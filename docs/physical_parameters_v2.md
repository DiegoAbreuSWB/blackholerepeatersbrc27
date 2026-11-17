# Perfil `nv_phenom_v2` — parâmetros físicos (Frente A)

**Perfil fenomenológico inspirado em NV (projeções de curto prazo). Não é "realista".** Arquivo: `configs/nv_phenom_v2.yaml`. Contrato normativo: `docs/ids/07_implementation_contracts.md` (Frente A). Motivação: auditoria independente, `docs/audit/04_physics_and_hardware_validity.md` (achados F2, F3, F3b, F3c, F4, F10) e `docs/audit/08_findings_matrix.md`.

> **A combinação de parâmetros abaixo não corresponde a nenhum dispositivo demonstrado.** Ela junta a fidelidade do par anunciado de Hensen 2015 (637 nm, sem cavidade, sem conversão) com projeções de cavidade, conversão de frequência e detectores SNSPD que nunca foram demonstradas em conjunto. Usa *heralding* Barrett–Kok (o que o SeQUeNCe implementa), enquanto a fonte modela o esquema *single-click*. A atenuação de 0,2 dB/km (padrão de fibra telecom) e a eficiência de conversão 0,3 são valores **assumidos**, **não** constam da Tabela 1 da fonte.

## 1. Fontes

- **[R19]** F. Rozpędek *et al.*, "Near-term quantum-repeater experiments with nitrogen-vacancy centers: Overcoming the limitations of direct transmission", *Phys. Rev. A* **99**, 052330 (2019): Tabela 1 (parâmetros) e Apêndice B, Eqs. 33–37 (canais de ruído da memória ¹³C).
- **[H15]** B. Hensen *et al.*, *Nature* **526**, 682 (2015): fidelidade do par NV–NV anunciado, 0,92 ± 0,03.
- Os valores de [R19] foram transcritos conforme a auditoria (`docs/audit/04`, §3 e §5) e o contrato 07; a fonte experimental original de cada linha da Tabela 1 **não** foi relida nesta tarefa.

Classes: **experimental** (medido, possivelmente em outro contexto), **derivado** (calculado a partir de outros valores), **hipotético** (escolha de cenário), **aspiracional** (projeção não demonstrada), **política** (escolha de operação da rede), **convenção** (escolha de modelagem).

## 2. Tabela de parâmetros

