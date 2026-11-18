# Auditoria do perfil NV (`nv_phenom_v2`) para o artigo SBRC

O perfil original (`configs/nv_phenom_v2.yaml`, commit `8b525b8`) foi **preservado**. Os quatro braços de falha honesta são sobreposições declaradas na campanha (`p_fail` → `swap_success_prob = 1 − p_fail`), não um perfil novo. Rótulo mantido: **perfil fenomenológico inspirado em NV**, não um dispositivo demonstrado. Detalhes de implementação e testes: `docs/physical_parameters_v2.md`.

Classes: **H** medida de hardware (experimental, possivelmente fora de contexto); **M** valor de modelo/projeção (aspiracional ou derivado); **S** hipótese de cenário ou política.

## 1. Tabela de parâmetros

| parâmetro | unidade | ponto da pilha | fonte específica | valor de referência | valor simulado | classe |
|---|---|---|---|---|---|---|
| comprimento do enlace | km | camada física (fibra) | — | — | 2 (BSM no meio) | S |
| atenuação | dB/km | camada física | padrão SMF 1550 nm (não está na Tab. 1 de [R19]) | 0,2 | 0,2 | S |
| fidelidade do par anunciado | — | geração (*herald*) | [H15] (637 nm, sem cavidade nem conversão); Pompili 2021: 0,81–0,82 por enlace (*single-click*) | 0,92 ± 0,03 [H15] | 0,92 (Werner em Φ⁺) | H (fora de contexto) |
| eficiência emissão·coleta·conversão | — | geração | [R19] Tab. 1 (p_zpl 0,46, p_ce 0,49) × conversão 0,3 ([R19] Fig. 17) | 0,0676 | 0,0676 | M |
| eficiência de detecção | — | estação BSM | [R19] Tab. 1 | 0,8 | 0,8 | H |
| contagens escuras | Hz | estação BSM | [R19] Tab. 1 | 10 | desprezadas no gerador rápido (≈1,5·10⁻⁹ por janela) | H |
| fidelidade de porta 2 qubits F_g | — | swap (BSM local) | [R19] Tab. 1 | 0,98 | 0,98 (despolarizante) | H (projeção de curto prazo) |
| parâmetro de leitura F_m | — | swap (BSM local) | [R19] Tab. 1 | 0,95 | 0,95 (bit invertido com q = 0,025, canal no destino) | H |
| dephasing por tentativa a₀ | 1/tentativa | memória ¹³C durante geração | [R19] Tab. 1, Ap. B | 1/2000 | 1/2000 (N₁/e implícito = 2000 tentativas) | H (projeção) |
| despolarização por tentativa b₀ | 1/tentativa | memória ¹³C | [R19] Tab. 1 | 1/5000 | 1/5000 | H (projeção) |
| dephasing / despolarização por tempo a₁, b₁ | s⁻¹ | memória ¹³C | [R19] Tab. 1 | 1/3, 1/3 | 1/3, 1/3 | H (projeção) |
| transferência elétron → ¹³C | — | nó intermediário | contrato 07 (F_g²) | — | 0,9604 | M (derivado) |
| interfaces ópticas por nó | — | geração | arquitetura NV (um spin eletrônico) | 1 | 1 (geração sequencial) | S |
| memórias por nó | — | gerenciador de recursos | — | — | 4 | S |
| cutoff de memória | s | gerenciador de recursos | política por F alvo (`physical_parameters_v2.md` §3) | — | 0,05 | S (política) |
| **falha honesta de swap** | por tentativa | swap (moeda antes da decisão do atacante) | sensibilidade deste trabalho | — | 0; 0,1; 0,2; 0,3 | S |
| heralding | — | geração | SeQUeNCe implementa Barrett–Kok; experimentos de Delft usam *single-click* | single-click | Barrett–Kok (gerador rápido calibrado contra o fotônico) | M (diferença de protocolo) |

[R19] Rozpędek *et al.*, PRA 99, 052330 (2019). [H15] Hensen *et al.*, Nature 526, 682 (2015).

## 2. Cadeia curta: simulado vs. experimentos de Delft

`scripts/sbrc/nv_chain_check.py` (`results/sbrc/nv_chain/nv_chain.csv`): cadeias de 1 e 2 enlaces, 60 requisições sequenciais, semente 11, sinalização causal, sem ataque.

