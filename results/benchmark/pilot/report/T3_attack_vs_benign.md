# Alarms in attack vs magnitude-matched benign episodes



| exp | profile | method | budget | exposure | n_attack | alarm_rate_attack | selective_alarm_attack | selective_acc120_attack | n_benign | alarm_rate_benign | selective_alarm_benign | selective_acc120_benign |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.000 |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.000 |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 4 | 1.000 | 0.000 | 0.000 | 4 | 1.000 | 0.000 | 0.000 |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.500 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.500 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.500 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.500 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 4 | 1.000 | 0.500 | 0.750 | 4 | 1.000 | 0.000 | 0.250 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 4 | 1.000 | 0.500 | 0.750 | 4 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 1.000 | 4 | 0.250 | 1.000 | 1.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 4 | 0.750 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 4 | 0.750 | 0.000 | 0.000 | 4 | 0.750 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | 4 | 0.500 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | 4 | 0.250 | 1.000 | 1.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 4 | 0.750 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.000 | 0.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 0.500 | 1.000 | 4 | 0.500 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 4 | 0.750 | 1.000 | 1.000 | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 4 | 0.750 | 1.000 | 1.000 | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 4 | 0.500 | 1.000 | 1.000 | 4 | 0.500 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | 4 | 0.250 | 0.000 | 0.000 | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 4 | 0.250 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | 4 | 0.500 |  |  | 4 | 0.250 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | 4 | 0.000 |  |  | 4 | 0.000 |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.000 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 1.000 | 1.000 | 8 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.500 | 0.500 | 8 | 0.500 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.500 | 0.500 | 8 | 0.500 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 8 | 0.500 | 0.500 | 0.500 | 8 | 0.500 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 8 | 1.000 | 0.375 | 0.250 | 8 | 1.000 | 0.125 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 8 | 1.000 | 0.625 | 0.500 | 8 | 1.000 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 8 | 0.500 | 1.000 | 1.000 | 8 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 8 | 0.500 | 1.000 | 1.000 | 8 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 8 | 1.000 | 0.750 | 0.500 | 8 | 1.000 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 8 | 1.000 | 0.500 | 1.000 | 8 | 1.000 | 0.375 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 8 | 0.500 | 0.250 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.500 | 8 | 0.500 | 0.250 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 8 | 0.625 | 0.000 | 0.000 | 8 | 0.625 | 0.000 | 0.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.000 | 8 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.000 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.000 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.000 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.500 | 1.000 | 8 | 0.750 | 0.833 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 8 | 0.875 | 0.000 | 0.143 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | 8 | 0.875 | 0.000 | 0.143 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | 8 | 0.875 | 0.000 | 0.143 | 8 | 0.750 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | 8 | 0.750 | 0.000 | 0.333 | 8 | 0.750 | 0.167 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.500 | 0.500 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 8 | 0.750 | 0.500 | 1.000 | 8 | 0.750 | 0.833 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 8 | 0.750 | 0.500 | 1.000 | 8 | 0.750 | 0.833 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 8 | 0.500 | 0.500 | 1.000 | 8 | 0.500 | 0.250 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 8 | 0.500 | 0.750 | 1.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.250 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | 8 | 0.375 | 0.000 | 0.000 | 8 | 0.500 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | 8 | 0.250 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | 8 | 0.000 |  |  | 8 | 0.125 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.000 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | 8 | 0.125 | 0.000 | 0.000 | 8 | 0.125 | 0.000 | 0.000 |
