# A4 — Validade física e de hardware

Evidência executável: `scripts/audit/physics_checks.py` (partes `units`, `regimes`, `sweeps`, `label`), `scripts/audit/check_f1_stale_timestamp.py` e `tests/audit/test_noise_end_to_end.py`. Saídas em `results/audit/physics/`.

Revisão de código independente marcada [rev]. Os achados [rev] de severidade alta foram **reconferidos** por execução própria ou pela fonte primária.

## 1. Canais e unidades (verificado nos objetos construídos)

Topologia `path_graph(3)` com `configs/realistic.yaml`, lida após `tl.init()` (`results/audit/physics/units_realistic.csv`):

| grandeza | pretendido | construído | status |
|---|---|---|---|
| atenuação | 0,2 dB/km = 2·10⁻⁴ dB/m | `QuantumChannel.attenuation` = 0,0002 | ok |
| meia fibra (meet-in-the-middle) | L/2 = 1000 m | `distance` = 1000,0 | ok |
| perda por meia fibra | 1 − 10^(−0,02) = 0,0450 | `loss` = 0,045007 | ok |
| atraso quântico por meia fibra | 1000 m / 2·10⁸ m/s = 5 µs | 5 000 000 ps | ok |
| canal clássico roteador–roteador | saltos × L/c = 10 µs por salto | 10 / 20 µs | ok |
| canal clássico roteador–BSM | 5 µs | 5 µs | ok |
| c na fibra | 2·10⁸ m/s | `SPEED_OF_LIGHT` = 2·10⁻⁴ m/ps | ok |
| η do enlace | η_mem · η_fibra(L/2) · η_det = 0,06762 · 0,955 · 0,8 | 0,05166 | ok |
| p de sucesso por tentativa BK | η²/2 | 1,334·10⁻³ (≈ 749 tentativas por par) | ok |
| `coherence_time` da memória SeQUeNCe | é o **cutoff** (expiração), não a decoerência | 0,1 s = `memory_cutoff_s` | ok, por desenho (`sequence_net.py:99`) |

Achado menor [rev, confirmado na leitura]: `classical_proc_delay_ps` existe no perfil e nunca é usado. Não há atraso de processamento clássico.

## 2. Geração: Barrett–Kok fotônico vs. gerador rápido

O teste unitário existente cobre **um único regime** (η_mem = 0,6, atenuação ignorada, sem ruído). A auditoria comparou os dois geradores (um enlace, 40 a 300 pares por modelo) no regime efetivamente usado em C e em regimes extremos (`results/audit/physics/regimes_summary.csv`):

| regime | η | tentativas esperadas | tentativas fotônico / rápido | latência média (ms) fotônico / rápido | KS latência p | Mann–Whitney tentativas p | F entregue fotônico / rápido |
|---|---|---|---|---|---|---|---|
| nominal (realistic) | 0,052 | 749 | 573 / 821 (n = 40 / 300) | 23,8 / 34,1 | 0,21 | 0,07 | 0,92 / 0,92 |
| 20 km, η_mem 0,5 | 0,252 | 31,4 | 31,1 / 32,0 | 14,5 / 15,0 | 0,71 | 0,54 | 0,92 / 0,92 |
| 0,2 km, η_mem 0,9, η_det 0,95 | 0,851 | 2,76 | 2,70 / 2,62 | 0,0157 / 0,0151 | 0,89 | 0,62 | 0,92 / 0,92 |
| dark counts 10⁴ Hz, η_mem 0,5 | 0,382 | 13,7 | 12,3 / 14,7 | 0,61 / 0,73 | 0,11 | 0,07 | 0,92 / 0,92 |
| dark counts 10⁶ Hz | — | — | **não executado** | — | — | — | — |

O regime de 10⁶ Hz foi interrompido: o custo cresce com o número de eventos de dark count, e o de 10⁴ Hz já levou 934 s. A análise analítica abaixo o substitui.

