# Validation report: `results/datasets/mvp_ideal`

- scenarios: 120
- checks: 847, failed: 0
- reference generation: `results/datasets/mvp_ideal_repro`

## Scenario checks

| check | scenarios | passed | failed |
|---|---|---|---|
| actions_inside_schedule | 120 | 120 | 0 |
| file_integrity | 120 | 120 | 0 |
| no_ground_truth_in_views | 120 | 120 | 0 |
| no_ground_truth_values_in_views | 120 | 120 | 0 |
| reproducible | 3 | 3 | 0 |
| single_measurement_per_pair | 120 | 120 | 0 |
| split_columns | 120 | 120 | 0 |
| time_causality | 120 | 120 | 0 |

## Campaign checks

| check | passed | detail |
|---|---|---|
| attacker_uid_not_constant | True | 48 attacked scenarios; most frequent attacker uid u10 in 7 (chance p=0.083, corrected p-value 1) |
| node_uid_permuted | True | 0/12 shared nodes keep one uid across 120 scenarios; most sticky node 0: uid u10 in 18/120 (corrected p-value 1) |
| split_groups_whole | True | 0/20 split groups span several splits |
| metadata_leakage | True | cross-validated AUC 0.402 (folds 0.180-0.531) on ['relative_time', 'topology_family', 'n_nodes', 'load_per_s'] (band [0.4, 0.6], n=11994, 5 folds by split_group) |

## Failures

none
