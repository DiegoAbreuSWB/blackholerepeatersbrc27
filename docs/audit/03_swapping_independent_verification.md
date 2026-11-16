# A3 — Verificação independente do entanglement swapping

## 1. O que o SeQUeNCe 1.3.1 executa (código instalado)

| etapa | código | o que acontece |
|---|---|---|
| sucesso do swap | `sequence/entanglement_management/swapping/swapping_circuit.py:85`; no projeto, `src/qra/quantum/protocols.py:112` | **moeda de Bernoulli** `random() < success_prob`, sorteada **antes** da BSM. Uma falha não é consequência física: com moeda negativa não há medição e as memórias são liberadas (`protocols.py:167-178`) |
| BSM | `swapping_circuit.py:48-52, 94-97`; `protocols.py:133` | circuito explícito `CNOT(0→1)`, `H(0)`, medida dos dois qubits sobre a matriz densidade **conjunta**; resultado pela regra de Born com a amostra `meas_samp` do gerador do nó |
| ruído de porta | `protocols.py:131-132` → `physical/noise.py` | canal despolarizante de 2 qubits (1−F_g)·I/4, aplicado **antes** do circuito. É equivalente a aplicá-lo depois, porque CNOT e H são Clifford |
| ruído de leitura | `protocols.py:135-136` | cada bit é invertido com p = 1 − F_m, por **amostragem** (trajetória), não por canal médio. Ver achado S3 |
| mensagens | `protocols.py:152-176` | o resultado da medida vai **só** para o nó da direita; o da esquerda recebe `meas_res=[]` |
| correção (Pauli frame) | `swapping_circuit.py:160-201` | `[1,0]→Z`, `[0,1]→X`, `[1,1]→X·Z`, aplicada fisicamente no estado ao chegar a mensagem (`QraSwappingB.received_message`, `protocols.py:183-192`) |
| rótulo de fidelidade | `swapping_circuit.py:125-138` | heurístico (f1·f2·degradação); **não** é usado nas métricas (ver A4-F18 e A5) |

**Classificação:** a BSM é **explícita por estado/circuito**, o sucesso do swap é **abstrato** (moeda) e o ruído é **fenomenológico**.

## 2. Testes executados nesta auditoria

### 2.1 Referência escrita do zero (`tests/audit/test_independent_swap_reference.py`)

O arquivo **não importa nada de `qra`**: nem oráculo, nem `bell.py`, nem harness, probe ou tracer. Ele monta os nós, os canais clássicos e os pares diretamente com o SeQUeNCe. A referência usa projetores de Bell, não o circuito. A correção de Pauli é **derivada** da exigência "entradas ideais terminam em Φ⁺", não copiada da convenção do SeQUeNCe.

| teste | casos | o que verifica | resultado |
|---|---|---|---|
| `test_reference_self_consistency` | 1 | probabilidades 1/4, correção restaura Φ⁺, mapa circuito→Bell (00→Φ⁺, 01→Ψ⁺, 10→Φ⁻, 11→Ψ⁻) derivado de `U = (H⊗I)·CNOT` | PASS |
| `test_arb_mixed_inputs_match_independent_reference` | 16 | **A—R—B**, entradas mistas aleatórias de posto 4: estado A–B produto antes do swap; depois do swap, ρ_AB = referência para o resultado anunciado, com erro ≤ 1e-9; o resultado→Bell é uma bijeção fixa; concurrence igual; memórias de R liberadas; A e B passam a apontar um para o outro; correção em t_swap + atraso do canal | 16/16 PASS |
| `test_arb_outcome_frequencies_follow_born_rule` | 600 execuções | frequências dos resultados contra as probabilidades de Born da referência, com entradas de posto 2 e probabilidades **não uniformes** (o teste discrimina); qui-quadrado | PASS |
| `test_chain_arrb_mixed_inputs_match_independent_reference` | 20 | **A—R1—R2—B**, três enlaces com estados mistos arbitrários, nas duas ordens (R1 primeiro, R2 primeiro): sem emaranhamento A–B antes do primeiro swap **e depois de um só swap**; estado final = composição de duas BSMs de referência com correções derivadas; as quatro memórias intermediárias liberadas; a última correção chega exatamente após o atraso do último nó que fez swap | 20/20 PASS |
| `test_mutation_sanity_wrong_correction_breaks_reference` | 12 | controle adversarial: com X e Z trocados no SeQUeNCe, a referência **precisa** discordar | PASS (discorda) |