**Leitura:** nenhuma diferença significativa (todos os p > 0,07). No regime nominal, a amostra fotônica tem só 40 pares, porque cada par custa cerca de 5 s; com 750 tentativas por par, o erro padrão da média de tentativas é cerca de 118. Os dois modelos entregam o **mesmo estado**: Werner centrado em Φ⁺ com F = F₀. O revisor mostrou que o 2 saltos dá F = 0,8483 nos dois [rev].

**Domínio de validade do gerador rápido** [rev, analítico, consistente com os regimes acima]:
- **dark counts:** a fração de anúncios falsos fica abaixo de 1 % enquanto R_dc ≲ 10⁵ Hz, com a janela de 150 ps do SeQUeNCe. Com uma janela física de fóton NV (≈ 25 ns), os **dois** modelos erram a partir de R_dc ≳ 10³–10⁴ Hz;
- **enlace curto:** L ≳ 0,1 km. Abaixo disso o gerador rápido ignora o período de excitação (0,5 µs) e as janelas de 12,5 ns: com 0,02 km, 4,7 µs (fotônico) contra 3,1 µs (rápido) [rev];
- **cutoff:** muito maior que 6L/c;
- **um par BK por enlace de cada vez.**

O domínio usado (2 km, 10 Hz, cutoff 0,1 s) está **dentro** desse intervalo.

## 3. Achados de física

