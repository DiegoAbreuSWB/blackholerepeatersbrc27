# A5 — Integridade do ataque (QBHA) e das métricas

Evidência executável:
- `tests/audit/test_attack_invariants.py` (7 testes, todos PASS);
- `scripts/audit/attack_data_checks.py`, que roda invariantes sobre os 720 000 registros de requisição de B, B_crn e C;
- `scripts/audit/attack_costs.py`.

Revisão de código independente marcada [rev].

## 1. Como o ataque é injetado (código)

| item | código | leitura |
|---|---|---|
| quem consulta a política | `QraSwappingA.start` → `ctx.attack_policy(node)` (`protocols.py:86-98`; `sequence_net.py:164-167`) | só o nó que executa o swap; antes de `attack_start_ps` a política **nem é consultada** |
| elegibilidade em tempo de execução | `QBHAPolicy.eligible` (`attacks/qbha.py:47-55`) | iniciador (ou respondedor, ou ambos, conforme `target_role`) da reserva ∈ alvos |
| decisão | `QBHAPolicy.decide` (`qbha.py:57-67`) | `elegível and (intensidade ≥ 1 or rng_política.random() < intensidade)`. O RNG é **separado** do RNG físico; a decisão é registrada em `policy.log` (verdade de campo) |
| execução | `QraSwappingA._run` (`protocols.py:101-178`) | a moeda natural é sorteada **antes** e de forma idêntica nos dois braços (`:112`); o ataque só age se o swap naturalmente teria sucesso |
| **abort** | `:120-123` | nenhuma BSM; falha relatada; memórias consumidas |
| **operation** | `:124-129` | medida Z⊗Z no lugar da BSM; relata sucesso ou falha conforme `report_success` |
| **control drop / delay / flip** | `:138-147` | mensagens não enviadas / atrasadas / bit de medida invertido |
| desfecho | `RequestController` (`sequence_net.py:204-330`) | derivado de mensagens SWAP_RES, entregas e expiração. **Nenhuma variante escreve contadores ou desfechos** [rev; confirmado na leitura] |

## 2. Invariantes verificados

### 2.1 Por execução instrumentada (`tests/audit/test_attack_invariants.py`)

| invariante | teste | resultado |
|---|---|---|
| intensidade 0 ≡ sem ataque, **bit a bit**: desfecho, latência, gerações, swaps, entregas e falhas naturais, com e sem números aleatórios comuns por requisição | `test_intensity_zero_is_bit_identical_to_no_attack[None, 40]` | PASS; o atacante viu swaps elegíveis e não decidiu nenhum |
| intensidade 1 sabota **todo** swap elegível e **nenhum** não elegível; requisições de origens não alvo idênticas ao baseline | `test_intensity_one_sabotages_all_and_only_eligible_swaps` | PASS |
| elegibilidade em tempo de execução ⊆ elegibilidade estática da análise (`eligible_flags`) | idem e `test_logged_decisions_match_route_and_target` | PASS |
| origem nunca alvo, época de ataque que nunca começa, atacante fora da rota: tudo idêntico ao baseline | `test_source_not_target_offroute_and_never_started_epoch_are_identical` | PASS |
| sucesso elegível não cresce com a intensidade (0 / 0,25 / 0,5 / 0,75 / 1); tráfego não alvo inalterado | `test_eligible_success_non_increasing_in_intensity` | PASS; 1,0 em intensidade 0, 0 em intensidade 1 |
| toda decisão maliciosa registrada está num nó interior da rota cujo alvo é a origem (BA, 3 atacantes) | `test_logged_decisions_match_route_and_target` | PASS |
| sem geração de EPR: nenhum swap, nenhuma decisão, nenhuma entrega | `test_no_entanglement_generation_means_no_swap_no_attack` | PASS |
| intensidade independente da física (p_swap 1,0 e 0,6) | `tests/test_black_hole_attack.py::test_intensity_is_independent_of_physics` | PASS (suíte original) |

