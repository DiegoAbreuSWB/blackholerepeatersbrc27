# Baselines: `results/datasets/mvp_ideal`

Scenarios per split: test 24, train 72, val 24

Fitted on `train`, thresholds on `val` (on `train` when `val` has no positive window).

| obs_id | label | model | split | n_scenarios | n_windows | prevalence | auc | precision | recall | f1 | detection_rate | false_alarm_rate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d0_l0.01_b0 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d0_l0.01_b0 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.566 | 0.203 | 0.808 | 0.324 | nan | nan |
| d0_l0.01_b0 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.596 | 0.246 | 0.865 | 0.383 | nan | nan |
| d0_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.653 | 0.226 | 1.000 | 0.369 | 1.000 | 0.833 |
| d0_l0.01_b0 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.605 | 0.135 | 0.824 | 0.232 | nan | nan |
| d0_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.641 | 0.152 | 0.971 | 0.263 | nan | nan |
| d0_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.719 | 0.571 | 0.353 | 0.436 | 0.667 | 0.125 |
| d0_l0.01_b0.05 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d0_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.566 | 0.203 | 0.808 | 0.324 | nan | nan |
| d0_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.596 | 0.246 | 0.865 | 0.383 | nan | nan |
| d0_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.653 | 0.226 | 1.000 | 0.369 | 1.000 | 0.833 |
| d0_l0.01_b0.05 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.605 | 0.135 | 0.824 | 0.232 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.641 | 0.152 | 0.971 | 0.263 | nan | nan |
| d0_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.719 | 0.571 | 0.353 | 0.436 | 0.667 | 0.125 |
| d0_l0_b0 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d0_l0_b0 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.572 | 0.202 | 0.808 | 0.323 | nan | nan |
| d0_l0_b0 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.606 | 0.266 | 0.865 | 0.407 | nan | nan |
| d0_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.649 | 0.225 | 1.000 | 0.367 | 1.000 | 0.833 |
| d0_l0_b0 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.611 | 0.136 | 0.794 | 0.233 | nan | nan |
| d0_l0_b0 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.625 | 0.286 | 0.176 | 0.218 | nan | nan |
| d0_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.715 | 0.632 | 0.353 | 0.453 | 0.500 | 0.167 |
| d0_l0_b0.05 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d0_l0_b0.05 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.572 | 0.202 | 0.808 | 0.323 | nan | nan |
| d0_l0_b0.05 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.606 | 0.266 | 0.865 | 0.407 | nan | nan |
| d0_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.649 | 0.225 | 1.000 | 0.367 | 1.000 | 0.833 |
| d0_l0_b0.05 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d0_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.611 | 0.136 | 0.794 | 0.233 | nan | nan |
| d0_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.625 | 0.286 | 0.176 | 0.218 | nan | nan |
| d0_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.715 | 0.632 | 0.353 | 0.453 | 0.500 | 0.167 |
| d10000000000_l0.01_b0 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.565 | 0.200 | 0.808 | 0.321 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.589 | 0.234 | 0.885 | 0.369 | nan | nan |
| d10000000000_l0.01_b0 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.651 | 0.228 | 1.000 | 0.371 | 1.000 | 0.833 |
| d10000000000_l0.01_b0 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.595 | 0.133 | 0.765 | 0.227 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.627 | 0.168 | 0.912 | 0.283 | nan | nan |
| d10000000000_l0.01_b0 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.720 | 0.545 | 0.353 | 0.429 | 0.667 | 0.125 |
| d10000000000_l0.01_b0.05 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.565 | 0.200 | 0.808 | 0.321 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.589 | 0.234 | 0.885 | 0.369 | nan | nan |
| d10000000000_l0.01_b0.05 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.651 | 0.228 | 1.000 | 0.371 | 1.000 | 0.833 |
| d10000000000_l0.01_b0.05 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.595 | 0.133 | 0.765 | 0.227 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.627 | 0.168 | 0.912 | 0.283 | nan | nan |
| d10000000000_l0.01_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.720 | 0.545 | 0.353 | 0.429 | 0.667 | 0.125 |
| d10000000000_l0_b0 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d10000000000_l0_b0 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.566 | 0.209 | 0.865 | 0.337 | nan | nan |
| d10000000000_l0_b0 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.611 | 0.290 | 0.346 | 0.316 | nan | nan |
| d10000000000_l0_b0 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.647 | 0.225 | 1.000 | 0.367 | 1.000 | 0.833 |
| d10000000000_l0_b0 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.598 | 0.133 | 0.765 | 0.227 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.643 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.716 | 0.632 | 0.353 | 0.453 | 0.500 | 0.167 |
| d10000000000_l0_b0.05 | attack_active | majority | test | 24 | 234 | 0.222 | 0.500 | 0.222 | 1.000 | 0.364 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | threshold_rate | test | 24 | 234 | 0.222 | 0.566 | 0.209 | 0.865 | 0.337 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | logistic_regression | test | 24 | 234 | 0.222 | 0.611 | 0.290 | 0.346 | 0.316 | nan | nan |
| d10000000000_l0_b0.05 | attack_active | cusum_per_node_src | test | 24 | 234 | 0.222 | 0.647 | 0.225 | 1.000 | 0.367 | 1.000 | 0.833 |
| d10000000000_l0_b0.05 | active_and_executed | majority | test | 24 | 234 | 0.145 | 0.500 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | threshold_rate | test | 24 | 234 | 0.145 | 0.598 | 0.133 | 0.765 | 0.227 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | logistic_regression | test | 24 | 234 | 0.145 | 0.643 | 0.145 | 1.000 | 0.254 | nan | nan |
| d10000000000_l0_b0.05 | active_and_executed | cusum_per_node_src | test | 24 | 234 | 0.145 | 0.716 | 0.632 | 0.353 | 0.453 | 0.500 | 0.167 |