Saída: `results/audit/pytest_final_with_audit.txt`.

### 2.2 Testes de mutação (`scripts/audit/mutants.py`, `scripts/audit/run_mutants.py`)

Os mutantes são aplicados por *monkeypatch* antes da coleta dos testes, sem editar nenhum arquivo. Um mutante é "morto" quando ao menos um teste falha.

| mutante | defeito injetado | morto? | testes que mataram (exemplos) |
|---|---|---|---|
| `none` (controle) | nenhum | — (145/145 passam) | — |
| `corr_swap_xz` | X e Z trocados na correção | sim (32 falhas) | `test_sequence_swap_matches_oracle`, `test_full_stack_ARB_ideal`, `test_chain_ideal_state_and_order` |
| `corr_none` | sem correção | sim (45) | idem + `test_control_flip_delivers_wrong_pauli_frame` |
| `corr_drop_z` | só a parte X da correção | sim (34) | idem |
| `bsm_no_h` | BSM sem Hadamard | sim (52) | idem + `test_wrong_correction_is_detected_as_wrong_frame…` |
| `bsm_no_cnot` | BSM sem CNOT | sim (52) | idem |
| `oracle_corr_swap` | convenção do oráculo trocada | sim (7) | `test_oracle_circuit_corrections_restore_phi_plus` |
| **`corr_and_oracle_swap`** | **SeQUeNCe e oráculo trocados de forma consistente** (pressuposto compartilhado) | **sim (29)** | `test_full_stack_ARB_ideal`, `test_chain_ideal_state_and_order`, `test_oracle_circuit_corrections_restore_phi_plus`: testes de teoria, independentes do oráculo |
| `decohere_noop` | decoerência desligada | sim (2) | `test_fidelity_monotone_in_coherence_time_and_distance` |
| `decohere_time_unit` | tempo com unidade errada (×1000) | sim (11) | `test_density_decoherence_matches_sequence_bds` |
| **`gate_noise_off`** | ruído de porta desligado **no protocolo** | **não**: sobreviveu, 40/40 passam | — |
| `fastbk_p_eta` | gerador rápido com p = η em vez de η²/2 | sim (2) | `test_fast_bk_matches_photonic_bk` |
| `atten_units` | atenuação ×1000 (dB/km lido como dB/m) | sim (1) | só `test_fidelity_monotone…`: cobertura fraca de unidades |
| `attack_elig_always` | ataque ignora a condição de alvo | sim (2) | `test_abort_blocks_target_requests_only` |
| `attack_intensity_ignored` | intensidade ignorada | sim (1) | `test_intensity_is_independent_of_physics` |
| `metric_assume_perfect` | métricas leem Φ⁺ ideal em vez do estado | sim (14) | `test_chain_werner_fidelity_propagation`, `test_operation_report_success_delivers_unentangled_pairs` |
| `level_a_pnet` | p_net 0,8 → 0,9 no modelo original | sim (2) | formas fechadas de `test_level_a.py` |

**Resultado:** 15 dos 16 mutantes foram mortos pela suíte original. O sobrevivente (`gate_noise_off`) mostrou uma lacuna real: o teste de ruído existente valida a **fórmula** contra o BDS do SeQUeNCe, mas não verifica que o caminho do protocolo aplica o ruído. A auditoria acrescentou `tests/audit/test_noise_end_to_end.py`:
- `test_gate_noise_applied_on_protocol_path`: A—R—B com pares perfeitos e F_g = 0,9 deve dar F = F_g + (1−F_g)/4 = 0,925 exatamente.
- Esse teste **mata** `gate_noise_off` (reexecutado com o plugin).

Resumo em `results/audit/mutation/summary.csv`; saída de cada mutante em `results/audit/mutation/<mutante>.txt`.

### 2.3 O "oráculo independente" compartilha pressupostos?

