# GATE 3 — Parâmetros físicos e cenários

**Veredito: PASS** — 40/40 testes (`tests/test_memory_decoherence.py`), além dos testes de Gate 1–2 reexecutados.

## 1. Arquitetura de referência (uma só plataforma)

Nós com **centros NV em diamante**: spin eletrônico como qubit de comunicação, memória de spin nuclear, heralding de dois fótons do tipo Barrett–Kok numa estação BSM no ponto médio do enlace, emissão com cavidade, conversão de frequência para a banda telecom e detectores de alta eficiência. Os parâmetros vêm de **uma única tabela publicada** de hardware NV de curto prazo:

- **[R19]** F. Rozpędek *et al.*, "Near-term quantum-repeater experiments with nitrogen-vacancy centers: Overcoming the limitations of direct transmission", *Phys. Rev. A* **99**, 052330 (2019), Tabela 1 (cada valor cita sua fonte experimental);
- **[H15]** B. Hensen *et al.*, "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres", *Nature* **526**, 682 (2015): fidelidade do estado anunciado 0.92 ± 0.03;
- **[A18]** M. H. Abobeih *et al.*, *Nat. Commun.* **9**, 2552 (2018): coerência > 1 s do spin eletrônico com desacoplamento dinâmico (limite superior para a faixa de sensibilidade).

**Ressalva de coerência:** [R19] modela o esquema de fóton único (e esquemas combinados), enquanto o SeQUeNCe implementa Barrett–Kok (dois fótons, P ∝ η²/2). Os parâmetros de dispositivo (eficiências, detectores, ruído) são da mesma plataforma. Só o protocolo de heralding muda, e ele é o que o simulador oferece.

## 2. Tabela de parâmetros

| parâmetro | ideal | físico (NV) | degradado | unidade | fonte | hipótese | faixa de sensibilidade | implementação |
|---|---|---|---|---|---|---|---|---|
| comprimento do enlace L | 1 | 2 | 10 | km | — (o artigo original não define distâncias) | enlace metropolitano | 1–40 | `link_length_km` → `qconnections.distance`; BSM no ponto médio (L/2 por lado) |
| atenuação α | 0 | 0.2 | 0.2 | dB/km | [R19]: L_att = 22 km em telecom ⇒ 4.343/22 = 0.197 | fibra SMF em 1550 nm | 0.17–0.25 | `attenuation_db_per_km` → `QuantumChannel.attenuation`; η = 10^(−αL/20) por meio-enlace |
| velocidade de propagação | 2·10⁸ | 2·10⁸ | 2·10⁸ | m/s | constante `SPEED_OF_LIGHT` do SeQUeNCe (n = 1.5); [R19] usa n = 1.44 (2.08·10⁸) | diferença de 4 % aceita | — | atrasos quânticos e clássicos |
| eficiência de emissão+coleta+conversão | 1 | 0.0676 | 0.0676 | — | [R19]: p_zpl = 0.46 (cavidade) × p_ce = 0.49 × conversão 0.3 | cavidade e conversão ainda não demonstradas juntas ([R19]) | 0.02–0.3 | `memory_efficiency` → `Memory.efficiency` |
| eficiência de detecção | 1 | 0.8 | 0.8 | — | [R19] (de [H15]) | — | 0.5–0.95 | `SingleAtomBSM.detectors[].efficiency` |
| dark counts | 0 | 10 | 10 | Hz | [R19] (de [H15]) | desprezado na geração rápida: 10 Hz × 150 ps ≈ 1.5·10⁻⁹ por janela | 0–1000 | detectores (modo fotônico) |
| fidelidade do par elementar F0 | 1 | 0.92 | 0.85 | — | [H15] | estado de Werner em torno de Φ⁺ | 0.8–0.97 | `raw_fidelity` → `_set_state_with_fidelity` |
| P(sucesso do swap) | 1 (0.8 no Nível B) | 1 | 1 | — | BSM determinística por portas no nó (sem limite de 50 % da óptica linear) | **probabilidade**, não fidelidade | 0.5–1 | `swapping_success_prob` (moeda do SeQUeNCe) |
| fidelidade de porta 2q | 1 | 0.98 | 0.95 | — | [R19] F_g (de Kalb 2017) | despolarizante de 2 qubits antes da BSM | 0.9–0.995 | `noise.apply_two_qubit_depolarizing` |
| fidelidade de medida | 1 | 0.95 | 0.90 | — | [R19] F_m (de Humphreys 2018; 0.98 no cenário melhorado) | troca de bit independente por resultado | 0.9–0.99 | `QraSwappingA` (troca dos bits relatados) |
| tempo de coerência T | ∞ | 0.1 | 0.02 | s | derivado de [R19]: defasagem nuclear por tentativa a0 = 1/2000 com ~52 µs/tentativa (L = 2 km) ⇒ 9.6 s⁻¹, + a1 = 1/3 s⁻¹ ⇒ T ≈ 0.1 s | canal de Pauli dominado por Z | 0.01–3 ([A18] como teto) | `noise.NoiseModel` (taxas como `Memory.bds_decohere`) |
| tipo de erro de memória | — | (0,0,1) | (0,0,1) | pesos X,Y,Z | [R19] (a0, a1 são de defasagem) | — | (⅓,⅓,⅓) como alternativa | `decoherence_errors` |
| cutoff de memória | ∞ | 0.1 | 0.02 | s | política = T | pares mais velhos que T são descartados | 0.02–1 | `Memory.coherence_time` (expiração do SeQUeNCe) |
| memórias por roteador | 4 | 4 | 4 | — | — | requisições sequenciais: 1 (extremos) ou 2 (interiores) bastam | 1–8 | `memo_size` |
| atraso clássico | L·d/c | L·d/c | L·d/c | ps | d = distância em saltos | controle sobre a mesma fibra | — | `cconnections.delay` |

