# Direct cost of the evidence until the alarm (detected episodes)



| exp | profile | method | budget | exposure | condition | n | n_detected | med_cost_requests | med_costact_requests | med_cost_measured_pairs | med_costact_measured_pairs | med_cost_eg_pairs | med_costact_eg_pairs | med_cost_wasted_pairs | med_costact_wasted_pairs | med_cost_bk_attempts | med_costact_bk_attempts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | const | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 10 | 5 | 197.000 | 136.000 | 0.000 | 0.000 | 387.000 | 245.000 | 114.000 | 87.000 | 735.000 | 454.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 10 | 57.000 | 50.500 | 0.000 | 0.000 | 166.000 | 131.500 | 68.500 | 55.500 | 345.000 | 278.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 11 | 30.000 | 27.000 | 0.000 | 0.000 | 84.000 | 80.000 | 43.000 | 37.000 | 169.000 | 155.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 191.000 | 116.000 | 0.000 | 0.000 | 506.000 | 314.000 | 169.000 | 115.000 | 1032.000 | 647.000 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 4 | 124.500 | 121.500 | 0.000 | 0.000 | 350.500 | 337.500 | 143.000 | 135.500 | 715.500 | 695.000 |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 9 | 38.000 | 35.000 | 0.000 | 0.000 | 116.000 | 106.000 | 58.000 | 52.000 | 233.000 | 213.000 |
| main | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 10 | 6 | 201.500 | 105.000 | 0.000 | 0.000 | 389.000 | 205.000 | 109.500 | 74.000 | 774.000 | 401.500 |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 10 | 87.000 | 75.500 | 0.000 | 0.000 | 213.500 | 191.500 | 81.000 | 76.000 | 440.500 | 401.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 1 | 240.000 | 239.000 | 0.000 | 0.000 | 657.000 | 653.000 | 213.000 | 213.000 | 1356.000 | 1347.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 11 | 32.000 | 29.000 | 0.000 | 0.000 | 91.000 | 81.000 | 43.000 | 37.000 | 175.000 | 155.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 1 | 240.000 | 239.000 | 0.000 | 0.000 | 657.000 | 653.000 | 213.000 | 213.000 | 1356.000 | 1347.000 |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 1 | 175.000 | 168.000 | 0.000 | 0.000 | 409.000 | 392.000 | 176.000 | 170.000 | 866.000 | 833.000 |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 2 | 88.000 | 85.000 | 0.000 | 0.000 | 209.500 | 200.500 | 118.500 | 112.500 | 450.000 | 433.000 |
| main | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 1 | 59.000 | 55.000 | 0.000 | 0.000 | 118.000 | 108.000 | 49.000 | 42.000 | 238.000 | 215.000 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 4 | 69.500 | 64.500 | 0.000 | 0.000 | 189.000 | 174.000 | 110.500 | 103.000 | 370.000 | 350.500 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 10 | 4 | 168.000 | 66.000 | 0.000 | 0.000 | 365.500 | 156.500 | 107.500 | 69.000 | 753.500 | 326.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 105.000 | 99.000 | 0.000 | 0.000 | 259.000 | 249.000 | 99.000 | 95.000 | 513.000 | 493.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 0.000 | 0.000 | 97.000 | 90.500 | 56.500 | 49.000 | 196.000 | 187.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 117.000 | 111.500 | 0.000 | 0.000 | 263.500 | 250.000 | 112.500 | 106.000 | 552.000 | 524.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 5 | 104.000 | 99.000 | 0.000 | 0.000 | 278.000 | 274.000 | 154.000 | 150.000 | 555.000 | 549.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 117.000 | 111.500 | 0.000 | 0.000 | 263.500 | 250.000 | 112.500 | 106.000 | 552.000 | 524.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 5 | 104.000 | 99.000 | 0.000 | 0.000 | 278.000 | 274.000 | 154.000 | 150.000 | 555.000 | 549.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 117.000 | 111.500 | 5.500 | 5.500 | 263.500 | 250.000 | 112.500 | 106.000 | 552.000 | 524.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 5 | 104.000 | 99.000 | 1.000 | 1.000 | 278.000 | 274.000 | 154.000 | 150.000 | 555.000 | 549.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 117.000 | 111.500 | 13.500 | 13.500 | 263.500 | 250.000 | 112.500 | 106.000 | 552.000 | 524.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 5 | 104.000 | 99.000 | 10.000 | 10.000 | 278.000 | 274.000 | 154.000 | 150.000 | 555.000 | 549.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 117.000 | 111.500 | 76.500 | 72.500 | 263.500 | 250.000 | 112.500 | 106.000 | 552.000 | 524.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 129.000 | 122.000 | 105.500 | 100.500 | 291.000 | 274.500 | 58.000 | 53.000 | 583.000 | 558.500 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 5 | 104.000 | 99.000 | 53.000 | 50.000 | 278.000 | 274.000 | 154.000 | 150.000 | 555.000 | 549.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 4 | 94.000 | 89.500 | 73.000 | 69.500 | 183.500 | 175.500 | 32.500 | 32.500 | 379.500 | 365.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 10 | 4 | 168.000 | 66.000 | 0.000 | 0.000 | 365.500 | 156.500 | 107.500 | 69.000 | 753.500 | 326.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 105.000 | 99.000 | 0.000 | 0.000 | 259.000 | 249.000 | 99.000 | 95.000 | 513.000 | 493.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 0.000 | 0.000 | 97.000 | 90.500 | 56.500 | 49.000 | 196.000 | 187.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 10 | 4 | 168.000 | 66.000 | 6.000 | 3.000 | 365.500 | 156.500 | 107.500 | 69.000 | 753.500 | 326.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 105.000 | 99.000 | 4.000 | 4.000 | 259.000 | 249.000 | 99.000 | 95.000 | 513.000 | 493.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 1.000 | 1.000 | 97.000 | 90.500 | 56.500 | 49.000 | 196.000 | 187.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 10 | 4 | 168.000 | 66.000 | 24.000 | 13.000 | 365.500 | 156.500 | 107.500 | 69.000 | 753.500 | 326.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 105.000 | 99.000 | 16.000 | 16.000 | 259.000 | 249.000 | 99.000 | 95.000 | 513.000 | 493.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 4.500 | 4.000 | 97.000 | 90.500 | 56.500 | 49.000 | 196.000 | 187.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 2 | 237.500 | 233.500 | 35.500 | 35.000 | 527.500 | 520.000 | 127.000 | 126.000 | 1057.500 | 1042.500 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 10 | 4 | 168.000 | 66.000 | 136.000 | 51.000 | 365.500 | 156.500 | 107.500 | 69.000 | 753.500 | 326.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 2 | 183.000 | 104.000 | 143.500 | 83.500 | 492.000 | 272.000 | 172.000 | 91.500 | 996.500 | 550.500 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 105.000 | 99.000 | 78.000 | 72.000 | 259.000 | 249.000 | 99.000 | 95.000 | 513.000 | 493.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 111.000 | 103.000 | 87.500 | 81.000 | 219.500 | 203.000 | 38.000 | 36.500 | 444.500 | 416.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 23.000 | 21.000 | 97.000 | 90.500 | 56.500 | 49.000 | 196.000 | 187.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 6 | 117.000 | 112.000 | 93.500 | 90.000 | 248.000 | 235.500 | 45.000 | 41.500 | 530.500 | 508.500 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 120.000 | 112.500 | 5.500 | 5.500 | 278.000 | 262.000 | 70.000 | 66.500 | 544.500 | 516.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 114.000 | 110.000 | 3.000 | 3.000 | 239.000 | 232.000 | 53.000 | 53.000 | 450.000 | 440.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 58.000 | 50.500 | 7.500 | 6.000 | 127.000 | 123.500 | 41.500 | 41.500 | 258.500 | 250.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 32.500 | 30.000 | 6.000 | 5.000 | 71.500 | 66.500 | 18.500 | 18.000 | 139.500 | 131.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 98.000 | 9.000 | 81.000 | 8.000 | 258.000 | 15.000 | 47.000 | 5.000 | 522.000 | 29.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 17.000 | 15.500 | 14.000 | 12.000 | 49.000 | 40.500 | 10.000 | 8.000 | 112.500 | 87.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 15.000 | 13.000 | 12.000 | 11.000 | 30.000 | 26.500 | 7.500 | 5.500 | 58.500 | 56.500 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 10 | 6 | 158.500 | 61.000 | 0.000 | 0.000 | 343.000 | 156.500 | 94.000 | 51.000 | 703.000 | 323.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 91.000 | 88.000 | 0.000 | 0.000 | 230.000 | 210.500 | 83.500 | 75.500 | 463.000 | 435.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 31.000 | 26.500 | 0.000 | 0.000 | 75.500 | 66.000 | 46.500 | 41.000 | 154.500 | 134.000 |
| main | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | abort | 10 | 4 | 167.000 | 87.000 | 0.000 | 0.000 | 369.000 | 212.500 | 114.500 | 85.500 | 748.500 | 433.500 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 130.000 | 125.000 | 0.000 | 0.000 | 312.000 | 295.000 | 117.000 | 112.000 | 662.000 | 630.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 3 | 265.000 | 261.000 | 0.000 | 0.000 | 554.000 | 546.000 | 136.000 | 134.000 | 1106.000 | 1086.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 41.000 | 37.000 | 0.000 | 0.000 | 113.000 | 104.000 | 63.500 | 57.000 | 224.500 | 207.000 |
| main | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 3 | 265.000 | 261.000 | 0.000 | 0.000 | 554.000 | 546.000 | 136.000 | 134.000 | 1106.000 | 1086.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | abort | 10 | 1 | 206.000 | 74.000 | 6.000 | 4.000 | 391.000 | 143.000 | 83.000 | 34.000 | 813.000 | 315.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 1 | 84.000 | 1.000 | 5.000 | 1.000 | 258.000 | 8.000 | 110.000 | 4.000 | 532.000 | 22.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 4 | 149.500 | 145.000 | 4.000 | 4.000 | 354.000 | 340.000 | 144.000 | 135.000 | 709.000 | 684.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 5 | 98.000 | 92.000 | 5.000 | 5.000 | 237.000 | 221.000 | 55.000 | 55.000 | 470.000 | 437.000 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 48.000 | 46.000 | 2.000 | 2.000 | 154.000 | 145.000 | 86.500 | 79.000 | 319.000 | 301.500 |
| main | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 78.000 | 73.000 | 1.000 | 1.000 | 179.000 | 163.000 | 31.000 | 31.000 | 371.000 | 346.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | abort | 10 | 2 | 170.500 | 92.000 | 29.000 | 18.000 | 381.500 | 225.000 | 118.000 | 84.500 | 783.000 | 468.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 141.000 | 9.000 | 19.000 | 3.000 | 261.000 | 15.000 | 69.000 | 4.000 | 532.000 | 28.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 1 | 156.000 | 152.000 | 20.000 | 20.000 | 328.000 | 318.000 | 139.000 | 132.000 | 637.000 | 614.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 89.000 | 88.000 | 12.000 | 10.000 | 226.500 | 206.500 | 62.500 | 57.500 | 446.500 | 412.000 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 50.000 | 47.000 | 6.500 | 6.500 | 154.000 | 145.000 | 86.500 | 79.000 | 319.000 | 301.500 |
| main | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 112.500 | 110.500 | 15.500 | 15.500 | 256.500 | 253.500 | 57.500 | 57.500 | 544.000 | 538.500 |
| main | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | abort | 10 | 2 | 165.500 | 87.000 | 133.000 | 66.500 | 369.000 | 212.500 | 114.500 | 81.000 | 748.500 | 433.500 |
| main | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 6 | 132.000 | 62.500 | 105.000 | 54.500 | 308.000 | 135.000 | 97.500 | 37.500 | 627.000 | 307.500 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 123.000 | 116.500 | 87.500 | 82.500 | 289.000 | 275.000 | 118.000 | 112.000 | 569.500 | 544.500 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 39.000 | 35.000 | 32.000 | 29.000 | 91.500 | 80.500 | 18.000 | 15.500 | 196.500 | 174.000 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 40.500 | 37.000 | 23.500 | 21.000 | 107.500 | 99.000 | 60.500 | 55.500 | 211.000 | 197.500 |
| main | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 28.000 | 25.500 | 21.000 | 20.000 | 57.000 | 51.500 | 13.500 | 13.000 | 115.000 | 100.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | abort | 10 | 2 | 147.000 | 68.500 | 4.000 | 3.000 | 322.500 | 166.000 | 104.500 | 71.000 | 653.500 | 338.500 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 1 | 84.000 | 1.000 | 5.000 | 1.000 | 258.000 | 8.000 | 110.000 | 4.000 | 532.000 | 22.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 92.000 | 89.000 | 2.000 | 2.000 | 230.000 | 214.000 | 96.000 | 90.000 | 477.000 | 454.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 110.500 | 103.000 | 5.500 | 5.500 | 246.500 | 230.500 | 70.000 | 68.000 | 475.500 | 447.000 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 40.500 | 37.000 | 1.500 | 1.500 | 122.500 | 108.500 | 70.500 | 64.000 | 245.000 | 221.500 |
| main | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 98.000 | 97.000 | 3.000 | 3.000 | 237.000 | 233.000 | 59.000 | 59.000 | 470.000 | 463.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | abort | 10 | 2 | 152.000 | 73.500 | 25.000 | 14.000 | 335.000 | 178.500 | 108.000 | 74.500 | 688.000 | 373.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 2 | 169.000 | 101.000 | 24.000 | 16.000 | 316.000 | 190.500 | 58.000 | 35.500 | 653.000 | 402.500 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 98.000 | 92.000 | 13.000 | 13.000 | 239.000 | 229.000 | 96.000 | 90.000 | 477.000 | 455.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 9 | 98.000 | 92.000 | 13.000 | 13.000 | 237.000 | 228.000 | 74.000 | 74.000 | 487.000 | 481.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 43.000 | 41.000 | 5.500 | 5.500 | 119.000 | 112.000 | 67.500 | 62.500 | 246.000 | 233.000 |
| main | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 112.500 | 110.500 | 17.000 | 17.000 | 275.500 | 272.500 | 59.500 | 59.500 | 578.500 | 573.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 130.000 | 58.000 | 102.000 | 43.000 | 340.000 | 148.000 | 105.000 | 51.000 | 694.000 | 309.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 240.000 | 189.000 | 186.000 | 145.000 | 530.000 | 417.000 | 158.000 | 110.000 | 1068.000 | 795.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 91.000 | 88.000 | 61.500 | 59.500 | 230.000 | 210.500 | 83.500 | 75.500 | 463.000 | 435.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 39.000 | 35.000 | 32.000 | 29.000 | 91.500 | 80.500 | 21.000 | 20.000 | 196.500 | 174.000 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 32.000 | 28.000 | 19.000 | 16.000 | 78.000 | 67.000 | 46.500 | 41.500 | 163.000 | 142.500 |
| main | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 28.000 | 25.500 | 21.000 | 20.000 | 60.000 | 55.000 | 14.000 | 14.000 | 122.500 | 113.500 |
| main | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 10 | 6 | 208.000 | 115.000 | 0.000 | 0.000 | 416.000 | 247.000 | 124.000 | 85.500 | 855.000 | 483.000 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 129.000 | 121.000 | 0.000 | 0.000 | 299.500 | 282.500 | 118.000 | 112.000 | 612.000 | 582.000 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 1 | 44.000 | 37.000 | 0.000 | 0.000 | 78.000 | 61.000 | 14.000 | 11.000 | 171.000 | 138.000 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 39.000 | 36.500 | 0.000 | 0.000 | 95.500 | 86.500 | 49.000 | 43.000 | 201.500 | 184.500 |
| main | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 1 | 44.000 | 39.000 | 0.000 | 0.000 | 78.000 | 69.000 | 14.000 | 14.000 | 171.000 | 152.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 10 | 2 | 152.000 | 73.500 | 0.000 | 0.000 | 334.000 | 177.500 | 105.500 | 72.000 | 685.000 | 370.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 117.000 | 110.000 | 0.000 | 0.000 | 261.000 | 244.000 | 119.000 | 112.000 | 562.000 | 529.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 2 | 47.500 | 39.500 | 0.000 | 0.000 | 93.000 | 76.500 | 21.500 | 20.000 | 194.000 | 165.500 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 43.000 | 39.000 | 0.000 | 0.000 | 101.000 | 91.500 | 57.500 | 51.000 | 198.500 | 181.000 |
| main | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 2 | 47.500 | 43.000 | 0.000 | 0.000 | 93.000 | 85.000 | 21.500 | 21.500 | 194.000 | 179.500 |
| main | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | abort | 10 | 2 | 147.000 | 68.500 | 4.000 | 3.000 | 322.500 | 166.000 | 104.500 | 71.000 | 653.500 | 338.500 |
| main | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 117.000 | 110.000 | 3.000 | 3.000 | 261.000 | 244.000 | 119.000 | 112.000 | 562.000 | 529.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 3 | 46.000 | 45.000 | 1.000 | 1.000 | 126.000 | 122.000 | 25.000 | 25.000 | 260.000 | 251.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 44.500 | 42.000 | 1.000 | 1.000 | 118.500 | 108.500 | 62.000 | 57.000 | 242.500 | 223.000 |
| main | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 55.000 | 54.000 | 1.000 | 1.000 | 154.000 | 150.000 | 31.000 | 31.000 | 325.000 | 316.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | abort | 10 | 2 | 152.000 | 73.500 | 25.000 | 14.000 | 335.000 | 178.500 | 108.000 | 74.500 | 688.000 | 373.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 191.000 | 116.000 | 29.000 | 27.000 | 371.000 | 321.000 | 69.000 | 69.000 | 784.000 | 654.000 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 131.000 | 127.000 | 16.500 | 16.500 | 299.500 | 288.000 | 130.500 | 124.000 | 648.000 | 625.500 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 63.500 | 60.000 | 7.500 | 7.000 | 154.500 | 151.000 | 41.500 | 41.500 | 328.000 | 319.500 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 31.000 | 27.500 | 4.000 | 3.500 | 82.500 | 73.000 | 41.500 | 36.500 | 156.500 | 140.500 |
| main | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 31.000 | 27.000 | 6.000 | 6.000 | 68.000 | 62.500 | 19.000 | 18.000 | 141.000 | 128.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | abort | 10 | 2 | 157.500 | 79.000 | 125.500 | 59.000 | 345.000 | 188.500 | 109.000 | 75.500 | 706.500 | 391.500 |
| main | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 141.000 | 78.000 | 119.000 | 60.000 | 340.000 | 180.000 | 61.000 | 35.000 | 677.000 | 388.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 4 | 134.000 | 131.500 | 87.500 | 86.500 | 305.500 | 297.500 | 135.000 | 128.500 | 636.000 | 618.500 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 9 | 61.000 | 54.000 | 48.000 | 42.000 | 114.000 | 97.000 | 29.000 | 24.000 | 257.000 | 224.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 39.000 | 37.000 | 24.500 | 23.500 | 107.000 | 99.000 | 49.000 | 43.000 | 216.000 | 200.000 |
| main | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 52.500 | 49.500 | 43.000 | 41.500 | 131.500 | 125.500 | 33.500 | 33.500 | 273.500 | 260.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 10 | 4 | 198.500 | 95.000 | 8.000 | 5.000 | 448.500 | 239.500 | 137.000 | 98.500 | 922.500 | 492.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 123.000 | 114.000 | 3.000 | 3.000 | 283.000 | 265.000 | 119.000 | 112.000 | 542.000 | 515.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 3 | 61.000 | 54.000 | 1.000 | 1.000 | 126.000 | 122.000 | 25.000 | 25.000 | 260.000 | 251.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 44.500 | 42.000 | 1.000 | 1.000 | 110.000 | 99.500 | 62.000 | 57.000 | 221.000 | 204.000 |
| main | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 55.000 | 54.000 | 2.000 | 2.000 | 154.000 | 150.000 | 50.000 | 43.000 | 325.000 | 316.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 10 | 4 | 198.500 | 95.000 | 26.500 | 13.000 | 448.500 | 239.500 | 137.000 | 98.500 | 922.500 | 492.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 191.000 | 116.000 | 29.000 | 27.000 | 371.000 | 321.000 | 69.000 | 69.000 | 784.000 | 654.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 7 | 141.000 | 132.000 | 17.000 | 17.000 | 333.000 | 316.000 | 119.000 | 112.000 | 662.000 | 635.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 85.500 | 80.500 | 12.500 | 11.500 | 200.000 | 190.000 | 45.000 | 45.000 | 405.500 | 389.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 43.500 | 39.000 | 4.000 | 4.000 | 113.000 | 103.500 | 62.000 | 57.000 | 229.000 | 212.000 |
| main | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 43.500 | 40.500 | 7.000 | 7.000 | 113.500 | 109.500 | 27.500 | 26.500 | 234.500 | 226.500 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 138.000 | 63.000 | 109.000 | 50.000 | 356.000 | 164.000 | 114.000 | 55.000 | 734.000 | 349.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 135.000 | 55.000 | 104.000 | 45.000 | 283.000 | 141.000 | 51.000 | 28.000 | 600.000 | 294.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 107.500 | 103.000 | 70.500 | 68.000 | 251.500 | 237.500 | 99.000 | 91.000 | 498.000 | 473.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 90.000 | 89.000 | 66.500 | 66.500 | 214.500 | 211.000 | 47.500 | 46.500 | 443.000 | 427.500 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 23.500 | 20.500 | 14.500 | 13.000 | 70.500 | 58.000 | 39.500 | 32.500 | 144.500 | 127.000 |
| main | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 11 | 35.000 | 34.000 | 28.000 | 27.000 | 92.000 | 88.000 | 23.000 | 23.000 | 199.000 | 193.000 |
| main | ideal | ml_lr_meta | -1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 1 | 84.000 | 1.000 | 5.000 | 1.000 | 258.000 | 8.000 | 110.000 | 4.000 | 532.000 | 22.000 |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 101.500 | 94.000 | 4.500 | 4.500 | 228.000 | 212.000 | 65.500 | 63.500 | 441.000 | 412.500 |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 69.000 | 64.000 | 2.000 | 2.000 | 157.000 | 150.000 | 31.000 | 31.000 | 330.000 | 316.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 58.000 | 50.500 | 7.500 | 6.000 | 127.000 | 123.500 | 38.500 | 35.000 | 258.500 | 250.000 |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 31.000 | 27.000 | 6.000 | 5.500 | 68.000 | 62.500 | 18.500 | 18.000 | 141.000 | 128.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 98.000 | 9.000 | 81.000 | 8.000 | 258.000 | 15.000 | 47.000 | 5.000 | 522.000 | 29.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 3 | 11.000 | 3.000 | 7.000 | 3.000 | 18.000 | 3.000 | 5.000 | 0.000 | 36.000 | 6.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 15.500 | 13.000 | 13.000 | 10.500 | 37.500 | 34.000 | 8.000 | 4.000 | 83.000 | 76.500 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 6 | 16.500 | 15.500 | 7.000 | 7.000 | 46.000 | 40.000 | 29.000 | 23.000 | 89.000 | 79.000 |
| main | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 15.500 | 12.500 | 14.000 | 12.000 | 39.000 | 32.500 | 10.500 | 9.500 | 92.000 | 79.500 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 169.000 | 74.000 | 0.000 | 0.000 | 391.000 | 214.000 | 133.000 | 84.000 | 813.000 | 431.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 129.500 | 122.500 | 0.000 | 0.000 | 303.500 | 286.000 | 122.000 | 113.500 | 631.500 | 601.500 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 1 | 52.000 | 45.000 | 0.000 | 0.000 | 91.000 | 74.000 | 14.000 | 11.000 | 197.000 | 164.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 46.000 | 45.000 | 0.000 | 0.000 | 122.000 | 114.000 | 64.500 | 58.500 | 254.500 | 238.000 |
| main | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 1 | 52.000 | 47.000 | 0.000 | 0.000 | 91.000 | 82.000 | 14.000 | 14.000 | 197.000 | 178.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | abort | 10 | 2 | 170.500 | 92.000 | 0.000 | 0.000 | 381.500 | 225.000 | 118.000 | 84.500 | 783.000 | 468.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 130.500 | 125.000 | 0.000 | 0.000 | 294.500 | 281.000 | 131.500 | 125.000 | 608.000 | 580.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 1 | 52.000 | 45.000 | 0.000 | 0.000 | 91.000 | 74.000 | 14.000 | 11.000 | 197.000 | 164.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 68.000 | 66.000 | 0.000 | 0.000 | 168.500 | 162.000 | 94.500 | 89.500 | 345.000 | 332.000 |
| main | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 1 | 52.000 | 47.000 | 0.000 | 0.000 | 91.000 | 82.000 | 14.000 | 14.000 | 197.000 | 178.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | abort | 10 | 2 | 170.500 | 92.000 | 6.000 | 5.000 | 381.500 | 225.000 | 118.000 | 84.500 | 783.000 | 468.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 126.500 | 121.000 | 5.500 | 5.500 | 282.000 | 268.500 | 123.000 | 116.500 | 582.500 | 554.500 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 5 | 98.000 | 92.000 | 4.000 | 4.000 | 219.000 | 203.000 | 46.000 | 46.000 | 412.000 | 388.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 68.000 | 66.000 | 1.500 | 1.500 | 168.500 | 162.000 | 94.500 | 89.500 | 345.000 | 332.000 |
| main | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 55.000 | 54.000 | 1.000 | 1.000 | 154.000 | 141.000 | 31.000 | 31.000 | 325.000 | 305.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | abort | 10 | 2 | 170.500 | 92.000 | 29.000 | 18.000 | 381.500 | 225.000 | 118.000 | 84.500 | 783.000 | 468.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 130.500 | 125.000 | 16.000 | 16.000 | 294.500 | 281.000 | 131.500 | 125.000 | 608.000 | 580.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 54.000 | 46.000 | 6.000 | 5.500 | 127.000 | 123.500 | 38.500 | 35.000 | 258.000 | 250.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 68.000 | 66.000 | 6.500 | 6.000 | 168.500 | 162.000 | 94.500 | 89.500 | 345.000 | 332.000 |
| main | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 31.500 | 30.500 | 6.000 | 5.500 | 76.500 | 73.000 | 23.500 | 22.500 | 154.500 | 147.500 |
| main | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | abort | 10 | 2 | 170.500 | 92.000 | 137.000 | 70.500 | 381.500 | 225.000 | 118.000 | 84.500 | 783.000 | 468.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 204.000 | 115.000 | 164.000 | 92.000 | 457.000 | 267.000 | 107.000 | 91.000 | 928.000 | 546.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 121.000 | 115.500 | 78.000 | 74.000 | 266.000 | 252.500 | 111.500 | 105.000 | 548.500 | 520.500 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 11 | 32.000 | 25.000 | 25.000 | 19.000 | 61.000 | 46.000 | 12.000 | 11.000 | 133.000 | 105.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 68.000 | 66.000 | 38.000 | 36.500 | 168.500 | 162.000 | 94.500 | 89.500 | 345.000 | 332.000 |
| main | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 22.000 | 19.000 | 16.500 | 14.500 | 46.000 | 39.500 | 12.000 | 11.500 | 103.000 | 90.500 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | abort | 10 | 3 | 169.000 | 74.000 | 6.000 | 4.000 | 391.000 | 214.000 | 133.000 | 84.000 | 813.000 | 431.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 129.500 | 122.500 | 2.500 | 2.500 | 303.500 | 286.000 | 122.000 | 113.500 | 631.500 | 601.500 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 5 | 98.000 | 92.000 | 4.000 | 4.000 | 219.000 | 203.000 | 46.000 | 46.000 | 412.000 | 388.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 12 | 46.000 | 45.000 | 1.000 | 1.000 | 122.000 | 114.000 | 64.500 | 58.500 | 254.500 | 238.000 |
| main | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 55.000 | 54.000 | 1.000 | 1.000 | 154.000 | 141.000 | 31.000 | 31.000 | 325.000 | 305.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | abort | 10 | 3 | 169.000 | 74.000 | 17.000 | 13.000 | 391.000 | 214.000 | 133.000 | 84.000 | 813.000 | 431.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 169.000 | 94.000 | 29.000 | 25.000 | 371.000 | 267.000 | 69.000 | 69.000 | 784.000 | 546.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 129.500 | 122.500 | 17.500 | 17.500 | 303.500 | 286.000 | 122.000 | 113.500 | 631.500 | 601.500 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 62.500 | 50.500 | 8.500 | 6.000 | 161.500 | 127.500 | 40.000 | 40.000 | 313.500 | 261.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 12 | 46.000 | 45.000 | 4.500 | 4.000 | 122.000 | 114.000 | 64.500 | 58.500 | 254.500 | 238.000 |
| main | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 33.500 | 30.500 | 6.000 | 6.000 | 76.500 | 73.000 | 23.500 | 22.500 | 154.500 | 147.500 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 169.000 | 64.000 | 133.000 | 51.000 | 366.000 | 165.000 | 105.000 | 84.000 | 744.000 | 337.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 6 | 223.000 | 144.500 | 173.500 | 113.500 | 511.000 | 366.500 | 126.500 | 99.000 | 1050.000 | 742.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 8 | 126.000 | 118.000 | 90.000 | 83.500 | 293.000 | 275.500 | 117.500 | 109.000 | 609.500 | 579.500 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 11 | 32.000 | 25.000 | 25.000 | 19.000 | 61.000 | 46.000 | 12.000 | 11.000 | 133.000 | 105.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 44.500 | 42.000 | 25.000 | 24.000 | 118.500 | 108.500 | 62.000 | 57.000 | 242.500 | 223.000 |
| main | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 22.000 | 19.000 | 16.500 | 14.500 | 46.000 | 39.500 | 12.000 | 11.500 | 103.000 | 90.500 |
| main | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 101.500 | 94.000 | 4.500 | 4.500 | 228.000 | 212.000 | 65.500 | 63.500 | 441.000 | 412.500 |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 69.000 | 64.000 | 2.000 | 2.000 | 157.000 | 150.000 | 31.000 | 31.000 | 330.000 | 316.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 58.000 | 50.500 | 7.500 | 6.000 | 127.000 | 123.500 | 38.500 | 35.000 | 258.500 | 250.000 |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 29.000 | 26.500 | 6.000 | 5.000 | 68.000 | 62.500 | 18.500 | 18.000 | 129.000 | 120.500 |
| main | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 98.000 | 9.000 | 81.000 | 8.000 | 258.000 | 15.000 | 47.000 | 5.000 | 522.000 | 29.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 15.500 | 9.500 | 13.500 | 8.500 | 33.500 | 20.000 | 8.500 | 5.500 | 62.500 | 43.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 2 | 321.000 | 317.000 | 180.000 | 177.500 | 811.500 | 802.000 | 449.500 | 444.000 | 1605.500 | 1588.000 |
| main | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 15.000 | 12.000 | 11.500 | 10.500 | 28.500 | 24.000 | 7.000 | 4.000 | 58.500 | 50.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 10 | 4 | 208.000 | 105.000 | 0.000 | 0.000 | 389.000 | 194.000 | 92.000 | 57.500 | 774.000 | 384.500 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 10 | 98.500 | 91.500 | 0.000 | 0.000 | 234.500 | 219.000 | 89.000 | 84.500 | 462.000 | 435.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 1 | 69.000 | 62.000 | 0.000 | 0.000 | 132.000 | 115.000 | 17.000 | 14.000 | 287.000 | 254.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 35.000 | 34.000 | 0.000 | 0.000 | 95.500 | 90.500 | 54.500 | 48.000 | 196.000 | 187.000 |
| main | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 1 | 69.000 | 64.000 | 0.000 | 0.000 | 132.000 | 123.000 | 17.000 | 17.000 | 287.000 | 268.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | abort | 10 | 3 | 196.000 | 96.000 | 0.000 | 0.000 | 366.000 | 263.000 | 141.000 | 123.000 | 744.000 | 534.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 11 | 70.000 | 65.000 | 0.000 | 0.000 | 202.000 | 180.000 | 90.000 | 84.000 | 415.000 | 381.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 2 | 174.000 | 168.000 | 0.000 | 0.000 | 389.500 | 373.000 | 97.000 | 92.000 | 818.000 | 789.000 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 12 | 12 | 40.000 | 39.000 | 0.000 | 0.000 | 115.000 | 108.000 | 62.500 | 58.500 | 242.000 | 231.500 |
| main | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 2 | 174.000 | 169.000 | 0.000 | 0.000 | 389.500 | 377.000 | 97.000 | 93.500 | 818.000 | 796.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | abort | 10 | 3 | 196.000 | 96.000 | 6.000 | 6.000 | 366.000 | 263.000 | 141.000 | 123.000 | 744.000 | 534.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 5 | 138.000 | 131.000 | 3.000 | 3.000 | 312.000 | 295.000 | 119.000 | 112.000 | 662.000 | 630.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 72.000 | 68.500 | 3.000 | 3.000 | 181.500 | 171.500 | 55.000 | 53.000 | 365.000 | 344.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 10 | 45.000 | 43.000 | 2.000 | 2.000 | 119.000 | 112.000 | 65.500 | 60.500 | 248.000 | 233.000 |
| main | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 6 | 82.500 | 79.500 | 2.500 | 2.500 | 200.500 | 190.500 | 53.000 | 48.500 | 427.000 | 410.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | abort | 10 | 2 | 165.500 | 87.000 | 28.500 | 17.500 | 369.000 | 212.500 | 114.500 | 81.000 | 748.500 | 433.500 |
| main | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 141.000 | 9.000 | 19.000 | 3.000 | 261.000 | 15.000 | 69.000 | 4.000 | 532.000 | 28.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 2 | 140.000 | 134.500 | 17.500 | 17.500 | 324.000 | 310.500 | 147.500 | 141.000 | 671.500 | 643.500 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 62.500 | 50.500 | 8.000 | 6.000 | 164.000 | 127.500 | 41.500 | 41.500 | 333.000 | 261.000 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 10 | 52.500 | 50.500 | 7.500 | 7.000 | 150.500 | 142.500 | 79.500 | 73.000 | 312.000 | 294.500 |
| main | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 57.500 | 54.500 | 8.500 | 8.500 | 131.000 | 121.500 | 30.000 | 26.500 | 270.500 | 254.500 |
| main | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 2 | 137.500 | 131.500 | 107.500 | 103.000 | 291.000 | 274.500 | 58.000 | 53.000 | 619.500 | 590.500 |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 104.000 | 99.000 | 79.000 | 75.000 | 211.000 | 195.000 | 44.000 | 44.000 | 445.000 | 420.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | abort | 10 | 6 | 157.500 | 89.500 | 5.500 | 4.000 | 330.500 | 195.000 | 93.500 | 67.500 | 641.000 | 395.500 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 1 | 84.000 | 1.000 | 5.000 | 1.000 | 258.000 | 8.000 | 110.000 | 4.000 | 532.000 | 22.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 9 | 114.000 | 105.000 | 3.000 | 3.000 | 259.000 | 248.000 | 99.000 | 95.000 | 511.000 | 484.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 83.500 | 77.000 | 3.000 | 3.000 | 184.500 | 171.500 | 55.000 | 53.000 | 378.500 | 345.500 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 11 | 43.000 | 39.000 | 1.000 | 1.000 | 117.000 | 111.000 | 63.000 | 59.000 | 244.000 | 233.000 |
| main | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 6 | 62.000 | 59.000 | 1.000 | 1.000 | 144.500 | 136.000 | 30.000 | 26.500 | 306.000 | 286.500 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | abort | 10 | 6 | 157.500 | 89.500 | 23.500 | 16.000 | 330.500 | 195.000 | 93.500 | 67.500 | 641.000 | 395.500 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 141.000 | 9.000 | 19.000 | 3.000 | 261.000 | 15.000 | 69.000 | 4.000 | 532.000 | 28.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 9 | 114.000 | 105.000 | 17.000 | 17.000 | 259.000 | 248.000 | 99.000 | 95.000 | 511.000 | 484.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 69.500 | 58.000 | 9.500 | 7.000 | 166.000 | 127.500 | 41.500 | 41.500 | 346.500 | 262.500 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 11 | 43.000 | 39.000 | 5.000 | 4.000 | 117.000 | 111.000 | 63.000 | 59.000 | 244.000 | 233.000 |
| main | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 57.500 | 54.500 | 8.500 | 8.500 | 131.000 | 121.500 | 30.000 | 26.500 | 270.500 | 254.500 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 6 | 152.000 | 96.500 | 120.000 | 76.000 | 310.000 | 199.500 | 54.000 | 40.000 | 654.500 | 403.000 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 9 | 104.000 | 101.000 | 78.000 | 76.000 | 215.000 | 204.000 | 41.000 | 39.000 | 446.000 | 426.000 |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 9 | 66.000 | 65.000 | 52.000 | 51.000 | 132.000 | 124.000 | 23.000 | 21.000 | 272.000 | 252.000 |
| main | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 134.000 | 26.500 | 6.000 | 1.500 | 296.500 | 48.500 | 86.000 | 10.500 | 607.500 | 105.500 |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 133.000 | 125.500 | 6.000 | 6.000 | 302.000 | 286.000 | 70.000 | 66.500 | 591.500 | 563.000 |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 69.000 | 64.000 | 3.000 | 3.000 | 157.000 | 150.000 | 50.000 | 48.000 | 330.000 | 316.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 141.000 | 9.000 | 19.000 | 3.000 | 261.000 | 15.000 | 69.000 | 4.000 | 532.000 | 28.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 65.500 | 54.000 | 9.500 | 7.000 | 161.500 | 127.500 | 40.000 | 40.000 | 313.500 | 261.000 |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 32.500 | 30.500 | 6.000 | 5.500 | 76.500 | 73.000 | 23.500 | 22.000 | 154.500 | 147.500 |
| main | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 98.000 | 9.000 | 81.000 | 8.000 | 258.000 | 15.000 | 47.000 | 5.000 | 522.000 | 29.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 17.000 | 12.500 | 14.000 | 11.000 | 35.500 | 26.000 | 10.500 | 9.500 | 70.000 | 54.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 8 | 96.000 | 91.500 | 50.500 | 47.500 | 250.000 | 236.000 | 154.500 | 145.500 | 504.000 | 479.000 |
| main | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 16.000 | 13.000 | 13.500 | 11.000 | 31.500 | 25.500 | 7.000 | 4.000 | 60.500 | 50.500 |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 101.500 | 94.000 | 4.500 | 4.500 | 228.000 | 212.000 | 65.500 | 63.500 | 441.000 | 412.500 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 69.000 | 64.000 | 2.000 | 2.000 | 157.000 | 150.000 | 31.000 | 31.000 | 330.000 | 316.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 58.000 | 50.500 | 7.500 | 6.000 | 127.000 | 123.500 | 38.500 | 35.000 | 258.500 | 250.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 29.000 | 26.500 | 6.000 | 5.000 | 68.000 | 62.500 | 18.500 | 18.000 | 129.000 | 120.500 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 6 | 107.000 | 16.500 | 83.500 | 14.500 | 259.500 | 29.500 | 76.000 | 7.500 | 527.000 | 66.500 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 15.500 | 9.500 | 13.500 | 8.500 | 33.500 | 20.000 | 8.500 | 5.500 | 62.500 | 43.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 15.000 | 12.000 | 11.500 | 10.500 | 28.500 | 24.000 | 7.000 | 4.000 | 58.500 | 50.000 |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 1 | 141.000 | 9.000 | 6.000 | 1.000 | 261.000 | 15.000 | 47.000 | 2.000 | 522.000 | 28.000 |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 3 | 105.000 | 96.000 | 4.000 | 4.000 | 219.000 | 203.000 | 46.000 | 46.000 | 412.000 | 388.000 |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 117.000 | 112.000 | 2.000 | 2.000 | 220.000 | 211.000 | 31.000 | 31.000 | 477.000 | 458.000 |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 3 | 218.000 | 184.000 | 32.000 | 32.000 | 397.000 | 392.000 | 69.000 | 69.000 | 844.000 | 837.000 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 7 | 105.000 | 96.000 | 16.000 | 15.000 | 219.000 | 203.000 | 46.000 | 46.000 | 412.000 | 390.000 |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 8 | 66.500 | 63.500 | 6.500 | 6.500 | 155.000 | 148.500 | 29.500 | 26.000 | 332.000 | 318.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 4 | 223.000 | 152.500 | 178.500 | 123.500 | 511.000 | 383.000 | 126.500 | 99.000 | 1050.000 | 750.500 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 9 | 32.000 | 25.000 | 25.000 | 21.000 | 61.000 | 50.000 | 15.000 | 15.000 | 133.000 | 111.000 |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 28.000 | 24.500 | 20.500 | 19.500 | 54.000 | 48.500 | 14.000 | 14.000 | 115.000 | 95.500 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 10 | 2 | 112.500 | 5.000 | 5.500 | 1.000 | 259.500 | 11.500 | 78.500 | 3.000 | 527.000 | 25.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | operation_success | 12 | 4 | 101.500 | 94.000 | 4.500 | 4.500 | 228.000 | 212.000 | 65.500 | 63.500 | 441.000 | 412.500 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | 12 | 7 | 69.000 | 64.000 | 2.000 | 2.000 | 157.000 | 150.000 | 31.000 | 31.000 | 330.000 | 316.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 10 | 4 | 155.000 | 51.500 | 24.000 | 14.000 | 316.000 | 141.000 | 89.500 | 36.500 | 658.000 | 287.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | operation_success | 12 | 10 | 58.000 | 50.500 | 7.500 | 6.000 | 127.000 | 123.500 | 38.500 | 35.000 | 258.500 | 250.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | 12 | 10 | 29.000 | 26.500 | 6.000 | 5.000 | 68.000 | 62.500 | 18.500 | 18.000 | 129.000 | 120.500 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | 10 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 10 | 7 | 98.000 | 9.000 | 81.000 | 8.000 | 258.000 | 15.000 | 47.000 | 5.000 | 522.000 | 29.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | operation_success | 12 | 12 | 15.500 | 9.500 | 13.500 | 8.500 | 33.500 | 20.000 | 8.500 | 5.500 | 62.500 | 43.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | 12 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | 12 | 12 | 15.000 | 12.000 | 11.500 | 10.500 | 28.500 | 24.000 | 7.000 | 4.000 | 58.500 | 50.000 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 104.000 | 46.000 | 0.000 | 0.000 | 402.500 | 194.000 | 233.500 | 116.000 | 299059.500 | 144327.500 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 25.500 | 17.000 | 0.000 | 0.000 | 105.500 | 75.000 | 68.500 | 44.000 | 81200.000 | 58496.500 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 115.000 | 114.000 | 0.000 | 0.000 | 339.000 | 336.000 | 155.000 | 155.000 | 252809.000 | 252516.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 134.000 | 71.000 | 0.000 | 0.000 | 545.000 | 294.500 | 323.000 | 178.000 | 408223.500 | 224162.500 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 1 | 169.000 | 128.000 | 0.000 | 0.000 | 361.000 | 288.000 | 117.000 | 103.000 | 273324.000 | 221597.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 31.000 | 22.500 | 0.000 | 0.000 | 127.500 | 97.000 | 85.000 | 60.500 | 95491.500 | 72788.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 115.000 | 114.000 | 0.000 | 0.000 | 339.000 | 336.000 | 155.000 | 155.000 | 252809.000 | 252516.000 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 104.000 | 46.000 | 0.000 | 0.000 | 402.500 | 194.000 | 233.500 | 116.000 | 299059.500 | 144327.500 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 25.500 | 17.000 | 0.000 | 0.000 | 105.500 | 75.000 | 68.500 | 44.000 | 81200.000 | 58496.500 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 115.000 | 114.000 | 0.000 | 0.000 | 339.000 | 336.000 | 155.000 | 155.000 | 252809.000 | 252516.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 138.000 | 97.000 | 0.000 | 0.000 | 275.000 | 196.000 | 82.000 | 59.000 | 197644.000 | 140784.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 3 | 104.000 | 92.000 | 0.000 | 0.000 | 377.000 | 371.000 | 239.000 | 233.000 | 280522.000 | 278909.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 2 | 61.000 | 56.000 | 0.000 | 0.000 | 223.500 | 184.500 | 153.500 | 122.000 | 169360.000 | 138995.500 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 91.000 | 33.000 | 0.000 | 0.000 | 337.000 | 128.500 | 189.000 | 71.500 | 249558.500 | 94826.500 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 3 | 117.000 | 64.000 | 0.000 | 0.000 | 301.000 | 201.000 | 117.000 | 61.000 | 217247.000 | 151917.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 26.000 | 23.000 | 0.000 | 0.000 | 117.500 | 79.000 | 81.000 | 48.500 | 91244.500 | 61890.500 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 3 | 147.000 | 106.000 | 0.000 | 0.000 | 649.000 | 311.000 | 422.000 | 210.000 | 483925.000 | 231321.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 84.000 | 81.000 | 0.000 | 0.000 | 341.000 | 297.000 | 244.500 | 214.000 | 259250.500 | 227503.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 2 | 184.500 | 181.500 | 0.000 | 0.000 | 613.500 | 581.500 | 302.500 | 279.000 | 457662.000 | 431138.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 3 | 3 | 147.000 | 106.000 | 0.000 | 0.000 | 649.000 | 311.000 | 422.000 | 210.000 | 483925.000 | 231321.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 84.000 | 81.000 | 0.000 | 0.000 | 341.000 | 297.000 | 244.500 | 214.000 | 259250.500 | 227503.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 2 | 184.500 | 181.500 | 0.000 | 0.000 | 613.500 | 581.500 | 302.500 | 279.000 | 457662.000 | 431138.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 3 | 147.000 | 106.000 | 7.000 | 3.000 | 649.000 | 311.000 | 422.000 | 210.000 | 483925.000 | 231321.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 4 | 84.000 | 81.000 | 1.000 | 1.000 | 341.000 | 297.000 | 244.500 | 214.000 | 259250.500 | 227503.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 2 | 184.500 | 181.500 | 9.500 | 9.500 | 613.500 | 581.500 | 302.500 | 279.000 | 457662.000 | 431138.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 3 | 147.000 | 106.000 | 21.000 | 12.000 | 669.000 | 331.000 | 424.000 | 218.000 | 501076.000 | 248472.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 84.000 | 81.000 | 8.500 | 8.000 | 341.000 | 297.000 | 244.500 | 214.000 | 259250.500 | 227503.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 2 | 197.000 | 194.000 | 34.500 | 34.500 | 646.000 | 614.000 | 315.000 | 291.500 | 478542.500 | 452018.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 146.000 | 88.000 | 116.000 | 71.000 | 546.500 | 338.000 | 308.000 | 190.500 | 411615.000 | 256883.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 3 | 124.000 | 112.000 | 69.000 | 63.000 | 445.000 | 432.000 | 322.000 | 315.000 | 320412.000 | 314058.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 210.000 | 205.000 | 168.000 | 165.000 | 828.000 | 767.000 | 455.000 | 408.000 | 611331.000 | 558576.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 3 | 2 | 91.000 | 33.000 | 0.000 | 0.000 | 337.000 | 128.500 | 189.000 | 71.500 | 249558.500 | 94826.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 3 | 117.000 | 64.000 | 0.000 | 0.000 | 301.000 | 201.000 | 117.000 | 61.000 | 217247.000 | 151917.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 26.000 | 23.000 | 0.000 | 0.000 | 117.500 | 79.000 | 81.000 | 48.500 | 91244.500 | 61890.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 2 | 91.000 | 33.000 | 4.000 | 1.500 | 337.000 | 128.500 | 189.000 | 71.500 | 249558.500 | 94826.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 1 | 138.000 | 97.000 | 4.000 | 4.000 | 274.000 | 201.000 | 75.000 | 61.000 | 203644.000 | 151917.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 4 | 26.000 | 23.000 | 0.000 | 0.000 | 117.500 | 79.000 | 81.000 | 48.500 | 91244.500 | 61890.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 2 | 91.000 | 33.000 | 15.000 | 4.000 | 337.000 | 128.500 | 189.000 | 71.500 | 249558.500 | 94826.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 138.000 | 97.000 | 22.000 | 14.000 | 274.000 | 201.000 | 75.000 | 61.000 | 203644.000 | 151917.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 26.000 | 23.000 | 4.000 | 2.500 | 117.500 | 79.000 | 81.000 | 48.500 | 91244.500 | 61890.500 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 123.500 | 65.500 | 97.000 | 52.000 | 440.500 | 232.000 | 245.000 | 127.500 | 329778.000 | 175046.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 49.000 | 46.000 | 31.500 | 30.000 | 202.000 | 163.000 | 137.500 | 106.000 | 150446.000 | 120907.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 138.000 | 133.000 | 114.000 | 111.000 | 533.000 | 472.000 | 274.000 | 227.000 | 398614.000 | 345859.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 92.000 | 60.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 210.000 | 205.000 | 168.000 | 165.000 | 828.000 | 767.000 | 455.000 | 408.000 | 611331.000 | 558576.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 154.000 | 96.000 | 0.000 | 0.000 | 584.500 | 376.000 | 333.000 | 215.500 | 438871.000 | 284139.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 55.000 | 50.500 | 0.000 | 0.000 | 245.000 | 209.500 | 168.500 | 137.500 | 184964.000 | 156970.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 2 | 109.500 | 106.500 | 0.000 | 0.000 | 355.500 | 346.000 | 241.500 | 235.000 | 264540.500 | 260557.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 130.000 | 89.000 | 3.000 | 2.000 | 258.000 | 179.000 | 74.000 | 51.000 | 188898.000 | 132038.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 2 | 84.000 | 81.000 | 9.500 | 9.500 | 284.000 | 274.500 | 195.000 | 188.500 | 206410.000 | 202426.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 1 | 117.000 | 112.000 | 65.000 | 61.000 | 411.000 | 398.000 | 300.000 | 293.000 | 297056.000 | 290702.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 130.000 | 89.000 | 3.000 | 2.000 | 258.000 | 179.000 | 74.000 | 51.000 | 188898.000 | 132038.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 2 | 147.000 | 138.500 | 4.000 | 4.000 | 696.500 | 654.500 | 519.000 | 486.500 | 530034.500 | 498310.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 2 | 169.000 | 111.000 | 24.000 | 13.000 | 614.500 | 406.000 | 342.000 | 224.500 | 455723.500 | 300991.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 44.000 | 3.000 | 9.000 | 1.000 | 84.000 | 11.000 | 22.000 | 8.000 | 56199.000 | 4472.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 63.500 | 55.000 | 9.000 | 7.500 | 252.000 | 213.000 | 173.000 | 141.500 | 187476.000 | 157937.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 138.000 | 97.000 | 111.000 | 79.000 | 275.000 | 196.000 | 82.000 | 59.000 | 197644.000 | 140784.000 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 73.500 | 69.000 | 45.000 | 42.500 | 279.500 | 244.000 | 196.000 | 164.500 | 211413.500 | 183419.500 |
| main | nv_phenom_v2_p0.9 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 0.000 | 0.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 122.500 | 119.500 | 0.000 | 0.000 | 457.500 | 422.000 | 312.500 | 281.500 | 338772.500 | 310778.500 |
| main | nv_phenom_v2_p0.9 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 2 | 120.000 | 117.000 | 0.000 | 0.000 | 383.500 | 374.000 | 259.500 | 253.000 | 286727.000 | 282743.500 |
| main | nv_phenom_v2_p0.9 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 2 | 126.500 | 123.500 | 2.000 | 2.000 | 414.500 | 405.000 | 284.000 | 277.500 | 304728.500 | 300745.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 3 | 124.000 | 123.000 | 12.000 | 12.000 | 377.000 | 371.000 | 251.000 | 244.000 | 280522.000 | 278909.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 2 | 138.500 | 133.500 | 77.500 | 74.000 | 521.500 | 482.500 | 370.500 | 339.000 | 381662.500 | 351298.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 3 | 104.000 | 99.000 | 0.000 | 0.000 | 349.000 | 336.000 | 251.000 | 244.000 | 261053.000 | 254699.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 19.000 | 10.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 104.000 | 101.000 | 11.000 | 10.500 | 383.500 | 348.000 | 270.000 | 238.500 | 284285.500 | 256291.500 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 92.000 | 60.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 114.000 | 105.500 | 63.500 | 58.500 | 418.000 | 382.500 | 284.500 | 253.500 | 312450.500 | 284456.500 |
| main | nv_phenom_v2_p0.9 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 108.000 | 50.000 | 0.000 | 0.000 | 412.500 | 204.000 | 237.500 | 120.000 | 307635.000 | 152903.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 63.500 | 56.000 | 0.000 | 0.000 | 282.500 | 247.000 | 194.500 | 163.500 | 216041.000 | 188047.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 0.000 | 0.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 98.000 | 89.500 | 0.000 | 0.000 | 353.500 | 318.000 | 242.500 | 211.500 | 265896.000 | 237902.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 1 | 175.000 | 134.000 | 5.000 | 5.000 | 373.000 | 300.000 | 118.000 | 104.000 | 281143.000 | 229416.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 2 | 104.000 | 99.000 | 1.000 | 1.000 | 396.500 | 357.500 | 282.500 | 251.000 | 294397.500 | 264033.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 19.000 | 10.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 98.000 | 89.500 | 10.500 | 10.000 | 373.000 | 337.500 | 253.500 | 222.500 | 279495.500 | 251501.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 117.000 | 76.000 | 92.000 | 60.000 | 232.000 | 153.000 | 68.000 | 45.000 | 175631.000 | 118771.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 98.000 | 89.500 | 53.000 | 48.000 | 373.000 | 337.500 | 253.500 | 222.500 | 279495.500 | 251501.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 200.000 | 195.000 | 163.000 | 160.000 | 769.000 | 708.000 | 413.000 | 366.000 | 569191.000 | 516436.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 2 | 133.500 | 75.500 | 5.500 | 3.000 | 517.000 | 308.500 | 297.000 | 179.500 | 386724.500 | 231992.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 1 | 175.000 | 134.000 | 5.000 | 5.000 | 373.000 | 300.000 | 118.000 | 104.000 | 281143.000 | 229416.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 4 | 67.500 | 60.000 | 1.000 | 1.000 | 282.500 | 247.000 | 194.500 | 165.500 | 216041.000 | 188047.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 2 | 108.000 | 50.000 | 15.500 | 4.500 | 412.500 | 204.000 | 237.500 | 120.000 | 307635.000 | 152903.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 4 | 63.500 | 56.000 | 8.500 | 7.500 | 282.500 | 247.000 | 194.500 | 163.500 | 216041.000 | 188047.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 2 | 123.500 | 65.500 | 98.500 | 53.500 | 494.500 | 286.000 | 291.000 | 173.500 | 374099.500 | 219367.500 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 4 | 63.500 | 56.000 | 37.000 | 33.500 | 282.500 | 247.000 | 194.500 | 163.500 | 216041.000 | 188047.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 200.000 | 195.000 | 163.000 | 160.000 | 769.000 | 708.000 | 413.000 | 366.000 | 569191.000 | 516436.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 90.000 | 78.000 | 13.000 | 11.000 | 449.000 | 381.000 | 285.000 | 233.000 | 338658.000 | 284121.000 |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 200.000 | 195.000 | 163.000 | 160.000 | 769.000 | 708.000 | 413.000 | 366.000 | 569191.000 | 516436.000 |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 200.000 | 195.000 | 163.000 | 160.000 | 769.000 | 708.000 | 413.000 | 366.000 | 569191.000 | 516436.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 322.000 | 247.000 | 45.000 | 32.000 | 1443.000 | 1105.000 | 874.000 | 662.000 | 1085923.000 | 833319.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 2 | 226.500 | 221.500 | 178.500 | 175.000 | 745.000 | 708.000 | 357.000 | 331.500 | 541193.500 | 511639.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 1 | 104.000 | 99.000 | 11.000 | 10.000 | 444.000 | 379.000 | 314.000 | 258.000 | 327742.000 | 273367.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 1 | 200.000 | 195.000 | 163.000 | 160.000 | 769.000 | 708.000 | 413.000 | 366.000 | 569191.000 | 516436.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | 4 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 0.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 9.000 | 6.000 | 0.000 | 0.000 | 38.000 | 19.000 | 23.000 | 14.500 | 34711.000 | 17930.500 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 5 | 2 | 144.000 | 40.500 | 0.000 | 0.000 | 359.000 | 81.500 | 115.000 | 17.000 | 265026.500 | 58482.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 6 | 16.000 | 12.000 | 0.000 | 0.000 | 85.500 | 43.000 | 66.500 | 30.500 | 56783.000 | 30858.500 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 0.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 9.000 | 6.000 | 0.000 | 0.000 | 38.000 | 19.000 | 23.000 | 14.500 | 34711.000 | 17930.500 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 5 | 1 | 138.000 | 97.000 | 0.000 | 0.000 | 256.000 | 183.000 | 63.000 | 46.000 | 182429.000 | 133572.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 4 | 114.000 | 113.000 | 0.000 | 0.000 | 466.500 | 449.500 | 324.500 | 307.500 | 350018.500 | 337689.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 5 | 1 | 206.000 | 74.000 | 0.000 | 0.000 | 404.000 | 136.000 | 79.000 | 22.000 | 281127.000 | 91640.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 4 | 45.500 | 41.000 | 0.000 | 0.000 | 144.000 | 129.000 | 98.500 | 88.000 | 105742.500 | 93200.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 0.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 9.000 | 6.000 | 0.000 | 0.000 | 38.000 | 19.000 | 23.000 | 14.500 | 34711.000 | 17930.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 5 | 3 | 147.000 | 74.000 | 0.000 | 0.000 | 404.000 | 200.000 | 79.000 | 48.000 | 281127.000 | 145390.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 5 | 90.000 | 87.000 | 0.000 | 0.000 | 382.000 | 314.000 | 271.000 | 210.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 5 | 3 | 147.000 | 74.000 | 0.000 | 0.000 | 404.000 | 200.000 | 79.000 | 48.000 | 281127.000 | 145390.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 5 | 90.000 | 87.000 | 0.000 | 0.000 | 382.000 | 314.000 | 271.000 | 210.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 5 | 3 | 147.000 | 74.000 | 7.000 | 5.000 | 404.000 | 200.000 | 79.000 | 48.000 | 281127.000 | 145390.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 5 | 90.000 | 87.000 | 2.000 | 2.000 | 382.000 | 314.000 | 271.000 | 210.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 5 | 3 | 169.000 | 94.000 | 37.000 | 17.000 | 404.000 | 200.000 | 79.000 | 48.000 | 281127.000 | 145390.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 5 | 92.000 | 87.000 | 7.000 | 6.000 | 382.000 | 314.000 | 271.000 | 210.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 5 | 3 | 169.000 | 94.000 | 144.000 | 80.000 | 404.000 | 200.000 | 79.000 | 48.000 | 281127.000 | 145390.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 5 | 92.000 | 87.000 | 52.000 | 49.000 | 382.000 | 314.000 | 271.000 | 210.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 0.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 9.000 | 6.000 | 0.000 | 0.000 | 38.000 | 19.000 | 23.000 | 14.500 | 34711.000 | 17930.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 3.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 8 | 11.000 | 10.000 | 1.000 | 0.500 | 55.000 | 28.500 | 35.500 | 14.500 | 41864.500 | 25539.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 13.000 | 0.000 | 209.000 | 9.000 | 61.000 | 0.000 | 154889.000 | 2462.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 1 | 265.000 | 198.000 | 27.000 | 22.000 | 866.000 | 674.000 | 388.000 | 307.000 | 644474.000 | 499460.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 8 | 16.000 | 14.000 | 2.000 | 2.000 | 73.500 | 48.000 | 53.500 | 29.000 | 52067.000 | 36731.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 243.000 | 238.500 | 37.500 | 36.500 | 640.500 | 604.000 | 217.500 | 188.500 | 472320.500 | 450617.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 92.000 | 17.000 | 77.000 | 13.000 | 285.000 | 50.000 | 92.000 | 17.000 | 203799.000 | 35765.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 31.000 | 26.500 | 15.500 | 15.500 | 105.000 | 94.000 | 63.500 | 53.500 | 78841.500 | 65146.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 1 | 265.000 | 198.000 | 27.000 | 22.000 | 866.000 | 674.000 | 388.000 | 307.000 | 644474.000 | 499460.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 243.000 | 238.500 | 37.500 | 36.500 | 640.500 | 604.000 | 217.500 | 188.500 | 472320.500 | 450617.500 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 78.000 | 4.000 | 0.000 | 0.000 | 271.000 | 9.000 | 61.000 | 0.000 | 200618.000 | 2462.000 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 31.000 | 26.500 | 0.000 | 0.000 | 116.500 | 97.500 | 74.000 | 59.000 | 81561.000 | 69162.000 |
| main | nv_phenom_v2_p1 | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | abort | 5 | 3 | 156.000 | 37.000 | 0.000 | 0.000 | 306.000 | 77.000 | 61.000 | 22.000 | 219092.000 | 56312.000 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 65.500 | 64.500 | 0.000 | 0.000 | 211.500 | 203.500 | 128.500 | 122.000 | 154278.000 | 151140.000 |
| main | nv_phenom_v2_p1 | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 6 | 100.500 | 98.000 | 4.000 | 4.000 | 390.500 | 365.000 | 267.500 | 246.500 | 290542.500 | 281638.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | abort | 5 | 1 | 196.000 | 64.000 | 44.000 | 14.000 | 381.000 | 113.000 | 74.000 | 17.000 | 270686.000 | 81199.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 5 | 105.000 | 101.000 | 11.000 | 10.000 | 382.000 | 314.000 | 271.000 | 227.000 | 287456.000 | 246955.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 6 | 96.000 | 91.500 | 53.000 | 51.500 | 350.500 | 331.500 | 250.500 | 231.000 | 257524.500 | 243670.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | abort | 5 | 2 | 124.000 | 20.500 | 6.500 | 2.000 | 321.500 | 44.000 | 108.500 | 10.500 | 239229.500 | 32685.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 6 | 87.500 | 83.000 | 3.000 | 3.000 | 340.500 | 318.000 | 250.500 | 231.000 | 253304.000 | 235245.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | abort | 5 | 4 | 132.000 | 36.500 | 18.000 | 3.500 | 311.000 | 102.000 | 96.500 | 30.000 | 226719.000 | 69262.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 7 | 61.000 | 56.000 | 10.000 | 9.000 | 236.000 | 223.000 | 134.000 | 126.000 | 169940.000 | 157927.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | abort | 5 | 4 | 91.000 | 19.000 | 75.000 | 15.000 | 247.000 | 47.000 | 76.500 | 14.500 | 179344.000 | 35312.000 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 63.000 | 60.000 | 36.000 | 34.000 | 191.500 | 176.500 | 118.500 | 109.000 | 137856.000 | 125313.500 |
| main | nv_phenom_v2_p1 | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 3 | 153.000 | 152.000 | 118.000 | 118.000 | 394.000 | 387.000 | 103.000 | 102.000 | 289259.000 | 285943.000 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 3 | 92.000 | 89.000 | 52.000 | 52.000 | 495.000 | 467.000 | 364.000 | 336.000 | 365719.000 | 342673.000 |
| main | nv_phenom_v2_p1 | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 207.500 | 203.000 | 168.000 | 165.000 | 566.500 | 530.000 | 196.500 | 167.500 | 415163.500 | 393460.500 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 5 | 4 | 108.000 | 29.500 | 0.000 | 0.000 | 317.000 | 58.000 | 78.500 | 12.000 | 221180.500 | 42158.000 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 7 | 90.000 | 88.000 | 0.000 | 0.000 | 331.000 | 263.000 | 203.000 | 173.000 | 235437.000 | 197536.000 |
| main | nv_phenom_v2_p1 | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 5 | 2 | 193.500 | 90.000 | 0.000 | 0.000 | 565.000 | 287.500 | 220.000 | 122.000 | 420528.000 | 213983.500 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 6 | 104.000 | 99.000 | 0.000 | 0.000 | 364.500 | 353.000 | 250.500 | 233.500 | 274640.500 | 267298.000 |
| main | nv_phenom_v2_p1 | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | abort | 5 | 2 | 162.500 | 59.000 | 9.000 | 4.500 | 467.000 | 189.500 | 176.000 | 78.000 | 344754.000 | 138209.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 6 | 97.500 | 95.000 | 3.000 | 3.000 | 351.500 | 342.000 | 232.000 | 223.500 | 255261.500 | 248448.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 219.000 | 214.000 | 8.000 | 8.000 | 693.000 | 627.000 | 274.000 | 217.000 | 514857.000 | 474767.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | abort | 5 | 3 | 156.000 | 76.000 | 37.000 | 12.000 | 306.000 | 146.000 | 61.000 | 38.000 | 219092.000 | 109408.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 6 | 109.000 | 106.500 | 12.500 | 12.500 | 364.500 | 353.000 | 250.500 | 242.000 | 274640.500 | 267298.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | abort | 5 | 1 | 196.000 | 64.000 | 169.000 | 53.000 | 381.000 | 113.000 | 74.000 | 17.000 | 270686.000 | 81199.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 6 | 109.000 | 106.500 | 61.000 | 59.500 | 387.500 | 367.000 | 272.500 | 239.000 | 294982.000 | 278869.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 5 | 4 | 108.000 | 29.500 | 5.000 | 1.500 | 317.000 | 58.000 | 78.500 | 12.000 | 221180.500 | 42158.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 7 | 92.000 | 89.000 | 2.000 | 2.000 | 334.000 | 328.000 | 208.000 | 200.000 | 244831.000 | 232818.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 5 | 4 | 98.000 | 35.000 | 20.000 | 8.000 | 289.500 | 60.500 | 70.500 | 13.000 | 202773.000 | 44201.500 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 7 | 104.000 | 99.000 | 12.000 | 11.000 | 334.000 | 328.000 | 215.000 | 204.000 | 244831.000 | 232818.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 5 | 4 | 120.000 | 40.500 | 98.500 | 32.500 | 337.500 | 91.000 | 80.500 | 20.500 | 236960.500 | 61765.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 7 | 90.000 | 87.000 | 52.000 | 49.000 | 296.000 | 290.000 | 197.000 | 191.000 | 217956.000 | 216343.000 |
| main | nv_phenom_v2_p1 | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_meta | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 92.000 | 17.000 | 0.000 | 0.000 | 245.000 | 50.000 | 77.000 | 16.000 | 167508.000 | 35765.000 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 52.500 | 47.500 | 0.000 | 0.000 | 200.000 | 157.500 | 131.000 | 102.500 | 140149.500 | 113363.000 |
| main | nv_phenom_v2_p1 | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | abort | 5 | 3 | 169.000 | 63.000 | 0.000 | 0.000 | 366.000 | 126.000 | 68.000 | 31.000 | 260030.000 | 91958.000 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 79.500 | 76.500 | 0.000 | 0.000 | 248.500 | 217.000 | 174.500 | 138.500 | 174826.000 | 153191.000 |
| main | nv_phenom_v2_p1 | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | abort | 5 | 3 | 196.000 | 116.000 | 9.000 | 6.000 | 381.000 | 293.000 | 81.000 | 64.000 | 270686.000 | 211967.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 7 | 78.000 | 73.000 | 2.000 | 2.000 | 331.000 | 263.000 | 221.000 | 173.000 | 238037.000 | 197536.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | abort | 5 | 3 | 191.000 | 76.000 | 40.000 | 14.000 | 381.000 | 146.000 | 74.000 | 38.000 | 270686.000 | 109408.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 7 | 90.000 | 87.000 | 10.000 | 10.000 | 334.000 | 314.000 | 221.000 | 210.000 | 246845.000 | 245232.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | abort | 5 | 1 | 196.000 | 64.000 | 169.000 | 53.000 | 381.000 | 113.000 | 74.000 | 17.000 | 270686.000 | 81199.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 6 | 92.000 | 87.000 | 51.500 | 48.000 | 332.000 | 313.500 | 232.000 | 212.500 | 245636.500 | 238294.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 190.000 | 186.000 | 148.000 | 145.000 | 413.000 | 406.000 | 108.000 | 107.000 | 306039.000 | 302723.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | abort | 5 | 5 | 104.000 | 17.000 | 5.000 | 2.000 | 277.000 | 50.000 | 87.000 | 17.000 | 189543.000 | 35765.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 8 | 61.000 | 56.000 | 2.000 | 1.000 | 225.000 | 182.500 | 154.000 | 118.000 | 158958.000 | 132171.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | abort | 5 | 5 | 92.000 | 17.000 | 15.000 | 2.000 | 277.000 | 50.000 | 87.000 | 17.000 | 189543.000 | 35765.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 8 | 61.000 | 56.000 | 8.000 | 7.500 | 225.000 | 182.500 | 154.000 | 118.000 | 158958.000 | 132171.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 104.000 | 17.000 | 85.000 | 13.000 | 285.000 | 50.000 | 92.000 | 17.000 | 203799.000 | 35765.000 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 67.500 | 64.500 | 39.500 | 37.500 | 248.500 | 206.000 | 174.500 | 138.500 | 174826.000 | 148039.500 |
| main | nv_phenom_v2_p1 | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 190.000 | 186.000 | 148.000 | 145.000 | 413.000 | 406.000 | 108.000 | 107.000 | 306039.000 | 302723.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 234.000 | 229.000 | 8.000 | 8.000 | 718.000 | 652.000 | 279.000 | 222.000 | 527939.000 | 487849.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 156.000 | 152.000 | 27.000 | 26.000 | 330.000 | 323.000 | 83.000 | 82.000 | 240229.000 | 236913.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 1 | 124.000 | 123.000 | 77.000 | 77.000 | 387.000 | 381.000 | 249.000 | 243.000 | 287204.000 | 285591.000 |
| main | nv_phenom_v2_p1 | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 3 | 141.000 | 137.000 | 108.000 | 105.000 | 307.000 | 300.000 | 81.000 | 80.000 | 221956.000 | 218640.000 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 0.000 | 0.000 | 209.000 | 15.000 | 74.000 | 2.000 | 154889.000 | 8010.000 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 8 | 43.500 | 39.000 | 0.000 | 0.000 | 141.000 | 127.000 | 97.500 | 81.500 | 106236.000 | 88573.000 |
| main | nv_phenom_v2_p1 | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 48.500 | 47.500 | 0.000 | 0.000 | 279.000 | 273.000 | 172.500 | 170.500 | 217790.000 | 212825.000 |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | abort | 5 | 4 | 96.500 | 37.000 | 5.000 | 1.500 | 271.000 | 66.500 | 67.500 | 9.500 | 190153.000 | 47089.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 7 | 43.000 | 39.000 | 1.000 | 1.000 | 137.000 | 115.000 | 92.000 | 77.000 | 101091.000 | 79194.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | abort | 5 | 5 | 71.000 | 4.000 | 13.000 | 1.000 | 209.000 | 15.000 | 74.000 | 2.000 | 154889.000 | 8010.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 7 | 30.000 | 26.000 | 2.000 | 2.000 | 124.000 | 109.000 | 92.000 | 64.000 | 85363.000 | 78045.000 |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 2 | 119.500 | 114.500 | 68.500 | 65.000 | 462.000 | 419.500 | 323.500 | 287.500 | 347077.500 | 320291.000 |
| main | nv_phenom_v2_p1 | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 3 | 123.000 | 119.000 | 95.000 | 92.000 | 262.000 | 255.000 | 61.000 | 60.000 | 187207.000 | 183891.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 190.500 | 185.500 | 9.500 | 9.500 | 539.000 | 501.500 | 196.000 | 167.500 | 393235.000 | 371718.500 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 135.000 | 134.000 | 22.000 | 22.000 | 579.000 | 574.000 | 304.000 | 303.000 | 430556.000 | 426863.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 1 | 400.000 | 268.000 | 357.000 | 241.000 | 782.000 | 516.000 | 138.000 | 85.000 | 562274.000 | 374057.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 1 | 115.000 | 114.000 | 72.000 | 72.000 | 365.000 | 359.000 | 235.000 | 229.000 | 273135.000 | 271522.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 2 | 230.500 | 226.000 | 188.500 | 185.500 | 624.000 | 587.500 | 215.500 | 186.500 | 463829.000 | 442126.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 264.000 | 259.000 | 11.000 | 11.000 | 813.000 | 747.000 | 325.000 | 268.000 | 603037.000 | 562947.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 1 | 265.000 | 198.000 | 27.000 | 22.000 | 866.000 | 674.000 | 388.000 | 307.000 | 644474.000 | 499460.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 2 | 167.500 | 163.000 | 22.500 | 21.500 | 586.000 | 547.000 | 363.000 | 329.000 | 439493.000 | 416911.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 1 | 264.000 | 259.000 | 40.000 | 39.000 | 813.000 | 747.000 | 325.000 | 268.000 | 603037.000 | 562947.000 |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 5 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | 8 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | const | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | const | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | const | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | const | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 235.000 | 146.000 | 0.000 | 0.000 | 523.000 | 343.000 | 135.000 | 97.000 | 1052.000 | 706.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | cusum_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | ewma_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 38.000 | 36.000 | 0.000 | 0.000 | 89.000 | 83.000 | 53.000 | 48.000 | 194.000 | 187.000 |
| ood | ideal | ewma_src | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | fail_rate_agg | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 0.000 | 0.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 187.000 | 185.000 | 0.000 | 0.000 | 491.000 | 486.000 | 288.000 | 284.000 | 947.000 | 941.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 187.000 | 185.000 | 0.000 | 0.000 | 491.000 | 486.000 | 288.000 | 284.000 | 947.000 | 941.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 1 | 187.000 | 185.000 | 6.000 | 6.000 | 491.000 | 486.000 | 288.000 | 284.000 | 947.000 | 941.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 1 | 187.000 | 185.000 | 14.000 | 14.000 | 491.000 | 486.000 | 288.000 | 284.000 | 947.000 | 941.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 187.000 | 185.000 | 100.000 | 99.000 | 491.000 | 486.000 | 288.000 | 284.000 | 947.000 | 941.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 38.000 | 36.000 | 34.000 | 33.000 | 78.000 | 74.000 | 12.000 | 12.000 | 168.000 | 164.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 0.000 | 0.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 9.000 | 3.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 1.000 | 1.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 36.000 | 17.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 4.000 | 3.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 47.000 | 45.000 | 11.000 | 11.000 | 91.000 | 87.000 | 14.000 | 14.000 | 206.000 | 202.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 138.000 | 63.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 1 | 155.000 | 66.000 | 135.000 | 60.000 | 338.000 | 160.000 | 74.000 | 40.000 | 683.000 | 341.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 18.000 | 17.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 19.000 | 17.000 | 17.000 | 16.000 | 36.000 | 32.000 | 5.000 | 5.000 | 77.000 | 73.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 21.000 | 19.000 | 0.000 | 0.000 | 51.000 | 46.000 | 32.000 | 28.000 | 95.000 | 89.000 |
| ood | ideal | ml_knn_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 0.000 | 0.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 2 | 29.500 | 28.000 | 0.000 | 0.000 | 68.500 | 64.000 | 40.500 | 36.500 | 127.000 | 122.000 |
| ood | ideal | ml_knn_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 187.000 | 98.000 | 10.000 | 4.000 | 418.000 | 238.000 | 109.000 | 71.000 | 853.000 | 507.000 |
| ood | ideal | ml_knn_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 1.000 | 1.000 | 89.000 | 83.000 | 53.000 | 48.000 | 194.000 | 187.000 |
| ood | ideal | ml_knn_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 170.000 | 81.000 | 37.000 | 18.000 | 388.000 | 208.000 | 107.000 | 69.000 | 781.000 | 435.000 |
| ood | ideal | ml_knn_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 2 | 44.500 | 43.000 | 4.000 | 4.000 | 109.500 | 105.000 | 61.000 | 57.000 | 202.000 | 197.000 |
| ood | ideal | ml_knn_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 32.000 | 30.500 | 6.500 | 6.500 | 68.500 | 66.000 | 17.000 | 17.000 | 127.000 | 124.000 |
| ood | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 126.000 | 51.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_knn_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 23.000 | 21.000 | 13.000 | 12.000 | 57.000 | 51.000 | 37.000 | 32.000 | 116.000 | 109.000 |
| ood | ideal | ml_knn_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 16.500 | 15.000 | 14.500 | 14.000 | 32.000 | 29.500 | 6.000 | 6.000 | 55.000 | 52.000 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 9.000 | 3.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 1.000 | 1.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_knn_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 36.000 | 17.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 4.000 | 3.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_knn_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 32.000 | 30.500 | 6.500 | 6.500 | 68.500 | 66.000 | 17.000 | 17.000 | 127.000 | 124.000 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 138.000 | 63.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 21.000 | 19.000 | 12.000 | 11.000 | 51.000 | 46.000 | 32.000 | 28.000 | 95.000 | 89.000 |
| ood | ideal | ml_knn_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 14.000 | 12.500 | 12.000 | 11.500 | 27.000 | 24.500 | 6.000 | 6.000 | 47.000 | 44.000 |
| ood | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_knn_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 0.000 | 0.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 23.000 | 21.000 | 0.000 | 0.000 | 57.000 | 51.000 | 37.000 | 32.000 | 116.000 | 109.000 |
| ood | ideal | ml_lr_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 0.000 | 0.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 23.000 | 21.000 | 0.000 | 0.000 | 57.000 | 51.000 | 32.000 | 28.000 | 112.000 | 108.000 |
| ood | ideal | ml_lr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 189.000 | 187.000 | 0.000 | 0.000 | 404.000 | 401.000 | 91.000 | 91.000 | 773.000 | 769.000 |
| ood | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 8.000 | 2.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_lr_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 27.000 | 26.000 | 1.000 | 1.000 | 60.000 | 56.000 | 32.000 | 28.000 | 112.000 | 108.000 |
| ood | ideal | ml_lr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 189.000 | 187.000 | 4.000 | 4.000 | 404.000 | 401.000 | 91.000 | 91.000 | 773.000 | 769.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 155.000 | 66.000 | 34.000 | 15.000 | 357.000 | 177.000 | 99.000 | 61.000 | 716.000 | 370.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 36.000 | 6.000 | 6.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_lr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 2 | 33.500 | 32.000 | 21.000 | 20.500 | 78.000 | 73.500 | 41.500 | 37.500 | 148.000 | 143.000 |
| ood | ideal | ml_lr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 23.000 | 21.000 | 21.000 | 20.000 | 44.000 | 40.000 | 5.000 | 5.000 | 91.000 | 87.000 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 155.000 | 66.000 | 8.000 | 2.000 | 357.000 | 177.000 | 99.000 | 61.000 | 716.000 | 370.000 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 36.000 | 1.000 | 1.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_lr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 187.000 | 98.000 | 42.000 | 23.000 | 418.000 | 238.000 | 109.000 | 71.000 | 853.000 | 507.000 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 36.000 | 6.000 | 6.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_lr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 252.000 | 163.000 | 213.000 | 138.000 | 565.000 | 385.000 | 149.000 | 111.000 | 1132.000 | 786.000 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 47.000 | 45.000 | 28.000 | 27.000 | 104.000 | 98.000 | 62.000 | 57.000 | 233.000 | 226.000 |
| ood | ideal | ml_lr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 19.000 | 17.000 | 17.000 | 16.000 | 36.000 | 32.000 | 5.000 | 5.000 | 77.000 | 73.000 |
| ood | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_lr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 14.000 | 12.000 | 8.000 | 7.000 | 32.000 | 27.000 | 20.000 | 16.000 | 61.000 | 55.000 |
| ood | ideal | ml_lr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 19.000 | 17.000 | 17.000 | 16.000 | 36.000 | 32.000 | 2.000 | 2.000 | 77.000 | 73.000 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | ml_nb_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 170.000 | 81.000 | 0.000 | 0.000 | 388.000 | 208.000 | 107.000 | 69.000 | 781.000 | 435.000 |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 26.000 | 24.000 | 0.000 | 0.000 | 67.000 | 62.000 | 44.000 | 40.000 | 121.000 | 115.000 |
| ood | ideal | ml_nb_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 170.000 | 81.000 | 9.000 | 3.000 | 388.000 | 208.000 | 107.000 | 69.000 | 781.000 | 435.000 |
| ood | ideal | ml_nb_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 26.000 | 24.000 | 0.000 | 0.000 | 67.000 | 62.000 | 44.000 | 40.000 | 121.000 | 115.000 |
| ood | ideal | ml_nb_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 170.000 | 81.000 | 37.000 | 18.000 | 388.000 | 208.000 | 107.000 | 69.000 | 781.000 | 435.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 3.000 | 2.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_nb_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 138.000 | 63.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_nb_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 68.000 | 19.500 | 58.000 | 17.000 | 137.000 | 40.500 | 27.500 | 9.500 | 263.000 | 78.500 |
| ood | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 21.000 | 21.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_nb_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 9.000 | 3.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 0.000 | 0.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | ml_nb_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 36.000 | 17.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 3.000 | 2.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | ml_nb_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 138.000 | 63.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 82.000 | 33.500 | 70.500 | 29.500 | 167.500 | 71.000 | 34.000 | 16.000 | 330.000 | 145.500 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 19.000 | 17.000 | 11.000 | 10.000 | 46.000 | 40.000 | 29.000 | 24.000 | 95.000 | 88.000 |
| ood | ideal | ml_nb_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| ood | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_nb_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 38.000 | 37.000 | 21.000 | 21.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_nb_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 0.000 | 0.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 32.000 | 30.000 | 0.000 | 0.000 | 86.000 | 81.000 | 49.000 | 45.000 | 155.000 | 149.000 |
| ood | ideal | ml_tree_ctrl_full | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 0.000 | 0.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 0.000 | 0.000 | 89.000 | 83.000 | 53.000 | 48.000 | 194.000 | 187.000 |
| ood | ideal | ml_tree_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 189.000 | 187.000 | 0.000 | 0.000 | 404.000 | 401.000 | 91.000 | 91.000 | 773.000 | 769.000 |
| ood | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 149.000 | 60.000 | 8.000 | 2.000 | 336.000 | 156.000 | 95.000 | 57.000 | 670.000 | 324.000 |
| ood | ideal | ml_tree_joint | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 1.000 | 1.000 | 89.000 | 83.000 | 53.000 | 48.000 | 194.000 | 187.000 |
| ood | ideal | ml_tree_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 189.000 | 187.000 | 4.000 | 4.000 | 404.000 | 401.000 | 91.000 | 91.000 | 773.000 | 769.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 155.000 | 66.000 | 34.000 | 15.000 | 357.000 | 177.000 | 99.000 | 61.000 | 716.000 | 370.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 336.000 | 247.000 | 61.000 | 47.000 | 716.000 | 538.000 | 171.000 | 137.000 | 1476.000 | 1134.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 6.000 | 6.000 | 89.000 | 83.000 | 53.000 | 48.000 | 194.000 | 187.000 |
| ood | ideal | ml_tree_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 23.000 | 21.000 | 5.000 | 5.000 | 44.000 | 40.000 | 5.000 | 5.000 | 91.000 | 87.000 |
| ood | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 109.000 | 107.000 | 89.000 | 88.000 | 229.000 | 226.000 | 51.000 | 51.000 | 427.000 | 423.000 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 9.000 | 3.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 1.000 | 1.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_tree_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | abort | 3 | 1 | 164.000 | 75.000 | 36.000 | 17.000 | 376.000 | 196.000 | 107.000 | 69.000 | 756.000 | 410.000 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 336.000 | 247.000 | 61.000 | 47.000 | 716.000 | 538.000 | 171.000 | 137.000 | 1476.000 | 1134.000 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 3 | 38.000 | 37.000 | 4.000 | 3.000 | 86.000 | 82.000 | 49.000 | 45.000 | 159.000 | 155.000 |
| ood | ideal | ml_tree_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 23.000 | 21.000 | 5.000 | 5.000 | 44.000 | 40.000 | 5.000 | 5.000 | 91.000 | 87.000 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 1 | 99.000 | 10.000 | 85.000 | 10.000 | 199.000 | 21.000 | 39.000 | 5.000 | 385.000 | 43.000 |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 61.000 | 59.000 | 51.000 | 50.000 | 132.000 | 129.000 | 33.000 | 33.000 | 244.000 | 240.000 |
| ood | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 329.000 | 240.000 | 60.000 | 46.000 | 697.000 | 519.000 | 163.000 | 129.000 | 1444.000 | 1102.000 |
| ood | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 23.000 | 21.000 | 5.000 | 5.000 | 44.000 | 40.000 | 5.000 | 5.000 | 91.000 | 87.000 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | ml_tree_quantum | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 1 | 124.000 | 122.000 | 71.000 | 70.000 | 303.000 | 298.000 | 163.000 | 159.000 | 550.000 | 544.000 |
| ood | ideal | ml_tree_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 19.000 | 17.000 | 17.000 | 16.000 | 36.000 | 32.000 | 2.000 | 2.000 | 77.000 | 73.000 |
| ood | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | parity_cusum_src | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| ood | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 336.000 | 247.000 | 61.000 | 47.000 | 716.000 | 538.000 | 171.000 | 137.000 | 1476.000 | 1134.000 |
| ood | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 18.000 | 16.500 | 3.500 | 3.500 | 35.000 | 32.000 | 3.500 | 3.500 | 68.500 | 65.500 |
| ood | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 84.000 | 35.500 | 72.500 | 31.500 | 177.000 | 80.500 | 37.000 | 19.000 | 348.000 | 163.500 |
| ood | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | qst_agg | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 2 | 68.000 | 66.000 | 55.000 | 54.000 | 136.000 | 132.500 | 26.500 | 26.500 | 258.500 | 254.500 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | 3 | 1 | 13.000 | 12.000 | 1.000 | 1.000 | 26.000 | 24.000 | 5.000 | 5.000 | 46.000 | 44.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | 3 | 1 | 252.000 | 163.000 | 47.000 | 33.000 | 536.000 | 358.000 | 122.000 | 88.000 | 1097.000 | 755.000 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 3.000 | 3.000 | 26.000 | 24.000 | 5.000 | 5.000 | 50.000 | 46.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | 3 | 2 | 59.000 | 10.500 | 50.500 | 9.500 | 118.000 | 21.500 | 21.500 | 3.500 | 224.000 | 39.500 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | 3 | 0 |  |  |  |  |  |  |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | 3 | 3 | 14.000 | 12.000 | 12.000 | 11.000 | 26.000 | 23.000 | 2.000 | 2.000 | 50.000 | 46.000 |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | 16 | 15 | 30.000 | 25.000 | 0.000 | 0.000 | 87.000 | 74.000 | 58.000 | 44.000 | 177.000 | 152.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 2 | 100.000 | 99.000 | 0.000 | 0.000 | 266.000 | 262.000 | 90.000 | 90.000 | 571.000 | 564.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 38.000 | 31.500 | 0.000 | 0.000 | 104.000 | 86.500 | 68.500 | 62.500 | 200.000 | 178.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 2 | 88.000 | 87.000 | 0.000 | 0.000 | 241.000 | 237.000 | 83.000 | 83.000 | 520.000 | 513.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 30.000 | 26.000 | 0.000 | 0.000 | 81.500 | 70.500 | 53.000 | 43.000 | 171.500 | 149.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | abort | 16 | 10 | 92.000 | 84.500 | 0.000 | 0.000 | 251.500 | 234.000 | 156.500 | 137.000 | 516.000 | 466.000 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | 16 | 7 | 84.000 | 80.000 | 0.000 | 0.000 | 212.000 | 200.000 | 123.000 | 115.000 | 434.000 | 409.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 6 | 194.000 | 193.000 | 0.000 | 0.000 | 439.000 | 433.000 | 147.000 | 147.000 | 939.000 | 930.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | 16 | 16 | 35.000 | 34.000 | 0.000 | 0.000 | 93.500 | 83.000 | 60.000 | 48.500 | 193.500 | 183.500 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 4 | 132.500 | 130.000 | 0.000 | 0.000 | 337.500 | 330.500 | 130.500 | 129.500 | 699.500 | 687.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 59.000 | 55.000 | 0.000 | 0.000 | 150.500 | 142.500 | 91.000 | 84.000 | 317.000 | 301.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 6 | 208.000 | 207.000 | 0.000 | 0.000 | 465.000 | 459.000 | 144.000 | 142.000 | 995.000 | 986.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | 16 | 14 | 59.000 | 55.000 | 0.000 | 0.000 | 150.500 | 142.500 | 91.000 | 84.000 | 317.000 | 301.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 6 | 208.000 | 207.000 | 0.000 | 0.000 | 465.000 | 459.000 | 144.000 | 142.000 | 995.000 | 986.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | 16 | 14 | 59.000 | 55.000 | 1.000 | 0.500 | 150.500 | 142.500 | 91.000 | 84.000 | 317.000 | 301.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 6 | 208.000 | 207.000 | 9.000 | 9.000 | 465.000 | 459.000 | 144.000 | 142.000 | 995.000 | 986.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | 16 | 14 | 59.000 | 55.000 | 5.500 | 5.500 | 150.500 | 142.500 | 91.000 | 84.000 | 317.000 | 301.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 7 | 208.000 | 207.000 | 29.000 | 29.000 | 465.000 | 459.000 | 144.000 | 142.000 | 995.000 | 986.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 59.000 | 55.000 | 30.000 | 29.000 | 150.500 | 142.500 | 91.000 | 84.000 | 317.000 | 301.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 11 | 130.000 | 123.000 | 84.000 | 80.000 | 319.000 | 308.000 | 79.000 | 73.000 | 683.000 | 664.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | 16 | 16 | 35.000 | 34.000 | 0.000 | 0.000 | 93.500 | 83.000 | 60.000 | 48.500 | 193.500 | 183.500 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 4 | 132.500 | 130.000 | 0.000 | 0.000 | 337.500 | 330.500 | 130.500 | 129.500 | 699.500 | 687.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 16 | 16 | 35.000 | 34.000 | 0.000 | 0.000 | 93.500 | 83.000 | 60.000 | 48.500 | 193.500 | 183.500 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 4 | 132.500 | 130.000 | 4.500 | 4.000 | 337.500 | 330.500 | 130.500 | 129.500 | 699.500 | 687.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 16 | 16 | 35.000 | 34.000 | 3.000 | 2.000 | 93.500 | 83.000 | 60.000 | 48.500 | 193.500 | 183.500 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 6 | 194.000 | 193.000 | 24.500 | 24.500 | 486.500 | 480.500 | 168.500 | 161.500 | 1025.500 | 1016.500 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 16 | 16 | 35.000 | 34.000 | 21.000 | 20.000 | 93.500 | 83.000 | 60.000 | 48.500 | 193.500 | 183.500 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 12 | 130.000 | 123.000 | 87.500 | 83.500 | 364.000 | 342.500 | 110.500 | 106.500 | 745.500 | 712.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 4.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 30.000 | 25.000 | 4.000 | 4.000 | 94.000 | 75.000 | 34.000 | 31.000 | 191.000 | 153.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 22.000 | 15.500 | 13.000 | 11.500 | 62.000 | 46.500 | 17.000 | 13.500 | 131.000 | 104.000 |
| r1r2 | ideal | ml_knn_ctrl_full | -1.000 | 0.333|uniform|q1 | abort | 16 | 15 | 66.000 | 65.000 | 0.000 | 0.000 | 186.000 | 180.000 | 107.000 | 101.000 | 404.000 | 378.000 |
| r1r2 | ideal | ml_knn_ctrl_full | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_endpoint | -1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 84.000 | 78.500 | 0.000 | 0.000 | 223.500 | 215.000 | 131.500 | 125.500 | 479.000 | 472.000 |
| r1r2 | ideal | ml_knn_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_joint | 0.050 | 0.333|uniform|q1 | abort | 16 | 13 | 84.000 | 75.000 | 2.000 | 2.000 | 219.000 | 213.000 | 128.000 | 121.000 | 456.000 | 449.000 |
| r1r2 | ideal | ml_knn_joint | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 5 | 158.000 | 151.000 | 7.000 | 7.000 | 401.000 | 383.000 | 150.000 | 138.000 | 879.000 | 847.000 |
| r1r2 | ideal | ml_knn_joint | 0.200 | 0.333|uniform|q1 | abort | 16 | 11 | 92.000 | 89.000 | 9.000 | 9.000 | 250.000 | 239.000 | 155.000 | 149.000 | 525.000 | 506.000 |
| r1r2 | ideal | ml_knn_joint | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_joint | 1.000 | 0.333|uniform|q1 | abort | 16 | 15 | 78.000 | 71.000 | 40.000 | 36.000 | 211.000 | 201.000 | 124.000 | 113.000 | 435.000 | 416.000 |
| r1r2 | ideal | ml_knn_joint | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 45.000 | 42.000 | 30.000 | 27.500 | 121.000 | 112.500 | 35.000 | 30.000 | 259.000 | 231.500 |
| r1r2 | ideal | ml_knn_joint_full | 0.050 | 0.333|uniform|q1 | abort | 16 | 14 | 70.000 | 66.000 | 2.000 | 1.500 | 187.000 | 175.500 | 118.000 | 110.500 | 393.500 | 369.000 |
| r1r2 | ideal | ml_knn_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 5 | 114.000 | 97.000 | 5.000 | 4.000 | 304.000 | 272.000 | 127.000 | 110.000 | 602.000 | 554.000 |
| r1r2 | ideal | ml_knn_joint_full | 0.200 | 0.333|uniform|q1 | abort | 16 | 11 | 84.000 | 80.000 | 8.000 | 7.000 | 222.000 | 206.000 | 136.000 | 121.000 | 456.000 | 416.000 |
| r1r2 | ideal | ml_knn_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 2 | 182.000 | 176.500 | 23.000 | 22.500 | 452.500 | 439.000 | 159.000 | 152.000 | 965.000 | 942.000 |
| r1r2 | ideal | ml_knn_joint_full | 1.000 | 0.333|uniform|q1 | abort | 16 | 15 | 66.000 | 65.000 | 36.000 | 36.000 | 186.000 | 174.000 | 113.000 | 107.000 | 383.000 | 376.000 |
| r1r2 | ideal | ml_knn_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 46.000 | 45.000 | 31.000 | 29.000 | 123.000 | 113.000 | 35.000 | 29.000 | 261.000 | 245.000 |
| r1r2 | ideal | ml_knn_quantum | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_knn_quantum | 1.000 | 0.333|uniform|q1 | abort | 16 | 7 | 104.000 | 103.000 | 48.000 | 46.000 | 262.000 | 256.000 | 152.000 | 146.000 | 555.000 | 546.000 |
| r1r2 | ideal | ml_knn_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 65.000 | 64.000 | 46.000 | 46.000 | 169.000 | 143.000 | 53.000 | 53.000 | 353.000 | 344.000 |
| r1r2 | ideal | ml_lr_ctrl_full | -1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 96.000 | 93.000 | 0.000 | 0.000 | 258.500 | 252.500 | 151.500 | 141.000 | 553.500 | 536.500 |
| r1r2 | ideal | ml_lr_ctrl_full | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 8 | 228.500 | 226.000 | 0.000 | 0.000 | 601.500 | 594.500 | 227.500 | 226.500 | 1234.500 | 1222.000 |
| r1r2 | ideal | ml_lr_endpoint | -1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 85.000 | 77.500 | 0.000 | 0.000 | 248.500 | 230.500 | 148.500 | 137.000 | 518.500 | 502.000 |
| r1r2 | ideal | ml_lr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 2 | 171.000 | 170.000 | 0.000 | 0.000 | 413.000 | 409.000 | 117.000 | 117.000 | 899.000 | 892.000 |
| r1r2 | ideal | ml_lr_joint | 0.050 | 0.333|uniform|q1 | abort | 16 | 12 | 100.500 | 90.500 | 2.500 | 2.500 | 281.000 | 261.500 | 173.000 | 154.500 | 573.500 | 535.000 |
| r1r2 | ideal | ml_lr_joint | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 5 | 78.000 | 70.000 | 4.000 | 4.000 | 273.000 | 241.000 | 121.000 | 104.000 | 538.000 | 490.000 |
| r1r2 | ideal | ml_lr_joint | 0.200 | 0.333|uniform|q1 | abort | 16 | 12 | 74.500 | 70.000 | 8.000 | 6.500 | 215.000 | 200.000 | 128.000 | 119.500 | 444.500 | 419.500 |
| r1r2 | ideal | ml_lr_joint | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 11 | 104.000 | 96.000 | 14.000 | 14.000 | 297.000 | 293.000 | 95.000 | 90.000 | 644.000 | 616.000 |
| r1r2 | ideal | ml_lr_joint | 1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 76.500 | 66.000 | 38.000 | 35.000 | 212.000 | 185.000 | 125.000 | 112.000 | 424.000 | 388.000 |
| r1r2 | ideal | ml_lr_joint | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 84.000 | 67.000 | 45.000 | 43.000 | 201.000 | 157.000 | 82.000 | 57.000 | 405.000 | 317.000 |
| r1r2 | ideal | ml_lr_joint_full | 0.050 | 0.333|uniform|q1 | abort | 16 | 13 | 92.000 | 89.000 | 2.000 | 2.000 | 258.000 | 249.000 | 154.000 | 146.000 | 552.000 | 528.000 |
| r1r2 | ideal | ml_lr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 6 | 78.000 | 70.500 | 4.500 | 4.000 | 273.000 | 244.000 | 110.000 | 98.500 | 538.000 | 494.500 |
| r1r2 | ideal | ml_lr_joint_full | 0.200 | 0.333|uniform|q1 | abort | 16 | 13 | 78.000 | 75.000 | 8.000 | 7.000 | 220.000 | 205.000 | 129.000 | 118.000 | 456.000 | 416.000 |
| r1r2 | ideal | ml_lr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 11 | 92.000 | 84.000 | 13.000 | 12.000 | 263.000 | 254.000 | 99.000 | 90.000 | 532.000 | 518.000 |
| r1r2 | ideal | ml_lr_joint_full | 1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 104.500 | 98.000 | 49.000 | 46.000 | 292.000 | 274.000 | 179.000 | 167.500 | 594.500 | 553.000 |
| r1r2 | ideal | ml_lr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 12 | 109.500 | 99.000 | 65.500 | 61.500 | 274.000 | 247.500 | 109.000 | 94.500 | 552.500 | 501.500 |
| r1r2 | ideal | ml_lr_meta | -1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_lr_meta | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_lr_quantum | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_lr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 5 | 78.000 | 70.000 | 4.000 | 4.000 | 273.000 | 241.000 | 121.000 | 104.000 | 538.000 | 490.000 |
| r1r2 | ideal | ml_lr_quantum | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_lr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 30.000 | 25.000 | 4.000 | 4.000 | 94.000 | 75.000 | 34.000 | 31.000 | 191.000 | 153.000 |
| r1r2 | ideal | ml_lr_quantum | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_lr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 30.000 | 26.000 | 20.000 | 20.000 | 83.000 | 61.000 | 26.000 | 23.000 | 143.000 | 129.000 |
| r1r2 | ideal | ml_nb_ctrl_full | -1.000 | 0.333|uniform|q1 | abort | 16 | 13 | 71.000 | 67.000 | 0.000 | 0.000 | 211.000 | 189.000 | 124.000 | 113.000 | 428.000 | 381.000 |
| r1r2 | ideal | ml_nb_ctrl_full | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_nb_endpoint | -1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 78.000 | 72.000 | 0.000 | 0.000 | 240.500 | 228.500 | 140.000 | 134.000 | 507.500 | 483.000 |
| r1r2 | ideal | ml_nb_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_nb_joint | 0.050 | 0.333|uniform|q1 | abort | 16 | 12 | 78.000 | 72.000 | 2.000 | 2.000 | 240.500 | 228.500 | 140.000 | 134.000 | 507.500 | 483.000 |
| r1r2 | ideal | ml_nb_joint | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 5.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | ml_nb_joint | 0.200 | 0.333|uniform|q1 | abort | 16 | 12 | 78.000 | 72.000 | 9.000 | 7.500 | 240.500 | 228.500 | 140.000 | 134.000 | 507.500 | 483.000 |
| r1r2 | ideal | ml_nb_joint | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 78.000 | 70.000 | 8.000 | 7.000 | 217.000 | 211.000 | 68.000 | 68.000 | 473.000 | 444.000 |
| r1r2 | ideal | ml_nb_joint | 1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 74.500 | 68.500 | 38.000 | 34.500 | 219.500 | 202.500 | 137.500 | 128.500 | 446.000 | 419.500 |
| r1r2 | ideal | ml_nb_joint | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 52.000 | 46.000 | 36.000 | 32.500 | 131.500 | 123.000 | 36.500 | 33.500 | 282.500 | 253.500 |
| r1r2 | ideal | ml_nb_joint_full | 0.050 | 0.333|uniform|q1 | abort | 16 | 13 | 71.000 | 67.000 | 2.000 | 2.000 | 211.000 | 189.000 | 124.000 | 113.000 | 428.000 | 381.000 |
| r1r2 | ideal | ml_nb_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 5.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | ml_nb_joint_full | 0.200 | 0.333|uniform|q1 | abort | 16 | 13 | 71.000 | 67.000 | 8.000 | 7.000 | 220.000 | 199.000 | 127.000 | 118.000 | 438.000 | 402.000 |
| r1r2 | ideal | ml_nb_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 12 | 60.000 | 54.500 | 8.000 | 6.500 | 165.000 | 148.000 | 56.000 | 55.000 | 331.500 | 304.000 |
| r1r2 | ideal | ml_nb_joint_full | 1.000 | 0.333|uniform|q1 | abort | 16 | 14 | 70.000 | 65.500 | 37.500 | 33.000 | 212.000 | 192.000 | 125.500 | 115.500 | 441.000 | 402.000 |
| r1r2 | ideal | ml_nb_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 61.000 | 56.000 | 43.000 | 39.000 | 147.000 | 141.000 | 38.000 | 38.000 | 328.000 | 289.000 |
| r1r2 | ideal | ml_nb_quantum | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_nb_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 4.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | ml_nb_quantum | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_nb_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 30.000 | 25.000 | 4.000 | 4.000 | 94.000 | 75.000 | 34.000 | 31.000 | 191.000 | 153.000 |
| r1r2 | ideal | ml_nb_quantum | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_nb_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 24.000 | 15.000 | 13.000 | 10.000 | 66.000 | 41.000 | 21.000 | 14.500 | 132.000 | 87.000 |
| r1r2 | ideal | ml_tree_ctrl_full | -1.000 | 0.333|uniform|q1 | abort | 16 | 15 | 52.000 | 47.000 | 0.000 | 0.000 | 132.000 | 124.000 | 82.000 | 73.000 | 284.000 | 259.000 |
| r1r2 | ideal | ml_tree_ctrl_full | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 2 | 46.000 | 45.000 | 0.000 | 0.000 | 105.000 | 99.000 | 17.000 | 15.000 | 228.000 | 219.000 |
| r1r2 | ideal | ml_tree_endpoint | -1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 73.500 | 67.500 | 0.000 | 0.000 | 202.000 | 187.000 | 118.000 | 107.500 | 424.500 | 392.000 |
| r1r2 | ideal | ml_tree_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | 16 | 2 | 46.000 | 45.000 | 0.000 | 0.000 | 105.000 | 99.000 | 17.000 | 15.000 | 228.000 | 219.000 |
| r1r2 | ideal | ml_tree_joint | 0.050 | 0.333|uniform|q1 | abort | 16 | 12 | 70.000 | 65.000 | 1.500 | 1.000 | 179.000 | 165.500 | 103.000 | 90.000 | 366.000 | 341.000 |
| r1r2 | ideal | ml_tree_joint | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 4 | 57.500 | 53.500 | 4.000 | 4.000 | 135.000 | 123.000 | 29.500 | 24.500 | 290.500 | 270.000 |
| r1r2 | ideal | ml_tree_joint | 0.200 | 0.333|uniform|q1 | abort | 16 | 12 | 71.000 | 66.000 | 7.000 | 6.500 | 185.000 | 171.000 | 109.000 | 99.000 | 376.500 | 363.000 |
| r1r2 | ideal | ml_tree_joint | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 6 | 104.500 | 98.500 | 12.500 | 10.500 | 299.000 | 278.500 | 121.000 | 109.500 | 598.000 | 567.000 |
| r1r2 | ideal | ml_tree_joint | 1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 70.000 | 66.000 | 36.500 | 36.000 | 202.500 | 190.500 | 126.000 | 111.500 | 425.000 | 400.000 |
| r1r2 | ideal | ml_tree_joint | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 59.000 | 55.000 | 37.000 | 37.000 | 149.000 | 143.000 | 54.000 | 54.000 | 320.000 | 311.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.050 | 0.333|uniform|q1 | abort | 16 | 12 | 70.000 | 65.000 | 1.500 | 1.000 | 179.000 | 165.500 | 103.000 | 90.000 | 366.000 | 341.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 4 | 57.500 | 53.500 | 4.000 | 4.000 | 135.000 | 123.000 | 29.500 | 24.500 | 290.500 | 270.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.200 | 0.333|uniform|q1 | abort | 16 | 12 | 70.000 | 65.000 | 7.000 | 6.000 | 179.000 | 165.500 | 103.000 | 90.000 | 366.000 | 341.000 |
| r1r2 | ideal | ml_tree_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 9 | 46.000 | 45.000 | 12.000 | 9.000 | 105.000 | 99.000 | 42.000 | 38.000 | 228.000 | 219.000 |
| r1r2 | ideal | ml_tree_joint_full | 1.000 | 0.333|uniform|q1 | abort | 16 | 12 | 70.000 | 65.000 | 34.000 | 31.500 | 179.000 | 165.500 | 103.000 | 90.000 | 366.000 | 341.000 |
| r1r2 | ideal | ml_tree_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 22.000 | 15.500 | 13.000 | 11.500 | 62.000 | 46.500 | 20.000 | 12.000 | 135.000 | 104.000 |
| r1r2 | ideal | ml_tree_quantum | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_tree_quantum | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 4.000 | 4.000 | 263.000 | 219.000 | 105.000 | 90.000 | 532.000 | 444.000 |
| r1r2 | ideal | ml_tree_quantum | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_tree_quantum | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | ml_tree_quantum | 1.000 | 0.333|uniform|q1 | abort | 16 | 8 | 103.000 | 92.000 | 47.000 | 44.000 | 291.500 | 269.500 | 189.000 | 167.500 | 590.500 | 542.500 |
| r1r2 | ideal | ml_tree_quantum | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 15 | 76.000 | 75.000 | 52.000 | 49.000 | 235.000 | 226.000 | 83.000 | 83.000 | 489.000 | 471.000 |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 4.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 30.000 | 25.000 | 4.000 | 4.000 | 94.000 | 75.000 | 34.000 | 31.000 | 191.000 | 153.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 13.500 | 10.000 | 9.500 | 8.000 | 44.000 | 26.000 | 16.000 | 8.500 | 81.500 | 59.000 |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 5.000 | 4.000 | 263.000 | 219.000 | 104.000 | 89.000 | 532.000 | 444.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 11 | 43.000 | 39.000 | 4.000 | 4.000 | 98.000 | 89.000 | 42.000 | 36.000 | 208.000 | 190.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 30.000 | 24.500 | 16.000 | 15.000 | 76.500 | 69.000 | 27.000 | 15.000 | 159.000 | 143.500 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | 16 | 7 | 78.000 | 70.000 | 4.000 | 4.000 | 263.000 | 219.000 | 104.000 | 87.000 | 532.000 | 444.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | 16 | 13 | 30.000 | 25.000 | 4.000 | 4.000 | 94.000 | 75.000 | 34.000 | 31.000 | 191.000 | 153.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | 16 | 0 |  |  |  |  |  |  |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | 16 | 16 | 13.000 | 10.000 | 9.500 | 8.000 | 41.000 | 26.000 | 14.500 | 8.500 | 81.500 | 59.000 |
