# GATE 2 — Swapping multi-hop (A—R1—…—Rk—B)

**Veredito: PASS** — 19/19 testes (`tests/test_multihop_swapping.py`); 360/360 requisições de validação corretas (`scripts/validate_multihop.py`).

Reprodução:
```
.venv/Scripts/python.exe -m pytest tests/test_multihop_swapping.py
.venv/Scripts/python.exe scripts/validate_multihop.py
```
Evidências: `results/validation/multihop_validation.csv`, `results/validation/multihop_trace_4links.csv`, `results/figures/multihop_timeline.png` e `results/validation/multihop_summary.json`.

## 1. Configuração
Pilha completa do SeQUeNCe (RSVP, regras, Barrett–Kok, swapping por circuito, correções) sobre caminhos de 2 a 5 enlaces de 1 km, formalismo de matriz densidade, sem perdas, `p_swap = 1`, com F0 ∈ {1, 0.95, 0.9} (par elementar de Werner). O estado entregue é lido do `QuantumManager` no instante em que os dois extremos confirmaram.

## 2. Ordem das operações
O SeQUeNCe usa um **esquema aninhado** (doubling), não a cadeia sequencial da Fig. 1 de [L]. Para 4 enlaces (`multihop_timeline.png`):

| t (µs) | evento |
|---|---|
| 35.0 | 4 pares elementares anunciados (A–R1, R1–R2, R2–R3, R3–B) |
| 45.0 | swaps em R1 (A–R1 ⊗ R1–R2) e R3 (R2–R3 ⊗ R3–B), em paralelo |
| 50.0 | resultados chegam a A, R2 (de ambos) e B |
| 70.0 | swap em R2 (A–R2 ⊗ R2–B), após o handshake de pareamento do gerenciador de recursos com A e B (ida e volta em 2 saltos) |
| 80.0 | resultados chegam a A e B → par A–B entregue |

Os testes verificam que cada nó interior faz exatamente um swap com os parceiros previstos por uma re-derivação independente do esquema aninhado, que ambos os pares de entrada existem (F = 1 com os parceiros corretos), que os extremos ainda não estão emaranhados no momento de cada swap, que o último swap é entre A e B, que cada mensagem chega após `saltos × 5 µs` e que a entrega só ocorre após o último `ES_B`.

## 3. Fidelidade, tempo e recursos

| enlaces | F0 | F(estado) | F(forma fechada) | erro máx. | rótulo SeQUeNCe | latência (µs) | pares gerados | desperdiçados |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.90 | 0.8133 | 0.8133 | 0 | 0.8100 | 86.5 | 2.0 | 0.0 |
| 3 | 0.90 | 0.7382 | 0.7382 | 0 | 0.7290 | 123.9 | 3.0 | 0.0 |
| 4 | 0.90 | 0.6731 | 0.6731 | 0 | 0.6561 | 144.7 | 4.0 | 0.0 |
| 5 | 0.90 | 0.6167 | 0.6167 | 0 | 0.5905 | 199.6 | 6.4 | 1.4 |
| 5 | 0.95 | 0.7812 | 0.7812 | 0 | 0.7738 | 199.6 | 6.4 | 1.4 |
| 2–5 | 1.00 | 1.0000 | 1.0000 | 0 | 1.0000 | 86.5–199.6 | — | — |

- A forma fechada é F_{k+1} = F_k F0 + (1−F_k)(1−F0)/3 (estados de Werner permanecem de Werner sob swapping com correção). O SeQUeNCe a reproduz com erro < 10⁻¹⁵.
- O **rótulo** do SeQUeNCe segue a regra heurística Π Fᵢ (aqui com `degradation = 1`) e subestima a fidelidade real, com a diferença crescendo com o número de swaps.
- A **latência** cresce monotonicamente com o número de enlaces; o custo é dominado pela sinalização clássica (anúncio BK, mensagens de swap, handshakes do gerenciador de recursos).
- **Pares desperdiçados mesmo sem falhas:** com 5 enlaces, memórias liberadas por swaps anteriores regeneram enlaces enquanto o último swap está pendente. Esses pares nunca são usados e são descartados no fim da requisição. O modelo original não tem esse efeito.

## 4. Controles negativos (multi-hop)

| teste | resultado |
|---|---|
| swap impossível em R2 (`p = 0`) com orçamento de 1 falha | `FAIL_SWAP`, 0 entregas, falha classificada como natural |
| repetidor fora do ar desde o início | `REJECTED`/`TIMEOUT`, 0 entregas |
| repetidor cai após a aprovação | `TIMEOUT`, 0 entregas |
| expiração (cutoff 5 µs) menor que uma tentativa BK | `TIMEOUT`, 0 entregas |
| cutoff 0.5 s | `SUCCESS` |
| memórias insuficientes (1 por roteador; interiores precisam de 2) | `REJECTED`, distinto de falha de swap |

**GATE 2: PASS.**