- `qra/quantum/oracle.py` usa só NumPy e **reimplementa o circuito** (CNOT, H, medida), não os projetores. A convenção de correção `Z^{m0}X^{m1}` está escrita à mão (`oracle.py:53-60`) e coincide com a do SeQUeNCe. Isso é um pressuposto compartilhado.
- A preparação dos estados de entrada (`bell.py`) é comum ao oráculo e aos testes.
- **Mitigação verificada:** o mutante `corr_and_oracle_swap` mostra que a suíte tem testes de teoria que não dependem do oráculo, por exemplo "estado final ideal = Φ⁺" e "correções do oráculo restauram Φ⁺". A referência do § 2.1 deriva a correção e o mapa de Bell por projeção e não compartilha código com o projeto.

## 3. Requisitos do plano, item a item

| requisito | evidência | status |
|---|---|---|
| sem emaranhamento fim a fim antes do swap | concurrence(A,B) < 1e-12 e ρ_AB = ρ_A ⊗ ρ_B (A—R—B e A—R1—R2—B, inclusive após o primeiro dos dois swaps) | **PASS** |
| pares elementares antes da BSM | `test_sequence_swap_matches_oracle` (F_pre = 1); entradas preparadas e verificadas na referência | **PASS** |
| BSM executada | circuito no estado conjunto (código instalado, § 1); mutantes `bsm_no_h` e `bsm_no_cnot` mortos | **PASS** |
| resultado, correção e estado remoto | referência independente, 36 casos, ≤ 1e-9; regra de Born (qui-quadrado) | **PASS** |
| fidelidade da matriz densidade, não do rótulo | `pair_density` → `summarize` (`sequence_net.py:349-352`); mutante `metric_assume_perfect` morto; em C o rótulo superestima a fidelidade em +0,27 a +0,34 com 2 a 5 saltos (`results/audit/physics/label_vs_true_C.csv`) | **PASS** |
| concurrence e negatividade | concurrence da referência igual à do SeQUeNCe (A—R—B); `summarize` também guarda negatividade | **PASS** |
| consumo e liberação de memórias, causalidade, mensagens | memórias intermediárias com `entangled_memory = None`; extremos reapontados; tempo de correção = t_swap + atraso exato | **PASS** |
| negativos: par ausente, memória expirada, BSM desabilitada, mensagem perdida, correção incorreta, falta de memória | `test_missing_pair_is_refused`, `test_expired_memory_rejects_swap_result`, `test_swapping_disabled_gives_no_remote_pair`, `test_lost_classical_result_leaves_inconsistent_half_claim`, `test_wrong_correction_is_detected…`, `test_insufficient_memory_is_rejected_not_failed`: todos passam; mutantes de correção mortos | **PASS** |

## 4. Achados

- **S1 (info): sucesso do swap é exógeno.** Uma "falha de swap" é uma moeda de Bernoulli, não o desfecho de uma BSM linear-óptica ou de uma porta falha. Isso é aceitável para o QBHA, cuja sabotagem atua sobre o swap. Mas o artigo não deve chamar a falha natural de "física".
- **S2 (low): cobertura fraca de unidades e de ruído no caminho do protocolo.** Só um teste mata `atten_units`. `gate_noise_off` sobrevivia antes da adição de `tests/audit/test_noise_end_to_end.py`.
- **S3 (medium): o ruído de leitura é sorteado por trajetória; porta e memória são canais médios.**
  - Consequência: a fidelidade **por requisição** com F_m < 1 é uma mistura de "Φ⁺ perfeito" com "frame errado, F=0". A média por cenário está correta (verificado: média 0,64 = F_m² com F_m = 0,8, `test_readout_noise_is_a_trajectory…`).
  - Já `above_threshold` (F ≥ 0,5) e as distribuições de fidelidade por requisição dependem de inversões ocultas: a fração "útil" é uma variável de trajetória, enquanto F médio é de ensemble.
  - Isso precisa ser explicitado em qualquer dataset que use F por requisição.

**Status do gate A3: PASS.** O swapping tem evidência físico-matemática adequada e independente:
- 36 comparações matriciais com referência escrita do zero;
- regra de Born;
- 16 de 16 mutantes mortos, contando o teste acrescentado.

Limitação declarada: o sucesso do swap é uma moeda (S1).