| grandeza | simulado (este perfil) | referência experimental | condicionamento | leitura |
|---|---|---|---|---|
| fidelidade do enlace | 0,920 (no *herald*) | 0,81–0,82 por enlace (Pompili 2021) | por par anunciado | simulado otimista (+0,10); herda F₀ de [H15] e Barrett–Kok |
| taxa de geração elementar | 33–40 Hz (≈ 650–730 tentativas BK por par; ≈ 25–30 ms por par) | 9 Hz e 7 Hz (Pompili 2021) | por par anunciado, sem *overheads* de CR check e estabilização de fase | simulado ~4× mais rápido: projeções de cavidade, conversão e SNSPD; tempo por tentativa herdado do BK do SeQUeNCe |
| fidelidade após um swap (2 enlaces) | 0,645–0,661 média; mínimo 0,517–0,522; 100 % acima de 0,5 | 0,551(13) média sobre resultados da BSM; 0,587(28) para o resultado 00 (Pompili 2021); ≈0,61 estimado (Hermans 2022) | por par entregue (simulado aceita todo resultado da BSM) | simulado ~0,1 acima da média experimental, coerente com a diferença de F do enlace |
| memória durante tentativas | N₁/e = 1/a₀ = 2000 tentativas | 1843 ± 32 (Pompili 2021); ≈ 5300 com desacoplamento (Hermans 2022) | por tentativa | compatível (mesma ordem de grandeza) |
| armazenamento antes do swap | 16–20 ms médios | timeout de 450 (Pompili) e 1000 (Hermans) tentativas | por requisição | cutoff de 50 ms é política deste perfil |
| latência de entrega (2 enlaces) | 64–88 ms | taxa do protocolo de swapping 1/(40 s) (Pompili 2021); teletransporte 1/(117 s) (Hermans 2022) | por requisição vs. por execução completa com *overheads* | **não comparável diretamente**: os experimentos incluem CR checks, estabilização de fase, timeouts e reinícios |
| sucesso por requisição (2 enlaces) | 1,00; 0,98; 0,98; 0,92 para p_falha 0; 0,1; 0,2; 0,3 | — | orçamento de 2 falhas de swap e janela de 1 s | efeito direto da falha honesta |

**Diferenças de regime** (declaradas no artigo):
- distâncias de laboratório e 637 nm nos experimentos vs. 2 km telecom com conversão no perfil;
- *single-click* (Delft) vs. Barrett–Kok (SeQUeNCe);
- o gerador rápido herda a temporização do BK do SeQUeNCe (custo de protocolo por tentativa, achado F5 da auditoria) e despreza contagens escuras;
- o perfil supõe BSM determinística no nó (`swap_success_prob = 1` no braço 0 %); os braços 10–30 % são sensibilidade, não medida.

**Conclusão da auditoria.** Nenhuma dimensão é calibrada contra um experimento único: taxa e F de enlace são otimistas (projeções), o ruído de memória por tentativa é compatível, e a F pós-swap fica ~0,1 acima da média de Pompili 2021. O rótulo "fenomenológico inspirado em NV" é mantido no artigo, com essas discrepâncias expostas.

## 3. Moeda de falha honesta: denominador e interação com as variantes

- Sorteio: `natural_success = gen.random() < swap_success_prob` no início de cada swap (`QraSwappingA._run`), do gerador físico do nó; a decisão do atacante usa o gerador próprio da política (`QBHAPolicy.rng`), consultada antes, e só tem efeito se `natural_success` for verdadeiro. Logo: ações efetivas = q × (1 − p_falha) × oportunidades; o denominador da taxa injetada é o número de tentativas de swap (todas, elegíveis ou não).
- Separação de mecanismos: falha de geração (Barrett–Kok, gerador rápido), expiração de memória (cutoff), degradação dos pares (`NoiseModel`), falha honesta (moeda acima) e decisão do atacante (política) têm geradores e pontos distintos.
- Validação na campanha: `results/sbrc/final/analysis/swap_coin.csv` compara, por nível, a fração de swaps com falha natural (relatada, sem ação maliciosa) com p_falha, e a fração de oportunidades com ação com q × (1 − p_falha).