| parâmetro | campo | valor | unidade | fonte | classe | convenção / implementação |
|---|---|---|---|---|---|---|
| comprimento do enlace L | `link_length_km` | 2 | km | — | hipotético | estação BSM no ponto médio (L/2 por lado); atraso clássico L/c com c = 2·10⁸ m/s (constante do SeQUeNCe) |
| atenuação α | `attenuation_db_per_km` | 0,2 | dB/km | padrão de fibra SMF em 1550 nm (**não** é da Tabela 1 de [R19], que lista L₀ = 0,542 km em 637 nm) | hipotético (valor padrão assumido) | η_fibra = 10^(−α·L/2/10) por meio-enlace = 0,955 |
| fidelidade do par anunciado F₀ | `raw_fidelity` | 0,92 | — | [H15] | experimental, **fora de contexto** (637 nm, sem cavidade nem conversão; ruído de conversão não incluído) | estado de Werner centrado em Φ⁺ |
| eficiência de emissão+coleta+conversão η_mem | `memory_efficiency` | 0,06762 = 0,46 · 0,49 · 0,3 | — | p_zpl = 0,46 e p_ce = 0,49: Tabela 1 de [R19]; conversão 0,3: legenda da Fig. 17 de [R19] | aspiracional (p_zpl, p_ce: projeções com cavidade) × hipotético (conversão 0,3 assumida) | `Memory.efficiency` |
| eficiência de detecção η_det | `detector_efficiency` | 0,8 | — | Tabela 1 de [R19] | experimental (SNSPD) | detectores da estação BSM |
| dark counts | `dark_count_hz` | 10 | Hz | Tabela 1 de [R19] | experimental | desprezados analiticamente pelo gerador rápido (10 Hz × 150 ps ≈ 1,5·10⁻⁹ por janela) |
| resolução temporal | `time_resolution_ps` | 150 | ps | padrão do SeQUeNCe | convenção | não específica de NV; sem efeito no gerador rápido |
| taxa máxima de excitação | `memory_frequency_hz` | 2·10⁶ | Hz | — | hipotético | sem efeito no gerador rápido (tentativas de ≈ 41–52 µs, achado F5) |
| fidelidade de porta de 2 qubits F_g | `gate_fidelity` | 0,98 | — | Tabela 1 de [R19] | experimental (projeção de curto prazo) | despolarizante de 2 qubits nos qubits da BSM: ρ → F_g ρ + (1 − F_g) I/4 |
| parâmetro de medida F_m | `meas_fidelity` | 0,95 | — | Tabela 1 de [R19] | experimental | com `meas_error_model: depolarizing`: canal despolarizante F_m antes de cada medida ⇒ cada bit da BSM invertido com q = (1 − F_m)/2 = 0,025 (resolve F3c conforme o contrato; o modo `flip`, legado, usa q = 1 − F_m) |
| modelo de erro de leitura | `meas_error_model` | `depolarizing` | — | Tabela 1 de [R19] (rótulo do parâmetro) | convenção | ver linha anterior |
| modo do ruído de leitura | `readout_noise_mode` | `channel` | — | — | convenção | bits verdadeiros enviados; no destino, após a correção do SeQUeNCe, canal de Pauli {I: (1−q)², Z: q(1−q), X: q(1−q), ZX: q²} (bit m0 ↔ Z, m1 ↔ X) = média exata das trajetórias; F por requisição determinística. O ataque *control-flip* continua atuando sobre os bits enviados |
| modelo de ruído da memória | `noise_model` | `rozpedek` | — | [R19] Ap. B, Eqs. 33–37 | convenção | substitui o canal de Pauli legado com T_coh (`t_coherence_s: -1`, desligado) |
| dephasing por tentativa a₀ | `dephasing_per_attempt` | 1/2000 = 0,0005 | por tentativa | Tabela 1 de [R19] ("dephasing do ¹³C por interação") | experimental (projeção de curto prazo) | λ₁ = (1 + e^{−a₀ n})/2, ρ → λ₁ρ + (1−λ₁)ZρZ, aplicado às memórias **armazenadas** do nó que tenta (regra de contagem na §4) |
| dephasing por tempo a₁ | `dephasing_rate_hz` | 1/3 | s⁻¹ | Tabela 1 de [R19] | experimental (projeção de curto prazo) | λ₁ = (1 + e^{−a₁ t})/2 para toda memória armazenada, aplicado de forma preguiçosa (exato: canais de Pauli comutam) |
| despolarização por tentativa b₀ | `depolarizing_per_attempt` | 1/5000 = 0,0002 | por tentativa | Tabela 1 de [R19] | experimental (projeção de curto prazo) | λ₂ = e^{−b₀ n}, ρ → λ₂ρ + (1−λ₂) I/2 |
| despolarização por tempo b₁ | `depolarizing_rate_hz` | 1/3 | s⁻¹ | Tabela 1 de [R19] | experimental (projeção de curto prazo) | λ₂ = e^{−b₁ t} |
| fidelidade de transferência F_swap | `transfer_fidelity` | 0,9604 = F_g² | — | contrato 07 (duas portas de 2 qubits por transferência elétron→¹³C) | derivado (simplificação) | despolarizante de 1 qubit com λ = F_swap no qubit anunciado em um nó **intermediário** da reserva (gerador rápido e fotônico) |
| interfaces ópticas por nó | `optical_interfaces_per_node` | 1 | — | plataforma NV: um spin eletrônico (interface óptica) por nó | hipotético (arquitetural) | geração **sequencial** por nó: um enlace só começa a tentar quando as interfaces dos dois extremos estão livres (só no gerador rápido) |
| memórias por roteador | `memo_size` | 4 | — | — | hipotético | número de qubits de armazenamento (¹³C) por nó; capacidade não restringe a geração, que é limitada pela interface |
| P(sucesso do swap) | `swap_success_prob` | 1,0 | — | BSM determinística por portas no nó | hipotético (suposição justificada) | probabilidade, não fidelidade |
| cutoff de memória | `memory_cutoff_s` | 0,05 | s | escolha por F alvo (§3) | política | expiração do SeQUeNCe contada a partir do clique (gerador rápido) |
| T_coh legado | `t_coherence_s` | −1 (desligado) | s | — | convenção | `noise_model: rozpedek` recusa T_coh > 0 (evita contar o ruído duas vezes) |
| gerador | `generation_model` | `fast` | — | validado contra o BK fotônico (auditoria, §2) | convenção | ruído por tentativa e interfaces finitas só existem no modo rápido; no fotônico, `NotImplementedError` |

**Grandezas derivadas** (L = 2 km): η_total = η_mem · η_fibra · η_det = 0,0517; P_sucesso por tentativa BK = η²/2 = 1,33·10⁻³, ≈ 749 tentativas por par; ≈ 41,5 µs (primário respondente) ou 51,5 µs (primário requisitante) por tentativa falha na temporização do BK do SeQUeNCe (achado F5: é sobretudo custo de protocolo); ≈ 31–39 ms por par elementar. Enquanto tenta, um nó aplica a₀/t_tentativa ≈ 10–12 s⁻¹ de dephasing às memórias armazenadas, cerca de 30× o termo a₁ = 1/3 s⁻¹.