Consequência direta (física): η_total = 0.0517 e P_BK = η²/2 = 1.33·10⁻³ por tentativa; ~750 tentativas, ≈ 31 ms por par elementar a 2 km.

## 3. Extensões físicas e sua validação

| item | validação | resultado |
|---|---|---|
| decoerência de Pauli em matriz densidade | contra `Memory.bds_decohere` do próprio SeQUeNCe (formalismo BDS), 3 tipos de erro × 3 tempos | igual a 10⁻¹² |
| ruído de porta/medida na BSM | contra a fórmula analítica `EntanglementSwappingA_BDS.swapping_res` (5 pares de fidelidades × 3 pares de entrada) | igual a 10⁻¹² |
| canal despolarizante em fatores separados | funde os fatores e preserva o traço | ok |
| **geração BK rápida** | contra o BK fotônico do SeQUeNCe, 2 orientações (primário requisitante/respondente), 300 requisições cada: latência mínima igual (± 12.5 ns de *time-bin*), KS em 1 µs com p > 0.01, nº médio de falhas = 1/P_S − 1 dentro de 4 erros-padrão, mesmo estado de Werner | ok |

**Ordem dos elementos BDS do SeQUeNCe:** [Φ⁺, Φ⁻, Ψ⁺, Ψ⁻] (I, Z, X, Y), deduzida da matriz de transferência de `bds_decohere`.

**Modelo da geração rápida** (`src/qra/quantum/fast_generation.py`), derivado da lógica de `SingleAtomBSM` e confirmado contra rastros:
- P_S = η²/2; P_R2 = η(1−η)/2 + (η²/2 + 2η(1−η))/4. O segundo termo é o falso anúncio de \|11⟩ por tempo morto do detector, que o round 2 rejeita. P_R1 = 1 − P_S − P_R2. Medido: η = 1 → 0.51/0.13/0.36 (teórico 0.5/0.125/0.375); η = 0.6 → 0.19/0.29/0.52 (teórico 0.18/0.285/0.535).
- Tempos a partir do `start()` do primário: sucesso em 6L/c, falha no round 1 em 3L/c, falha no round 2 em 6L/c, e cada nova tentativa paga o re-pareamento do gerenciador de recursos (L/c ou 2L/c).

## 4. Testes de sanidade (todos passam)

- A transmissividade diminui estritamente com a distância; η(0) = 1; η(10 km, 0.2 dB/km, meio-enlace) = 10^(−0.1).
- Menor T nunca melhora a fidelidade (canal isolado e rede completa: F(T = 1) > F(0.1) > F(0.01)).
- Enlaces mais longos (1, 10, 40 km) reduzem a fidelidade média entregue na rede.
- **Decoerência não altera o histórico de eventos:** com as mesmas sementes, latências e números de tentativas são idênticos com e sem decoerência; só a fidelidade muda (o canal é determinístico e não consome números aleatórios).
- Ao fim das execuções, todas as memórias estão RAW e todos os estados têm traço 1; todos os desfechos pertencem às 5 categorias.
- Probabilidades em [0,1] (P_S, P_R1, P_R2 numa grade de η; probabilidades de Pauli em função do tempo).
- Causalidade: testes de Gate 1–2 (mensagens chegam após `saltos × L/c`; swaps só depois dos pares que consomem).

## 5. Peculiaridades encontradas durante o Gate 3
- O processo de dark counts do SeQUeNCe é auto-perpetuante: com `stop_time` padrão (10²³ ps), a simulação nunca termina. O `run_sequence` agora para logo após a última janela de requisição.
- A expiração por `coherence_time` do SeQUeNCe conta do início da última tentativa BK; na geração rápida conta do clique (diferença < 1 tentativa).

## 6. Observação física preliminar (motiva H3)
No cenário NV (12 nós em grade, 100 requisições), **100 % das requisições entregam um par** (P_swap = 1, janela de 1 s), mas a fidelidade entregue cai com os saltos: 0.92 (1 salto) → ≈ 0.55 (2) → ≈ 0.44 (3) → ≈ 0.39 (4). Uma métrica de sucesso pura (o T_s do artigo) não distingue esse regime; é preciso medir também a **entrega acima de um limiar de fidelidade**.