| ID | sev. | arquivo:linha | achado | evidência | efeito nos resultados relatados |
|---|---|---|---|---|---|
| **F1** | **high** (latente) | `src/qra/quantum/protocols.py:57-66` | **timestamp defasado** na geração fotônica com decoerência: `super()._entanglement_succeed()` dispara a atualização do ResourceManager → `noise.decohere` com o `_qra_last_update` do par **anterior** da memória; a hora de nascimento só é gravada depois | **reproduzido**: fotônico, 1 salto, F por requisição = 0,92 / 0,83 / 0,85 / 0,84 / 0,83 (slot 2 ms) e 0,92 / 0,53 / 0,53 / 0,53 / 0,53 (slot 100 ms); rápido = 0,92 sempre (`results/audit/physics/f1_stale_timestamp.csv`). A fidelidade passa a depender do espaçamento entre requisições, o que não é físico | **nenhum** resultado relatado usa fotônico com ruído: C e C_degraded usam `fast`, e `ideal` não tem decoerência. Bloqueia o uso do modo fotônico com ruído no framework. Correção: gravar `_qra_last_update = born` **antes** de `super()` |
| **F2** | **high** | `src/qra/physical/noise.py:25-32`; `configs/realistic.yaml:12` | **convenção de T_coh**: com erros só em Z, p_Z(t) = (1 − e^{−2t/T})/2 e a coerência decai como e^{−2t/T}, a mesma convenção do `_p_id` do SeQUeNCe. A fonte (Rozpędek et al. 2019, Ap. B, Eqs. 33–37) define λ₁ = (1 + e^{−a·n})/2, ou seja, coerência e^{−a·n} com a = a₀ + a₁·t_tentativa. O perfil tomou T = 1/(a₀/t_tent + a₁) = 0,1 s, mas o equivalente correto na convenção do SeQUeNCe é **T ≈ 0,2 s** | código lido e conferido numericamente [rev: ⟨X⟩(t=T) = e⁻² = 0,135]; fonte primária consultada (ar5iv 1809.00364, Apêndice B e Tabela 1) | o dephasing de idle fica **2× rápido demais**. Afeta fidelidade e "entregas úteis" em C (60,6 %; grade 35,7 %), não T_s de disponibilidade. Com T = 0,2 s, 2 saltos dão F 0,598 contra 0,533 [rev] |
| **F3** | med–high | `noise.py:99-108`; `sequence_net.py:169-178, 344-347` | dephasing por **relógio** em toda memória armazenada, inclusive extremos ociosos. Na fonte, a₀ = 1/2000 **por tentativa** é ruído de interação, que só ocorre em nós que estão tentando gerar; o termo de tempo é a₁ = 1/3 s⁻¹ (≈ 30× menor) | fonte primária (Tabela 1: "Dephasing of ¹³C due to interaction" a₀ por tentativa; "with time" a₁ por segundo) | memórias ociosas decaem até cerca de 30× rápido demais, somando-se a F2. A queda de qualidade em C está **superestimada** |
| F3b | medium | `configs/realistic.yaml:13` | a fonte também tem **despolarização** do ¹³C (b₀ = 1/5000 por tentativa, b₁ = 1/3 s⁻¹), não modelada (`decoherence_errors: [0,0,1]`) | Tabela 1 da fonte | subestima ruído; o sinal é oposto a F2/F3 e a magnitude é menor |
| F3c | medium (plausível) | `protocols.py:135-136` | F_m = 0,95 é, na fonte, um "parâmetro de despolarização da medida"; um canal despolarizante com parâmetro F dá inversão (1−F)/2 = 0,025, mas o código inverte com 1 − F_m = 0,05 | Tabela 1 (rótulo do parâmetro); a definição exata da fonte **não foi lida** no texto completo | erro de leitura possivelmente 2× maior; marcar como PLAUSIBLE até conferir o Apêndice B |
| **F4** | med–high | `sequence_net.py:96-105` (MemoryArray, `memo_size` 4) | cada memória do SeQUeNCe é um emissor independente, então um nó gera nos dois enlaces **em paralelo**. Um nó NV tem uma interface óptica: a geração é sequencial e precisa de transferência elétron→¹³C (porta extra), não modelada | leitura de código [rev] | latência subestimada (≈ 1,33× para 2 saltos, mais em cadeias longas); falta ruído de transferência. O perfil não é uma arquitetura NV |
| F5 | medium | `quantum/fast_generation.py:62-72`; SeQUeNCe `barret_kok.py:134-202` | o BK do SeQUeNCe espera uma ida e volta de negociação por rodada, mais o re-pareamento a cada tentativa: cerca de 46 µs por tentativa a 2 km. Em hardware, as duas rodadas são locais e só se espera o anúncio | [rev, verificado por execução]; consistente com 750 tentativas em ≈ 30 ms (§ 2) | latência por enlace (≈ 30 ms) é sobretudo **custo de protocolo**; a derivação de T a partir de "52 µs por tentativa" herda isso |
| F6 | medium | `protocols.py:135-136` | ruído de leitura por trajetória, porta e memória como canais (= A3-S3) | `tests/audit/test_noise_end_to_end.py` | "útil por requisição" é uma variável de trajetória |
| F7 | low | `sequence_net.py:93` | o modo rápido zera os dark counts; o fotônico usa janela de 150 ps (padrão do SeQUeNCe), cerca de 100× mais estreita que uma janela de fóton NV | analítico [rev] | desprezível com 10 Hz; os dois modelos erram com R_dc alto |
| F8 | low | `fast_generation.py:92-108` | o modo rápido ignora o período de excitação e as janelas de 12,5 ns | [rev] | só abaixo de 0,1 km |
| F9 | medium | `configs/degraded.yaml` | tempo médio por enlace de 223–278 ms contra cutoff/T de 20 ms: é uma **mudança de regime** dominada por expiração, não uma piora controlada | [rev, verificado por execução] | os resultados "degradados" medem a política de cutoff, não o hardware |
| F10 | medium | `realistic.yaml:14` | cutoff = T = 0,1 s não garante emaranhamento útil: um par Werner 0,92 com os dois qubits ociosos cai abaixo de 0,5 após cerca de 70 ms | [rev]; consistente com a fidelidade real de 2 saltos 0,576 em C (`label_vs_true_C.csv`) | 39 % das entregas de C estão abaixo de 0,5 e contam como sucesso em T (ver A5) |
| F11 | low | `fast_generation.py:127-128` | tentativas só são contabilizadas no anúncio, que é pré-amostrado | leitura | `eg_fail` subcontado em TIMEOUT e teardown (só contabilidade) |
| F12 | low | `sequence_net.py:267-281` | teardown instantâneo em todos os nós do caminho, sem mensagens: controlador **onisciente** | leitura (confirmado) | afeta `t_done`, pares desperdiçados e latência das falhas; não os estados entregues. Relevante para o IDS (A7) |
| F13 | low | `sequence_net.py:423` | `t_coherence_s=None` derruba `run_sequence` (`None > 0`) | reproduzido | robustez; a auditoria usa 0 |
| F14 | low | `sequence_net.py:95` | `count_rate` = 10¹² Hz (tempo morto de 1 ps) não é físico | leitura [rev] | só no ramo de falso positivo de ordem η² |
| F16 | info | `fast_generation.py:47-59` | probabilidades dos ramos BK exatas: p_S = η²/2, p_R2 conforme o tempo morto do detector | [rev] + regimes do § 2 | — |
| F17 | info | `bell.py:37-43`; SeQUeNCe `bsm.py` | os dois geradores entregam o mesmo estado Werner em Φ⁺ com F = F₀ | § 2 (F = 0,92 em todos os regimes) | correções subsequentes idênticas |
| F18 | info | `sequence_net.py:207, 248` | o rótulo de fidelidade do ResourceManager **nunca** decide nada: o alvo é 10⁻³, a purificação nunca dispara e só `fidelity > 0` é usado como sinal de sucesso | leitura (confirmado) | os resultados não dependem do rótulo heurístico |