**Convenções de coerência.** Na convenção legada (canal de Pauli do SeQUeNCe, só Z), a coerência decai como e^{−2t/T}; no modelo `rozpedek`, como e^{−a₁ t}. Equivalência do termo de tempo: T = 2/a₁ = 6 s (auditoria F2). O termo por tentativa não tem equivalente em T: depende de quantas tentativas o nó faz enquanto guarda o qubit.

## 3. Escolha do cutoff (F alvo)

Critério: **o maior valor redondo de cutoff para o qual um par guardado num nó intermediário durante todo o cutoff, com o nó tentando continuamente no outro enlace (geração sequencial), ainda produz após um swap (2 saltos) F(Φ⁺) > 0,5 com margem.**

Cálculo analítico (estados de Werner; taxa média de 21 500 tentativas/s, média entre primário requisitante e respondente): o par do lado que espera sofre transferência (F₀ → F_swap·F₀ + (1−F_swap)/4 = 0,893), dephasing e despolarização por tentativa e por tempo no nó intermediário, só por tempo no extremo; o par parceiro chega fresco (0,893); swap de Werner F = F₁F₂ + (1−F₁)(1−F₂)/3; porta F → F_g F + (1−F_g)/4; leitura F → (1−q)² F + (1 − (1−q)²)(1−F)/3.

| espera w (ms) | 0 | 10 | 20 | 31 | 40 | **50** | 60 | 75 | 100 |
|---|---|---|---|---|---|---|---|---|---|
| tentativas no nó | 0 | 215 | 430 | 667 | 861 | 1 076 | 1 291 | 1 614 | 2 151 |
| F do par que esperou | 0,893 | 0,818 | 0,753 | 0,692 | 0,648 | 0,606 | 0,569 | 0,522 | 0,462 |
| F entregue, 2 saltos | 0,755 | 0,696 | 0,645 | 0,597 | 0,563 | **0,529** | 0,500 | 0,464 | 0,416 |

O cruzamento de 0,5 fica em ≈ 60 ms; uma variação de ±10 % na taxa de tentativas o desloca em ≈ ±5 ms. **Cutoff = 50 ms** (pior caso analítico 0,529).

Verificação por simulação (`run_sequence`, cadeias 0–…–h, 40 requisições sequenciais, semente 11, janela 1 s, `swap_failure_budget=None`, interface única):

| saltos | cutoff | F média | F mínima | fração útil (F > 0,5) | latência média (ms) |
|---|---|---|---|---|---|
| 1 | qualquer | 0,920 | 0,920 | 1,00 | 25,0 |
| 2 | 30 ms | 0,686 | 0,593 | 1,00 | 66,5 |
| 2 | **50 ms** | 0,650 | **0,518** | **1,00** | 76,6 |
| 2 | 100 ms / ∞ | 0,625 | 0,453 | 0,88 | 50,8 |
| 3 | 30 ms | 0,541 | 0,451 | 0,85 | 183,1 |
| 3 | **50 ms** | 0,512 | 0,425 | 0,53 | 81,8 |
| 3 | 100 ms | 0,470 | 0,352 | 0,38 | 93,0 |
| 3 | ∞ | 0,462 | 0,317 | 0,40 | 77,0 |

- Com 50 ms, todas as entregas de 2 saltos ficam acima de 0,5. O custo é latência: pares que expiram são regenerados (em 2 saltos, com 100 ms nenhum par expirou nesta amostra, daí o resultado igual ao de ∞).
- Com 30 ms, a fidelidade sobe pouco, mas a regeneração em 3 saltos ("pingue-pongue" entre os enlaces que disputam a interface) mais que dobra a latência.
- Com 40 requisições, a latência média tem erro padrão de ≈ 15 %.
- **Nenhum cutoff garante 3 ou mais saltos acima de 0,5 neste perfil.** O limite vem de F₀, porta, leitura e transferência, além do ruído por tentativa. Os resultados de qualidade para cadeias longas devem ser lidos como tal.

## 4. Regras de modelagem (gerador rápido)

