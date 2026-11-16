# GATE 1 — Validação do entanglement swapping A—R—B

**Veredito: PASS** — 710/710 verificações por tentativa; 69/69 testes automatizados.

Reprodução:
```
.venv/Scripts/python.exe -m pytest tests/test_swapping_physics.py
.venv/Scripts/python.exe scripts/validate_swapping.py
```
Evidências: `results/validation/swapping_validation.csv` (uma linha por tentativa), `results/validation/swapping_trace_fullstack.csv` (todos os eventos EG/ES rastreados) e `results/validation/swapping_validation_summary.json` (contagens, versões, hash SHA-256 de `src/`).

## 1. O que foi testado e como

**Classes testadas:** `EntanglementSwappingA_Circuit` / `EntanglementSwappingB_Circuit` **originais** do SeQUeNCe 1.3.1, no formalismo de matriz densidade. As instâncias são criadas pelas fábricas do SeQUeNCe e pareadas como o gerenciador de recursos as parearia (`src/qra/experiments/harness.py`).

**Instrumentação:** `src/qra/quantum/trace.py` envolve os métodos dos protocolos **sem alterar o comportamento** (chama o original) e registra `t_ps`, `event_id`, `request_id`, memórias, estados reais antes e depois (lidos do `QuantumManager`), resultado da BSM, mensagens e aceitação.

**Oráculo independente:** `src/qra/quantum/oracle.py` (somente NumPy, sem importar o SeQUeNCe) com 4 qubits (A, R1, R2, B), projeção de Bell e BSM por circuito com correção Z^m0 X^m1.

**Topologia:** A—R—B com canais clássicos A↔R (5 µs) e R↔B (7 µs), **sem canal quântico nem clássico entre A e B** (`test_no_direct_link_between_A_and_B`). Na pilha completa: nós BSM só em n0–n1 e n1–n2 (não existe `BSM.n0.n2`).

## 2. Resultados

| família | n | critério | resultado |
|---|---|---|---|
| ideal (Φ⁺⊗Φ⁺) | 400 | concorrência A–B = 0 antes; estado não corrigido = estado de Bell previsto pelo oráculo para o resultado; F(Φ⁺)=1 após correção; memórias de R resetadas; A↔B se apontam; t_A = t_swap+5 µs, t_B = t_swap+7 µs | 400/400 |
| frequências dos resultados | 400 | χ² uniforme | 00:108, 01:99, 10:93, 11:100 (p > 10⁻³) |
| Werner (F1,F2) ∈ {(0.95,0.9),(0.9,0.8),(0.8,0.7),(0.7,0.6)} | 100 | F = F1F2 + (1−F1)(1−F2)/3 em **cada** ramo | 100/100 (erro < 10⁻⁹) |
| entradas mistas aleatórias | 100 | ρ_AB do SeQUeNCe = ramo do oráculo com o mesmo resultado (matriz inteira) | 100/100, max\|Δ\| = 1.1·10⁻¹⁶ |
| neg: swap desativado (p=0) | 20 | sem BSM, A/B não aceitam, concorrência 0 | 20/20 |
| neg: memória expirada | 20 | BSM ocorre, mas A e B rejeitam (`now ≥ expire_time`) e não se apontam | 20/20 |
| neg: resultado perdido em B | 20 | A afirma o par, B não: **sucesso exige confirmação dos dois lados** | 20/20 (F(Φ⁺) sem correção: 0 em 17, 1 em 3 = resultados 00) |
| neg: par ausente | teste | o SeQUeNCe recusa parear o protocolo; com rótulo 0, `start()` falha por asserção | passa |
| neg: correção errada (B não corrige) | 40 | estado continua maximamente emaranhado, mas no quadro de Pauli errado: F(Φ⁺)=0 para 01/10/11 e F_best=1 | passa |
| pilha completa A—R—B (RSVP→BK→ES→correções) | 50 | 4 EG_SUCCESS antes do único ES_A; concorrência A–B = 0 no ES; Bell não corrigido = oráculo; entrega só quando o último extremo atualiza; F(Φ⁺)=1 | 50/50 (latência 50–195 µs, média 99 µs, 1 km/enlace) |
| equivalência classes qra ↔ SeQUeNCe | 10 | mesmo resultado de BSM e mesmo ρ_AB para as mesmas sementes | 10/10 |

## 3. Conclusões

1. **O swapping do SeQUeNCe (circuito, matriz densidade) executa uma BSM explícita** no estado conjunto. O estado pós-medida é exatamente o previsto pela mecânica quântica para cada resultado, e a correção de Pauli no nó direito restaura Φ⁺. Isso foi verificado **matriz a matriz** contra um oráculo independente, inclusive para estados mistos arbitrários.
2. **Não há EPR remoto antes do swap** (concorrência A–B = 0 em todos os casos) e não há falso sucesso nos controles negativos.
3. **Limitações a declarar no artigo:**
   - o *sucesso* do swap é uma moeda (`success_prob`) sorteada antes da BSM, a mesma abstração do artigo original; a falha não tem conteúdo físico;
   - o rótulo `fidelity` que o SeQUeNCe propaga (`f1·f2·0.95`) é heurístico e diverge do estado (ex.: pares de Werner 0.8 e 0.7 → rótulo 0.8·0.7·0.95 = 0.532, estado 0.8·0.7 + 0.2·0.3/3 = 0.580). As métricas deste projeto usam **somente** o estado;
   - entre a chegada do resultado ao extremo esquerdo (que não corrige) e ao direito (que corrige), o par já está rotulado ENTANGLED num quadro de Pauli pendente. Por isso a entrega é contada só após confirmação mútua;
   - a geração Barrett–Kok é semi-fenomenológica: o estado anunciado é imposto, não derivado de uma interferência de fótons simulada.
4. Uma peculiaridade do SeQUeNCe (`update_expire_time` sem evento prévio) foi documentada; ela não afeta os experimentos, que usam o mecanismo de expiração padrão (`coherence_time`).

**GATE 1: PASS.**
