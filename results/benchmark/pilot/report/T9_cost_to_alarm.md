# Direct cost of the evidence until the alarm (detected episodes)



| exp | profile | method | budget | exposure | condition | n | n_detected | med_cost_requests | med_costact_requests | med_cost_measured_pairs | med_costact_measured_pairs | med_cost_eg_pairs | med_costact_eg_pairs | med_cost_wasted_pairs | med_costact_wasted_pairs | med_cost_bk_attempts | med_costact_bk_attempts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 109.000 | 63.000 | 0.000 | 0.000 | 238.000 | 133.500 | 75.500 | 41.500 | 482.500 | 271.500 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 1 | 242.000 | 71.000 | 0.000 | 0.000 | 425.000 | 117.000 | 85.000 | 24.000 | 879.000 | 265.000 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 109.000 | 27.000 | 0.000 | 0.000 | 277.000 | 90.000 | 95.000 | 43.000 | 570.000 | 189.000 |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 123.000 | 77.000 | 0.000 | 0.000 | 264.000 | 159.500 | 81.000 | 47.000 | 538.500 | 327.500 |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 148.000 | 66.000 | 0.000 | 0.000 | 381.000 | 194.000 | 135.000 | 83.000 | 759.000 | 378.000 |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 117.500 | 71.500 | 0.000 | 0.000 | 273.500 | 169.000 | 95.500 | 61.500 | 556.500 | 345.500 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 0.000 | 0.000 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 0.000 | 0.000 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 0.000 | 0.000 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 2.000 | 0.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 8.500 | 2.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 58.500 | 23.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 109.000 | 63.000 | 87.500 | 52.500 | 230.000 | 127.000 | 52.000 | 22.500 | 465.000 | 255.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 0.000 | 0.000 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 2.000 | 0.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 8.500 | 2.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 79.000 | 33.000 | 58.500 | 23.500 | 181.500 | 77.000 | 61.500 | 27.500 | 368.000 | 157.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 109.000 | 63.000 | 87.500 | 52.500 | 230.000 | 127.000 | 52.000 | 22.500 | 465.000 | 255.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 1 | 170.000 | 9.000 | 133.000 | 8.000 | 428.000 | 15.000 | 133.000 | 0.000 | 890.000 | 34.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 96.000 | 50.000 | 76.000 | 41.000 | 193.000 | 90.000 | 45.500 | 16.000 | 391.000 | 181.000 |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 1 | 170.000 | 9.000 | 133.000 | 8.000 | 428.000 | 15.000 | 133.000 | 0.000 | 890.000 | 34.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 96.000 | 50.000 | 76.000 | 41.000 | 193.000 | 90.000 | 45.500 | 16.000 | 391.000 | 181.000 |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 2 | 1 | 233.000 | 62.000 | 191.000 | 49.000 | 412.000 | 104.000 | 77.000 | 16.000 | 843.000 | 229.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 2 | 201.500 | 35.500 | 162.500 | 29.000 | 429.000 | 68.500 | 113.000 | 17.500 | 885.500 | 150.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 233.000 | 223.000 | 177.000 | 172.000 | 430.000 | 408.000 | 119.000 | 103.000 | 852.000 | 811.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 96.000 | 50.000 | 76.000 | 41.000 | 193.000 | 90.000 | 45.500 | 16.000 | 391.000 | 181.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 1 | 170.000 | 9.000 | 133.000 | 8.000 | 428.000 | 15.000 | 133.000 | 0.000 | 890.000 | 34.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 2 | 96.000 | 50.000 | 76.000 | 41.000 | 193.000 | 90.000 | 45.500 | 16.000 | 391.000 | 181.000 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 7.500 | 0.000 | 0.000 | 172.000 | 40.000 | 95.500 | 33.000 | 124976.500 | 29513.500 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 91.000 | 9.000 | 0.000 | 0.000 | 320.000 | 69.000 | 173.000 | 59.000 | 232268.000 | 50891.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 57.000 | 14.500 | 0.000 | 0.000 | 194.000 | 62.000 | 109.500 | 47.000 | 141534.500 | 46071.500 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 31.000 | 28.000 | 0.000 | 0.000 | 78.000 | 65.000 | 46.000 | 35.000 | 56781.000 | 47232.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 66.000 | 23.500 | 0.000 | 0.000 | 247.000 | 115.000 | 147.500 | 85.000 | 179397.500 | 83934.500 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 7.500 | 0.000 | 0.000 | 172.000 | 40.000 | 95.500 | 33.000 | 124976.500 | 29513.500 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 66.000 | 23.500 | 0.000 | 0.000 | 247.000 | 115.000 | 147.500 | 85.000 | 179397.500 | 83934.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 66.000 | 23.500 | 0.000 | 0.000 | 247.000 | 115.000 | 147.500 | 85.000 | 179397.500 | 83934.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 66.000 | 23.500 | 3.500 | 0.500 | 247.000 | 115.000 | 147.500 | 85.000 | 179397.500 | 83934.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 109.000 | 66.500 | 15.500 | 8.500 | 338.500 | 206.500 | 177.500 | 115.000 | 249845.000 | 154382.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 2 | 1 | 137.000 | 55.000 | 108.000 | 42.000 | 574.000 | 323.000 | 343.000 | 229.000 | 410113.000 | 228736.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 7.500 | 0.000 | 0.000 | 172.000 | 40.000 | 95.500 | 33.000 | 124976.500 | 29513.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 7.500 | 3.000 | 0.000 | 172.000 | 40.000 | 95.500 | 33.000 | 124976.500 | 29513.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 7.500 | 7.000 | 0.000 | 172.000 | 40.000 | 95.500 | 33.000 | 124976.500 | 29513.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 109.000 | 66.500 | 82.000 | 48.000 | 338.500 | 206.500 | 177.500 | 115.000 | 249845.000 | 154382.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 1 | 200.000 | 38.000 | 6.000 | 0.000 | 834.000 | 122.000 | 474.000 | 60.000 | 625263.000 | 77380.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 0.000 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 1 | 179.000 | 6.000 | 0.000 | 0.000 | 350.000 | 7.000 | 83.000 | 1.000 | 256837.000 | 6601.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 0.000 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 8.000 | 0.000 | 0.000 | 153.500 | 34.000 | 74.500 | 25.000 | 111982.500 | 24157.500 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 0.000 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 0.000 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 8.000 | 0.000 | 0.000 | 153.500 | 34.000 | 74.500 | 25.000 | 111982.500 | 24157.500 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 8.000 | 0.000 | 0.000 | 153.500 | 34.000 | 74.500 | 25.000 | 111982.500 | 24157.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 50.000 | 8.000 | 1.000 | 0.500 | 153.500 | 34.000 | 74.500 | 25.000 | 111982.500 | 24157.500 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 54.000 | 12.000 | 6.000 | 0.500 | 193.500 | 74.000 | 110.500 | 61.000 | 151037.000 | 63212.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 54.000 | 12.000 | 41.000 | 7.000 | 193.500 | 74.000 | 110.500 | 61.000 | 151037.000 | 63212.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 0.000 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.000 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 5.500 | 0.000 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 0.500 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 33.000 | 0.500 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 5.500 | 0.000 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 2 | 2 | 174.500 | 7.500 | 147.500 | 5.500 | 517.500 | 11.500 | 219.000 | 1.000 | 386180.000 | 8501.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 2 | 2 | 46.000 | 4.000 | 36.500 | 2.500 | 125.500 | 6.000 | 52.500 | 3.000 | 91319.500 | 3494.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 2 | 1 | 49.000 | 47.000 | 8.000 | 8.000 | 99.000 | 90.000 | 38.000 | 30.000 | 70459.000 | 63376.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 2 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 23.000 | 21.000 | 0.000 | 0.000 | 66.500 | 56.500 | 45.000 | 38.000 | 127.500 | 108.500 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 23.000 | 21.000 | 0.000 | 0.000 | 73.000 | 61.500 | 54.500 | 46.500 | 133.500 | 113.500 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 16.000 | 13.000 | 0.000 | 0.000 | 46.500 | 36.500 | 33.500 | 26.500 | 90.500 | 71.500 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 39.500 | 36.500 | 0.000 | 0.000 | 115.000 | 106.000 | 70.000 | 63.000 | 215.000 | 201.000 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 230.000 | 227.000 | 0.000 | 0.000 | 657.000 | 647.500 | 243.000 | 241.000 | 1376.000 | 1356.500 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 87.000 | 84.000 | 0.000 | 0.000 | 237.500 | 226.000 | 144.000 | 136.000 | 469.500 | 451.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 40.000 | 37.000 | 0.000 | 0.000 | 115.000 | 107.500 | 65.500 | 58.500 | 228.000 | 214.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 0.000 | 0.000 | 139.000 | 127.500 | 81.500 | 74.500 | 273.000 | 253.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 0.000 | 0.000 | 139.000 | 127.500 | 81.500 | 74.500 | 273.000 | 253.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 1.000 | 1.000 | 139.000 | 127.500 | 81.500 | 74.500 | 273.000 | 253.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 4.000 | 3.500 | 139.000 | 127.500 | 81.500 | 74.500 | 273.000 | 253.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 128.500 | 125.500 | 18.500 | 18.500 | 337.500 | 329.000 | 114.500 | 113.500 | 695.500 | 679.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 22.500 | 21.500 | 139.000 | 127.500 | 81.500 | 74.500 | 273.000 | 253.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 16.000 | 14.000 | 8.500 | 8.000 | 37.500 | 30.000 | 9.000 | 9.000 | 76.500 | 66.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 4 | 4 | 40.000 | 37.000 | 0.000 | 0.000 | 115.000 | 107.500 | 65.500 | 58.500 | 228.000 | 214.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 4 | 4 | 40.000 | 37.000 | 0.500 | 0.500 | 115.000 | 107.500 | 65.500 | 58.500 | 228.000 | 214.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 4 | 4 | 40.000 | 37.000 | 2.500 | 2.000 | 115.000 | 107.500 | 65.500 | 58.500 | 228.000 | 214.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 128.500 | 125.500 | 18.500 | 18.500 | 337.500 | 329.000 | 114.500 | 113.500 | 695.500 | 679.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 40.000 | 37.000 | 16.000 | 14.500 | 115.000 | 107.500 | 65.500 | 58.500 | 228.000 | 214.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 16.000 | 14.000 | 8.500 | 8.000 | 37.500 | 30.000 | 9.000 | 9.000 | 76.500 | 66.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 2 | 147.500 | 144.500 | 4.500 | 4.500 | 371.500 | 363.000 | 118.000 | 117.000 | 775.500 | 759.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 83.000 | 80.000 | 10.000 | 9.500 | 204.000 | 195.500 | 63.000 | 62.000 | 419.500 | 403.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 9.000 | 7.000 | 5.000 | 4.000 | 21.500 | 14.000 | 6.000 | 5.000 | 47.500 | 34.500 |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 2 | 147.500 | 144.500 | 4.500 | 4.500 | 371.500 | 363.000 | 118.000 | 117.000 | 775.500 | 759.000 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 83.000 | 80.000 | 10.000 | 9.500 | 204.000 | 195.500 | 63.000 | 62.000 | 419.500 | 403.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 9.000 | 7.000 | 5.000 | 4.000 | 21.500 | 14.000 | 6.000 | 5.000 | 47.500 | 34.500 |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 2 | 147.500 | 144.500 | 4.500 | 4.500 | 371.500 | 363.000 | 118.000 | 117.000 | 775.500 | 759.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 4 | 1 | 158.000 | 156.000 | 7.000 | 7.000 | 509.000 | 503.000 | 329.000 | 323.000 | 1058.000 | 1045.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 83.000 | 80.000 | 10.000 | 9.500 | 204.000 | 195.500 | 63.000 | 62.000 | 419.500 | 403.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 4 | 2 | 158.000 | 156.000 | 76.500 | 75.500 | 455.500 | 447.500 | 283.000 | 276.000 | 909.500 | 896.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 9.000 | 7.000 | 5.000 | 4.000 | 21.500 | 14.000 | 6.000 | 5.000 | 47.500 | 34.500 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 2 | 147.500 | 144.500 | 4.500 | 4.500 | 371.500 | 363.000 | 118.000 | 117.000 | 775.500 | 759.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 4 | 83.000 | 80.000 | 10.000 | 9.500 | 204.000 | 195.500 | 63.000 | 62.000 | 419.500 | 403.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | 4 | 2 | 95.000 | 92.000 | 43.000 | 42.000 | 290.000 | 280.000 | 177.500 | 170.500 | 585.500 | 566.500 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 9.000 | 7.000 | 5.000 | 4.000 | 19.000 | 14.000 | 6.000 | 6.000 | 47.000 | 37.000 |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 9.000 | 7.000 | 0.000 | 0.000 | 40.000 | 30.500 | 35.500 | 26.500 | 29997.000 | 25750.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 23.000 | 21.000 | 0.000 | 0.000 | 107.500 | 90.500 | 88.500 | 72.500 | 69581.000 | 64159.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 242.000 | 239.000 | 0.000 | 0.000 | 1303.000 | 1284.000 | 882.000 | 865.500 | 959147.000 | 947676.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 2 | 9.000 | 7.000 | 0.000 | 0.000 | 33.500 | 24.000 | 28.500 | 20.000 | 24047.500 | 19399.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 39.500 | 36.500 | 0.000 | 0.000 | 193.000 | 176.000 | 156.500 | 140.500 | 138182.500 | 128445.500 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 56.000 | 54.000 | 0.000 | 0.000 | 200.000 | 190.000 | 108.000 | 103.000 | 148896.000 | 144575.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 4 | 2 | 9.000 | 7.000 | 0.000 | 0.000 | 33.500 | 24.000 | 28.500 | 20.000 | 24047.500 | 19399.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 141.000 | 138.000 | 0.000 | 0.000 | 721.000 | 705.000 | 475.000 | 464.000 | 532348.500 | 523105.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 16.000 | 14.000 | 0.000 | 0.000 | 56.000 | 47.000 | 44.000 | 35.500 | 41194.000 | 36619.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 207.000 | 204.000 | 0.000 | 0.000 | 1062.000 | 1043.000 | 691.000 | 674.500 | 782959.000 | 771488.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 4 | 3 | 23.000 | 21.000 | 0.000 | 0.000 | 124.000 | 114.000 | 104.000 | 95.000 | 96662.000 | 92341.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 103.000 | 101.000 | 0.000 | 0.000 | 437.500 | 424.500 | 270.000 | 259.500 | 330727.000 | 324178.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 4 | 3 | 23.000 | 21.000 | 0.000 | 0.000 | 124.000 | 114.000 | 104.000 | 95.000 | 96662.000 | 92341.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 4 | 103.000 | 101.000 | 0.000 | 0.000 | 437.500 | 424.500 | 270.000 | 259.500 | 330727.000 | 324178.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 4 | 3 | 23.000 | 21.000 | 0.000 | 0.000 | 124.000 | 114.000 | 104.000 | 95.000 | 96662.000 | 92341.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 4 | 103.000 | 101.000 | 3.000 | 3.000 | 437.500 | 424.500 | 270.000 | 259.500 | 330727.000 | 324178.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 4 | 4 | 16.000 | 14.000 | 1.000 | 1.000 | 56.000 | 47.000 | 44.000 | 35.500 | 41194.000 | 36619.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 2 | 50.000 | 47.000 | 2.500 | 2.500 | 243.500 | 224.500 | 169.000 | 152.500 | 183484.000 | 172013.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 69.000 | 66.000 | 26.000 | 24.500 | 298.000 | 281.000 | 224.500 | 208.500 | 212779.000 | 203042.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 4 | 4 | 16.000 | 14.000 | 0.000 | 0.000 | 56.000 | 47.000 | 44.000 | 35.500 | 41194.000 | 36619.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 2 | 207.000 | 204.000 | 0.000 | 0.000 | 1062.000 | 1043.000 | 691.000 | 674.500 | 782959.000 | 771488.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 4 | 4 | 16.000 | 14.000 | 0.000 | 0.000 | 56.000 | 47.000 | 44.000 | 35.500 | 41194.000 | 36619.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 2 | 207.000 | 204.000 | 7.500 | 7.500 | 1062.000 | 1043.000 | 691.000 | 674.500 | 782959.000 | 771488.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 4 | 4 | 23.000 | 21.000 | 1.500 | 1.500 | 107.500 | 90.500 | 90.000 | 74.000 | 74417.500 | 68921.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 4 | 4 | 49.000 | 47.000 | 22.000 | 20.500 | 230.000 | 213.000 | 178.500 | 162.500 | 167566.500 | 157829.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 1 | 69.000 | 67.000 | 5.000 | 5.000 | 256.000 | 246.000 | 148.000 | 143.000 | 190942.000 | 186621.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 4 | 1 | 148.000 | 146.000 | 3.000 | 3.000 | 904.000 | 895.000 | 758.000 | 749.000 | 638091.000 | 633918.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 2 | 213.500 | 210.500 | 23.500 | 23.500 | 1116.500 | 1097.500 | 733.500 | 717.000 | 822130.000 | 810659.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 4 | 2 | 98.500 | 96.500 | 2.000 | 2.000 | 565.500 | 556.000 | 462.000 | 453.000 | 404472.000 | 400225.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 1 | 230.000 | 228.000 | 8.000 | 8.000 | 1248.000 | 1232.000 | 844.000 | 828.000 | 919104.000 | 910328.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 4 | 1 | 49.000 | 47.000 | 3.000 | 3.000 | 227.000 | 217.000 | 166.000 | 157.000 | 170853.000 | 166532.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 1 | 210.000 | 208.000 | 17.000 | 17.000 | 1081.000 | 1065.000 | 703.000 | 687.000 | 796864.000 | 788088.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | 4 | 1 | 220.000 | 216.000 | 21.000 | 21.000 | 1186.000 | 1162.000 | 959.000 | 936.000 | 872011.000 | 856858.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | 4 | 1 | 128.000 | 126.000 | 56.000 | 55.000 | 796.000 | 787.000 | 669.000 | 660.000 | 572704.000 | 568531.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
