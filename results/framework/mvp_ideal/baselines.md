# Baselines: `results/datasets/mvp_ideal`

Scenarios per split: test 24, train 72, val 24

Fitted on `train`, thresholds on `val` (on `train` when `val` has no positive window).

| obs_id | label | model | split | n_scenarios | n_windows | prevalence | auc | precision | recall | f1 | detection_rate | false_alarm_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d0_l0.01_b0 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0.01_b0 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.539 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0.01_b0 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.513 | 0.157 | 0.761 | 0.260 | nan | nan |
| d0_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.653 | 0.165 | 0.901 | 0.278 | 1.000 | 0.833 |
| d0_l0.01_b0 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d0_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.628 | 0.053 | 0.456 | 0.094 | nan | nan |
| d0_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.690 | 0.072 | 0.570 | 0.127 | nan | nan |
| d0_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.704 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d0_l0.01_b0.05 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.539 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.513 | 0.157 | 0.761 | 0.260 | nan | nan |
| d0_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.653 | 0.165 | 0.901 | 0.278 | 1.000 | 0.833 |
| d0_l0.01_b0.05 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.628 | 0.053 | 0.456 | 0.094 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.690 | 0.072 | 0.570 | 0.127 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.704 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d0_l0_b0 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0_b0 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.539 | 0.153 | 0.954 | 0.264 | nan | nan |
| d0_l0_b0 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.503 | 0.156 | 0.688 | 0.254 | nan | nan |
| d0_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.656 | 0.154 | 1.000 | 0.267 | 1.000 | 0.833 |
| d0_l0_b0 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d0_l0_b0 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.631 | 0.057 | 0.456 | 0.101 | nan | nan |
| d0_l0_b0 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.688 | 0.067 | 0.570 | 0.120 | nan | nan |
| d0_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.702 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d0_l0_b0.05 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d0_l0_b0.05 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.539 | 0.153 | 0.954 | 0.264 | nan | nan |
| d0_l0_b0.05 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.503 | 0.156 | 0.688 | 0.254 | nan | nan |
| d0_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.656 | 0.154 | 1.000 | 0.267 | 1.000 | 0.833 |
| d0_l0_b0.05 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d0_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.631 | 0.057 | 0.456 | 0.101 | nan | nan |
| d0_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.688 | 0.067 | 0.570 | 0.120 | nan | nan |
| d0_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.702 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d10000000000_l0.01_b0 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.553 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.519 | 0.158 | 0.882 | 0.267 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.654 | 0.165 | 0.898 | 0.279 | 1.000 | 0.833 |
| d10000000000_l0.01_b0 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.630 | 0.056 | 0.532 | 0.101 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.692 | 0.073 | 0.468 | 0.127 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.711 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d10000000000_l0.01_b0.05 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.553 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.519 | 0.158 | 0.882 | 0.267 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.654 | 0.165 | 0.898 | 0.279 | 1.000 | 0.833 |
| d10000000000_l0.01_b0.05 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.630 | 0.056 | 0.532 | 0.101 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.692 | 0.073 | 0.468 | 0.127 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.711 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d10000000000_l0_b0 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0_b0 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.552 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0_b0 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.525 | 0.164 | 0.876 | 0.276 | nan | nan |
| d10000000000_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.657 | 0.154 | 1.000 | 0.268 | 1.000 | 0.833 |
| d10000000000_l0_b0 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.635 | 0.056 | 0.532 | 0.101 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.701 | 0.091 | 0.430 | 0.151 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.710 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
| d10000000000_l0_b0.05 | attack_active | majority | test | 24 | 2412 | 0.154 | 0.500 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | threshold_rate | test | 24 | 2412 | 0.154 | 0.552 | 0.154 | 1.000 | 0.267 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | logistic_regression | test | 24 | 2412 | 0.154 | 0.525 | 0.164 | 0.876 | 0.276 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 2412 | 0.154 | 0.657 | 0.154 | 1.000 | 0.268 | 1.000 | 0.833 |
| d10000000000_l0_b0.05 | active_and_executed | majority | test | 24 | 2412 | 0.033 | 0.500 | 0.033 | 1.000 | 0.063 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 2412 | 0.033 | 0.635 | 0.056 | 0.532 | 0.101 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 2412 | 0.033 | 0.701 | 0.091 | 0.430 | 0.151 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 2412 | 0.033 | 0.710 | 0.234 | 0.190 | 0.210 | 0.167 | 0.000 |
