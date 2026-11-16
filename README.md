# quantum-repeater-attacks

Reavaliação, com o simulador **SeQUeNCe 1.3.1**, dos experimentos do artigo *"Ataques de Repetidores em Redes de Entrelaçamento Quântico"* (Smith, Abreu, Abelém), com foco no **Quantum Black Hole Attack (QBHA)**. A pergunta central é se o comportamento do ataque se mantém quando o modelo probabilístico original é substituído por geração de entrelaçamento, *entanglement swapping*, memórias, perdas e sinalização clássica simulados.

O primeiro objetivo **não** é reproduzir uma figura, e sim provar que a simulação executa de fato o processo quântico cujo comprometimento sustenta o artigo.

## Estado dos gates

| gate | conteúdo | evidência | status |
|---|---|---|---|
| 0 | auditoria do artigo, do código original e do SeQUeNCe | `docs/original_paper_audit.md`, `docs/original_code_audit.md`, `docs/sequence_physical_audit.md` | concluído |
| 1 | swapping A—R—B contra oráculo independente de 4 qubits | `tests/test_swapping_physics.py` (69), `docs/swapping_validation_report.md`, `results/validation/swapping_*` | **PASS** |
| 2 | swaps em cadeia (2–5 enlaces) | `tests/test_multihop_swapping.py` (19), `docs/multihop_validation_report.md` | **PASS** |
| 3 | parâmetros físicos, decoerência, perdas, causalidade | `tests/test_memory_decoherence.py` (40), `docs/physical_parameters.md` | **PASS** |
| 4 | QBHA no protocolo, com ground truth separado | `tests/test_black_hole_attack.py` (11), `docs/attack_model.md` | **PASS** |
| 5 | comparação A-orig / A-swap / B / B-crn / C | `docs/replication_report.md`, `results/processed/replication_*` | **PASS** (C em subconjunto) |
| 6 | expansões e monitoramento | `docs/replication_report.md` §§ 3–5 | **PASS** (limitações declaradas) |
| 7 | artigo | `paper/main.tex` | rascunho completo, não compilado (sem TeX) |

Resumo PASS/FAIL e hipóteses: [`docs/gates_summary.md`](docs/gates_summary.md).

## Estrutura

```
configs/      ideal.yaml, realistic.yaml (NV, Rozpędek 2019 + Hensen 2015), degraded.yaml
src/qra/
  quantum/    bell.py (análise 2 qubits), oracle.py (oráculo NumPy), probe.py (leitura de estado),
              trace.py (rastreador não invasivo), protocols.py (subclasses SeQUeNCe + ganchos),
              fast_generation.py (BK rápido calibrado)
  physical/   params.py (perfis), noise.py (decoerência de Pauli, ruído de BSM)
  attacks/    qbha.py (abort / operation / control; seleção de atacantes e alvos)
  routing/    hops.py (menor nº de saltos, encaminhamento consistente salto a salto)
  experiments/harness.py (A—R—B controlado), sequence_net.py (rede SeQUeNCe + controlador),
              level_a.py (modelo original e semântica textual), replication.py (cenários pareados)
  monitoring/ detectors.py (QST, QST por origem, agregado, por origem, por nó, por nó×origem)
  metrics/    provenance.py (manifesto de versões e hash do código)
tests/        145 testes (gates 1–4 e nível A)
scripts/      validate_swapping.py, validate_multihop.py, run_experiments.py, analyze_replication.py,
              run_monitoring.py, run_expansions.py, reproduce_original.py
results/      validation/, raw/, processed/, figures/
docs/         auditorias, relatórios de validação, parâmetros, modelo de ataque, metodologia, replicação
paper/        main.tex, references.bib
```

## Ambiente

```
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -e .
.venv/Scripts/python.exe -m pytest
```
Versões registradas em cada manifesto JSON: Python 3.12.14, sequence 1.3.1, numpy 2.5.4, scipy 1.18.1, networkx 3.7, pandas 3.1.0 (Windows 11). O projeto **não é um repositório git**; a rastreabilidade é feita por hash SHA-256 de `src/` gravado em cada manifesto.

## Reprodução completa
Ver `docs/experimental_methodology.md` §7. O lote principal é retomável (cenários concluídos são pulados) e roda em processos independentes por *shard*.

## Achados de engenharia sobre o SeQUeNCe 1.3.1 (documentados nas auditorias)
- O swapping por circuito executa uma BSM explícita no estado conjunto. O *sucesso* do swap, porém, é uma moeda, e o rótulo de fidelidade propagado (`f1·f2·0.95`) é heurístico: as métricas deste projeto usam somente o estado.
- Nos formalismos ket e matriz densidade não há decoerência, só expiração. A decoerência foi adicionada e validada contra o modelo BDS do próprio SeQUeNCe.
- `Memory.update_expire_time` sem evento prévio não registra a expiração.
- O processo de dark counts não termina sozinho: é preciso definir `stop_time`.
- A ordem BDS é [Φ⁺, Φ⁻, Ψ⁺, Ψ⁻].
- O `RouterNetTopo` roteia por distância, não por saltos.
