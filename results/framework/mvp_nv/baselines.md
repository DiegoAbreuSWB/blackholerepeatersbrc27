# Baselines: `results/datasets/mvp_nv`

Scenarios per split: test 24, train 72, val 24

Fitted on `train`, thresholds on `val` (on `train` when `val` has no positive window).

| obs_id | label | model | split | n_scenarios | n_windows | prevalence | auc | precision | recall | f1 | detection_rate | false_alarm_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d0_l0.01_b0 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.503 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.994 | 0.254 | nan | nan |
| d0_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d0_l0.01_b0 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d0_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.691 | 0.010 | 0.357 | 0.019 | nan | nan |
| d0_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.975 | 1.000 | 0.629 | 0.772 | nan | nan |
| d0_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.756 | 0.002 | 0.057 | 0.004 | 0.167 | 0.000 |
| d0_l0.01_b0.05 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.503 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.994 | 0.254 | nan | nan |
| d0_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d0_l0.01_b0.05 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.691 | 0.010 | 0.357 | 0.019 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.975 | 1.000 | 0.629 | 0.772 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.756 | 0.002 | 0.057 | 0.004 | 0.167 | 0.000 |
| d0_l0_b0 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.503 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.995 | 0.254 | nan | nan |
| d0_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d0_l0_b0 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d0_l0_b0 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.690 | 0.010 | 0.357 | 0.019 | nan | nan |
| d0_l0_b0 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.975 | 1.000 | 0.629 | 0.772 | nan | nan |
| d0_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.756 | 0.002 | 0.064 | 0.004 | 0.167 | 0.000 |
| d0_l0_b0.05 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0.05 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.503 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0.05 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.995 | 0.254 | nan | nan |
| d0_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d0_l0_b0.05 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d0_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.690 | 0.010 | 0.357 | 0.019 | nan | nan |
| d0_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.975 | 1.000 | 0.629 | 0.772 | nan | nan |
| d0_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.756 | 0.002 | 0.064 | 0.004 | 0.167 | 0.000 |
| d10000000000_l0.01_b0 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.993 | 0.254 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d10000000000_l0.01_b0 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.663 | 0.010 | 0.321 | 0.018 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.942 | 1.000 | 0.557 | 0.716 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.754 | 0.002 | 0.050 | 0.003 | 0.167 | 0.000 |
| d10000000000_l0.01_b0.05 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 0.993 | 0.254 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d10000000000_l0.01_b0.05 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.663 | 0.010 | 0.321 | 0.018 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.942 | 1.000 | 0.557 | 0.716 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.754 | 0.002 | 0.050 | 0.003 | 0.167 | 0.000 |
| d10000000000_l0_b0 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.501 | 0.145 | 0.994 | 0.254 | nan | nan |
| d10000000000_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d10000000000_l0_b0 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.663 | 0.009 | 0.321 | 0.018 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.941 | 1.000 | 0.557 | 0.716 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.754 | 0.002 | 0.057 | 0.004 | 0.167 | 0.000 |
| d10000000000_l0_b0.05 | attack_active | majority | test | 24 | 241781 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | threshold_rate | test | 24 | 241781 | 0.145 | 0.502 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | logistic_regression | test | 24 | 241781 | 0.145 | 0.501 | 0.145 | 0.994 | 0.254 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 241781 | 0.145 | 0.609 | 0.302 | 0.315 | 0.308 | 0.375 | 0.000 |
| d10000000000_l0_b0.05 | active_and_executed | majority | test | 24 | 241781 | 0.001 | 0.500 | 0.001 | 1.000 | 0.001 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 241781 | 0.001 | 0.663 | 0.009 | 0.321 | 0.018 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 241781 | 0.001 | 0.941 | 1.000 | 0.557 | 0.716 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 241781 | 0.001 | 0.754 | 0.002 | 0.057 | 0.004 | 0.167 | 0.000 |