### 2.2 Nos dados brutos (`results/audit/attack/data_invariants.csv`)

| verificação | B | B_crn | C |
|---|---|---|---|
| requisições | 336 000 | 336 000 | 48 000 |
| ação disparada no braço **sem ataque** | 0 | 0 | 0 |
| ação disparada em requisição **não elegível** | 0 | 0 | 0 |
| swap elegível em execução com flag estática 0 | 0 | 0 | 0 |
| falha maliciosa sem ação disparada | 0 | 0 | 0 |
| SUCCESS sem entrega / entrega sem SUCCESS | 0 / 0 | 0 / 0 | 0 / 0 |
| "útil" sem SUCCESS | 0 | 0 | 0 |
| `swaps_ok > swaps` | 0 | 0 | 0 |
| requisições elegíveis (braço com ataque) | 1 540 | 1 540 | 284 |
| … com swap elegível executado | 1 467 | 1 465 | 284 |
| … com ação efetivamente disparada | **692** | **699** | **142** |
| não elegíveis com desfecho diferente entre os braços | 24 567 (sem CRN) | **0** | **0** |

Nas elegíveis sem swap elegível executado (73 em B, 75 em B_crn), a falha natural ocorreu antes de o pedido chegar ao atacante [rev].

## 3. Taxonomia de desfechos (`results/audit/attack/outcome_taxonomy.csv`)

| nível | braço | SUCCESS | FAIL_SWAP | TIMEOUT | NO_ROUTE | REJECTED |
|---|---|---|---|---|---|---|
| B_crn | baseline | 146 451 | 18 323 | 0 | 3 226 | 0 |
| B_crn | ataque | 145 986 | 18 788 | 0 | 3 226 | 0 |
| C | baseline | 23 953 | 0 | 0 | 47 | 0 |
| C | ataque | 23 872 | 80 | 1 | 47 | 0 |

- **Exclusividade:** os desfechos são mutuamente exclusivos por construção (um único `_finish` por requisição, `sequence_net.py:267-276`).
- **Causa da falha:** natural e induzida só se distinguem pela verdade de campo (`n_fail_natural` / `n_fail_malicious`, classe G0). A análise e os detectores não usam esses campos [rev].
- **REJECTED** nunca ocorre nos dados. Achado menor: `approved=None` no fechamento é rotulado REJECTED, confundindo "sem resposta" com "rejeitado" (`sequence_net.py:263-265`).

## 4. Definições e denominadores das métricas

| métrica | definição (código) | denominador | observação |
|---|---|---|---|
| T (sucesso) | 100 · #SUCCESS / #requisições (`analyze_replication.py:72`) | **todas** as requisições, inclusive NO_ROUTE | mesmo denominador do original (A2) |
| T_s | T_baseline − T_ataque, por cenário, em p.p. | — | sinal e unidade conferidos |
| efeito condicional | razão Σ(sucesso_b − sucesso_a \| elegível) / #elegíveis (o "ponderado" do relatório) | #elegíveis | IC não relatado; acrescentado em A6 |
| U (útil) | 100 · #(SUCCESS e F_Φ⁺ ≥ 0,5) / #requisições | todas | F do estado verdadeiro (`sequence_net.py:349-355`) |
| F entregue | média de F_Φ⁺ **condicionada à entrega** | #entregas | não mede disponibilidade (§ 5) |
| pares desperdiçados | `eg_success − saltos·entregue` (`sequence_net.py:271-272`) | por requisição | `eg_success` conta cada par uma vez (lado primário) |
| latência | `t_done − t_issue` | só sucessos | teardown onisciente (A4-F12) |

**Custos do ataque recomputados** (`results/audit/attack/attack_costs_recomputed.csv`), conferindo `replication_report.md` § 3:

