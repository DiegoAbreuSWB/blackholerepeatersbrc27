# Alarms in attack vs magnitude-matched benign episodes



| exp | profile | method | budget | exposure | n_attack | alarm_rate_attack | selective_alarm_attack | selective_acc120_attack | n_benign | alarm_rate_benign | selective_alarm_benign | selective_acc120_benign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 20 | 0.250 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 24 | 0.458 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.167 | 0.000 | 0.000 |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.458 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.042 | 0.000 | 0.000 | 24 | 0.000 |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.000 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.042 | 0.000 | 0.000 | 24 | 0.000 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.125 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 20 | 0.200 | 1.000 | 0.500 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.429 | 0.429 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.750 | 0.750 | 24 | 0.458 | 0.182 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 24 | 0.208 | 0.400 | 0.600 | 24 | 0.167 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | 24 | 0.208 | 0.400 | 0.600 | 24 | 0.167 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | 24 | 0.208 | 0.400 | 0.600 | 24 | 0.167 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | 24 | 0.208 | 0.400 | 0.600 | 24 | 0.208 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.250 | 0.167 | 0.167 | 24 | 0.208 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | 24 | 0.375 | 0.333 | 0.556 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 20 | 0.200 | 1.000 | 0.500 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.429 | 0.429 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.750 | 0.750 | 24 | 0.458 | 0.182 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 20 | 0.200 | 1.000 | 0.500 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.429 | 0.429 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.750 | 0.750 | 24 | 0.458 | 0.182 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 1.000 | 0.500 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.429 | 0.429 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 24 | 0.583 | 0.643 | 0.714 | 24 | 0.542 | 0.154 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 20 | 0.300 | 1.000 | 0.500 | 22 | 0.227 | 0.200 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.458 | 0.455 | 0.455 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 24 | 0.750 | 0.722 | 0.667 | 24 | 0.708 | 0.118 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.091 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 20 | 0.350 | 0.143 | 0.714 | 22 | 0.364 | 0.000 | 0.250 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.167 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.000 | 0.250 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.182 | 0.000 | 0.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.333 | 0.000 | 0.000 | 24 | 0.375 | 0.000 | 0.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 24 | 0.625 | 0.000 | 0.000 | 24 | 0.625 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.750 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 20 | 0.250 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.458 | 0.000 | 0.000 | 24 | 0.375 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.708 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 20 | 0.400 | 0.000 | 0.000 | 22 | 0.318 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.833 | 0.000 | 0.000 | 24 | 0.583 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 24 | 1.000 | 0.000 | 0.000 | 24 | 1.000 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.458 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.875 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.667 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.708 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 20 | 0.500 | 0.000 | 0.000 | 22 | 0.409 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.833 | 0.000 | 0.000 | 24 | 0.875 | 0.000 | 0.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 24 | 1.000 | 0.000 | 0.000 | 24 | 1.000 | 0.000 | 0.000 |
| main | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 24 | 0.583 | 0.000 | 0.000 | 24 | 0.583 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.833 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 20 | 0.250 | 0.000 | 0.000 | 22 | 0.136 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.750 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.833 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 20 | 0.450 | 0.000 | 0.000 | 22 | 0.318 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.958 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.792 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.136 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.708 | 0.000 | 0.000 | 24 | 0.375 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.833 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 20 | 0.500 | 0.000 | 0.000 | 22 | 0.364 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.750 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 24 | 0.958 | 0.000 | 0.000 | 24 | 0.958 | 0.000 | 0.000 |
| main | ideal | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 20 | 0.050 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 20 | 0.450 | 0.000 | 0.000 | 22 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.625 | 0.000 | 0.000 | 24 | 0.625 | 0.000 | 0.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 24 | 0.750 | 0.000 | 0.000 | 24 | 0.667 | 0.000 | 0.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.125 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.875 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.917 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 20 | 0.450 | 0.000 | 0.000 | 22 | 0.318 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 24 | 1.000 | 0.000 | 0.000 | 24 | 0.958 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 20 | 0.250 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.917 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.136 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.750 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 24 | 0.917 | 0.000 | 0.000 | 24 | 0.917 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 20 | 0.450 | 0.000 | 0.000 | 22 | 0.364 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.792 | 0.000 | 0.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 24 | 1.000 | 0.000 | 0.000 | 24 | 1.000 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.364 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 24 | 0.583 | 0.000 | 0.000 | 24 | 0.583 | 0.000 | 0.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.458 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q0.5 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 24 | 0.583 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 24 | 0.667 | 0.000 | 0.000 | 24 | 0.667 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 20 | 0.250 | 0.000 | 0.000 | 22 | 0.136 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.375 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 24 | 0.833 | 0.000 | 0.000 | 24 | 0.667 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.083 | 0.000 | 0.000 | 24 | 0.083 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.542 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 24 | 0.708 | 0.000 | 0.000 | 24 | 0.667 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 20 | 0.450 | 0.000 | 0.000 | 22 | 0.136 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.792 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 24 | 0.875 | 0.000 | 0.000 | 24 | 0.833 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.318 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.375 | 0.000 | 0.000 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.364 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.542 | 0.000 | 0.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 24 | 0.833 | 0.000 | 0.000 | 24 | 0.833 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 20 | 0.300 | 0.000 | 0.000 | 22 | 0.318 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 20 | 0.050 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.125 | 0.000 | 0.000 | 24 | 0.250 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 20 | 0.150 | 0.000 | 0.000 | 22 | 0.045 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.208 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | 24 | 0.333 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.227 | 0.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.375 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 20 | 0.000 |  |  | 22 | 0.000 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | 24 | 0.000 |  |  | 24 | 0.000 |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 20 | 0.100 | 0.000 | 0.000 | 22 | 0.000 |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | 24 | 0.167 | 0.000 | 0.000 | 24 | 0.292 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | 24 | 0.292 | 0.000 | 0.000 | 24 | 0.417 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 20 | 0.200 | 0.000 | 0.000 | 22 | 0.091 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.333 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | 24 | 0.417 | 0.000 | 0.000 | 24 | 0.458 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 20 | 0.350 | 0.000 | 0.000 | 22 | 0.364 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | 24 | 0.500 | 0.000 | 0.000 | 24 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.625 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | 6 | 0.667 | 0.000 | 0.000 | 7 | 0.429 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.625 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.625 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|via_attacker|q1 | 8 | 0.375 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 6 | 0.833 | 0.800 | 0.400 | 7 | 0.714 | 0.600 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.500 | 1.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 8 | 0.750 | 0.333 | 0.333 | 8 | 0.625 | 0.400 | 0.200 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | 8 | 0.750 | 0.333 | 0.333 | 8 | 0.625 | 0.400 | 0.200 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | 8 | 0.750 | 0.333 | 0.333 | 8 | 0.625 | 0.400 | 0.200 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | 8 | 0.750 | 0.333 | 0.333 | 8 | 0.625 | 0.400 | 0.200 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.500 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.250 | 0.250 | 8 | 0.375 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 6 | 0.833 | 0.800 | 0.400 | 7 | 0.714 | 0.600 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.500 | 1.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.286 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.500 | 1.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.500 | 0.667 | 0.667 | 7 | 0.286 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.500 | 1.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.500 | 0.500 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.600 | 0.800 | 8 | 0.500 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.375 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 8 | 0.375 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 8 | 0.375 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.625 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.167 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|via_attacker|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 7 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.429 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | 10 | 0.200 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.429 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|via_attacker|q1 | 16 | 0.250 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 16 | 0.250 | 0.000 | 0.000 | 16 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.600 | 1.000 | 14 | 0.429 | 0.167 | 0.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.125 | 0.875 | 16 | 0.500 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 10 | 0.300 | 1.000 | 0.667 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.200 | 0.400 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | 10 | 0.300 | 1.000 | 0.667 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.200 | 0.400 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | 10 | 0.300 | 1.000 | 0.667 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.200 | 0.400 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | 10 | 0.300 | 1.000 | 0.333 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.200 | 0.400 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | 10 | 0.300 | 1.000 | 0.333 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.200 | 0.400 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.600 | 1.000 | 14 | 0.429 | 0.167 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.125 | 0.875 | 16 | 0.500 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 10 | 0.500 | 0.600 | 1.000 | 14 | 0.429 | 0.167 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.250 | 0.875 | 16 | 0.500 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 10 | 0.600 | 0.500 | 0.833 | 14 | 0.286 | 0.250 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 16 | 0.625 | 0.400 | 0.700 | 16 | 0.500 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.600 | 0.800 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.625 | 0.875 | 16 | 0.562 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 16 | 0.125 | 0.000 | 0.000 | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.375 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 10 | 0.300 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 10 | 0.200 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 16 | 0.688 | 0.000 | 0.000 | 16 | 0.438 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 10 | 0.200 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 10 | 0.200 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 10 | 0.300 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 16 | 0.375 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 10 | 0.300 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.375 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 10 | 0.300 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 10 | 0.300 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 16 | 0.500 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.214 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 16 | 0.562 | 0.000 | 0.000 | 16 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 16 | 0.062 | 0.000 | 0.000 | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 16 | 0.062 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 16 | 0.250 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.286 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 16 | 0.625 | 0.000 | 0.000 | 16 | 0.625 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 10 | 0.400 | 0.000 | 0.000 | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 10 | 0.500 | 0.000 | 0.000 | 14 | 0.286 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 16 | 0.438 | 0.000 | 0.000 | 16 | 0.312 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 16 | 0.312 | 0.000 | 0.000 | 16 | 0.125 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 16 | 0.125 | 0.000 | 0.000 | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 16 | 0.062 | 0.000 | 0.000 | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 16 | 0.188 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|via_attacker|q1 | 16 | 0.062 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | 10 | 0.100 | 0.000 | 0.000 | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|via_attacker|q1 | 16 | 0.188 | 0.000 | 0.000 | 16 | 0.062 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.143 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.188 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.071 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | 10 | 0.000 |  |  | 14 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | 16 | 0.000 |  |  | 16 | 0.062 | 0.000 | 0.000 |
| ood | ideal | const | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | const | -1.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 1.000 | 1.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.667 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 1.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 1.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 1.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | 6 | 0.167 | 1.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.500 | 0.250 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 6 | 0.167 | 1.000 | 1.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.667 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 1.000 | 1.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.667 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 1.000 | 1.000 | 6 | 0.000 |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.500 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 1.000 | 1.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.167 | 0.500 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 1.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.500 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.333 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | 6 | 0.833 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | 6 | 0.833 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | 6 | 0.833 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | 6 | 0.833 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 1.000 | 0.000 | 0.000 |
| ood | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | 6 | 1.000 | 0.000 | 0.000 | 6 | 0.833 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 6 | 0.667 | 0.000 | 0.000 | 6 | 0.667 | 0.000 | 0.000 |
| ood | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 6 | 0.000 |  |  | 6 | 0.000 |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 6 | 0.167 | 0.000 | 0.000 | 6 | 0.167 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 6 | 0.333 | 0.000 | 0.000 | 6 | 0.333 | 0.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | 6 | 0.500 | 0.000 | 0.000 | 6 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 32 | 0.531 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 32 | 0.438 | 0.000 | 0.000 | 32 | 0.344 | 0.000 | 0.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 32 | 0.438 | 0.000 | 0.000 | 32 | 0.375 | 0.000 | 0.000 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 32 | 0.312 | 0.000 | 0.000 | 32 | 0.062 | 0.000 | 0.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.375 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 32 | 0.625 | 0.650 | 0.600 | 32 | 0.594 | 0.105 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 32 | 0.625 | 0.400 | 0.200 | 32 | 0.406 | 0.154 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 32 | 0.625 | 0.400 | 0.200 | 32 | 0.406 | 0.154 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 32 | 0.625 | 0.400 | 0.200 | 32 | 0.406 | 0.154 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 32 | 0.656 | 0.429 | 0.190 | 32 | 0.438 | 0.214 | 0.071 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 32 | 0.781 | 0.320 | 0.320 | 32 | 0.531 | 0.059 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 32 | 0.625 | 0.650 | 0.600 | 32 | 0.594 | 0.105 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 32 | 0.625 | 0.650 | 0.600 | 32 | 0.594 | 0.105 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 32 | 0.688 | 0.591 | 0.545 | 32 | 0.625 | 0.100 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 32 | 0.875 | 0.607 | 0.643 | 32 | 0.812 | 0.154 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.250 | 32 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_ctrl_full | -1.000 | 0.333|uniform|q1 | 32 | 0.469 | 0.000 | 0.000 | 32 | 0.281 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_endpoint | -1.000 | 0.333|uniform|q1 | 32 | 0.438 | 0.000 | 0.000 | 32 | 0.312 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint | 0.050 | 0.333|uniform|q1 | 32 | 0.562 | 0.000 | 0.000 | 32 | 0.375 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint | 0.200 | 0.333|uniform|q1 | 32 | 0.344 | 0.000 | 0.000 | 32 | 0.125 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint | 1.000 | 0.333|uniform|q1 | 32 | 0.969 | 0.000 | 0.000 | 32 | 0.812 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint_full | 0.050 | 0.333|uniform|q1 | 32 | 0.594 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint_full | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.125 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_joint_full | 1.000 | 0.333|uniform|q1 | 32 | 0.938 | 0.000 | 0.000 | 32 | 0.750 | 0.000 | 0.000 |
| r1r2 | ideal | ml_knn_quantum | 0.050 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.200 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | ml_knn_quantum | 1.000 | 0.333|uniform|q1 | 32 | 0.688 | 0.000 | 0.000 | 32 | 0.562 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_ctrl_full | -1.000 | 0.333|uniform|q1 | 32 | 0.688 | 0.000 | 0.000 | 32 | 0.406 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_endpoint | -1.000 | 0.333|uniform|q1 | 32 | 0.438 | 0.000 | 0.000 | 32 | 0.312 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint | 0.050 | 0.333|uniform|q1 | 32 | 0.531 | 0.000 | 0.000 | 32 | 0.219 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint | 0.200 | 0.333|uniform|q1 | 32 | 0.719 | 0.000 | 0.000 | 32 | 0.625 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint | 1.000 | 0.333|uniform|q1 | 32 | 0.844 | 0.000 | 0.000 | 32 | 0.656 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint_full | 0.050 | 0.333|uniform|q1 | 32 | 0.594 | 0.000 | 0.000 | 32 | 0.188 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint_full | 0.200 | 0.333|uniform|q1 | 32 | 0.750 | 0.000 | 0.000 | 32 | 0.531 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_joint_full | 1.000 | 0.333|uniform|q1 | 32 | 0.750 | 0.000 | 0.000 | 32 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_meta | -1.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | ml_lr_quantum | 0.050 | 0.333|uniform|q1 | 32 | 0.156 | 0.000 | 0.000 | 32 | 0.125 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_quantum | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | ml_lr_quantum | 1.000 | 0.333|uniform|q1 | 32 | 0.469 | 0.000 | 0.000 | 32 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_ctrl_full | -1.000 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.312 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_endpoint | -1.000 | 0.333|uniform|q1 | 32 | 0.375 | 0.000 | 0.000 | 32 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint | 0.050 | 0.333|uniform|q1 | 32 | 0.594 | 0.000 | 0.000 | 32 | 0.406 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint | 0.200 | 0.333|uniform|q1 | 32 | 0.781 | 0.000 | 0.000 | 32 | 0.656 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint | 1.000 | 0.333|uniform|q1 | 32 | 0.875 | 0.000 | 0.000 | 32 | 0.781 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint_full | 0.050 | 0.333|uniform|q1 | 32 | 0.625 | 0.000 | 0.000 | 32 | 0.469 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint_full | 0.200 | 0.333|uniform|q1 | 32 | 0.781 | 0.000 | 0.000 | 32 | 0.656 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_joint_full | 1.000 | 0.333|uniform|q1 | 32 | 0.906 | 0.000 | 0.000 | 32 | 0.906 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_quantum | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_quantum | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | ml_nb_quantum | 1.000 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_ctrl_full | -1.000 | 0.333|uniform|q1 | 32 | 0.531 | 0.000 | 0.000 | 32 | 0.406 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_endpoint | -1.000 | 0.333|uniform|q1 | 32 | 0.438 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint | 0.050 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.406 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint | 0.200 | 0.333|uniform|q1 | 32 | 0.562 | 0.000 | 0.000 | 32 | 0.375 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint | 1.000 | 0.333|uniform|q1 | 32 | 0.844 | 0.000 | 0.000 | 32 | 0.719 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.050 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.375 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.200 | 0.333|uniform|q1 | 32 | 0.656 | 0.000 | 0.000 | 32 | 0.406 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_joint_full | 1.000 | 0.333|uniform|q1 | 32 | 0.875 | 0.000 | 0.000 | 32 | 0.844 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_quantum | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | ml_tree_quantum | 0.200 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | ml_tree_quantum | 1.000 | 0.333|uniform|q1 | 32 | 0.719 | 0.000 | 0.000 | 32 | 0.562 | 0.000 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 32 | 0.344 | 0.000 | 0.000 | 32 | 0.344 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 32 | 0.000 |  |  | 32 | 0.000 |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 32 | 0.219 | 0.000 | 0.000 | 32 | 0.156 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 32 | 0.406 | 0.000 | 0.000 | 32 | 0.438 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 32 | 0.500 | 0.000 | 0.000 | 32 | 0.500 | 0.000 | 0.000 |