- **Ruído por tentativa (a₀, b₀).** Ao anunciar um par no enlace (u, v) após n tentativas no intervalo [t_ini, t_herald], cada **outra** memória já armazenada em u ou v recebe n_ef tentativas de ruído: n_ef = n · (t_herald − max(t_b, t_ini)) / (t_herald − t_ini). Aqui t_b é o nascimento da memória (clique do seu anúncio). A regra é exata no modo sequencial (t_b ≤ t_ini) e rateada no modo paralelo. As duas pontas tentam (Barrett–Kok), então ambas aplicam o ruído. **Convenção de contagem:** n é o número de tentativas Barrett–Kok (falhas + 1). Uma tentativa que chega à rodada 2 envolve uma segunda excitação óptica, mas conta como uma só tentativa, como no contrato 07 (a₀/b₀ por tentativa). Em `nv_phenom_v2` há ≈ 1,05 rodadas de excitação por tentativa (η = 0,052), de modo que contar excitações aumentaria o expoente do ruído por tentativa em ≈ 5 %.
- **Transferência.** É aplicada ao qubit anunciado em todo nó intermediário da reserva, inclusive ao segundo enlace de um nó. Com uma única interface, só o primeiro precisaria ser transferido. A regra do contrato, portanto, superestima o ruído em até um fator F_swap por nó intermediário (questão aberta).
- **Interface única.** Cada interface de um nó guarda todas as suas reservas vivas (enlaces agendados que ainda podem ser anunciados). Ela fica livre no último anúncio entre essas reservas. Um enlace que começa em t₀ só passa a tentar em t_ini = max(t₀, livre_u, livre_v), e o anúncio fica em t_ini + tempo amostrado. As duas interfaces ficam ocupadas até o anúncio. Se um protocolo é removido antes do anúncio (*teardown*), sua reserva deixa de ocupar a interface. As reservas anteriores continuam valendo: remover um enlace que esperava atrás de outro ainda ativo não libera a interface. Um enlace que já esperava pelo removido mantém o início planejado (conservador). Com k > 1 interfaces, o enlace usa, em cada ponta, a que fica livre primeiro.
- **Leitura como canal.** O canal é aplicado logo após a correção de Pauli do SeQUeNCe e antes da atualização do gerenciador de recursos, que pode entregar o par. Os bits efetivamente enviados ao nó da direita ficam em `QraSwappingA.qra_meas_bits` (p.ex. `"01"`, ou `None` se nada foi enviado).

## 5. Limitações conhecidas

- As tentativas de uma sequência que nunca é anunciada (*teardown* no meio) não são cobradas como ruído. Isso só afeta memórias que o mesmo *teardown* descarta.
- O ruído por tentativa é rateado no tempo dentro de [t_ini, t_herald], sem simular cada tentativa.
- Dark counts são desprezados no gerador rápido. O período de excitação e as janelas de 12,5 ns também são ignorados (válido para L ≳ 0,1 km; auditoria F7, F8).
- A duração de cada tentativa herda o custo de protocolo do BK do SeQUeNCe (F5). Isso não afeta o ruído por tentativa, mas alonga a exposição aos termos por tempo (a₁, b₁) e a latência.
- No modo fotônico, ruído por tentativa e interfaces finitas levantam `NotImplementedError`. Os termos por tempo, o modelo de leitura e a transferência funcionam nos dois modos.
- Com os padrões (`noise_model: legacy`, `meas_error_model: flip`, `readout_noise_mode: trajectory`, `transfer_fidelity: None`, `optical_interfaces_per_node: None`), o simulador é bit a bit idêntico ao anterior (verificado com `scripts/audit/repro_subset.py --levels B_crn C`).

## 6. Testes

`tests/test_physics_v2.py` faz verificações analíticas independentes, com fórmulas de referência escritas no teste em NumPy:

- os canais do Ap. B em matrizes densidade aleatórias;
- o decaimento temporal de Φ⁺, direto no `NoiseModel` e por `run_sequence` numa cadeia de 2 enlaces (a₁, b₁ somados sobre o tempo de armazenamento dos 4 qubits);
- o ruído por tentativa no nó do meio de uma cadeia de 2 enlaces, a partir das contagens de tentativas registradas;
- a média de trajetória (1−q)² com q = (1−F_m)/2;
- o modo canal determinístico e igual à média das trajetórias;
- o ataque *control-flip* nos dois modos e o valor de `qra_meas_bits` (bits verdadeiros, com m0 invertido pelo ataque);
- a transferência só em nós intermediários (rápido e fotônico);
- a interface única mais lenta e sem intervalos de tentativa sobrepostos por nó, inclusive com reservas sobrepostas e *teardown* de um enlace em espera; a liberação da interface por *teardown*; k = 2 igual a ilimitado numa cadeia; k < 1 rejeitado;
- `NotImplementedError` no fotônico;
- o carregamento e uma execução de 3 nós com o perfil `nv_phenom_v2`.