| nível | sucesso elegível b → a | desperdício elegível b → a | latência dos sucessos elegíveis (ms) b → a |
|---|---|---|---|
| B_crn | 76,6 → 46,4 % ✓ | 2,84 → 4,30 ✓ | 0,171 → 0,178 |
| C | 100 → 71,5 % ✓ | 1,09 → 3,56 ✓ | 78,5 → 86,2 ✓ |

## 5. A fidelidade dos entregues mascara falhas de disponibilidade

- **Em C, F entregue média é 0,596 nos dois braços**, enquanto o sucesso das elegíveis cai 28,5 p.p. A métrica de fidelidade é **cega** ao abort por construção: o ataque não piora pares, ele os elimina.
- **Em C, 39 % das entregas têm F < 0,5 e contam como sucesso em T**: 18 811 de cerca de 47 800 [rev]; 38,7 % na conta da auditoria. Na grade, só 35,7 % das entregas são úteis. **T mede disponibilidade, não utilidade.**
- **A avaliação correta separa três quantidades:** T (disponibilidade), U (sucesso útil por requisição) e F condicional. O relatório já faz isso; o artigo precisa explicitar.
- **Nas varreduras de A4 § 4, F dos entregues estabiliza em ≈ 0,56 enquanto a fração útil cai de 0,90 para 0,15:** o mesmo mascaramento produzido por cutoff.

## 6. Achados

| ID | sev. | arquivo:linha | achado | efeito |
|---|---|---|---|---|
| M1 | low | `sequence_net.py:355` | `above_threshold` usa F ≥ 0,5. Estados separáveis atingem exatamente 0,5; entregas de `operation_success` dão 0,49999999999999994 e ficam fora de "útil" só por arredondamento [rev] | qualquer mudança na ordem de soma pode contá-las como úteis. Usar F > 0,5 + ε, ou concurrence > 0 |
| M2 | low | `analyze_replication.py:113-123` | o IC de `Ts_elig` por ponto usa só cenários com ≥ 1 elegível (59 % dos cenários de B_crn e 52 % dos de C não têm nenhum), mas a coluna `seeds` mostra todas as sementes | n efetivo do IC condicional muito menor que o aparente |
| M3 | low | `analyze_replication.py:123` | `elig_share = n_elig / 100.0`, número de requisições fixo no código | falha silenciosa se `n_requests` mudar |
| M4 | info | `replication.py:3-7, 117` | a docstring afirma números aleatórios comuns em todos os níveis; B não os usa (24 567 não elegíveis divergem) e A_swap e A_orig os usam só parcialmente (A2-E2) | documentação incorreta |
| M5 | info | `sequence_net.py:302-308`; `qbha.py:57-67` | `decision` (decidido) ≠ `triggered` (executado): em 14 a 45 swaps por variante de monitoramento havia decisão e a moeda natural falhou, logo sem ação [rev] | quem rotular por `decision` superconta ataques. O LabelBuilder do IDS precisa distinguir decidido, executado e efeito |
| M6 | low | `sequence_net.py:267-281, 302-323` | FAIL_SWAP é decidido pelo `is_success` do nó intermediário no instante do swap; o teardown expira regras em todos os nós ao mesmo tempo (controlador onisciente) | igual nos dois braços (T_s não viesado); tempos de falha otimistas; telemetria de controlador irrealista (A7) |
| M7 | info | `protocols.py:113-176` | control-drop e control-delay só agem sobre sucesso natural; mensagens de falha sempre saem; `operation` não aplica ruído à medida Z⊗Z | escolha de modelo de atacante, declarar |
| M8 | low | `fast_generation.py:127-128` | `eg_fail` subcontado em TIMEOUT e teardown | só contabilidade |

**Status do gate A5: PASS.**
- O ataque só age onde deve, sem editar contadores.
- A intensidade é independente da física; intensidade 0 é o baseline e intensidade 1 atinge só elegíveis.
- Os desfechos são distinguíveis, e a verdade de campo fica separada.

Limitações: M1 a M8, nenhuma altera T_s.