**Rótulo vs. estado verdadeiro em C** (`results/audit/physics/label_vs_true_C.csv`, 47 825 entregas):

| saltos | F verdadeira | F do rótulo | fração < 0,5 (verdadeira) |
|---|---|---|---|
| 1 | 0,920 | 0,920 | 0 % |
| 2 | 0,576 | 0,846 | 27 % |
| 3 | 0,441 | 0,779 | 72 % |
| 4 | 0,385 | 0,716 | 95 % |
| 5 | 0,348 | 0,659 | 100 % |

- Correlação: 0,70.
- Desacordo no limiar de 0,5: 38,7 % das entregas.

Conclusão: o rótulo é inútil como medida de qualidade **e não pode ser feature de IDS** (A7).

## 4. Sanidade (varreduras A—R—B, modelo rápido, 40 requisições)

`results/audit/physics/sweeps.csv`:

| L (km) | 0,5 | 1 | 2 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|---|
| sucesso | 1,0 | 1,0 | 1,0 | 1,0 | 0,8 | 0,25 | 0 |
| latência (ms) | 9,9 | 20,3 | 43,9 | 110,6 | 311,6 | 514,7 | — |
| F entregue | 0,684 | 0,631 | 0,565 | 0,562 | 0,564 | 0,544 | — |
| fração útil (F ≥ 0,5) | 0,90 | 0,88 | 0,73 | 0,53 | 0,50 | 0,15 | 0 |

| T (s) | 0,01 | 0,03 | 0,1 | 0,3 | 1 | ∞ |
|---|---|---|---|---|---|---|
| F entregue | 0,435 | 0,474 | 0,565 | 0,660 | 0,723 | 0,758 |
| latência (ms) | 43,9 | 43,9 | 43,9 | 43,9 | 43,9 | 43,9 |

- **Monotonicidade:** sucesso e fração útil não crescem com L; latência cresce com L; F cresce com T.
- **Decoerência não altera o histórico de eventos:** a latência é idêntica para todo T.
- **Platô de F em L ≥ 2 km:** é seleção de sobrevivência pelo cutoff. Pares velhos expiram, e a perda aparece em disponibilidade, não na F dos entregues. Isso exemplifica por que a F média dos entregues mascara falhas (A5).
- **Limite analítico sem decoerência:** swap de Werner 0,92² + 0,08²/3 = 0,8485; com porta 0,98, 0,8365; com leitura 0,95², cerca de 0,760. Medido: **0,758**.
- **Probabilidades em [0, 1] e normalização de estados:** cobertas por `test_bk_attempt_probabilities` e `test_memories_released_and_states_normalized_after_run`.

## 5. Parâmetros NV: origem e classe

