# False alarms per clean hour on the test split (target: 1 per clean hour)

Pre-action alarms count as false alarms. 'all' pools the exposure arms of a profile.

| exp | profile | method | budget | exposure | clean_hours | n_false_alarms | fa_per_clean_hour | p_fa_clean_scenario | n_detect_attack | n_detect_benign | precision_anomaly | precision_attack |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | cusum_node_src | -1.000 | all | 9.191 | 1 | 0.109 | 0.000 | 26 | 20 | 0.979 | 0.553 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 3.337 | 1 | 0.300 | 0.000 | 5 | 1 | 0.857 | 0.714 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 11 | 11 | 1.000 | 0.500 |
| main | ideal | cusum_src | -1.000 | all | 9.191 | 15 | 1.632 | 0.139 | 16 | 12 | 0.651 | 0.372 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 3.337 | 3 | 0.899 | 0.083 | 3 | 0 | 0.500 | 0.500 |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 6 | 2.041 | 0.167 | 4 | 4 | 0.571 | 0.286 |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | 2.914 | 6 | 2.059 | 0.167 | 9 | 8 | 0.739 | 0.391 |
| main | ideal | ewma_node_src | -1.000 | all | 9.191 | 2 | 0.218 | 0.056 | 29 | 19 | 0.960 | 0.580 |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 6 | 1 | 1.000 | 0.857 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 1 | 0.340 | 0.083 | 11 | 7 | 0.947 | 0.579 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.083 | 12 | 11 | 0.958 | 0.500 |
| main | ideal | ewma_src | -1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | fail_rate_agg | -1.000 | all | 9.191 | 6 | 0.653 | 0.056 | 5 | 3 | 0.571 | 0.357 |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 3 | 1.021 | 0.083 | 1 | 0 | 0.250 | 0.250 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 2.914 | 3 | 1.029 | 0.083 | 4 | 3 | 0.700 | 0.400 |
| main | ideal | glr_ctrl | -1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 23 | 18 | 1.000 | 0.561 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 11 | 1.000 | 0.522 |
| main | ideal | glr_endpoint | -1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| main | ideal | glr_joint | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| main | ideal | glr_joint | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| main | ideal | glr_joint | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 7 | 7 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | ideal | glr_joint | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 15 | 15 | 1.000 | 0.500 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 6 | 5 | 1.000 | 0.545 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 9 | 10 | 1.000 | 0.474 |
| main | ideal | glr_joint_full | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 23 | 18 | 1.000 | 0.561 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 11 | 1.000 | 0.522 |
| main | ideal | glr_joint_full | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 23 | 18 | 1.000 | 0.561 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 11 | 1.000 | 0.522 |
| main | ideal | glr_joint_full | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 25 | 21 | 1.000 | 0.543 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 7 | 6 | 1.000 | 0.538 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 14 | 13 | 1.000 | 0.519 |
| main | ideal | glr_joint_full | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 35 | 34 | 1.000 | 0.507 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 6 | 5 | 1.000 | 0.545 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 11 | 12 | 1.000 | 0.478 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 18 | 17 | 1.000 | 0.514 |
| main | ideal | glr_quantum | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 13 | 17 | 1.000 | 0.433 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | glr_quantum | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 24 | 21 | 1.000 | 0.533 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 10 | 11 | 1.000 | 0.476 |
| main | ideal | glr_quantum | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 31 | 32 | 1.000 | 0.492 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 7 | 8 | 1.000 | 0.467 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | ml_knn_ctrl_full | -1.000 | all | 9.191 | 15 | 1.632 | 0.083 | 26 | 25 | 0.773 | 0.394 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 3.337 | 15 | 4.495 | 0.250 | 6 | 4 | 0.400 | 0.240 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 8 | 9 | 1.000 | 0.471 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | ml_knn_endpoint | -1.000 | all | 9.191 | 47 | 5.114 | 0.389 | 29 | 23 | 0.525 | 0.293 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 3.337 | 17 | 5.094 | 0.333 | 4 | 1 | 0.227 | 0.182 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 16 | 5.443 | 0.417 | 10 | 7 | 0.515 | 0.303 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 2.914 | 14 | 4.804 | 0.417 | 15 | 15 | 0.682 | 0.341 |
| main | ideal | ml_knn_joint | 0.050 | all | 9.191 | 16 | 1.741 | 0.139 | 30 | 24 | 0.771 | 0.429 |
| main | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 3.337 | 6 | 1.798 | 0.083 | 2 | 0 | 0.250 | 0.250 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 6 | 2.041 | 0.250 | 9 | 6 | 0.714 | 0.429 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 2.914 | 4 | 1.373 | 0.083 | 19 | 18 | 0.902 | 0.463 |
| main | ideal | ml_knn_joint | 0.200 | all | 9.191 | 15 | 1.632 | 0.139 | 38 | 28 | 0.815 | 0.469 |
| main | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 3.337 | 6 | 1.798 | 0.083 | 5 | 2 | 0.538 | 0.385 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 5 | 1.701 | 0.167 | 11 | 9 | 0.800 | 0.440 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 2.914 | 4 | 1.373 | 0.167 | 22 | 17 | 0.907 | 0.512 |
| main | ideal | ml_knn_joint | 1.000 | all | 9.191 | 24 | 2.611 | 0.278 | 52 | 45 | 0.802 | 0.430 |
| main | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 3.337 | 9 | 2.697 | 0.167 | 8 | 7 | 0.625 | 0.333 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.333 | 20 | 14 | 0.810 | 0.476 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 2.914 | 7 | 2.402 | 0.333 | 24 | 24 | 0.873 | 0.436 |
| main | ideal | ml_knn_joint_full | 0.050 | all | 9.191 | 9 | 0.979 | 0.111 | 33 | 35 | 0.883 | 0.429 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 3.337 | 1 | 0.300 | 0.000 | 3 | 2 | 0.833 | 0.500 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 4 | 1.361 | 0.167 | 11 | 12 | 0.852 | 0.407 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 2.914 | 4 | 1.373 | 0.167 | 19 | 21 | 0.909 | 0.432 |
| main | ideal | ml_knn_joint_full | 0.200 | all | 9.191 | 1 | 0.109 | 0.000 | 42 | 32 | 0.987 | 0.560 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 3.337 | 1 | 0.300 | 0.000 | 4 | 2 | 0.857 | 0.571 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 16 | 13 | 1.000 | 0.552 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 22 | 17 | 1.000 | 0.564 |
| main | ideal | ml_knn_joint_full | 1.000 | all | 9.191 | 14 | 1.523 | 0.056 | 54 | 54 | 0.885 | 0.443 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 3.337 | 14 | 4.195 | 0.167 | 10 | 9 | 0.576 | 0.303 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 20 | 21 | 1.000 | 0.488 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 24 | 24 | 1.000 | 0.500 |
| main | ideal | ml_knn_quantum | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_lr_ctrl_full | -1.000 | all | 9.191 | 15 | 1.632 | 0.139 | 28 | 19 | 0.758 | 0.452 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 3.337 | 6 | 1.798 | 0.083 | 6 | 0 | 0.500 | 0.500 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 5 | 1.701 | 0.167 | 9 | 6 | 0.750 | 0.450 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 2.914 | 4 | 1.373 | 0.167 | 13 | 13 | 0.867 | 0.433 |
| main | ideal | ml_lr_endpoint | -1.000 | all | 9.191 | 49 | 5.331 | 0.306 | 25 | 23 | 0.495 | 0.258 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 3.337 | 12 | 3.596 | 0.250 | 2 | 1 | 0.200 | 0.133 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 19 | 6.463 | 0.333 | 9 | 8 | 0.472 | 0.250 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 2.914 | 18 | 6.177 | 0.333 | 14 | 14 | 0.609 | 0.304 |
| main | ideal | ml_lr_joint | 0.050 | all | 9.191 | 43 | 4.679 | 0.278 | 31 | 32 | 0.594 | 0.292 |
| main | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 3.337 | 15 | 4.495 | 0.250 | 2 | 1 | 0.167 | 0.111 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 14 | 4.762 | 0.333 | 10 | 11 | 0.600 | 0.286 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 2.914 | 14 | 4.804 | 0.250 | 19 | 20 | 0.736 | 0.358 |
| main | ideal | ml_lr_joint | 0.200 | all | 9.191 | 26 | 2.829 | 0.167 | 45 | 33 | 0.750 | 0.433 |
| main | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 13 | 4.422 | 0.250 | 18 | 10 | 0.683 | 0.439 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 2.914 | 13 | 4.461 | 0.250 | 22 | 20 | 0.764 | 0.400 |
| main | ideal | ml_lr_joint | 1.000 | all | 9.191 | 13 | 1.414 | 0.056 | 44 | 42 | 0.869 | 0.444 |
| main | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 9 | 7 | 1.000 | 0.562 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 3 | 1.021 | 0.083 | 13 | 12 | 0.893 | 0.464 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 2.914 | 10 | 3.432 | 0.083 | 22 | 23 | 0.818 | 0.400 |
| main | ideal | ml_lr_joint_full | 0.050 | all | 9.191 | 5 | 0.544 | 0.083 | 33 | 26 | 0.922 | 0.516 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 3.337 | 3 | 0.899 | 0.083 | 4 | 0 | 0.571 | 0.571 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 1 | 0.340 | 0.083 | 10 | 7 | 0.944 | 0.556 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.083 | 19 | 19 | 0.974 | 0.487 |
| main | ideal | ml_lr_joint_full | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 46 | 32 | 1.000 | 0.590 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 7 | 3 | 1.000 | 0.700 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 17 | 9 | 1.000 | 0.654 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 22 | 20 | 1.000 | 0.524 |
| main | ideal | ml_lr_joint_full | 1.000 | all | 9.191 | 16 | 1.741 | 0.000 | 51 | 44 | 0.856 | 0.459 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 4 | 1.361 | 0.000 | 18 | 13 | 0.886 | 0.514 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 2.914 | 12 | 4.118 | 0.000 | 23 | 23 | 0.793 | 0.397 |
| main | ideal | ml_lr_meta | -1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_lr_quantum | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 12 | 17 | 1.000 | 0.414 |
| main | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | ml_lr_quantum | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 24 | 21 | 1.000 | 0.533 |
| main | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 10 | 11 | 1.000 | 0.476 |
| main | ideal | ml_lr_quantum | 1.000 | all | 9.191 | 46 | 5.005 | 0.389 | 40 | 39 | 0.632 | 0.320 |
| main | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 3.337 | 17 | 5.094 | 0.333 | 7 | 9 | 0.485 | 0.212 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 14 | 4.762 | 0.417 | 15 | 14 | 0.674 | 0.349 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 2.914 | 15 | 5.147 | 0.417 | 18 | 16 | 0.694 | 0.367 |
| main | ideal | ml_nb_ctrl_full | -1.000 | all | 9.191 | 21 | 2.285 | 0.194 | 25 | 21 | 0.687 | 0.373 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 3.337 | 5 | 1.498 | 0.083 | 3 | 1 | 0.444 | 0.333 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 9 | 7 | 0.667 | 0.375 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 13 | 13 | 0.765 | 0.382 |
| main | ideal | ml_nb_endpoint | -1.000 | all | 9.191 | 23 | 2.502 | 0.194 | 18 | 14 | 0.582 | 0.327 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 3.337 | 7 | 2.098 | 0.083 | 2 | 0 | 0.222 | 0.222 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 3 | 2 | 0.385 | 0.231 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 13 | 12 | 0.758 | 0.394 |
| main | ideal | ml_nb_joint | 0.050 | all | 9.191 | 23 | 2.502 | 0.194 | 30 | 29 | 0.720 | 0.366 |
| main | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 3.337 | 7 | 2.098 | 0.083 | 4 | 0 | 0.364 | 0.364 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 7 | 8 | 0.652 | 0.304 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 19 | 21 | 0.833 | 0.396 |
| main | ideal | ml_nb_joint | 0.200 | all | 9.191 | 24 | 2.611 | 0.222 | 40 | 32 | 0.750 | 0.417 |
| main | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 3.337 | 7 | 2.098 | 0.083 | 6 | 2 | 0.533 | 0.400 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 12 | 8 | 0.714 | 0.429 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 2.914 | 9 | 3.088 | 0.333 | 22 | 22 | 0.830 | 0.415 |
| main | ideal | ml_nb_joint | 1.000 | all | 9.191 | 25 | 2.720 | 0.250 | 46 | 43 | 0.781 | 0.404 |
| main | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 3.337 | 7 | 2.098 | 0.083 | 9 | 7 | 0.696 | 0.391 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 9 | 3.062 | 0.333 | 13 | 13 | 0.743 | 0.371 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 2.914 | 9 | 3.088 | 0.333 | 24 | 23 | 0.839 | 0.429 |
| main | ideal | ml_nb_joint_full | 0.050 | all | 9.191 | 21 | 2.285 | 0.194 | 37 | 35 | 0.774 | 0.398 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 3.337 | 5 | 1.498 | 0.083 | 5 | 1 | 0.545 | 0.455 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 13 | 12 | 0.758 | 0.394 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 19 | 22 | 0.837 | 0.388 |
| main | ideal | ml_nb_joint_full | 0.200 | all | 9.191 | 21 | 2.285 | 0.194 | 46 | 38 | 0.800 | 0.438 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 3.337 | 5 | 1.498 | 0.083 | 6 | 3 | 0.643 | 0.429 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 18 | 13 | 0.795 | 0.462 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 22 | 22 | 0.846 | 0.423 |
| main | ideal | ml_nb_joint_full | 1.000 | all | 9.191 | 21 | 2.285 | 0.194 | 52 | 51 | 0.831 | 0.419 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 3.337 | 5 | 1.498 | 0.083 | 9 | 8 | 0.773 | 0.409 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 8 | 2.721 | 0.250 | 19 | 19 | 0.826 | 0.413 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.250 | 24 | 24 | 0.857 | 0.429 |
| main | ideal | ml_nb_quantum | 0.050 | all | 9.191 | 1 | 0.109 | 0.000 | 13 | 17 | 0.968 | 0.419 |
| main | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.000 | 7 | 10 | 0.944 | 0.389 |
| main | ideal | ml_nb_quantum | 0.200 | all | 9.191 | 12 | 1.306 | 0.028 | 24 | 21 | 0.789 | 0.421 |
| main | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 3.337 | 1 | 0.300 | 0.000 | 4 | 2 | 0.857 | 0.571 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 3 | 1.021 | 0.000 | 10 | 8 | 0.857 | 0.476 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.083 | 10 | 11 | 0.724 | 0.345 |
| main | ideal | ml_nb_quantum | 1.000 | all | 9.191 | 67 | 7.290 | 0.472 | 33 | 34 | 0.500 | 0.246 |
| main | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 3.337 | 22 | 6.593 | 0.417 | 7 | 8 | 0.405 | 0.189 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 22 | 7.484 | 0.500 | 12 | 12 | 0.522 | 0.261 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 2.914 | 23 | 7.893 | 0.500 | 14 | 14 | 0.549 | 0.275 |
| main | ideal | ml_tree_ctrl_full | -1.000 | all | 9.191 | 2 | 0.218 | 0.056 | 28 | 21 | 0.961 | 0.549 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 1 | 0.340 | 0.083 | 11 | 8 | 0.950 | 0.550 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.083 | 13 | 12 | 0.962 | 0.500 |
| main | ideal | ml_tree_endpoint | -1.000 | all | 9.191 | 59 | 6.419 | 0.417 | 30 | 20 | 0.459 | 0.275 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 3.337 | 14 | 4.195 | 0.250 | 3 | 1 | 0.222 | 0.167 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 2.940 | 21 | 7.144 | 0.500 | 13 | 7 | 0.488 | 0.317 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 2.914 | 24 | 8.236 | 0.500 | 14 | 12 | 0.520 | 0.280 |
| main | ideal | ml_tree_joint | 0.050 | all | 9.191 | 38 | 4.135 | 0.306 | 28 | 25 | 0.582 | 0.308 |
| main | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 3.337 | 14 | 4.195 | 0.250 | 3 | 1 | 0.222 | 0.167 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 12 | 4.082 | 0.333 | 9 | 8 | 0.586 | 0.310 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 2.914 | 12 | 4.118 | 0.333 | 16 | 16 | 0.727 | 0.364 |
| main | ideal | ml_tree_joint | 0.200 | all | 9.191 | 34 | 3.699 | 0.278 | 37 | 28 | 0.657 | 0.374 |
| main | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 3.337 | 10 | 2.997 | 0.167 | 5 | 3 | 0.444 | 0.278 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 12 | 4.082 | 0.333 | 12 | 9 | 0.636 | 0.364 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 2.914 | 12 | 4.118 | 0.333 | 20 | 16 | 0.750 | 0.417 |
| main | ideal | ml_tree_joint | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 9 | 9 | 1.000 | 0.500 |
| main | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 7 | 1.000 | 0.500 |
| main | ideal | ml_tree_joint_full | 0.050 | all | 9.191 | 5 | 0.544 | 0.056 | 37 | 28 | 0.929 | 0.529 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 3.337 | 3 | 0.899 | 0.000 | 7 | 1 | 0.727 | 0.636 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 1 | 0.340 | 0.083 | 13 | 11 | 0.960 | 0.520 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.083 | 17 | 16 | 0.971 | 0.500 |
| main | ideal | ml_tree_joint_full | 0.200 | all | 9.191 | 5 | 0.544 | 0.056 | 49 | 36 | 0.944 | 0.544 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 3.337 | 3 | 0.899 | 0.000 | 9 | 3 | 0.800 | 0.600 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 1 | 0.340 | 0.083 | 19 | 13 | 0.970 | 0.576 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 2.914 | 1 | 0.343 | 0.083 | 21 | 20 | 0.976 | 0.500 |
| main | ideal | ml_tree_joint_full | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 24 | 22 | 1.000 | 0.522 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 6 | 7 | 1.000 | 0.462 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 9 | 9 | 1.000 | 0.500 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 9 | 6 | 1.000 | 0.600 |
| main | ideal | ml_tree_quantum | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 13 | 17 | 1.000 | 0.433 |
| main | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | ml_tree_quantum | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 23 | 21 | 1.000 | 0.523 |
| main | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 10 | 11 | 1.000 | 0.476 |
| main | ideal | ml_tree_quantum | 1.000 | all | 9.191 | 38 | 4.135 | 0.306 | 39 | 41 | 0.678 | 0.331 |
| main | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 3.337 | 2 | 0.599 | 0.083 | 7 | 8 | 0.882 | 0.412 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 17 | 5.783 | 0.417 | 12 | 13 | 0.595 | 0.286 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 2.914 | 19 | 6.520 | 0.417 | 20 | 20 | 0.678 | 0.339 |
| main | ideal | parity_cusum_src | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 13 | 17 | 1.000 | 0.433 |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | parity_cusum_src | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 24 | 21 | 1.000 | 0.533 |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 10 | 11 | 1.000 | 0.476 |
| main | ideal | parity_cusum_src | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 30 | 31 | 1.000 | 0.492 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 6 | 7 | 1.000 | 0.462 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | qst_agg | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 11 | 16 | 1.000 | 0.407 |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 3 | 6 | 1.000 | 0.333 |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | qst_agg | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 18 | 14 | 1.000 | 0.562 |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| main | ideal | qst_agg | 1.000 | all | 9.191 | 31 | 3.373 | 0.306 | 23 | 28 | 0.622 | 0.280 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 3.337 | 11 | 3.296 | 0.250 | 4 | 5 | 0.450 | 0.200 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 12 | 4.082 | 0.333 | 9 | 11 | 0.625 | 0.281 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | 2.914 | 8 | 2.745 | 0.333 | 10 | 12 | 0.733 | 0.333 |
| main | ideal | route_anom | 0.000 | all | 9.191 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.050 | all | 9.191 | 0 | 0.000 | 0.000 | 13 | 17 | 1.000 | 0.433 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 4 | 7 | 1.000 | 0.364 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 7 | 10 | 1.000 | 0.412 |
| main | ideal | route_anom | 0.200 | all | 9.191 | 0 | 0.000 | 0.000 | 24 | 21 | 1.000 | 0.533 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 10 | 8 | 1.000 | 0.556 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 10 | 11 | 1.000 | 0.476 |
| main | ideal | route_anom | 1.000 | all | 9.191 | 0 | 0.000 | 0.000 | 31 | 32 | 1.000 | 0.492 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 3.337 | 0 | 0.000 | 0.000 | 7 | 8 | 1.000 | 0.467 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | 2.940 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | 2.914 | 0 | 0.000 | 0.000 | 12 | 12 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | all | 2.128 | 1 | 0.470 | 0.125 | 7 | 5 | 0.923 | 0.538 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.250 | 5 | 5 | 0.909 | 0.455 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | all | 2.128 | 26 | 12.217 | 0.750 | 8 | 7 | 0.366 | 0.195 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | 1.142 | 18 | 15.759 | 1.000 | 3 | 2 | 0.217 | 0.130 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|via_attacker|q1 | 0.986 | 8 | 8.114 | 0.500 | 5 | 5 | 0.556 | 0.278 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | all | 2.128 | 5 | 2.349 | 0.250 | 7 | 5 | 0.706 | 0.412 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 2 | 0 | 0.667 | 0.667 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 0.986 | 4 | 4.057 | 0.500 | 5 | 5 | 0.714 | 0.357 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 4 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | all | 2.128 | 4 | 1.880 | 0.125 | 2 | 2 | 0.500 | 0.250 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | all | 2.128 | 10 | 4.699 | 0.625 | 9 | 9 | 0.643 | 0.321 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.750 | 5 | 5 | 0.714 | 0.357 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 4 | 4 | 0.571 | 0.286 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | all | 2.128 | 5 | 2.349 | 0.375 | 9 | 6 | 0.750 | 0.450 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 3 | 1 | 0.571 | 0.429 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.500 | 6 | 5 | 0.846 | 0.462 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | all | 2.128 | 5 | 2.349 | 0.375 | 9 | 6 | 0.750 | 0.450 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 3 | 1 | 0.571 | 0.429 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.500 | 6 | 5 | 0.846 | 0.462 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | all | 2.128 | 6 | 2.819 | 0.375 | 9 | 6 | 0.714 | 0.429 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.250 | 3 | 1 | 0.500 | 0.375 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.500 | 6 | 5 | 0.846 | 0.462 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | all | 2.128 | 7 | 3.289 | 0.375 | 9 | 5 | 0.667 | 0.429 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | 1.142 | 5 | 4.377 | 0.250 | 3 | 0 | 0.375 | 0.375 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.500 | 6 | 5 | 0.846 | 0.462 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | all | 2.128 | 3 | 1.410 | 0.000 | 6 | 3 | 0.750 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.000 | 2 | 0 | 0.400 | 0.400 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | all | 2.128 | 10 | 4.699 | 0.625 | 9 | 9 | 0.643 | 0.321 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.750 | 5 | 5 | 0.714 | 0.357 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 4 | 4 | 0.571 | 0.286 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | all | 2.128 | 7 | 3.289 | 0.375 | 7 | 6 | 0.650 | 0.350 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.250 | 3 | 2 | 0.833 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 4 | 4 | 0.571 | 0.286 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | all | 2.128 | 11 | 5.169 | 0.375 | 7 | 6 | 0.542 | 0.292 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 3 | 2 | 0.625 | 0.375 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.986 | 8 | 8.114 | 0.500 | 4 | 4 | 0.500 | 0.250 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | all | 2.128 | 1 | 0.470 | 0.000 | 7 | 4 | 0.917 | 0.583 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.000 | 5 | 4 | 0.900 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | all | 2.128 | 8 | 3.759 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 0.986 | 5 | 5.071 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | all | 2.128 | 1 | 0.470 | 0.000 | 2 | 0 | 0.667 | 0.667 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.000 | 1 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | all | 2.128 | 2 | 0.940 | 0.000 | 6 | 1 | 0.778 | 0.667 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.000 | 2 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | all | 2.128 | 2 | 0.940 | 0.000 | 1 | 2 | 0.600 | 0.200 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.000 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 7 | 3 | 1.000 | 0.700 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | all | 2.128 | 5 | 2.349 | 0.250 | 5 | 1 | 0.545 | 0.455 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 1 | 0 | 0.250 | 0.250 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.250 | 4 | 1 | 0.714 | 0.571 |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 5 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 5 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 5 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 4 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | all | 2.128 | 5 | 2.349 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 0.986 | 5 | 5.071 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | all | 2.128 | 1 | 0.470 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | all | 2.128 | 6 | 2.819 | 0.250 | 0 | 2 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.250 | 0 | 1 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 0.986 | 5 | 5.071 | 0.250 | 0 | 1 | 0.167 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | all | 2.128 | 13 | 6.109 | 0.250 | 0 | 3 | 0.188 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.250 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 0.986 | 11 | 11.157 | 0.250 | 0 | 2 | 0.154 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | all | 2.128 | 7 | 3.289 | 0.250 | 6 | 4 | 0.588 | 0.353 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 2 | 0 | 0.667 | 0.667 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 4 | 4 | 0.571 | 0.286 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | all | 2.128 | 8 | 3.759 | 0.250 | 5 | 2 | 0.467 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 4 | 2 | 0.500 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | all | 2.128 | 8 | 3.759 | 0.250 | 3 | 1 | 0.333 | 0.250 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 0.986 | 8 | 8.114 | 0.500 | 2 | 1 | 0.273 | 0.182 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | all | 2.128 | 5 | 2.349 | 0.125 | 5 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 1 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 0.986 | 4 | 4.057 | 0.250 | 4 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | all | 2.128 | 10 | 4.699 | 0.250 | 6 | 1 | 0.412 | 0.353 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.000 | 1 | 0 | 0.200 | 0.200 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.500 | 5 | 1 | 0.500 | 0.417 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | all | 2.128 | 11 | 5.169 | 0.250 | 7 | 4 | 0.500 | 0.318 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 3 | 0 | 0.750 | 0.750 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.986 | 10 | 10.143 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | all | 2.128 | 7 | 3.289 | 0.125 | 6 | 4 | 0.588 | 0.353 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.000 | 2 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.986 | 5 | 5.071 | 0.250 | 4 | 4 | 0.615 | 0.308 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | all | 2.128 | 16 | 7.518 | 0.250 | 7 | 5 | 0.429 | 0.250 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.000 | 2 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.986 | 12 | 12.171 | 0.500 | 5 | 5 | 0.455 | 0.227 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | all | 2.128 | 1 | 0.470 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | all | 2.128 | 2 | 0.940 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | all | 2.128 | 8 | 3.759 | 0.125 | 1 | 2 | 0.273 | 0.091 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 0.986 | 6 | 6.086 | 0.250 | 1 | 2 | 0.333 | 0.111 |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | all | 2.128 | 4 | 1.880 | 0.125 | 1 | 1 | 0.333 | 0.167 |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 0.986 | 3 | 3.043 | 0.250 | 1 | 1 | 0.400 | 0.200 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | all | 2.128 | 7 | 3.289 | 0.375 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 1.142 | 2 | 1.751 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 0.986 | 5 | 5.071 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | all | 2.128 | 4 | 1.880 | 0.250 | 1 | 0 | 0.200 | 0.200 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 1.142 | 3 | 2.626 | 0.250 | 1 | 0 | 0.250 | 0.250 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | all | 2.128 | 8 | 3.759 | 0.125 | 2 | 0 | 0.200 | 0.200 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 1.142 | 4 | 3.502 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 0.986 | 4 | 4.057 | 0.250 | 2 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | all | 2.128 | 2 | 0.940 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | all | 2.128 | 3 | 1.410 | 0.125 | 1 | 0 | 0.250 | 0.250 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.250 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | all | 2.128 | 2 | 0.940 | 0.000 | 1 | 1 | 0.500 | 0.250 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.000 | 1 | 1 | 0.667 | 0.333 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | all | 2.128 | 2 | 0.940 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | 1.142 | 1 | 0.875 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | 0.986 | 1 | 1.014 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | all | 2.128 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | 0.986 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | all | 2.128 | 2 | 0.940 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | 1.142 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | 0.986 | 2 | 2.029 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | const | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 6 | 1.000 | 0.455 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 6 | 1.000 | 0.571 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 6 | 5 | 1.000 | 0.545 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 6 | 1.000 | 0.455 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 5 | 1 | 1.000 | 0.833 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 6 | 1.000 | 0.455 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 6 | 1.000 | 0.455 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | all | 4.328 | 8 | 1.849 | 0.188 | 13 | 14 | 0.771 | 0.371 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.125 | 5 | 6 | 0.846 | 0.385 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.250 | 8 | 8 | 0.727 | 0.364 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | all | 4.328 | 13 | 3.004 | 0.125 | 16 | 12 | 0.683 | 0.390 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 2.347 | 7 | 2.983 | 0.000 | 6 | 4 | 0.588 | 0.353 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.250 | 10 | 8 | 0.750 | 0.417 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | all | 4.328 | 1 | 0.231 | 0.000 | 13 | 12 | 0.962 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 8 | 9 | 0.944 | 0.444 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | all | 4.328 | 8 | 1.849 | 0.188 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | all | 4.328 | 13 | 3.004 | 0.125 | 3 | 0 | 0.188 | 0.188 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | 2.347 | 7 | 2.983 | 0.000 | 1 | 0 | 0.125 | 0.125 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.250 | 2 | 0 | 0.250 | 0.250 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | all | 4.328 | 1 | 0.231 | 0.000 | 0 | 3 | 0.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 0 | 2 | 0.667 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 13 | 9 | 1.000 | 0.591 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 6 | 1.000 | 0.571 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 11 | 6 | 1.000 | 0.647 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 8 | 5 | 1.000 | 0.615 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | all | 4.328 | 1 | 0.231 | 0.000 | 6 | 2 | 0.889 | 0.667 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 6 | 2 | 0.889 | 0.667 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 6 | 3 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 5 | 2 | 1.000 | 0.714 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 6 | 3 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 6 | 2 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | all | 4.328 | 8 | 1.849 | 0.188 | 8 | 5 | 0.619 | 0.381 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 2.347 | 3 | 1.278 | 0.250 | 2 | 2 | 0.571 | 0.286 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.125 | 6 | 3 | 0.643 | 0.429 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | all | 4.328 | 5 | 1.155 | 0.125 | 11 | 7 | 0.783 | 0.478 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.000 | 4 | 2 | 0.750 | 0.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 1.981 | 3 | 1.515 | 0.250 | 7 | 5 | 0.800 | 0.467 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | all | 4.328 | 14 | 3.235 | 0.188 | 15 | 10 | 0.641 | 0.385 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 2.347 | 1 | 0.426 | 0.000 | 4 | 3 | 0.875 | 0.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 1.981 | 13 | 6.564 | 0.375 | 11 | 7 | 0.581 | 0.355 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | all | 4.328 | 5 | 1.155 | 0.188 | 5 | 3 | 0.615 | 0.385 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 2.347 | 1 | 0.426 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 1.981 | 4 | 2.020 | 0.375 | 5 | 3 | 0.667 | 0.417 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | all | 4.328 | 2 | 0.462 | 0.000 | 11 | 3 | 0.875 | 0.688 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.000 | 7 | 1 | 0.800 | 0.700 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 8 | 4 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 6 | 3 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | all | 4.328 | 3 | 0.693 | 0.125 | 9 | 4 | 0.812 | 0.562 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 1.981 | 3 | 1.515 | 0.250 | 7 | 3 | 0.769 | 0.538 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 9 | 3 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 6 | 2 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 7 | 4 | 1.000 | 0.636 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 6 | 3 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | all | 4.328 | 5 | 1.155 | 0.125 | 11 | 4 | 0.750 | 0.550 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.250 | 7 | 2 | 0.643 | 0.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 11 | 2 | 1.000 | 0.846 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 7 | 1 | 1.000 | 0.875 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | all | 4.328 | 5 | 1.155 | 0.062 | 11 | 4 | 0.750 | 0.550 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 2.347 | 1 | 0.426 | 0.125 | 4 | 2 | 0.857 | 0.571 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 1.981 | 4 | 2.020 | 0.000 | 7 | 2 | 0.692 | 0.538 |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | all | 4.328 | 5 | 1.155 | 0.062 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | all | 4.328 | 2 | 0.462 | 0.062 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | all | 4.328 | 8 | 1.849 | 0.062 | 0 | 1 | 0.111 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.000 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | all | 4.328 | 3 | 0.693 | 0.125 | 0 | 1 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 1.981 | 3 | 1.515 | 0.250 | 0 | 1 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | all | 4.328 | 6 | 1.386 | 0.062 | 13 | 11 | 0.800 | 0.433 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 1.981 | 6 | 3.029 | 0.125 | 8 | 8 | 0.727 | 0.364 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | all | 4.328 | 5 | 1.155 | 0.062 | 11 | 7 | 0.783 | 0.478 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 2.347 | 1 | 0.426 | 0.000 | 3 | 1 | 0.800 | 0.600 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 1.981 | 4 | 2.020 | 0.125 | 8 | 6 | 0.778 | 0.444 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | all | 4.328 | 1 | 0.231 | 0.000 | 10 | 6 | 0.941 | 0.588 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 7 | 5 | 0.923 | 0.538 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | all | 4.328 | 2 | 0.462 | 0.062 | 10 | 4 | 0.875 | 0.625 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.125 | 7 | 3 | 0.833 | 0.583 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | all | 4.328 | 4 | 0.924 | 0.125 | 8 | 4 | 0.750 | 0.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 1.981 | 4 | 2.020 | 0.250 | 7 | 3 | 0.714 | 0.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | all | 4.328 | 3 | 0.693 | 0.062 | 13 | 11 | 0.889 | 0.481 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 1.981 | 3 | 1.515 | 0.125 | 8 | 8 | 0.842 | 0.421 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | all | 4.328 | 5 | 1.155 | 0.062 | 13 | 11 | 0.828 | 0.448 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.125 | 8 | 8 | 0.762 | 0.381 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | all | 4.328 | 5 | 1.155 | 0.125 | 14 | 11 | 0.833 | 0.467 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 5 | 3 | 1.000 | 0.625 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.250 | 9 | 8 | 0.773 | 0.409 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | all | 4.328 | 2 | 0.462 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | all | 4.328 | 23 | 5.315 | 0.125 | 1 | 3 | 0.148 | 0.037 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 2.347 | 8 | 3.409 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 1.981 | 15 | 7.573 | 0.250 | 1 | 3 | 0.211 | 0.053 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | all | 4.328 | 13 | 3.004 | 0.312 | 4 | 1 | 0.278 | 0.222 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 2.347 | 6 | 2.557 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 1.981 | 7 | 3.534 | 0.500 | 4 | 1 | 0.417 | 0.333 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | all | 4.328 | 20 | 4.622 | 0.312 | 15 | 14 | 0.592 | 0.306 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 2.347 | 13 | 5.539 | 0.250 | 5 | 4 | 0.409 | 0.227 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 1.981 | 7 | 3.534 | 0.375 | 10 | 10 | 0.741 | 0.370 |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | all | 4.328 | 0 | 0.000 | 0.000 | 11 | 4 | 1.000 | 0.733 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 4 | 1 | 1.000 | 0.800 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 7 | 3 | 1.000 | 0.700 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | all | 4.328 | 5 | 1.155 | 0.062 | 12 | 9 | 0.808 | 0.462 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 2.347 | 4 | 1.704 | 0.125 | 5 | 4 | 0.692 | 0.385 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 7 | 5 | 0.923 | 0.538 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | all | 4.328 | 3 | 0.693 | 0.125 | 5 | 2 | 0.700 | 0.500 |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 1.981 | 3 | 1.515 | 0.250 | 5 | 2 | 0.700 | 0.500 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | all | 4.328 | 3 | 0.693 | 0.062 | 2 | 1 | 0.500 | 0.333 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 2.347 | 1 | 0.426 | 0.000 | 0 | 1 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.125 | 2 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | all | 4.328 | 6 | 1.386 | 0.062 | 1 | 0 | 0.143 | 0.143 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 2.347 | 5 | 2.130 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 1 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | all | 4.328 | 2 | 0.462 | 0.000 | 4 | 1 | 0.714 | 0.571 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 3 | 1 | 1.000 | 0.750 |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | all | 4.328 | 2 | 0.462 | 0.000 | 1 | 1 | 0.500 | 0.250 |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.000 | 1 | 1 | 0.500 | 0.250 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | all | 4.328 | 11 | 2.542 | 0.062 | 4 | 3 | 0.389 | 0.222 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | 2.347 | 3 | 1.278 | 0.000 | 1 | 2 | 0.500 | 0.167 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|via_attacker|q1 | 1.981 | 8 | 4.039 | 0.125 | 3 | 1 | 0.333 | 0.250 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | all | 4.328 | 12 | 2.773 | 0.125 | 0 | 4 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | 2.347 | 7 | 2.983 | 0.000 | 0 | 1 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|via_attacker|q1 | 1.981 | 5 | 2.524 | 0.250 | 0 | 3 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | all | 4.328 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | 1.981 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | all | 4.328 | 3 | 0.693 | 0.062 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | 2.347 | 2 | 0.852 | 0.125 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | all | 4.328 | 5 | 1.155 | 0.062 | 0 | 1 | 0.167 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | 2.347 | 3 | 1.278 | 0.125 | 0 | 1 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | 1.981 | 2 | 1.010 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | all | 4.328 | 1 | 0.231 | 0.000 | 0 | 1 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | 2.347 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | 1.981 | 1 | 0.505 | 0.000 | 0 | 1 | 0.500 | 0.000 |
| ood | ideal | const | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | const | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | const | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | cusum_node_src | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | cusum_src | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ewma_node_src | -1.000 | all | 2.055 | 5 | 2.433 | 0.167 | 4 | 3 | 0.583 | 0.333 |
| ood | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 1.062 | 5 | 4.707 | 0.333 | 1 | 0 | 0.167 | 0.167 |
| ood | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ewma_src | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | fail_rate_agg | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | glr_ctrl | -1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 3 | 0.700 | 0.400 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | glr_endpoint | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.000 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | glr_joint | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 2 | 1.000 | 0.667 |
| ood | ideal | glr_joint_full | 0.000 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 3 | 0.700 | 0.400 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | glr_joint_full | 0.050 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 3 | 0.700 | 0.400 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | glr_joint_full | 0.200 | all | 2.055 | 3 | 1.460 | 0.167 | 5 | 4 | 0.750 | 0.417 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | glr_joint_full | 1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 8 | 8 | 0.842 | 0.421 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 2 | 2 | 0.571 | 0.286 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 0.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_quantum | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | glr_quantum | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | all | 2.055 | 11 | 5.353 | 0.333 | 4 | 2 | 0.353 | 0.235 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.062 | 11 | 10.355 | 0.667 | 1 | 0 | 0.083 | 0.083 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| ood | ideal | ml_knn_endpoint | -1.000 | all | 2.055 | 5 | 2.433 | 0.167 | 3 | 2 | 0.500 | 0.300 |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 1.062 | 5 | 4.707 | 0.333 | 1 | 0 | 0.167 | 0.167 |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | ml_knn_joint | 0.050 | all | 2.055 | 1 | 0.487 | 0.000 | 4 | 4 | 0.889 | 0.444 |
| ood | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 0.993 | 1 | 1.007 | 0.000 | 3 | 4 | 0.875 | 0.375 |
| ood | ideal | ml_knn_joint | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 5 | 1.000 | 0.444 |
| ood | ideal | ml_knn_joint | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 8 | 6 | 1.000 | 0.571 |
| ood | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| ood | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| ood | ideal | ml_knn_joint_full | 0.050 | all | 2.055 | 7 | 3.406 | 0.333 | 4 | 4 | 0.533 | 0.267 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 1.062 | 4 | 3.765 | 0.333 | 1 | 0 | 0.200 | 0.200 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.993 | 3 | 3.022 | 0.333 | 3 | 4 | 0.700 | 0.300 |
| ood | ideal | ml_knn_joint_full | 0.200 | all | 2.055 | 3 | 1.460 | 0.167 | 6 | 4 | 0.769 | 0.462 |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 5 | 4 | 1.000 | 0.556 |
| ood | ideal | ml_knn_joint_full | 1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 8 | 7 | 0.833 | 0.444 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 3 | 2 | 0.625 | 0.375 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | ml_knn_quantum | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_lr_ctrl_full | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_lr_endpoint | -1.000 | all | 2.055 | 1 | 0.487 | 0.167 | 5 | 4 | 0.900 | 0.500 |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.993 | 1 | 1.007 | 0.333 | 4 | 4 | 0.889 | 0.444 |
| ood | ideal | ml_lr_joint | 0.050 | all | 2.055 | 5 | 2.433 | 0.333 | 5 | 5 | 0.667 | 0.333 |
| ood | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 1.062 | 1 | 0.941 | 0.000 | 1 | 0 | 0.500 | 0.500 |
| ood | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 0.993 | 4 | 4.030 | 0.667 | 4 | 5 | 0.692 | 0.308 |
| ood | ideal | ml_lr_joint | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 8 | 7 | 1.000 | 0.533 |
| ood | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| ood | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_lr_joint | 1.000 | all | 2.055 | 5 | 2.433 | 0.000 | 7 | 6 | 0.722 | 0.389 |
| ood | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 0.993 | 5 | 5.037 | 0.000 | 5 | 4 | 0.643 | 0.357 |
| ood | ideal | ml_lr_joint_full | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 5 | 1.000 | 0.444 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 5 | 1.000 | 0.375 |
| ood | ideal | ml_lr_joint_full | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 8 | 7 | 1.000 | 0.533 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_lr_joint_full | 1.000 | all | 2.055 | 6 | 2.920 | 0.000 | 9 | 6 | 0.714 | 0.429 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.993 | 6 | 6.044 | 0.000 | 6 | 4 | 0.625 | 0.375 |
| ood | ideal | ml_lr_quantum | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 2 | 1.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 2 | 1.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_lr_quantum | 1.000 | all | 2.055 | 20 | 9.732 | 0.667 | 6 | 6 | 0.375 | 0.188 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 1.062 | 10 | 9.413 | 0.667 | 2 | 2 | 0.286 | 0.143 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 0.993 | 10 | 10.074 | 0.667 | 4 | 4 | 0.444 | 0.222 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 3 | 0.700 | 0.400 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_nb_endpoint | -1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_nb_joint | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 5 | 1.000 | 0.444 |
| ood | ideal | ml_nb_joint | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 8 | 7 | 1.000 | 0.533 |
| ood | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| ood | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_nb_joint | 1.000 | all | 2.055 | 4 | 1.946 | 0.000 | 9 | 8 | 0.810 | 0.429 |
| ood | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| ood | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 0.993 | 4 | 4.030 | 0.000 | 6 | 6 | 0.750 | 0.375 |
| ood | ideal | ml_nb_joint_full | 0.050 | all | 2.055 | 3 | 1.460 | 0.167 | 5 | 5 | 0.769 | 0.385 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 5 | 1.000 | 0.444 |
| ood | ideal | ml_nb_joint_full | 0.200 | all | 2.055 | 4 | 1.946 | 0.167 | 8 | 7 | 0.789 | 0.421 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 1.062 | 4 | 3.765 | 0.333 | 2 | 1 | 0.429 | 0.286 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_nb_joint_full | 1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 9 | 8 | 0.850 | 0.450 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 3 | 2 | 0.625 | 0.375 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_nb_quantum | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_nb_quantum | 0.200 | all | 2.055 | 2 | 0.973 | 0.000 | 4 | 5 | 0.818 | 0.364 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 1.062 | 1 | 0.941 | 0.000 | 1 | 1 | 0.667 | 0.333 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 0.993 | 1 | 1.007 | 0.000 | 3 | 4 | 0.875 | 0.375 |
| ood | ideal | ml_nb_quantum | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 6 | 6 | 1.000 | 0.500 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 3 | 0.700 | 0.400 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | ml_tree_endpoint | -1.000 | all | 2.055 | 1 | 0.487 | 0.167 | 5 | 3 | 0.889 | 0.556 |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 0.993 | 1 | 1.007 | 0.333 | 4 | 3 | 0.875 | 0.500 |
| ood | ideal | ml_tree_joint | 0.050 | all | 2.055 | 1 | 0.487 | 0.167 | 5 | 4 | 0.900 | 0.500 |
| ood | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 0.993 | 1 | 1.007 | 0.333 | 4 | 4 | 0.889 | 0.444 |
| ood | ideal | ml_tree_joint | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 8 | 4 | 1.000 | 0.667 |
| ood | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 0 | 1.000 | 1.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 4 | 1.000 | 0.600 |
| ood | ideal | ml_tree_joint | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_tree_joint_full | 0.050 | all | 2.055 | 3 | 1.460 | 0.167 | 4 | 4 | 0.727 | 0.364 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 1 | 0 | 0.250 | 0.250 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 4 | 1.000 | 0.429 |
| ood | ideal | ml_tree_joint_full | 0.200 | all | 2.055 | 3 | 1.460 | 0.167 | 8 | 5 | 0.812 | 0.500 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 2 | 0 | 0.400 | 0.400 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 6 | 5 | 1.000 | 0.545 |
| ood | ideal | ml_tree_joint_full | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 2 | 3 | 1.000 | 0.400 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_tree_quantum | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | ml_tree_quantum | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 2 | 1.000 | 0.600 |
| ood | ideal | ml_tree_quantum | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 6 | 5 | 1.000 | 0.545 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 4 | 3 | 1.000 | 0.571 |
| ood | ideal | parity_cusum_src | 0.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | parity_cusum_src | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | parity_cusum_src | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | parity_cusum_src | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | qst_agg | 0.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | qst_agg | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | qst_agg | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 3 | 4 | 1.000 | 0.429 |
| ood | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 2 | 3 | 1.000 | 0.400 |
| ood | ideal | qst_agg | 1.000 | all | 2.055 | 8 | 3.893 | 0.333 | 4 | 6 | 0.556 | 0.222 |
| ood | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 1.062 | 3 | 2.824 | 0.333 | 2 | 4 | 0.667 | 0.222 |
| ood | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | 0.993 | 5 | 5.037 | 0.333 | 2 | 2 | 0.444 | 0.222 |
| ood | ideal | route_anom | 0.000 | all | 2.055 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | route_anom | 0.050 | all | 2.055 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 1 | 2 | 1.000 | 0.333 |
| ood | ideal | route_anom | 0.200 | all | 2.055 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| ood | ideal | route_anom | 1.000 | all | 2.055 | 0 | 0.000 | 0.000 | 5 | 5 | 1.000 | 0.500 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 1.062 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | 0.993 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| r1r2 | ideal | const | -1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | all | 3.969 | 8 | 2.016 | 0.250 | 17 | 14 | 0.795 | 0.436 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 3.969 | 8 | 2.016 | 0.250 | 17 | 14 | 0.795 | 0.436 |
| r1r2 | ideal | cusum_src | -1.000 | all | 3.969 | 15 | 3.779 | 0.375 | 14 | 11 | 0.625 | 0.350 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 3.969 | 15 | 3.779 | 0.375 | 14 | 11 | 0.625 | 0.350 |
| r1r2 | ideal | ewma_node_src | -1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 14 | 12 | 1.000 | 0.538 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 14 | 12 | 1.000 | 0.538 |
| r1r2 | ideal | ewma_src | -1.000 | all | 3.969 | 6 | 1.512 | 0.125 | 10 | 2 | 0.667 | 0.556 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 3.969 | 6 | 1.512 | 0.125 | 10 | 2 | 0.667 | 0.556 |
| r1r2 | ideal | fail_rate_agg | -1.000 | all | 3.969 | 24 | 6.047 | 0.625 | 13 | 12 | 0.510 | 0.265 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 3.969 | 24 | 6.047 | 0.625 | 13 | 12 | 0.510 | 0.265 |
| r1r2 | ideal | glr_ctrl | -1.000 | all | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_endpoint | -1.000 | all | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_joint | 0.000 | all | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_joint | 0.050 | all | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 3.969 | 32 | 8.062 | 0.750 | 20 | 13 | 0.508 | 0.308 |
| r1r2 | ideal | glr_joint | 0.200 | all | 3.969 | 32 | 8.062 | 0.750 | 21 | 14 | 0.522 | 0.313 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 3.969 | 32 | 8.062 | 0.750 | 21 | 14 | 0.522 | 0.313 |
| r1r2 | ideal | glr_joint | 1.000 | all | 3.969 | 32 | 8.062 | 0.750 | 25 | 17 | 0.568 | 0.338 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 3.969 | 32 | 8.062 | 0.750 | 25 | 17 | 0.568 | 0.338 |
| r1r2 | ideal | glr_joint_full | 0.000 | all | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_joint_full | 0.050 | all | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.250 | 20 | 19 | 0.907 | 0.465 |
| r1r2 | ideal | glr_joint_full | 0.200 | all | 3.969 | 4 | 1.008 | 0.250 | 22 | 20 | 0.913 | 0.478 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.250 | 22 | 20 | 0.913 | 0.478 |
| r1r2 | ideal | glr_joint_full | 1.000 | all | 3.969 | 4 | 1.008 | 0.250 | 28 | 26 | 0.931 | 0.483 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.250 | 28 | 26 | 0.931 | 0.483 |
| r1r2 | ideal | glr_quantum | 0.000 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | glr_quantum | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | glr_quantum | 1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
| r1r2 | ideal | ml_knn_ctrl_full | -1.000 | all | 3.969 | 8 | 2.016 | 0.000 | 15 | 9 | 0.750 | 0.469 |
| r1r2 | ideal | ml_knn_ctrl_full | -1.000 | 0.333|uniform|q1 | 3.969 | 8 | 2.016 | 0.000 | 15 | 9 | 0.750 | 0.469 |
| r1r2 | ideal | ml_knn_endpoint | -1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 14 | 10 | 1.000 | 0.583 |
| r1r2 | ideal | ml_knn_endpoint | -1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 14 | 10 | 1.000 | 0.583 |
| r1r2 | ideal | ml_knn_joint | 0.050 | all | 3.969 | 5 | 1.260 | 0.000 | 18 | 12 | 0.857 | 0.514 |
| r1r2 | ideal | ml_knn_joint | 0.050 | 0.333|uniform|q1 | 3.969 | 5 | 1.260 | 0.000 | 18 | 12 | 0.857 | 0.514 |
| r1r2 | ideal | ml_knn_joint | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 11 | 4 | 1.000 | 0.733 |
| r1r2 | ideal | ml_knn_joint | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 11 | 4 | 1.000 | 0.733 |
| r1r2 | ideal | ml_knn_joint | 1.000 | all | 3.969 | 4 | 1.008 | 0.000 | 31 | 26 | 0.934 | 0.508 |
| r1r2 | ideal | ml_knn_joint | 1.000 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.000 | 31 | 26 | 0.934 | 0.508 |
| r1r2 | ideal | ml_knn_joint_full | 0.050 | all | 3.969 | 10 | 2.519 | 0.062 | 19 | 14 | 0.767 | 0.442 |
| r1r2 | ideal | ml_knn_joint_full | 0.050 | 0.333|uniform|q1 | 3.969 | 10 | 2.519 | 0.062 | 19 | 14 | 0.767 | 0.442 |
| r1r2 | ideal | ml_knn_joint_full | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 13 | 4 | 1.000 | 0.765 |
| r1r2 | ideal | ml_knn_joint_full | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 13 | 4 | 1.000 | 0.765 |
| r1r2 | ideal | ml_knn_joint_full | 1.000 | all | 3.969 | 6 | 1.512 | 0.000 | 30 | 24 | 0.900 | 0.500 |
| r1r2 | ideal | ml_knn_joint_full | 1.000 | 0.333|uniform|q1 | 3.969 | 6 | 1.512 | 0.000 | 30 | 24 | 0.900 | 0.500 |
| r1r2 | ideal | ml_knn_quantum | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_knn_quantum | 1.000 | all | 3.969 | 36 | 9.070 | 0.750 | 22 | 18 | 0.526 | 0.289 |
| r1r2 | ideal | ml_knn_quantum | 1.000 | 0.333|uniform|q1 | 3.969 | 36 | 9.070 | 0.750 | 22 | 18 | 0.526 | 0.289 |
| r1r2 | ideal | ml_lr_ctrl_full | -1.000 | all | 3.969 | 24 | 6.047 | 0.625 | 22 | 13 | 0.593 | 0.373 |
| r1r2 | ideal | ml_lr_ctrl_full | -1.000 | 0.333|uniform|q1 | 3.969 | 24 | 6.047 | 0.625 | 22 | 13 | 0.593 | 0.373 |
| r1r2 | ideal | ml_lr_endpoint | -1.000 | all | 3.969 | 21 | 5.291 | 0.375 | 14 | 10 | 0.533 | 0.311 |
| r1r2 | ideal | ml_lr_endpoint | -1.000 | 0.333|uniform|q1 | 3.969 | 21 | 5.291 | 0.375 | 14 | 10 | 0.533 | 0.311 |
| r1r2 | ideal | ml_lr_joint | 0.050 | all | 3.969 | 4 | 1.008 | 0.000 | 17 | 7 | 0.857 | 0.607 |
| r1r2 | ideal | ml_lr_joint | 0.050 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.000 | 17 | 7 | 0.857 | 0.607 |
| r1r2 | ideal | ml_lr_joint | 0.200 | all | 3.969 | 16 | 4.031 | 0.188 | 23 | 20 | 0.729 | 0.390 |
| r1r2 | ideal | ml_lr_joint | 0.200 | 0.333|uniform|q1 | 3.969 | 16 | 4.031 | 0.188 | 23 | 20 | 0.729 | 0.390 |
| r1r2 | ideal | ml_lr_joint | 1.000 | all | 3.969 | 11 | 2.771 | 0.000 | 27 | 21 | 0.814 | 0.458 |
| r1r2 | ideal | ml_lr_joint | 1.000 | 0.333|uniform|q1 | 3.969 | 11 | 2.771 | 0.000 | 27 | 21 | 0.814 | 0.458 |
| r1r2 | ideal | ml_lr_joint_full | 0.050 | all | 3.969 | 4 | 1.008 | 0.125 | 19 | 6 | 0.862 | 0.655 |
| r1r2 | ideal | ml_lr_joint_full | 0.050 | 0.333|uniform|q1 | 3.969 | 4 | 1.008 | 0.125 | 19 | 6 | 0.862 | 0.655 |
| r1r2 | ideal | ml_lr_joint_full | 0.200 | all | 3.969 | 1 | 0.252 | 0.000 | 24 | 17 | 0.976 | 0.571 |
| r1r2 | ideal | ml_lr_joint_full | 0.200 | 0.333|uniform|q1 | 3.969 | 1 | 0.252 | 0.000 | 24 | 17 | 0.976 | 0.571 |
| r1r2 | ideal | ml_lr_joint_full | 1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 24 | 8 | 1.000 | 0.750 |
| r1r2 | ideal | ml_lr_joint_full | 1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 24 | 8 | 1.000 | 0.750 |
| r1r2 | ideal | ml_lr_meta | -1.000 | all | 3.969 | 20 | 5.039 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_meta | -1.000 | 0.333|uniform|q1 | 3.969 | 20 | 5.039 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_quantum | 0.050 | all | 3.969 | 1 | 0.252 | 0.000 | 5 | 4 | 0.900 | 0.500 |
| r1r2 | ideal | ml_lr_quantum | 0.050 | 0.333|uniform|q1 | 3.969 | 1 | 0.252 | 0.000 | 5 | 4 | 0.900 | 0.500 |
| r1r2 | ideal | ml_lr_quantum | 0.200 | all | 3.969 | 15 | 3.779 | 0.000 | 13 | 14 | 0.643 | 0.310 |
| r1r2 | ideal | ml_lr_quantum | 0.200 | 0.333|uniform|q1 | 3.969 | 15 | 3.779 | 0.000 | 13 | 14 | 0.643 | 0.310 |
| r1r2 | ideal | ml_lr_quantum | 1.000 | all | 3.969 | 11 | 2.771 | 0.000 | 15 | 16 | 0.738 | 0.357 |
| r1r2 | ideal | ml_lr_quantum | 1.000 | 0.333|uniform|q1 | 3.969 | 11 | 2.771 | 0.000 | 15 | 16 | 0.738 | 0.357 |
| r1r2 | ideal | ml_nb_ctrl_full | -1.000 | all | 3.969 | 19 | 4.787 | 0.250 | 13 | 10 | 0.548 | 0.310 |
| r1r2 | ideal | ml_nb_ctrl_full | -1.000 | 0.333|uniform|q1 | 3.969 | 19 | 4.787 | 0.250 | 13 | 10 | 0.548 | 0.310 |
| r1r2 | ideal | ml_nb_endpoint | -1.000 | all | 3.969 | 21 | 5.291 | 0.250 | 12 | 8 | 0.488 | 0.293 |
| r1r2 | ideal | ml_nb_endpoint | -1.000 | 0.333|uniform|q1 | 3.969 | 21 | 5.291 | 0.250 | 12 | 8 | 0.488 | 0.293 |
| r1r2 | ideal | ml_nb_joint | 0.050 | all | 3.969 | 21 | 5.291 | 0.250 | 19 | 13 | 0.604 | 0.358 |
| r1r2 | ideal | ml_nb_joint | 0.050 | 0.333|uniform|q1 | 3.969 | 21 | 5.291 | 0.250 | 19 | 13 | 0.604 | 0.358 |
| r1r2 | ideal | ml_nb_joint | 0.200 | all | 3.969 | 21 | 5.291 | 0.250 | 25 | 21 | 0.687 | 0.373 |
| r1r2 | ideal | ml_nb_joint | 0.200 | 0.333|uniform|q1 | 3.969 | 21 | 5.291 | 0.250 | 25 | 21 | 0.687 | 0.373 |
| r1r2 | ideal | ml_nb_joint | 1.000 | all | 3.969 | 31 | 7.810 | 0.500 | 28 | 25 | 0.631 | 0.333 |
| r1r2 | ideal | ml_nb_joint | 1.000 | 0.333|uniform|q1 | 3.969 | 31 | 7.810 | 0.500 | 28 | 25 | 0.631 | 0.333 |
| r1r2 | ideal | ml_nb_joint_full | 0.050 | all | 3.969 | 18 | 4.535 | 0.250 | 20 | 15 | 0.660 | 0.377 |
| r1r2 | ideal | ml_nb_joint_full | 0.050 | 0.333|uniform|q1 | 3.969 | 18 | 4.535 | 0.250 | 20 | 15 | 0.660 | 0.377 |
| r1r2 | ideal | ml_nb_joint_full | 0.200 | all | 3.969 | 16 | 4.031 | 0.250 | 25 | 21 | 0.742 | 0.403 |
| r1r2 | ideal | ml_nb_joint_full | 0.200 | 0.333|uniform|q1 | 3.969 | 16 | 4.031 | 0.250 | 25 | 21 | 0.742 | 0.403 |
| r1r2 | ideal | ml_nb_joint_full | 1.000 | all | 3.969 | 33 | 8.314 | 0.500 | 29 | 29 | 0.637 | 0.319 |
| r1r2 | ideal | ml_nb_joint_full | 1.000 | 0.333|uniform|q1 | 3.969 | 33 | 8.314 | 0.500 | 29 | 29 | 0.637 | 0.319 |
| r1r2 | ideal | ml_nb_quantum | 0.050 | all | 3.969 | 3 | 0.756 | 0.000 | 7 | 5 | 0.800 | 0.467 |
| r1r2 | ideal | ml_nb_quantum | 0.050 | 0.333|uniform|q1 | 3.969 | 3 | 0.756 | 0.000 | 7 | 5 | 0.800 | 0.467 |
| r1r2 | ideal | ml_nb_quantum | 0.200 | all | 3.969 | 5 | 1.260 | 0.000 | 13 | 14 | 0.844 | 0.406 |
| r1r2 | ideal | ml_nb_quantum | 0.200 | 0.333|uniform|q1 | 3.969 | 5 | 1.260 | 0.000 | 13 | 14 | 0.844 | 0.406 |
| r1r2 | ideal | ml_nb_quantum | 1.000 | all | 3.969 | 13 | 3.275 | 0.000 | 16 | 16 | 0.711 | 0.356 |
| r1r2 | ideal | ml_nb_quantum | 1.000 | 0.333|uniform|q1 | 3.969 | 13 | 3.275 | 0.000 | 16 | 16 | 0.711 | 0.356 |
| r1r2 | ideal | ml_tree_ctrl_full | -1.000 | all | 3.969 | 20 | 5.039 | 0.500 | 17 | 13 | 0.600 | 0.340 |
| r1r2 | ideal | ml_tree_ctrl_full | -1.000 | 0.333|uniform|q1 | 3.969 | 20 | 5.039 | 0.500 | 17 | 13 | 0.600 | 0.340 |
| r1r2 | ideal | ml_tree_endpoint | -1.000 | all | 3.969 | 8 | 2.016 | 0.250 | 14 | 5 | 0.704 | 0.519 |
| r1r2 | ideal | ml_tree_endpoint | -1.000 | 0.333|uniform|q1 | 3.969 | 8 | 2.016 | 0.250 | 14 | 5 | 0.704 | 0.519 |
| r1r2 | ideal | ml_tree_joint | 0.050 | all | 3.969 | 20 | 5.039 | 0.500 | 16 | 13 | 0.592 | 0.327 |
| r1r2 | ideal | ml_tree_joint | 0.050 | 0.333|uniform|q1 | 3.969 | 20 | 5.039 | 0.500 | 16 | 13 | 0.592 | 0.327 |
| r1r2 | ideal | ml_tree_joint | 0.200 | all | 3.969 | 9 | 2.267 | 0.250 | 18 | 12 | 0.769 | 0.462 |
| r1r2 | ideal | ml_tree_joint | 0.200 | 0.333|uniform|q1 | 3.969 | 9 | 2.267 | 0.250 | 18 | 12 | 0.769 | 0.462 |
| r1r2 | ideal | ml_tree_joint | 1.000 | all | 3.969 | 11 | 2.771 | 0.250 | 27 | 23 | 0.820 | 0.443 |
| r1r2 | ideal | ml_tree_joint | 1.000 | 0.333|uniform|q1 | 3.969 | 11 | 2.771 | 0.250 | 27 | 23 | 0.820 | 0.443 |
| r1r2 | ideal | ml_tree_joint_full | 0.050 | all | 3.969 | 20 | 5.039 | 0.500 | 16 | 12 | 0.583 | 0.333 |
| r1r2 | ideal | ml_tree_joint_full | 0.050 | 0.333|uniform|q1 | 3.969 | 20 | 5.039 | 0.500 | 16 | 12 | 0.583 | 0.333 |
| r1r2 | ideal | ml_tree_joint_full | 0.200 | all | 3.969 | 20 | 5.039 | 0.500 | 21 | 13 | 0.630 | 0.389 |
| r1r2 | ideal | ml_tree_joint_full | 0.200 | 0.333|uniform|q1 | 3.969 | 20 | 5.039 | 0.500 | 21 | 13 | 0.630 | 0.389 |
| r1r2 | ideal | ml_tree_joint_full | 1.000 | all | 3.969 | 23 | 5.795 | 0.500 | 28 | 27 | 0.705 | 0.359 |
| r1r2 | ideal | ml_tree_joint_full | 1.000 | 0.333|uniform|q1 | 3.969 | 23 | 5.795 | 0.500 | 28 | 27 | 0.705 | 0.359 |
| r1r2 | ideal | ml_tree_quantum | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | ml_tree_quantum | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | ml_tree_quantum | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_tree_quantum | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | ml_tree_quantum | 1.000 | all | 3.969 | 1 | 0.252 | 0.000 | 23 | 18 | 0.976 | 0.548 |
| r1r2 | ideal | ml_tree_quantum | 1.000 | 0.333|uniform|q1 | 3.969 | 1 | 0.252 | 0.000 | 23 | 18 | 0.976 | 0.548 |
| r1r2 | ideal | parity_cusum_src | 0.000 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | parity_cusum_src | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | parity_cusum_src | 1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 0.000 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | qst_agg | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | qst_agg | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 11 | 11 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 11 | 11 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 1.000 | all | 3.969 | 5 | 1.260 | 0.250 | 16 | 16 | 0.865 | 0.432 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 3.969 | 5 | 1.260 | 0.250 | 16 | 16 | 0.865 | 0.432 |
| r1r2 | ideal | route_anom | 0.000 | all | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | route_anom | 0.050 | all | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 7 | 5 | 1.000 | 0.583 |
| r1r2 | ideal | route_anom | 0.200 | all | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 13 | 14 | 1.000 | 0.481 |
| r1r2 | ideal | route_anom | 1.000 | all | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 3.969 | 0 | 0.000 | 0.000 | 16 | 16 | 1.000 | 0.500 |
