# Localization at the alarm, accumulated after it, and oracle upper bound

e2e: denominator = every episode with action (no alarm = failure); cond: among localized episodes. oracle: evidence accumulated from the true onset (uses the ground truth; upper bound only).

| exp | profile | method | budget | exposure | condition | point | n | n_localized | top1_e2e | top1_e2e_ci | top3_e2e | coverage_e2e | innocent_e2e | top1_cond | abstain_cond | set_size_cond | tie_cond |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 5 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.200 | 0.800 | 0.600 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.300 | 0.30 [0.00, 0.67] | 0.300 | 0.300 | 0.000 | 0.300 | 0.700 | 0.900 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.300 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 10 | 0.417 | 0.42 [0.17, 0.67] | 0.417 | 0.417 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 10 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.800 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 10 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.800 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 8 | 0.417 | 0.42 [0.17, 0.67] | 0.417 | 0.417 | 0.000 | 0.625 | 0.375 | 1.875 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 8 | 0.417 | 0.42 [0.17, 0.67] | 0.417 | 0.417 | 0.000 | 0.625 | 0.375 | 1.875 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 8 | 0.333 | 0.33 [0.08, 0.67] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 1.250 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 11 | 0.583 | 0.58 [0.25, 0.92] | 0.583 | 0.583 | 0.000 | 0.636 | 0.364 | 1.909 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 2.727 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 2.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.583 | 0.58 [0.25, 0.92] | 0.583 | 0.583 | 0.000 | 0.636 | 0.364 | 1.909 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 0.917 | 0.083 | 2.750 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 4 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.400 | 0.40 [0.11, 0.70] | 0.400 | 0.400 | 0.000 | 0.400 | 0.600 | 0.400 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.100 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 7 | 0.583 | 0.58 [0.17, 0.92] | 0.583 | 0.583 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 12 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 0.909 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.667 | 0.67 [0.33, 1.00] | 0.667 | 0.667 | 0.000 | 0.727 | 0.273 | 0.727 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.083 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 5 | 0.250 | 0.25 [0.08, 0.42] | 0.333 | 0.333 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.083 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 5 | 0.250 | 0.25 [0.08, 0.42] | 0.333 | 0.333 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.083 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 12 | 5 | 0.250 | 0.25 [0.08, 0.42] | 0.333 | 0.333 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.083 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 12 | 5 | 0.250 | 0.25 [0.08, 0.42] | 0.333 | 0.333 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 1 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 1 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 1 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.083 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 3 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 3 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 3 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.250 | 0.750 | 0.417 | 0.083 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 5 | 0.250 | 0.25 [0.08, 0.42] | 0.333 | 0.333 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 5 | 0.333 | 0.33 [0.08, 0.67] | 0.417 | 0.417 | 0.000 | 0.800 | 0.200 | 1.200 | 0.200 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 0.167 | 0.833 | 0.167 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 6 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 6 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.333 | 0.333 | 0.000 | 0.250 | 0.750 | 0.417 | 0.083 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 4 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.400 | 0.40 [0.11, 0.70] | 0.400 | 0.400 | 0.000 | 0.400 | 0.600 | 0.400 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.100 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 7 | 0.583 | 0.58 [0.17, 0.92] | 0.583 | 0.583 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 12 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 0.909 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.667 | 0.67 [0.33, 1.00] | 0.667 | 0.667 | 0.000 | 0.727 | 0.273 | 0.727 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 10 | 4 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.400 | 0.40 [0.11, 0.70] | 0.400 | 0.400 | 0.000 | 0.400 | 0.600 | 0.400 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.100 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 7 | 0.583 | 0.58 [0.17, 0.92] | 0.583 | 0.583 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 12 | 12 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 0.909 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.667 | 0.67 [0.33, 1.00] | 0.667 | 0.667 | 0.000 | 0.727 | 0.273 | 0.727 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 10 | 4 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.400 | 0.40 [0.11, 0.70] | 0.400 | 0.400 | 0.000 | 0.400 | 0.600 | 0.400 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.100 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 1 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 7 | 0.583 | 0.58 [0.17, 0.92] | 0.583 | 0.583 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 12 | 12 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 0.909 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.667 | 0.67 [0.33, 1.00] | 0.667 | 0.667 | 0.000 | 0.727 | 0.273 | 0.727 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 2 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 2 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 2 | 0.167 | 0.17 [0.00, 0.50] | 0.167 | 0.167 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.083 | 0.083 | 0.083 | 0.000 | 0.500 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.083 | 0.083 | 0.083 | 0.000 | 0.500 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 4 | 0.400 | 0.40 [0.25, 0.50] | 0.400 | 0.400 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 4 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.400 | 0.40 [0.11, 0.70] | 0.400 | 0.400 | 0.000 | 0.400 | 0.600 | 0.400 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 1 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.27] | 0.100 | 0.100 | 0.000 | 0.100 | 0.900 | 0.100 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 4 | 0.333 | 0.33 [0.08, 0.58] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 4 | 0.250 | 0.25 [0.00, 0.58] | 0.250 | 0.250 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 4 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.083 | 0.083 | 0.000 | 0.083 | 0.917 | 0.083 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 2 | 0.100 | 0.10 [0.00, 0.30] | 0.100 | 0.100 | 0.100 | 0.500 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 2 | 0.100 | 0.10 [0.00, 0.30] | 0.100 | 0.100 | 0.100 | 0.500 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 2 | 0.100 | 0.10 [0.00, 0.30] | 0.100 | 0.100 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 7 | 0.583 | 0.58 [0.17, 0.92] | 0.583 | 0.583 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 7 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 6 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 6 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 4 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.333 | 0.33 [0.00, 0.67] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 12 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 11 | 0.917 | 0.92 [0.75, 1.00] | 0.917 | 0.917 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 11 | 0.833 | 0.83 [0.50, 1.00] | 0.833 | 0.833 | 0.000 | 0.909 | 0.091 | 0.909 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 11 | 0.667 | 0.67 [0.33, 1.00] | 0.667 | 0.667 | 0.000 | 0.727 | 0.273 | 0.727 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 6 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 6 | 0.500 | 0.50 [0.17, 0.83] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.167 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 6 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.833 | 0.167 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 6 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.833 | 0.167 | 0.833 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.417 | 0.417 | 0.000 | 0.417 | 0.583 | 0.417 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.600 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.417 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 10 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.200 | 0.200 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.200 | 0.200 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.200 | 0.200 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.700 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.583 | 0.000 | 0.000 | 1.000 | 7.286 | 0.143 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 0.583 | 0.000 | 0.000 | 1.000 | 7.286 | 0.143 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 0.583 | 0.000 | 0.000 | 1.000 | 7.286 | 0.143 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.167 | 0.333 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.167 | 0.333 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.417 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.833 | 0.000 | 0.000 | 1.000 | 7.200 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.833 | 0.000 | 0.000 | 1.000 | 7.200 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.833 | 0.000 | 0.000 | 1.000 | 7.200 | 0.100 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.583 | 0.000 | 0.000 | 1.000 | 8.286 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.583 | 0.000 | 0.000 | 1.000 | 8.286 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.583 | 0.000 | 0.000 | 1.000 | 8.286 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.917 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 5.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 5.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 5.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.417 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 10 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 0.400 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 4 | 0.100 | 0.10 [0.00, 0.30] | 0.400 | 0.400 | 0.000 | 0.250 | 0.750 | 7.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 4 | 0.100 | 0.10 [0.00, 0.30] | 0.400 | 0.400 | 0.000 | 0.250 | 0.750 | 7.000 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.100 | 0.10 [0.00, 0.30] | 0.800 | 1.000 | 0.000 | 0.100 | 0.900 | 7.100 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.000 | 0.000 | 1.000 | 7.625 | 0.125 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.667 | 0.000 | 0.000 | 1.000 | 7.625 | 0.125 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 0.667 | 0.000 | 0.000 | 1.000 | 7.625 | 0.125 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.583 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 10 | 0.083 | 0.08 [0.00, 0.25] | 0.667 | 0.833 | 0.000 | 0.100 | 0.900 | 7.700 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 10 | 0.083 | 0.08 [0.00, 0.25] | 0.667 | 0.833 | 0.000 | 0.100 | 0.900 | 7.700 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 10 | 0.083 | 0.08 [0.00, 0.25] | 0.667 | 0.833 | 0.000 | 0.100 | 0.900 | 7.700 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.167 | 0.17 [0.00, 0.33] | 0.833 | 1.000 | 0.000 | 0.167 | 0.833 | 6.500 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.417 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 11 | 0.000 | 0.00 [0.00, 0.00] | 0.833 | 0.917 | 0.000 | 0.000 | 1.000 | 7.455 | 0.091 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 11 | 0.167 | 0.17 [0.00, 0.33] | 0.833 | 0.917 | 0.000 | 0.182 | 0.818 | 6.273 | 0.091 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 11 | 0.250 | 0.25 [0.00, 0.58] | 0.833 | 0.917 | 0.000 | 0.273 | 0.727 | 5.545 | 0.091 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.917 | 1.000 | 0.000 | 0.250 | 0.750 | 5.750 | 0.083 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 0.833 | 0.000 | 0.000 | 1.000 | 7.600 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.833 | 0.833 | 0.000 | 0.000 | 1.000 | 7.600 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 10 | 0.083 | 0.08 [0.00, 0.25] | 0.750 | 0.833 | 0.000 | 0.100 | 0.900 | 7.000 | 0.100 |
| main | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.917 | 1.000 | 0.000 | 0.250 | 0.750 | 5.750 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.400 | 1.000 | 0.000 | 0.000 | 1.000 | 7.700 | 0.100 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 8 | 0.250 | 0.25 [0.08, 0.42] | 0.667 | 0.667 | 0.000 | 0.375 | 0.625 | 5.375 | 0.125 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 8 | 0.333 | 0.33 [0.17, 0.50] | 0.667 | 0.667 | 0.083 | 0.500 | 0.375 | 4.375 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 8 | 0.333 | 0.33 [0.17, 0.50] | 0.667 | 0.667 | 0.083 | 0.500 | 0.375 | 4.375 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.250 | 0.25 [0.08, 0.42] | 0.667 | 1.000 | 0.083 | 0.250 | 0.667 | 6.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 7 | 0.300 | 0.30 [0.00, 0.67] | 0.700 | 0.700 | 0.100 | 0.429 | 0.429 | 4.857 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 7 | 0.600 | 0.60 [0.20, 0.91] | 0.600 | 0.600 | 0.100 | 0.857 | 0.000 | 1.429 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 7 | 0.600 | 0.60 [0.20, 0.91] | 0.600 | 0.600 | 0.100 | 0.857 | 0.000 | 1.286 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.500 | 0.50 [0.11, 0.82] | 0.700 | 0.900 | 0.100 | 0.500 | 0.400 | 3.800 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.833 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 12 | 0.167 | 0.17 [0.00, 0.50] | 0.750 | 0.917 | 0.083 | 0.167 | 0.750 | 6.083 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.833 | 1.000 | 0.000 | 0.250 | 0.750 | 5.917 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.833 | 1.000 | 0.000 | 0.500 | 0.500 | 4.167 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 12 | 0.250 | 0.25 [0.00, 0.58] | 0.833 | 1.000 | 0.000 | 0.250 | 0.750 | 5.750 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 12 | 0.333 | 0.33 [0.08, 0.58] | 0.833 | 1.000 | 0.083 | 0.333 | 0.583 | 4.500 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.917 | 1.000 | 0.000 | 0.417 | 0.583 | 4.250 | 0.167 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.417 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 1.000 | 0.000 | 0.000 | 1.000 | 7.667 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 12 | 0.583 | 0.58 [0.25, 0.83] | 0.917 | 0.917 | 0.000 | 0.583 | 0.417 | 3.167 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 12 | 0.667 | 0.67 [0.33, 0.92] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 4.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.667 | 0.67 [0.33, 0.92] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 3.917 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.833 | 1.000 | 0.000 | 0.083 | 0.917 | 7.167 | 0.083 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 1.000 | 1.000 | 0.000 | 0.417 | 0.583 | 3.583 | 0.250 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 1.000 | 1.000 | 0.000 | 0.417 | 0.583 | 3.750 | 0.167 |
| main | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 1.000 | 1.000 | 0.000 | 0.417 | 0.583 | 3.583 | 0.250 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 10 | 2 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 2 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 2 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.200 | 0.20 [0.00, 0.40] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 7 | 0.333 | 0.33 [0.08, 0.58] | 0.583 | 0.583 | 0.000 | 0.571 | 0.429 | 1.429 | 0.429 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 7 | 0.250 | 0.25 [0.08, 0.42] | 0.417 | 0.417 | 0.000 | 0.429 | 0.571 | 1.000 | 0.286 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 7 | 0.250 | 0.25 [0.08, 0.42] | 0.417 | 0.417 | 0.000 | 0.429 | 0.571 | 1.000 | 0.286 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.250 | 0.25 [0.08, 0.42] | 0.417 | 0.417 | 0.000 | 0.250 | 0.750 | 0.583 | 0.167 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 4 | 0.167 | 0.17 [0.00, 0.33] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 4 | 0.083 | 0.08 [0.00, 0.25] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 4 | 0.083 | 0.08 [0.00, 0.25] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.250 | 0.250 | 0.000 | 0.083 | 0.917 | 0.417 | 0.167 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 10 | 0.417 | 0.42 [0.25, 0.50] | 0.833 | 0.833 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 10 | 0.500 | 0.50 [0.25, 0.75] | 0.750 | 0.750 | 0.000 | 0.600 | 0.400 | 1.400 | 0.300 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 10 | 0.500 | 0.50 [0.25, 0.75] | 0.667 | 0.667 | 0.000 | 0.600 | 0.400 | 1.200 | 0.200 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.500 | 0.50 [0.25, 0.75] | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 1.167 | 0.250 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 7 | 0.333 | 0.33 [0.08, 0.58] | 0.583 | 0.583 | 0.000 | 0.571 | 0.429 | 1.429 | 0.429 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 7 | 0.333 | 0.33 [0.08, 0.58] | 0.583 | 0.583 | 0.000 | 0.571 | 0.429 | 1.429 | 0.429 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 7 | 0.333 | 0.33 [0.08, 0.58] | 0.583 | 0.583 | 0.000 | 0.571 | 0.429 | 1.571 | 0.429 |
| main | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.333 | 0.33 [0.08, 0.58] | 0.583 | 0.583 | 0.000 | 0.333 | 0.667 | 0.917 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 2 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.083 | 0.08 [0.00, 0.25] | 0.167 | 0.167 | 0.000 | 0.083 | 0.917 | 0.250 | 0.083 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 10 | 4 | 0.300 | 0.30 [0.00, 0.60] | 0.400 | 0.400 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 4 | 0.300 | 0.30 [0.00, 0.60] | 0.400 | 0.400 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 4 | 0.300 | 0.30 [0.00, 0.60] | 0.400 | 0.400 | 0.000 | 0.750 | 0.250 | 1.250 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.300 | 0.30 [0.00, 0.60] | 0.400 | 0.400 | 0.000 | 0.300 | 0.700 | 0.500 | 0.100 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 8 | 0.333 | 0.33 [0.08, 0.67] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 8 | 0.417 | 0.42 [0.08, 0.75] | 0.583 | 0.583 | 0.000 | 0.625 | 0.375 | 1.375 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 8 | 0.333 | 0.33 [0.00, 0.67] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.375 | 0.250 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.417 | 0.42 [0.08, 0.75] | 0.583 | 0.583 | 0.000 | 0.417 | 0.583 | 1.000 | 0.167 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 10 | 0.333 | 0.33 [0.08, 0.58] | 0.833 | 0.833 | 0.000 | 0.400 | 0.600 | 1.800 | 0.600 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 10 | 0.250 | 0.25 [0.08, 0.42] | 0.667 | 0.667 | 0.000 | 0.300 | 0.700 | 1.600 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 10 | 0.417 | 0.42 [0.08, 0.75] | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 1.700 | 0.400 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.333 | 0.33 [0.08, 0.67] | 0.667 | 0.667 | 0.000 | 0.333 | 0.667 | 1.333 | 0.333 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 11 | 0.667 | 0.67 [0.50, 0.83] | 0.833 | 0.833 | 0.000 | 0.727 | 0.273 | 1.636 | 0.273 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 11 | 0.750 | 0.75 [0.58, 0.92] | 0.750 | 0.750 | 0.000 | 0.818 | 0.182 | 1.636 | 0.091 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 11 | 0.750 | 0.75 [0.58, 0.92] | 0.750 | 0.750 | 0.000 | 0.818 | 0.182 | 1.636 | 0.091 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.750 | 0.75 [0.58, 0.92] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 1.583 | 0.083 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 10 | 0.417 | 0.42 [0.08, 0.75] | 0.833 | 0.833 | 0.000 | 0.500 | 0.500 | 1.600 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 10 | 0.500 | 0.50 [0.17, 0.83] | 0.750 | 0.750 | 0.000 | 0.600 | 0.400 | 1.700 | 0.300 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 10 | 0.500 | 0.50 [0.17, 0.83] | 0.667 | 0.667 | 0.000 | 0.600 | 0.400 | 1.600 | 0.200 |
| main | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 1.333 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.100 | 0.000 | 0.900 | 0.100 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 10 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 10 | 10 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.100 | 0.000 | 0.900 | 0.100 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 12 | 8 | 0.417 | 0.42 [0.17, 0.67] | 0.667 | 0.667 | 0.000 | 0.625 | 0.375 | 1.375 | 0.375 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 12 | 8 | 0.417 | 0.42 [0.17, 0.67] | 0.667 | 0.667 | 0.000 | 0.625 | 0.375 | 1.625 | 0.375 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 12 | 8 | 0.417 | 0.42 [0.17, 0.67] | 0.667 | 0.667 | 0.000 | 0.625 | 0.375 | 1.750 | 0.375 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 12 | 12 | 0.417 | 0.42 [0.17, 0.67] | 0.667 | 0.667 | 0.000 | 0.417 | 0.583 | 1.167 | 0.250 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 10 | 7 | 0.500 | 0.50 [0.11, 0.82] | 0.700 | 0.700 | 0.000 | 0.714 | 0.286 | 1.286 | 0.286 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 10 | 7 | 0.500 | 0.50 [0.11, 0.82] | 0.700 | 0.700 | 0.000 | 0.714 | 0.286 | 1.571 | 0.286 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 10 | 7 | 0.500 | 0.50 [0.11, 0.82] | 0.700 | 0.700 | 0.000 | 0.714 | 0.286 | 1.571 | 0.286 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 10 | 10 | 0.500 | 0.50 [0.11, 0.82] | 0.700 | 0.700 | 0.000 | 0.500 | 0.500 | 1.100 | 0.200 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.083 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.083 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | alarm | 12 | 12 | 0.583 | 0.58 [0.33, 0.83] | 1.000 | 1.000 | 0.000 | 0.583 | 0.417 | 1.583 | 0.417 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc60 | 12 | 12 | 0.583 | 0.58 [0.25, 0.92] | 0.833 | 0.833 | 0.000 | 0.583 | 0.417 | 1.917 | 0.250 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | acc120 | 12 | 12 | 0.583 | 0.58 [0.25, 0.92] | 0.750 | 0.750 | 0.000 | 0.583 | 0.417 | 1.750 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | benign_integ | oracle | 12 | 12 | 0.583 | 0.58 [0.25, 0.92] | 0.750 | 0.750 | 0.000 | 0.583 | 0.417 | 1.833 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | operation_success | alarm | 12 | 12 | 0.417 | 0.42 [0.17, 0.67] | 1.000 | 1.000 | 0.000 | 0.417 | 0.583 | 1.583 | 0.583 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc60 | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 1.500 | 0.250 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | operation_success | acc120 | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 1.333 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q0.5 | operation_success | oracle | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 1.333 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 12 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 12 | 12 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 12 | 12 | 0.333 | 0.33 [0.08, 0.67] | 1.000 | 1.000 | 0.000 | 0.333 | 0.667 | 1.750 | 0.667 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 12 | 12 | 0.833 | 0.83 [0.67, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 2.333 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 12 | 12 | 0.750 | 0.75 [0.42, 1.00] | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 2.250 | 0.250 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 12 | 12 | 0.833 | 0.83 [0.67, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 2.250 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 12 | 12 | 0.417 | 0.42 [0.17, 0.67] | 1.000 | 1.000 | 0.000 | 0.417 | 0.583 | 1.833 | 0.583 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 12 | 12 | 0.583 | 0.58 [0.33, 0.83] | 0.917 | 0.917 | 0.000 | 0.583 | 0.417 | 1.750 | 0.333 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 12 | 12 | 0.500 | 0.50 [0.17, 0.83] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 1.333 | 0.167 |
| main | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 12 | 12 | 0.583 | 0.58 [0.33, 0.83] | 0.750 | 0.750 | 0.000 | 0.583 | 0.417 | 1.417 | 0.167 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 2.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.500 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.500 | 0.333 | 0.000 | 1.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.250 | 0.333 | 0.333 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.250 | 0.333 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.667 | 0.333 | 0.000 | 1.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 1.000 | 1.000 | 0.000 | 0.250 | 0.750 | 1.750 | 0.750 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.750 | 0.750 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 3 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 1.000 | 1.000 | 0.000 | 0.250 | 0.750 | 1.750 | 0.750 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.750 | 0.750 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 3 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 1.000 | 1.000 | 0.000 | 0.250 | 0.750 | 1.750 | 0.750 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.750 | 0.750 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 3 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 1.000 | 1.000 | 0.000 | 0.250 | 0.750 | 1.750 | 0.750 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.750 | 0.750 | 0.000 | 0.250 | 0.750 | 1.250 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 3 | 0.750 | 0.75 [0.50, 1.00] | 0.750 | 0.750 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 3 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 3 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 2 | 0.500 | 0.50 [0.50, 0.50] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.750 | 0.750 | 0.000 | 0.333 | 0.667 | 1.667 | 0.667 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.333 | 0.667 | 1.000 | 0.333 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.333 | 0.667 | 1.000 | 0.333 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 2 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 2 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 2 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.500 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 2 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.500 | 0.333 | 0.000 | 1.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.250 | 0.333 | 0.333 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 3 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.250 | 0.333 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.667 | 0.333 | 0.000 | 1.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.333 | 0.667 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.333 | 0.000 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 1.000 | 0.000 | 0.000 | 1.000 | 7.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 7.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 7.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 7.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 1 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 0.600 | 0.400 | 1.800 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 0.800 | 0.80 [0.50, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 2.400 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 0.800 | 0.80 [0.50, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 2.400 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.800 | 0.80 [0.50, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 2.400 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 6 | 0.333 | 0.33 [0.00, 0.86] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 6 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 6 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 1.125 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 1.125 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 6 | 0.500 | 0.50 [0.00, 0.86] | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.833 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.800 | 1.000 | 0.000 | 0.000 | 1.000 | 8.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 0.625 | 0.62 [0.50, 0.88] | 1.000 | 1.000 | 0.000 | 0.625 | 0.375 | 2.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 8 | 0.750 | 0.75 [0.50, 1.00] | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 2.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.200 | 0.20 [0.00, 0.50] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.625 | 0.625 | 0.000 | 0.600 | 0.400 | 1.400 | 0.400 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 5 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.200 | 0.20 [0.00, 0.50] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.625 | 0.625 | 0.000 | 0.600 | 0.400 | 1.400 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 5 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.200 | 0.20 [0.00, 0.50] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.625 | 0.625 | 0.000 | 0.600 | 0.400 | 1.400 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 5 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 5 | 3 | 0.400 | 0.40 [0.00, 0.50] | 0.400 | 0.400 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.200 | 0.20 [0.00, 0.50] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.625 | 0.625 | 0.000 | 0.600 | 0.400 | 1.400 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 5 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 3 | 0.600 | 0.60 [0.00, 1.00] | 0.600 | 0.600 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 3 | 0.400 | 0.40 [0.00, 0.50] | 0.400 | 0.400 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.200 | 0.20 [0.00, 0.50] | 0.200 | 0.200 | 0.000 | 0.200 | 0.800 | 0.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.625 | 0.625 | 0.000 | 0.600 | 0.400 | 1.400 | 0.400 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 5 | 0.375 | 0.38 [0.00, 0.75] | 0.500 | 0.500 | 0.000 | 0.600 | 0.400 | 1.000 | 0.200 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 5 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 5 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 6 | 0.500 | 0.50 [0.00, 0.86] | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.833 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.800 | 1.000 | 0.000 | 0.000 | 1.000 | 8.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 0.625 | 0.62 [0.50, 0.88] | 1.000 | 1.000 | 0.000 | 0.625 | 0.375 | 2.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 8 | 0.750 | 0.75 [0.50, 1.00] | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 2.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 6 | 0.500 | 0.50 [0.00, 0.86] | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.833 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.833 | 0.83 [0.57, 1.00] | 1.000 | 1.000 | 0.000 | 0.833 | 0.167 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.125 | 0.000 | 0.000 | 1.000 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 0.750 | 0.75 [0.50, 1.00] | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 2.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 8 | 0.750 | 0.75 [0.50, 1.00] | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 2.375 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 4 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 4 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 4 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.667 | 0.67 [0.25, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.200 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.200 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 5 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 5 | 0.800 | 0.80 [0.00, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 5 | 0.800 | 0.80 [0.00, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.800 | 0.80 [0.00, 1.00] | 0.800 | 0.800 | 0.000 | 0.800 | 0.200 | 0.800 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.167 | 0.667 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.167 | 0.667 | 0.000 | 1.333 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 3 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.167 | 0.667 | 0.000 | 1.667 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.333 | 0.33 [0.00, 0.50] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 8 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 8 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 8 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 7 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 7 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 7 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.600 | 1.000 | 0.000 | 0.000 | 1.000 | 8.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.833 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.800 | 1.000 | 0.000 | 0.000 | 1.000 | 8.200 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 7.750 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.125 | 0.000 | 0.000 | 1.000 | 0.875 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.200 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.200 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.167 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.167 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.167 | 0.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 2 | 0.125 | 0.12 [0.00, 0.38] | 0.125 | 0.125 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 2 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.250 | 0.25 [0.00, 0.50] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.125 | 0.000 | 0.875 | 0.125 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 6 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 6 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 5 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 5 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 8 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 8 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 8 | 8 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 2.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 1.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | cusum_node_src | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_ctrl | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_endpoint | -1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | glr_joint_full | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 0.667 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.667 | 0.000 | 1.333 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_joint_full | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.000 | 0.000 | 1.000 | 7.500 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.000 | 0.000 | 1.000 | 7.500 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.000 | 0.000 | 1.000 | 7.500 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 7.000 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 7.000 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 7.000 | 0.000 |
| ood | ideal | glr_quantum | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 1 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 8.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 1.000 | 0.000 | 0.333 | 0.667 | 5.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 1.000 | 1.000 | 0.667 | 0.000 | 0.333 | 4.000 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.333 | 0.000 | 0.667 | 3.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.333 | 0.000 | 0.667 | 3.333 | 0.000 |
| ood | ideal | glr_quantum | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 2 | 0.333 | 0.33 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 4.500 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 2 | 0.333 | 0.33 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 4.500 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 2 | 0.333 | 0.33 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 4.500 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 1.000 | 0.000 | 0.667 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 2 | 0.333 | 0.33 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.500 | 0.500 | 4.500 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 1.000 | 0.000 | 0.667 | 0.333 | 3.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 1.000 | 0.000 | 0.000 | 1.000 | 7.333 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 3.333 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.333 | 0.333 | 0.333 | 3.667 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | glr_quantum | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 0.667 | 0.333 | 0.667 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.050 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 1 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 0.333 | 0.333 | 0.000 | 0.333 | 0.667 | 0.333 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 3 | 0.333 | 0.33 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.333 | 0.667 | 1.667 | 0.667 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.333 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.333 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.333 | 0.333 |
| ood | ideal | route_anom | 0.200 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.333 | 0.333 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.667 | 0.000 | 0.333 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.667 | 0.667 | 0.000 | 0.000 | 1.000 | 2.000 | 0.667 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 3.000 | 0.333 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 3 | 2 | 0.667 | 0.67 [0.00, 1.00] | 0.667 | 0.667 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 2.333 | 0.333 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | abort | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.000 | 0.000 | 1.000 | 2.000 | 0.667 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | alarm | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc60 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | acc120 | 3 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_avail | oracle | 3 | 3 | 0.000 | 0.00 [0.00, 0.00] | 0.333 | 0.333 | 0.333 | 0.000 | 0.667 | 2.000 | 0.333 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | alarm | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 2.333 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 2.667 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | benign_integ | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | alarm | 3 | 3 | 0.667 | 0.67 [0.00, 1.00] | 1.000 | 1.000 | 0.000 | 0.667 | 0.333 | 1.333 | 0.333 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc60 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | acc120 | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| ood | ideal | route_anom | 1.000 | 0.333|via_attacker|q1 | operation_success | oracle | 3 | 3 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 15 | 0.375 | 0.38 [0.00, 0.75] | 0.438 | 0.438 | 0.125 | 0.400 | 0.467 | 1.600 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 15 | 0.812 | 0.81 [0.44, 1.00] | 0.812 | 0.812 | 0.000 | 0.867 | 0.133 | 2.600 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 15 | 0.812 | 0.81 [0.44, 1.00] | 0.812 | 0.812 | 0.000 | 0.867 | 0.133 | 2.600 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 2.625 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 12 | 0.312 | 0.31 [0.12, 0.50] | 0.375 | 0.375 | 0.062 | 0.417 | 0.500 | 1.500 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 12 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 0.833 | 0.167 | 2.500 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 12 | 0.625 | 0.62 [0.25, 1.00] | 0.625 | 0.625 | 0.000 | 0.833 | 0.167 | 2.500 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.812 | 0.81 [0.62, 1.00] | 0.812 | 0.812 | 0.000 | 0.812 | 0.188 | 2.438 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 2 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 16 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 16 | 0.750 | 0.75 [0.25, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 15 | 0.875 | 0.88 [0.75, 1.00] | 0.875 | 0.875 | 0.062 | 0.933 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.688 | 0.312 | 0.688 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 14 | 0.312 | 0.31 [0.25, 0.44] | 0.875 | 0.875 | 0.125 | 0.357 | 0.500 | 2.071 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 14 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.357 | 0.643 | 1.000 | 0.286 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 14 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.286 | 0.714 | 0.857 | 0.286 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.312 | 0.688 | 0.875 | 0.250 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.143 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 7 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.667 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.667 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 16 | 14 | 0.312 | 0.31 [0.25, 0.44] | 0.875 | 0.875 | 0.125 | 0.357 | 0.500 | 2.071 | 0.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 14 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.357 | 0.643 | 1.000 | 0.286 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 14 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.286 | 0.714 | 0.857 | 0.286 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.312 | 0.688 | 0.875 | 0.250 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.143 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 7 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.667 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.667 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 16 | 14 | 0.312 | 0.31 [0.25, 0.44] | 0.875 | 0.875 | 0.125 | 0.357 | 0.500 | 2.071 | 0.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 16 | 14 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.357 | 0.643 | 1.000 | 0.286 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 16 | 14 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.286 | 0.714 | 0.857 | 0.286 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.312 | 0.688 | 0.875 | 0.250 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.143 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 7 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.667 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.312 | 0.167 | 0.000 | 1.333 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 0.833 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.333 | 1.667 | 0.333 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 16 | 14 | 0.312 | 0.31 [0.25, 0.44] | 0.875 | 0.875 | 0.125 | 0.357 | 0.500 | 2.071 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 16 | 14 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.357 | 0.643 | 1.000 | 0.286 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 16 | 14 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.286 | 0.714 | 0.857 | 0.286 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.312 | 0.688 | 0.875 | 0.250 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.143 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 7 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 7 | 0.062 | 0.06 [0.00, 0.19] | 0.125 | 0.125 | 0.375 | 0.143 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 0.062 | 0.312 | 0.000 | 0.286 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 0.062 | 0.312 | 0.000 | 0.286 | 1.857 | 0.286 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 16 | 7 | 0.062 | 0.06 [0.00, 0.19] | 0.125 | 0.125 | 0.375 | 0.143 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 0.062 | 0.312 | 0.000 | 0.286 | 1.143 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.250 | 0.000 | 0.429 | 1.429 | 0.286 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.250 | 0.125 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 14 | 0.312 | 0.31 [0.25, 0.44] | 0.875 | 0.875 | 0.125 | 0.357 | 0.500 | 2.071 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 14 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.357 | 0.643 | 1.000 | 0.286 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 14 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.000 | 0.286 | 0.714 | 0.857 | 0.286 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.312 | 0.31 [0.12, 0.50] | 0.562 | 0.562 | 0.000 | 0.312 | 0.688 | 0.875 | 0.250 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.571 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 7 | 0.438 | 0.44 [0.00, 0.88] | 0.438 | 0.438 | 0.000 | 1.000 | 0.000 | 1.143 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 7 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.857 | 0.143 | 0.857 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.375 | 0.375 | 0.000 | 0.375 | 0.625 | 0.375 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 10 | 0.500 | 0.50 [0.12, 0.88] | 0.625 | 0.625 | 0.062 | 0.800 | 0.100 | 1.800 | 0.100 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 10 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.125 | 0.800 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 10 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.125 | 0.800 | 0.000 | 1.100 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.312 | 0.31 [0.00, 0.75] | 0.312 | 0.312 | 0.000 | 0.312 | 0.688 | 0.312 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 11 | 0.250 | 0.25 [0.06, 0.44] | 0.625 | 0.625 | 0.125 | 0.364 | 0.455 | 2.091 | 0.364 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 11 | 0.188 | 0.19 [0.00, 0.38] | 0.500 | 0.500 | 0.250 | 0.273 | 0.364 | 1.636 | 0.364 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 11 | 0.125 | 0.12 [0.00, 0.38] | 0.500 | 0.500 | 0.312 | 0.182 | 0.364 | 1.727 | 0.364 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.062 | 0.06 [0.00, 0.19] | 0.375 | 0.375 | 0.125 | 0.062 | 0.812 | 0.750 | 0.188 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 16 | 16 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 16 | 0.750 | 0.75 [0.25, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 15 | 0.875 | 0.88 [0.75, 1.00] | 0.875 | 0.875 | 0.062 | 0.933 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.688 | 0.312 | 0.688 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 16 | 16 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 16 | 16 | 0.750 | 0.75 [0.25, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 15 | 0.875 | 0.88 [0.75, 1.00] | 0.875 | 0.875 | 0.062 | 0.933 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.688 | 0.312 | 0.688 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 16 | 4 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.188 | 0.250 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 4 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 16 | 16 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 16 | 16 | 0.750 | 0.75 [0.25, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 15 | 0.875 | 0.88 [0.75, 1.00] | 0.875 | 0.875 | 0.062 | 0.933 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.688 | 0.312 | 0.688 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 5 | 0.125 | 0.12 [0.00, 0.25] | 0.125 | 0.125 | 0.188 | 0.400 | 0.000 | 1.400 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 0.062 | 0.062 | 0.000 | 0.800 | 0.600 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 5 | 0.062 | 0.06 [0.00, 0.19] | 0.062 | 0.062 | 0.000 | 0.200 | 0.800 | 0.600 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 16 | 6 | 0.062 | 0.06 [0.00, 0.19] | 0.188 | 0.188 | 0.312 | 0.167 | 0.000 | 1.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 0.062 | 0.062 | 0.000 | 0.833 | 0.333 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 6 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.062 | 0.000 | 0.833 | 0.167 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 16 | 1.000 | 1.00 [1.00, 1.00] | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 16 | 0.750 | 0.75 [0.25, 1.00] | 0.750 | 0.750 | 0.000 | 0.750 | 0.250 | 0.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.875 | 0.88 [0.62, 1.00] | 0.875 | 0.875 | 0.000 | 0.875 | 0.125 | 0.875 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 15 | 0.875 | 0.88 [0.75, 1.00] | 0.875 | 0.875 | 0.062 | 0.933 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 15 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.733 | 0.267 | 0.733 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.688 | 0.69 [0.25, 1.00] | 0.688 | 0.688 | 0.000 | 0.688 | 0.312 | 0.688 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 11 | 0.500 | 0.50 [0.12, 0.88] | 0.562 | 0.562 | 0.188 | 0.727 | 0.000 | 1.545 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 11 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.062 | 0.727 | 0.182 | 0.909 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 11 | 0.500 | 0.50 [0.00, 1.00] | 0.500 | 0.500 | 0.062 | 0.727 | 0.182 | 0.909 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.250 | 0.25 [0.00, 0.75] | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.250 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 12 | 0.312 | 0.31 [0.12, 0.50] | 0.625 | 0.625 | 0.250 | 0.417 | 0.250 | 1.750 | 0.250 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 12 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.125 | 0.333 | 0.500 | 1.167 | 0.167 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 12 | 0.250 | 0.25 [0.00, 0.50] | 0.500 | 0.500 | 0.250 | 0.333 | 0.333 | 1.417 | 0.167 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.188 | 0.19 [0.00, 0.38] | 0.312 | 0.312 | 0.125 | 0.188 | 0.688 | 0.625 | 0.062 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.062 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.312 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.312 | 0.312 | 0.000 | 0.000 | 1.000 | 9.600 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.312 | 0.312 | 0.000 | 0.000 | 1.000 | 9.600 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 5 | 0.000 | 0.00 [0.00, 0.00] | 0.250 | 0.312 | 0.000 | 0.000 | 1.000 | 9.600 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.438 | 0.438 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 0.438 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.312 | 0.438 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 14 | 0.000 | 0.00 [0.00, 0.00] | 0.812 | 0.875 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 14 | 0.000 | 0.00 [0.00, 0.00] | 0.625 | 0.875 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 14 | 0.000 | 0.00 [0.00, 0.00] | 0.625 | 0.875 | 0.000 | 0.000 | 1.000 | 10.286 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.625 | 1.000 | 0.000 | 0.000 | 1.000 | 10.062 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 16 | 13 | 0.000 | 0.00 [0.00, 0.00] | 0.688 | 0.812 | 0.000 | 0.000 | 1.000 | 10.385 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 13 | 0.000 | 0.00 [0.00, 0.00] | 0.688 | 0.812 | 0.000 | 0.000 | 1.000 | 10.385 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 13 | 0.000 | 0.00 [0.00, 0.00] | 0.688 | 0.812 | 0.062 | 0.000 | 0.923 | 9.154 | 0.077 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.750 | 1.000 | 0.062 | 0.000 | 0.938 | 9.500 | 0.062 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.375 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.875 | 1.000 | 0.125 | 0.000 | 0.875 | 9.125 | 0.062 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 16 | 0.375 | 0.38 [0.00, 0.75] | 0.875 | 1.000 | 0.000 | 0.375 | 0.625 | 6.938 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 16 | 0.438 | 0.44 [0.00, 0.88] | 1.000 | 1.000 | 0.000 | 0.438 | 0.562 | 6.250 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.438 | 0.44 [0.00, 0.88] | 1.000 | 1.000 | 0.000 | 0.438 | 0.562 | 5.625 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.688 | 1.000 | 0.125 | 0.000 | 0.875 | 9.562 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 16 | 0.125 | 0.12 [0.00, 0.25] | 0.875 | 1.000 | 0.062 | 0.125 | 0.812 | 6.500 | 0.250 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 16 | 0.250 | 0.25 [0.06, 0.44] | 0.875 | 1.000 | 0.062 | 0.250 | 0.688 | 5.688 | 0.250 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.250 | 0.25 [0.06, 0.44] | 0.875 | 1.000 | 0.062 | 0.250 | 0.688 | 5.625 | 0.250 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 5 | 0.062 | 0.06 [0.00, 0.19] | 0.312 | 0.312 | 0.000 | 0.200 | 0.800 | 2.800 | 0.800 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 5 | 0.062 | 0.06 [0.00, 0.19] | 0.312 | 0.312 | 0.000 | 0.200 | 0.800 | 2.800 | 0.800 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 5 | 0.062 | 0.06 [0.00, 0.19] | 0.312 | 0.312 | 0.000 | 0.200 | 0.800 | 2.800 | 0.800 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.062 | 0.06 [0.00, 0.19] | 0.312 | 0.312 | 0.000 | 0.062 | 0.938 | 0.875 | 0.250 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.438 | 0.438 | 0.000 | 0.000 | 1.000 | 2.714 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.438 | 0.438 | 0.000 | 0.000 | 1.000 | 2.857 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 7 | 0.000 | 0.00 [0.00, 0.00] | 0.438 | 0.438 | 0.000 | 0.000 | 1.000 | 2.857 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.438 | 0.438 | 0.000 | 0.000 | 1.000 | 1.250 | 0.438 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 14 | 0.125 | 0.12 [0.00, 0.25] | 0.875 | 0.875 | 0.000 | 0.143 | 0.857 | 2.500 | 0.857 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 14 | 0.250 | 0.25 [0.06, 0.44] | 0.875 | 0.875 | 0.000 | 0.286 | 0.714 | 2.786 | 0.714 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 14 | 0.250 | 0.25 [0.06, 0.44] | 0.812 | 0.812 | 0.000 | 0.286 | 0.714 | 2.571 | 0.643 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.250 | 0.25 [0.06, 0.44] | 0.875 | 0.875 | 0.000 | 0.250 | 0.750 | 2.438 | 0.625 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 16 | 13 | 0.000 | 0.00 [0.00, 0.00] | 0.812 | 0.812 | 0.000 | 0.000 | 1.000 | 2.923 | 1.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 13 | 0.062 | 0.06 [0.00, 0.19] | 0.812 | 0.812 | 0.000 | 0.077 | 0.923 | 3.000 | 0.923 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 13 | 0.062 | 0.06 [0.00, 0.19] | 0.750 | 0.750 | 0.000 | 0.077 | 0.923 | 2.769 | 0.846 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.062 | 0.06 [0.00, 0.19] | 0.812 | 0.812 | 0.000 | 0.062 | 0.938 | 2.438 | 0.750 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 16 | 0 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 16 | 16 | 0.062 | 0.06 [0.00, 0.19] | 1.000 | 1.000 | 0.000 | 0.062 | 0.938 | 2.688 | 0.938 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 16 | 16 | 0.688 | 0.69 [0.38, 0.94] | 1.000 | 1.000 | 0.000 | 0.688 | 0.312 | 2.938 | 0.312 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 16 | 16 | 0.625 | 0.62 [0.19, 0.94] | 0.938 | 0.938 | 0.062 | 0.625 | 0.312 | 2.750 | 0.250 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 16 | 16 | 0.688 | 0.69 [0.38, 0.94] | 1.000 | 1.000 | 0.000 | 0.688 | 0.312 | 2.875 | 0.312 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 16 | 16 | 0.000 | 0.00 [0.00, 0.00] | 0.938 | 0.938 | 0.000 | 0.000 | 1.000 | 2.875 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 16 | 16 | 0.250 | 0.25 [0.06, 0.44] | 1.000 | 1.000 | 0.000 | 0.250 | 0.750 | 3.000 | 0.750 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 16 | 16 | 0.188 | 0.19 [0.00, 0.38] | 0.938 | 0.938 | 0.000 | 0.188 | 0.812 | 2.812 | 0.750 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 16 | 16 | 0.188 | 0.19 [0.00, 0.38] | 1.000 | 1.000 | 0.000 | 0.188 | 0.812 | 2.938 | 0.812 |