| parâmetro | valor | classe | fonte e observação |
|---|---|---|---|
| comprimento do enlace | 2 km | **hipotético** | escolha de projeto |
| atenuação | 0,2 dB/km | padrão de telecom (derivado) | a Tabela 1 da fonte lista L₀ = 0,542 km, que é 637 nm sem conversão; o valor de telecom (22 km) **não foi localizado** no texto lido. Plausível com conversão; NOT_VERIFIED na fonte |
| F₀ do par anunciado | 0,92 | **experimental**, fora de contexto | Hensen 2015: 637 nm, sem cavidade, sem conversão, 1,3 km. Ruído de conversão não incluído |
| η_mem = 0,46 · 0,49 · 0,3 | 0,0676 | **derivado de projeções (aspiracional)** | p_zpl = 0,46 e p_ce = 0,49 (Tabela 1 da fonte, conferidas); conversão 0,3 (legenda da Fig. 17 da fonte). Nunca demonstrados em conjunto |
| η_det | 0,8 | experimental (SNSPD) | Tabela 1 (conferido) |
| dark count | 10 Hz | experimental | Tabela 1 (conferido); ignorado no modo rápido |
| T_coh | 0,1 s | **derivado com escala errada** | F2/F3: deveria ser 0,2 s na convenção do SeQUeNCe, e por tentativa, não por relógio |
| tipo de erro de memória | só Z | simplificação | a fonte tem também despolarização (F3b) |
| cutoff | 0,1 s | política | F10 |
| `memo_size` | 4 | **incompatível** com NV | F4 |
| F_g | 0,98 | experimental (projeção de curto prazo) | Tabela 1 (conferido) |
| F_m | 0,95 | experimental | Tabela 1 (conferido); convenção possivelmente divergente (F3c) |
| p_swap | 1,0 | suposição justificada | BSM determinística por portas |
| resolução temporal | 150 ps | padrão do SeQUeNCe | não específico de NV (F7) |
| frequência de memória | 2 MHz | suposição | sem efeito (tentativas de cerca de 46 µs, F5) |

**A combinação não corresponde a nenhum dispositivo demonstrado.**
- Ela mistura a fidelidade de Hensen 2015 com eficiências de cavidade, conversão e SNSPD. Como recorda o revisor, p_S fica em cerca de 10⁻³ aqui contra cerca de 6·10⁻⁹ em Hensen.
- Usa Barrett–Kok, enquanto os experimentos recentes com NV usam *single-click*.
- Assume nós com vários emissores em paralelo.
- Aplica dephasing por relógio em vez de por tentativa.

**Rotulagem:** o rótulo "hardware NV realista" deve ser substituído por "perfil fenomenológico inspirado em NV (projeções de curto prazo)".

## 6. Nível de fidelidade de simulação por componente

| componente | nível |
|---|---|
| geração (eventos) | **estocástico com fundamento físico**: perda Beer–Lambert, escolha de detector, tempo morto; dark counts só no fotônico. O modo rápido é a marginal analítica do fotônico |
| geração (estado produzido) | **fenomenológico**: Werner fixo com F₀ |
| swapping (BSM) | **explícito por estado/circuito** |
| swapping (sucesso) | **puramente abstrato** (moeda) |
| ruído de BSM | **fenomenológico**: canal despolarizante + inversões amostradas |
| memória | **fenomenológico**: canal de Pauli aplicado explicitamente, com a escala de F2/F3 |
| cutoff | **abstrato** (política) |
| canais quânticos | **estocástico com fundamento físico**: perda e tempo de voo; sem ruído de fase ou polarização |
| sinalização clássica | **abstrata com tempo físico**: sem perda, sem processamento; teardown onisciente (F12) |

**Status do gate A4: PASS_WITH_LIMITATIONS.**
- Unidades, canais, geração (rápido ≡ fotônico no domínio usado), monotonicidade e limites analíticos: **PASS**.
- O perfil "NV realista": **FAIL como alegação de realismo de hardware.** F2 está confirmado na fonte, F3/F3b/F4 são inconsistências de arquitetura e F1 é um defeito latente no modo fotônico.
- Os resultados de **disponibilidade** (T_s) de C não dependem dessas escalas. Os de **qualidade** (fração útil, F entregue) dependem e precisam ser refeitos após a recalibração.
