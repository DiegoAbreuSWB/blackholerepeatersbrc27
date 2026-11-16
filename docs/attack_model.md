# GATE 4 — Modelo de ataque QBHA implementado no protocolo

**Veredito: PASS** — 11/11 testes (`tests/test_black_hole_attack.py`).

## 1. Modelo de ameaça
- O adversário controla `⌊f·n⌋` roteadores (padrão f = 0.2, como no código original). A posição é aleatória (padrão), por grau ou por betweenness (`src/qra/attacks/qbha.py: select_attackers`).
- Cada atacante tem **um alvo**, sorteado entre os nós honestos (`select_targets`), como no código original.
- **Observabilidade do atacante:** só o que um repetidor vê no próprio plano de controle, isto é, a reserva RSVP que gerou a regra de swapping (`initiator`, `responder`). O alvo é casado com o `initiator` (padrão, igual ao original); `responder` e `either` são opcionais.
- **Intensidade** = probabilidade de agir num swap elegível, **independente** de `swap_success_prob` (testado com P_swap ∈ {1, 0.6}). Equivalência com o artigo: o atacante do código original usa 0.4 no lugar de 0.8 no seu fator, o que corresponde aqui a intensidade 0.5 sobre P_swap = 0.8 (0.8 × 0.5 = 0.4). "Deliberadamente falham" ([C] §4) corresponde a intensidade 1.

## 2. Onde o ataque atua
`QraSwappingA.start()` (subclasse do swapping por circuito do SeQUeNCe) consulta a política do **próprio nó** antes de cada swap. A moeda física de sucesso e o número aleatório da medida são sorteados **antes** da decisão e de forma idêntica nos ramos honesto e malicioso. A decisão do atacante usa um gerador separado (`QBHAPolicy.rng`). Assim, o ataque não desloca as sequências aleatórias físicas.

| variante | o que o repetidor faz | efeito físico/protocolar | assinatura observável |
|---|---|---|---|
| **QBHA-abort** | não executa a BSM; envia `fidelity = 0` aos dois parceiros; libera as memórias | os dois pares elementares são consumidos; os parceiros resetam; regeneração | indistinguível de uma falha natural de swap numa mensagem isolada |
| **QBHA-operation** (`report=failure`) | mede Z⊗Z (circuito sem CNOT/H) em vez da base de Bell; relata falha | os pares são destruídos por medida; A–B fica num estado produto | idem abort para quem observa mensagens |
| **QBHA-operation** (`report=success`) | idem, mas relata sucesso com os bits medidos | **par entregue não emaranhado** (concorrência 0, F ≤ 0.5) | detectável por teste de fidelidade dos pares entregues |
| **QBHA-control** `drop` | BSM correta; suprime as mensagens SWAP_RES | parceiros esperam até a janela fechar; memórias retidas | TIMEOUT; ausência de mensagens de swap |
| **QBHA-control** `delay` | BSM correta; atrasa as mensagens em D | latência +D; com cutoff < D o resultado é rejeitado | latência anômala / expiração |
| **QBHA-control** `flip` | BSM correta; inverte o bit de fase enviado ao nó corretor | par entregue em estado de Bell **errado** (F(Φ⁺)=0, F_best=1) | detectável por teste de fidelidade |

O ataque **nunca** escreve em contadores, desfechos ou métricas. O controlador de requisições apenas observa os protocolos, e um sucesso exige confirmação mútua dos extremos com leitura do estado.

## 3. Ground truth × observável
- **Ground truth** (somente análise): `QBHAPolicy.log` (`attacker_id, t_ps, request_id, initiator, responder, eligible, decided, variant`), o `swap_log` do controlador (`natural_success, reported_success, eligible, triggered, stage`) e, por requisição, `n_fail_natural / n_fail_malicious / triggered / eligible_swaps`.
- **Observável por um operador** (usado no monitoramento, Fase 8): desfecho da requisição, latência, mensagens de swap recebidas pelos extremos, contagens agregadas por nó/rota e amostras tomográficas **de pares entregues**. O estado verdadeiro do simulador nunca é usado como se fosse medida (ver `src/qra/monitoring/`).

## 4. Testes (todos passam)

| teste | verifica |
|---|---|
| `test_abort_blocks_target_requests_only` | requisições fora do alvo, emitidas antes das do alvo, são **idênticas** às da execução sem ataque (desfecho, latência, pares, tentativas); requisições do alvo falham com 2 falhas maliciosas e 0 naturais; nos swaps atacados não há BSM, o estágio é `abort_before_bsm` e as memórias são consumidas |
| `test_natural_failures_are_not_labelled_attacks` | com P_swap = 0.5 e sem atacante (ou com atacante mirando outro nó), `n_fail_malicious = 0` |
| `test_attacker_off_route_has_no_effect` | atacante fora da rota: 0 swaps elegíveis, 100 % de sucesso |
| `test_intensity_is_independent_of_physics` | fração de swaps elegíveis sabotados ≈ intensidade (binomial, p > 10⁻³) para P_swap ∈ {1, 0.6} |
| `test_untargeted_mode_affects_everyone_on_route` | modo sem alvo afeta as duas direções |
| `test_operation_report_failure_consumes_pairs_without_delivery` | medida em base errada executada; estado A–B produto; sem entrega |
| `test_operation_report_success_delivers_unentangled_pairs` | "sucesso" com concorrência 0 em todas as entregas |
| `test_control_drop_times_out_and_holds_memories` | BSM correta + silêncio ⇒ TIMEOUT; os extremos nunca recebem resultado |
| `test_control_flip_delivers_wrong_pauli_frame` | F(Φ⁺) = 0, F_best = 1, concorrência 1 |
| `test_control_delay_increases_latency_or_expires` | latência +D; com cutoff 150 µs < D = 300 µs, nenhuma entrega |
| `test_attacker_and_target_selection` | ⌊0.2n⌋ atacantes distintos; alvos honestos; posicionamento por grau correto |

**GATE 4: PASS.**
