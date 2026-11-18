# Localization at the alarm, accumulated after it, and oracle upper bound

e2e: denominator = every episode with action (no alarm = failure); cond: among localized episodes. oracle: evidence accumulated from the true onset (uses the ground truth; upper bound only).

| exp | profile | method | budget | exposure | condition | point | n | n_localized | top1_e2e | top1_e2e_ci | top3_e2e | coverage_e2e | innocent_e2e | top1_cond | abstain_cond | set_size_cond | tie_cond |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.000 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 4.500 | 0.500 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.500 | 0.000 | 0.500 | 6.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 4.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 2 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.500 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.000 | 0.500 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.000 | 0.500 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.000 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 1 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.000 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.500 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.500 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 2 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.500 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 2 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.500 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.500 | 0.500 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 3.500 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 1.500 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 1 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 0.500 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 8.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 2 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.500 | 0.000 | 0.500 | 2.750 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.250 | 0.500 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.250 | 0.500 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.500 | 0.000 | 0.500 | 2.750 | 0.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 2.000 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.250 | 0.750 | 0.000 | 1.500 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 1.000 | 0.000 | 0.000 | 2.750 | 0.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 1.750 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.750 | 0.250 | 0.000 | 2.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.250 | 0.500 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.250 | 0.500 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.750 | 0.250 | 0.000 | 2.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.500 | 0.50 | 0.750 | 0.750 | 0.500 | 0.500 | 0.000 | 1.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.750 | 0.250 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.750 | 0.250 | 0.000 | 1.750 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.500 | 0.500 | 0.000 | 1.500 | 0.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.750 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.250 | 0.000 | 0.750 | 5.250 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 4.000 | 0.250 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 4.000 | 0.250 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 1.500 | 0.250 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.500 | 0.000 | 0.500 | 3.000 | 0.500 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.250 | 0.000 | 0.750 | 2.500 | 0.750 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.000 | 0.00 | 0.750 | 0.750 | 0.750 | 0.000 | 0.250 | 2.500 | 0.250 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 1.000 | 0.000 | 0.000 | 2.750 | 0.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 1.750 | 0.500 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.500 | 0.500 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 1.250 | 0.500 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.000 | 0.500 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.000 | 0.500 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.000 | 0.500 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 1.000 | 1.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 2 | 0.000 | 0.00 | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 2 | 0.000 | 0.00 | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 2 | 0.000 | 0.00 | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 1.500 | 0.500 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.500 | 0.500 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 2.500 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.500 | 0.500 | 0.000 | 0.000 | 1.000 | 3.000 | 1.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 3.000 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.250 | 0.000 | 0.250 | 0.750 | 0.750 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 2.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.250 | 0.667 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 3 | 0.250 | 0.25 | 0.750 | 0.750 | 0.250 | 0.333 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.250 | 0.667 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 3 | 0.250 | 0.25 | 0.750 | 0.750 | 0.250 | 0.333 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.250 | 0.667 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 3 | 0.250 | 0.25 | 0.750 | 0.750 | 0.250 | 0.333 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 3 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.667 | 0.333 | 1.667 | 0.333 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 2 | 0.500 | 0.50 | 0.500 | 0.500 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 2.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 4 | 0.250 | 0.25 | 1.000 | 1.000 | 0.250 | 0.250 | 0.500 | 3.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.500 | 0.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 | 0.500 | 0.500 | 0.500 | 0.250 | 0.250 | 1.750 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 1.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.750 | 0.75 | 1.000 | 1.000 | 0.000 | 0.750 | 0.250 | 1.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.500 | 0.500 | 0.500 | 0.000 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.250 | 0.25 | 0.250 | 0.250 | 0.250 | 0.500 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.250 | 0.000 | 0.750 | 0.250 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.250 | 0.25 | 0.250 | 0.250 | 0.250 | 0.500 | 0.000 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.250 | 0.000 | 0.500 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.250 | 0.000 | 0.500 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.250 | 0.25 | 0.750 | 0.750 | 0.500 | 0.250 | 0.250 | 1.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.250 | 0.500 | 0.250 | 1.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.500 | 0.50 | 1.000 | 1.000 | 0.000 | 0.500 | 0.500 | 1.500 | 0.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.250 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 2.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 0.500 | 0.50 | 0.750 | 0.750 | 0.000 | 0.500 | 0.500 | 2.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.750 | 0.250 | 0.750 | 0.000 | 1.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 2 | 0.000 | 0.00 | 0.000 | 0.000 | 0.500 | 0.000 | 0.000 | 2.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.000 | 0.000 | 1.000 | 0.000 | 1.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.250 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.500 | 1.000 | 0.000 | 0.000 | 1.000 | 10.500 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.250 | 0.000 | 0.000 | 1.000 | 9.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 1 | 0.000 | 0.00 | 0.250 | 0.250 | 0.000 | 0.000 | 1.000 | 12.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.250 | 0.000 | 0.000 | 1.000 | 9.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.250 | 0.000 | 0.000 | 1.000 | 9.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.250 | 0.000 | 0.000 | 1.000 | 9.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.250 | 0.000 | 0.000 | 1.000 | 2.250 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 2.000 | 1.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.500 | 0.250 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | alarm | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc60 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | acc120 | 4 | 1 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | alarm | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc60 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | acc120 | 4 | 0 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 |  |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | oracle | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
