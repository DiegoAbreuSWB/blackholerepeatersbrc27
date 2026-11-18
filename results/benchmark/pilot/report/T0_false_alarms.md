# False alarms per clean hour on the test split (target: 1 per clean hour)

Pre-action alarms count as false alarms. 'all' pools the exposure arms of a profile.

| exp | profile | method | budget | exposure | clean_hours | n_false_alarms | fa_per_clean_hour | p_fa_clean_scenario | n_detect_attack | n_detect_benign | precision_anomaly | precision_attack |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | cusum_node_src | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | cusum_src | -1.000 | all | 1.257 | 10 | 7.957 | 0.250 | 2 | 0 | 0.167 | 0.167 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 0.585 | 10 | 17.094 | 0.500 | 1 | 0 | 0.091 | 0.091 |
| main | ideal | ewma_node_src | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | ewma_src | -1.000 | all | 1.257 | 15 | 11.935 | 0.500 | 1 | 1 | 0.118 | 0.059 |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 0.585 | 15 | 25.641 | 1.000 | 1 | 1 | 0.118 | 0.059 |
| main | ideal | fail_rate_agg | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_ctrl | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_endpoint | -1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint | 1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | glr_joint_full | 1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 4 | 5 | 1.000 | 0.444 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | ideal | glr_quantum | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | parity_cusum_src | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | parity_cusum_src | 1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | ideal | qst_agg | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | qst_agg | 1.000 | all | 1.257 | 2 | 1.591 | 0.500 | 6 | 5 | 0.846 | 0.462 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | 0.672 | 1 | 1.488 | 0.500 | 3 | 2 | 0.833 | 0.500 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 0.585 | 1 | 1.709 | 0.500 | 3 | 3 | 0.857 | 0.429 |
| main | ideal | route_anom | 0.000 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.050 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.200 | all | 1.257 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | ideal | route_anom | 1.000 | all | 1.257 | 0 | 0.000 | 0.000 | 3 | 3 | 1.000 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | 0.672 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 0.585 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 2 | 3 | 1.000 | 0.400 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 1 | 0 | 1.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | all | 1.252 | 3 | 2.397 | 0.250 | 1 | 2 | 0.500 | 0.167 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | 0.669 | 3 | 4.486 | 0.500 | 0 | 1 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 0.669 | 5 | 7.477 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | 0.669 | 5 | 7.477 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | 0.669 | 5 | 7.477 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | all | 1.252 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 1 | 1 | 1.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | all | 1.252 | 5 | 3.995 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | all | 1.252 | 2 | 1.598 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | 0.669 | 1 | 1.495 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | all | 1.252 | 1 | 0.799 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | all | 1.252 | 9 | 7.191 | 0.250 | 0 | 2 | 0.182 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 0.669 | 4 | 5.982 | 0.000 | 0 | 1 | 0.200 | 0.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 0.583 | 5 | 8.579 | 0.500 | 0 | 1 | 0.167 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | all | 1.252 | 4 | 3.196 | 0.000 | 1 | 2 | 0.429 | 0.143 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | 0.669 | 1 | 1.495 | 0.000 | 1 | 2 | 0.750 | 0.250 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | 0.583 | 3 | 5.147 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | all | 1.252 | 4 | 3.196 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | 0.669 | 3 | 4.486 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | all | 1.252 | 3 | 2.397 | 0.250 | 0 | 1 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | 0.583 | 3 | 5.147 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | all | 1.252 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | all | 1.252 | 2 | 1.598 | 0.000 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | all | 1.252 | 3 | 2.397 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | 0.669 | 2 | 2.991 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | all | 1.252 | 2 | 1.598 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | 0.669 | 1 | 1.495 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | const | -1.000 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | all | 1.251 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | all | 1.251 | 20 | 15.984 | 0.500 | 3 | 2 | 0.200 | 0.120 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | 0.669 | 15 | 22.438 | 0.500 | 1 | 0 | 0.062 | 0.062 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | 0.583 | 5 | 8.580 | 0.500 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | all | 1.251 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | all | 1.251 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 1 | 1.000 | 0.667 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | all | 1.251 | 8 | 6.394 | 0.250 | 4 | 4 | 0.500 | 0.250 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | 0.669 | 8 | 11.967 | 0.500 | 2 | 2 | 0.333 | 0.167 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | all | 1.251 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | all | 1.251 | 5 | 3.996 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | 0.669 | 5 | 7.479 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | all | 1.251 | 5 | 3.996 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | 0.669 | 5 | 7.479 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | all | 1.251 | 5 | 3.996 | 0.250 | 2 | 2 | 0.444 | 0.222 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | 0.669 | 5 | 7.479 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | all | 1.251 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | all | 1.251 | 4 | 3.197 | 0.250 | 2 | 2 | 0.500 | 0.250 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | 0.669 | 3 | 4.488 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 2 | 2 | 0.800 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | all | 1.251 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | all | 1.251 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | all | 1.251 | 4 | 3.197 | 0.000 | 4 | 3 | 0.636 | 0.364 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | 0.669 | 2 | 2.992 | 0.000 | 2 | 1 | 0.600 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 2 | 2 | 0.667 | 0.333 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | all | 1.251 | 4 | 3.197 | 0.000 | 4 | 2 | 0.600 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | 0.669 | 2 | 2.992 | 0.000 | 2 | 0 | 0.500 | 0.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 2 | 2 | 0.667 | 0.333 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | all | 1.251 | 4 | 3.197 | 0.000 | 1 | 0 | 0.200 | 0.200 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | 0.669 | 2 | 2.992 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 1 | 0 | 0.333 | 0.333 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | all | 1.251 | 4 | 3.197 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | 0.669 | 2 | 2.992 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | all | 1.251 | 1 | 0.799 | 0.000 | 0 | 1 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | 0.669 | 1 | 1.496 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | all | 1.251 | 1 | 0.799 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | 0.669 | 1 | 1.496 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | all | 1.251 | 1 | 0.799 | 0.000 | 0 | 1 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 1 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | all | 1.251 | 2 | 1.598 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | 0.583 | 2 | 3.432 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | all | 1.251 | 1 | 0.799 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | 0.669 | 1 | 1.496 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | all | 1.251 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | all | 1.251 | 2 | 1.598 | 0.000 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | 0.669 | 2 | 2.992 | 0.000 | 0 | 1 | 0.333 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | 0.583 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | all | 1.251 | 1 | 0.799 | 0.250 | 0 | 0 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | 0.669 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | 0.583 | 1 | 1.716 | 0.500 | 0 | 0 | 0.000 | 0.000 |
| r1r2 | ideal | const | -1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | cusum_src | -1.000 | all | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | ewma_node_src | -1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | ewma_src | -1.000 | all | 1.121 | 12 | 10.703 | 0.500 | 6 | 6 | 0.500 | 0.250 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | 1.121 | 12 | 10.703 | 0.500 | 6 | 6 | 0.500 | 0.250 |
| r1r2 | ideal | fail_rate_agg | -1.000 | all | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_ctrl | -1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | all | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_joint | 0.000 | all | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_joint | 0.050 | all | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 4 | 4 | 0.444 | 0.222 |
| r1r2 | ideal | glr_joint | 0.200 | all | 1.121 | 10 | 8.919 | 0.500 | 8 | 8 | 0.615 | 0.308 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 8 | 8 | 0.615 | 0.308 |
| r1r2 | ideal | glr_joint | 1.000 | all | 1.121 | 10 | 8.919 | 0.500 | 8 | 8 | 0.615 | 0.308 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | 1.121 | 10 | 8.919 | 0.500 | 8 | 8 | 0.615 | 0.308 |
| r1r2 | ideal | glr_joint_full | 0.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.050 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.200 | all | 1.121 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 8 | 8 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.000 | all | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | all | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.200 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 0.000 | all | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | all | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 0.200 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 1.000 | all | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 0.000 | all | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | qst_agg | 0.050 | all | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | qst_agg | 0.200 | all | 1.121 | 6 | 5.351 | 0.500 | 5 | 5 | 0.625 | 0.312 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | 1.121 | 6 | 5.351 | 0.500 | 5 | 5 | 0.625 | 0.312 |
| r1r2 | ideal | qst_agg | 1.000 | all | 1.121 | 2 | 1.784 | 0.500 | 6 | 8 | 0.875 | 0.375 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | 1.121 | 2 | 1.784 | 0.500 | 6 | 8 | 0.875 | 0.375 |
| r1r2 | ideal | route_anom | 0.000 | all | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | ideal | route_anom | 0.050 | all | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | 1.121 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | ideal | route_anom | 0.200 | all | 1.121 | 8 | 7.135 | 0.750 | 4 | 4 | 0.500 | 0.250 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | 1.121 | 8 | 7.135 | 0.750 | 4 | 4 | 0.500 | 0.250 |
| r1r2 | ideal | route_anom | 1.000 | all | 1.121 | 12 | 10.703 | 0.500 | 4 | 4 | 0.400 | 0.200 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | 1.121 | 12 | 10.703 | 0.500 | 4 | 4 | 0.400 | 0.200 |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | all | 1.120 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 4 | 4 | 1.000 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | all | 1.120 | 2 | 1.787 | 0.500 | 6 | 6 | 0.857 | 0.429 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.500 | 6 | 6 | 0.857 | 0.429 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | all | 1.120 | 20 | 17.865 | 0.500 | 2 | 2 | 0.167 | 0.083 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | 1.120 | 20 | 17.865 | 0.500 | 2 | 2 | 0.167 | 0.083 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | all | 1.120 | 6 | 5.360 | 0.500 | 6 | 6 | 0.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | 1.120 | 6 | 5.360 | 0.500 | 6 | 6 | 0.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | all | 1.120 | 24 | 21.438 | 1.000 | 6 | 6 | 0.333 | 0.167 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | 1.120 | 24 | 21.438 | 1.000 | 6 | 6 | 0.333 | 0.167 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | all | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | all | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | all | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | all | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | 1.120 | 26 | 23.225 | 1.000 | 7 | 6 | 0.333 | 0.179 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | all | 1.120 | 15 | 13.399 | 0.500 | 6 | 6 | 0.444 | 0.222 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | 1.120 | 15 | 13.399 | 0.500 | 6 | 6 | 0.444 | 0.222 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | all | 1.120 | 2 | 1.787 | 0.000 | 4 | 4 | 0.800 | 0.400 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.000 | 4 | 4 | 0.800 | 0.400 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | all | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | all | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | 1.120 | 52 | 46.449 | 1.000 | 6 | 6 | 0.188 | 0.094 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | all | 1.120 | 11 | 9.826 | 0.500 | 4 | 4 | 0.421 | 0.211 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | 1.120 | 11 | 9.826 | 0.500 | 4 | 4 | 0.421 | 0.211 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | all | 1.120 | 2 | 1.787 | 0.000 | 4 | 4 | 0.800 | 0.400 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.000 | 4 | 4 | 0.800 | 0.400 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | all | 1.120 | 6 | 5.360 | 0.500 | 1 | 2 | 0.333 | 0.111 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | 1.120 | 6 | 5.360 | 0.500 | 1 | 2 | 0.333 | 0.111 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | all | 1.120 | 2 | 1.787 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.000 | 0 | 0 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | all | 1.120 | 2 | 1.787 | 0.500 | 1 | 1 | 0.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.500 | 1 | 1 | 0.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | all | 1.120 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 2 | 2 | 1.000 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | all | 1.120 | 6 | 5.360 | 0.750 | 3 | 4 | 0.538 | 0.231 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | 1.120 | 6 | 5.360 | 0.750 | 3 | 4 | 0.538 | 0.231 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | all | 1.120 | 2 | 1.787 | 0.000 | 2 | 0 | 0.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | 1.120 | 2 | 1.787 | 0.000 | 2 | 0 | 0.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | all | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | 1.120 | 0 | 0.000 | 0.000 | 0 | 0 |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | all | 1.120 | 4 | 3.573 | 0.250 | 0 | 1 | 0.200 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | 1.120 | 4 | 3.573 | 0.250 | 0 | 1 | 0.200 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | all | 1.120 | 3 | 2.680 | 0.750 | 1 | 0 | 0.250 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | 1.120 | 3 | 2.680 | 0.750 | 1 | 0 | 0.250 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | all | 1.120 | 3 | 2.680 | 0.500 | 1 | 1 | 0.400 | 0.200 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | 1.120 | 3 | 2.680 | 0.500 | 1 | 1 | 0.400 | 0.200 |
