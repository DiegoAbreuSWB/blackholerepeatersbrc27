# Baselines: `results/datasets/mvp_nv`

Scenarios per split: test 24, train 72, val 24

Fitted on `train`, thresholds on `val` (on `train` when `val` has no positive window).

| obs_id | label | model | split | n_scenarios | n_windows | prevalence | auc | precision | recall | f1 | detection_rate | false_alarm_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d0_l0.01_b0 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0.01_b0 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.517 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0.01_b0 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.499 | 0.146 | 0.968 | 0.253 | nan | nan |
| d0_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d0_l0.01_b0 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d0_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.034 | 0.220 | 0.059 | nan | nan |
| d0_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.830 | 1.000 | 0.532 | 0.695 | nan | nan |
| d0_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.711 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d0_l0.01_b0.05 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.517 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.499 | 0.146 | 0.968 | 0.253 | nan | nan |
| d0_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d0_l0.01_b0.05 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.034 | 0.220 | 0.059 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.830 | 1.000 | 0.532 | 0.695 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.711 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d0_l0_b0 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0_b0 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.517 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0_b0 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.503 | 0.145 | 0.970 | 0.253 | nan | nan |
| d0_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d0_l0_b0 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d0_l0_b0 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.035 | 0.220 | 0.061 | nan | nan |
| d0_l0_b0 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.826 | 1.000 | 0.523 | 0.687 | nan | nan |
| d0_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.711 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d0_l0_b0.05 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0_b0.05 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.517 | 0.146 | 1.000 | 0.255 | nan | nan |
| d0_l0_b0.05 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.503 | 0.145 | 0.970 | 0.253 | nan | nan |
| d0_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d0_l0_b0.05 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d0_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.035 | 0.220 | 0.061 | nan | nan |
| d0_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.826 | 1.000 | 0.523 | 0.687 | nan | nan |
| d0_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.711 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d10000000000_l0.01_b0 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.516 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.499 | 0.145 | 0.971 | 0.253 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d10000000000_l0.01_b0 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.034 | 0.220 | 0.059 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.821 | 1.000 | 0.514 | 0.679 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.710 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d10000000000_l0.01_b0.05 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.516 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.499 | 0.145 | 0.971 | 0.253 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d10000000000_l0.01_b0.05 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.034 | 0.220 | 0.059 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.821 | 1.000 | 0.514 | 0.679 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.710 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d10000000000_l0_b0 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0_b0 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.516 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0_b0 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.502 | 0.146 | 0.976 | 0.253 | nan | nan |
| d10000000000_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d10000000000_l0_b0 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.035 | 0.220 | 0.061 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.817 | 1.000 | 0.505 | 0.671 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.710 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
| d10000000000_l0_b0.05 | attack_active | majority | test | 24 | 24164 | 0.146 | 0.500 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | threshold_rate | test | 24 | 24164 | 0.146 | 0.516 | 0.146 | 1.000 | 0.255 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | logistic_regression | test | 24 | 24164 | 0.146 | 0.502 | 0.146 | 0.976 | 0.253 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 24164 | 0.146 | 0.610 | 0.304 | 0.315 | 0.309 | 0.375 | 0.000 |
| d10000000000_l0_b0.05 | active_and_executed | majority | test | 24 | 24164 | 0.005 | 0.500 | 0.005 | 1.000 | 0.009 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 24164 | 0.005 | 0.735 | 0.035 | 0.220 | 0.061 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 24164 | 0.005 | 0.817 | 1.000 | 0.505 | 0.671 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 24164 | 0.005 | 0.710 | 0.016 | 0.532 | 0.031 | 0.500 | 0.000 |
