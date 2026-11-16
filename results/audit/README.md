# results/audit — saídas da auditoria independente (2026-11-02)

Documentos: `docs/audit/00_executive_verdict.md` … `08_findings_matrix.md`; desenho do framework: `docs/ids/01…06`.

Nenhum arquivo preexistente foi alterado: compare `00_baseline_hashes.csv` (antes) com `99_post_audit_hashes.csv` (depois) — 0 alterados, 0 removidos fora das pastas `*/audit/` e `docs/ids/`.

## Comandos de reprodução (a partir da raiz do projeto, `.venv` do projeto)

| passo | comando | tempo aprox. | saída |
|---|---|---|---|
| inventário de hashes | `.venv/Scripts/python.exe scripts/audit/hash_inventory.py results/audit/<nome>.csv` | 3 min | CSV com SHA-256 |
| suíte completa (145 originais + 48 de auditoria) | `.venv/Scripts/python.exe -m pytest -p no:cacheprovider -rA tests` | 4–5 min | `pytest_final_with_audit.txt` (193 passed) |
| testes de mutação | `.venv/Scripts/python.exe scripts/audit/run_mutants.py` (ou `--recount` para reler as saídas) | ~30 min | `mutation/summary.csv`, `mutation/<mutante>.txt` |
| mutante sobrevivente vs. teste novo | `QRA_MUTANT=gate_noise_off PYTHONPATH=scripts/audit .venv/Scripts/python.exe -m pytest -p mutants tests/audit/test_noise_end_to_end.py` | 1 min | deve falhar (mutante morto) |
| reprodução determinística (subconjunto) | `.venv/Scripts/python.exe scripts/audit/repro_subset.py --levels A_orig A_swap B B_crn` e `--levels C` | 3 + 2 min | `repro/comparison_*.csv` |
| reprodução A (28 suspeitos + 400 aleatórios) | `cd scripts/audit && ../../.venv/Scripts/python.exe repro_level_a_sample.py` | 5 min | `repro_level_a/comparison.csv` |
| recomparar arquivos já regenerados | `cd scripts/audit && ../../.venv/Scripts/python.exe recompare.py` | 1 min | `repro/comparison_all.csv` |
| determinismo entre processos | `.venv/Scripts/python.exe scripts/audit/determinism_check.py A_orig er 0.3 96 0` (repetir com `PYTHONHASHSEED`) | s | digest |
| estatística independente | `.venv/Scripts/python.exe scripts/audit/recompute_stats.py` (lê 26 000 brutos; `--cached` reutiliza `stats/scenarios_*.csv`) | 15 min / 1 min | `stats/*` |
| invariantes de ataque nos dados | `.venv/Scripts/python.exe scripts/audit/attack_data_checks.py` | 2 min | `attack/data_invariants.csv`, `attack/outcome_taxonomy.csv` |
| custos do ataque | `.venv/Scripts/python.exe scripts/audit/attack_costs.py` | 1 min | `attack/attack_costs_recomputed.csv` |
| física: unidades, rótulo vs. verdade | `.venv/Scripts/python.exe scripts/audit/physics_checks.py units` / `label` | s / 1 min | `physics/units_*`, `physics/label_vs_true_C.*` |
| física: varreduras | `.venv/Scripts/python.exe scripts/audit/physics_checks.py sweeps` | 10 min | `physics/sweeps.csv` |
| física: rápido vs. fotônico | `.venv/Scripts/python.exe scripts/audit/physics_checks.py regimes short_0.2km_mem0.9_det0.95 long_20km_mem0.5 dark_1e4Hz_mem0.5 nominal_realistic` | ~25 min (fotônico domina) | `physics/regimes_summary.csv`, `physics/regime_*` |
| achado F1 e validação do patch | `.venv/Scripts/python.exe scripts/audit/check_f1_stale_timestamp.py`; `scripts/audit/check_f1_patch.py` | 1 min cada | `physics/f1_stale_timestamp.csv` |

O regime `dark_1e6Hz_mem0.5` está definido em `physics_checks.py` mas **não foi executado** (custo proporcional ao número de eventos de dark count; o de 10⁴ Hz levou 934 s).
