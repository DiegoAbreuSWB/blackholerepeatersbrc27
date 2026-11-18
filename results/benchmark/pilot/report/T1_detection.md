# Episode detection (test split)

det_action: episodes with >= 1 executed action; det_all: every episode (operational denominator). 95 % CI: percentile bootstrap over seeds (condition twins resampled together). Delay medians: 'cens' counts undetected episodes as +inf; 'det' is among detected only (not an estimate of the delay).

| exp | profile | method | budget | exposure | condition | view | family | n_episodes | n_with_action | det_all | det_all_ci | det_action | det_action_ci | fa_per_clean_hour | fa_per_clean_hour_arm | median_delay_action_cens_s | median_delay_action_det_s | median_measured_pairs_det | median_requests_det |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | ideal | const | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | const | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 33.157 | 33.157 | 0.000 | 109.000 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 78.963 | 78.963 | 0.000 | 164.500 |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 7.957 | 0.000 | inf | 44.997 | 0.000 | 242.000 |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 0.000 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 0.000 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 0.000 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 7.957 | 17.094 | inf | 16.374 | 0.000 | 109.000 |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 17.094 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 17.094 | inf |  |  |  |
| main | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.957 | 17.094 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 40.657 | 40.657 | 0.000 | 123.000 |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 78.963 | 78.963 | 0.000 | 164.500 |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 0.000 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 0.000 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 0.000 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 0.000 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 11.935 | 25.641 | inf | 36.374 | 0.000 | 148.000 |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 11.935 | 25.641 | inf | 39.941 | 0.000 | 91.000 |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 25.641 | inf |  |  |  |
| main | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 11.935 | 25.641 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 35.657 | 35.657 | 0.000 | 117.500 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 0.000 | 69.500 |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 0.000 | 79.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 0.000 | 70.000 |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 0.000 | 79.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 23.963 | 23.963 | 0.000 | 66.000 |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 0.000 | 79.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 23.963 | 23.963 | 0.000 | 66.000 |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 2.000 | 79.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 23.963 | 23.963 | 1.000 | 66.000 |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 8.500 | 79.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 23.963 | 23.963 | 10.000 | 66.000 |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 58.500 | 79.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 23.963 | 23.963 | 46.500 | 66.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 43.963 | 43.963 | 79.000 | 100.000 |
| main | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 33.157 | 33.157 | 87.500 | 109.000 |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 0.000 | 79.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 0.000 | 70.000 |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 2.000 | 79.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 1.000 | 70.000 |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 8.500 | 79.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 10.500 | 70.000 |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 62.181 | 113.000 | 137.000 |
| main | ideal | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 15.657 | 15.657 | 58.500 | 79.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 26.463 | 26.463 | 49.000 | 70.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 43.963 | 43.963 | 79.000 | 100.000 |
| main | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 33.157 | 33.157 | 87.500 | 109.000 |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 3.000 | 91.000 |
| main | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 15.000 | 91.000 |
| main | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 62.181 | 113.000 | 137.000 |
| main | ideal | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 4.215 | 133.000 | 170.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 38.963 | 38.963 | 72.000 | 92.000 |
| main | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 25.657 | 25.657 | 76.000 | 96.000 |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 3.000 | 91.000 |
| main | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 15.000 | 91.000 |
| main | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 62.181 | 113.000 | 137.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 4.215 | 133.000 | 170.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 38.963 | 38.963 | 72.000 | 92.000 |
| main | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 25.657 | 25.657 | 76.000 | 96.000 |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 3.000 | 91.000 |
| main | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 15.000 | 91.000 |
| main | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.591 | 1.488 | inf | 39.997 | 191.000 | 233.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.591 | 1.488 | inf | 64.805 | 191.000 | 233.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.591 | 1.488 | inf | 62.181 | 113.000 | 137.000 |
| main | ideal | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 1.591 | 1.488 | 22.106 | 22.106 | 162.500 | 201.500 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.591 | 1.709 | inf | 119.941 | 177.000 | 233.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.591 | 1.709 | inf | 104.941 | 156.000 | 210.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 1.591 | 1.709 | 38.963 | 38.963 | 72.000 | 92.000 |
| main | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 1.591 | 1.709 | 25.657 | 25.657 | 76.000 | 96.000 |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 3.000 | 91.000 |
| main | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 37.985 | 15.000 | 91.000 |
| main | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 62.181 | 113.000 | 137.000 |
| main | ideal | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 4.215 | 133.000 | 170.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 38.963 | 38.963 | 72.000 | 92.000 |
| main | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 25.657 | 25.657 | 76.000 | 96.000 |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 112.957 | 0.000 | 242.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.132 | 4.132 | 0.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 19.950 | 19.950 | 0.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 6.259 | 0.000 | 91.000 |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 6.632 | 6.632 | 0.000 | 57.000 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 57.450 | 57.450 | 0.000 | 121.500 |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 2.397 | 4.486 | inf | 29.588 | 0.000 | 75.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 2.397 | 0.000 | inf | 12.005 | 0.000 | 31.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 2.397 | 0.000 | inf | 12.005 | 0.000 | 31.000 |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 11.632 | 11.632 | 0.000 | 66.000 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 7.005 | 0.000 | 23.000 |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 4.132 | 4.132 | 0.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 14.950 | 14.950 | 0.000 | 42.000 |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 11.632 | 11.632 | 0.000 | 66.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 19.950 | 19.950 | 0.000 | 53.000 |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 11.632 | 11.632 | 0.000 | 66.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 19.950 | 19.950 | 0.000 | 53.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 7.477 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 11.632 | 11.632 | 3.500 | 66.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 0.000 | 19.950 | 19.950 | 0.500 | 53.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 34.132 | 34.132 | 15.500 | 109.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 44.950 | 44.950 | 16.000 | 100.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 31.259 | 108.000 | 137.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 42.005 | 67.000 | 91.000 |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 4.132 | 4.132 | 0.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 14.950 | 14.950 | 0.000 | 42.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 4.132 | 4.132 | 3.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 14.950 | 14.950 | 0.500 | 42.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 4.132 | 4.132 | 7.000 | 50.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 14.950 | 14.950 | 6.000 | 42.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 34.132 | 34.132 | 82.000 | 109.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.995 | 8.579 | 37.450 | 37.450 | 65.000 | 87.000 |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.995 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 5.982 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 5.982 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 7.191 | 5.982 | inf | 92.139 | 166.000 | 200.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 5.982 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 7.191 | 8.579 | inf | 22.895 | 51.000 | 69.000 |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 7.191 | 8.579 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 3.196 | 1.495 | inf | 29.491 | 6.000 | 158.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 3.196 | 1.495 | inf | 72.139 | 8.000 | 158.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 3.196 | 1.495 | inf | 19.029 | 6.000 | 200.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 4.486 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.196 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 2.397 | 0.000 | inf | 87.139 | 155.000 | 185.000 |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 5.147 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.598 | 0.000 | inf | 67.139 | 8.000 | 148.000 |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 2.991 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 2.991 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 2.991 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 2.991 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 2.397 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.495 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | const | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.473 | 4.473 | 0.000 | 174.500 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 3.952 | 3.952 | 0.000 | 79.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.422 | 2.422 | 0.000 | 16.000 |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 15.984 | 22.438 | inf | 4.841 | 0.000 | 179.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 15.984 | 22.438 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 15.984 | 22.438 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 15.984 | 22.438 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 15.984 | 8.580 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 15.984 | 8.580 | 2.422 | 2.422 | 0.000 | 16.000 |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 15.984 | 8.580 | inf |  |  |  |
| main | nv_phenom_v2_p1 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 15.984 | 8.580 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.473 | 4.473 | 0.000 | 174.500 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 3.952 | 3.952 | 0.000 | 79.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.422 | 2.422 | 0.000 | 16.000 |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.243 | 4.243 | 0.000 | 50.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 2.166 | 0.000 | 9.000 |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 6.394 | 11.967 | 4.473 | 4.473 | 0.000 | 174.500 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 6.394 | 11.967 | inf | 8.425 | 0.000 | 56.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 6.394 | 11.967 | inf | 64.862 | 0.000 | 137.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 6.394 | 11.967 | inf |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 6.394 | 0.000 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 6.394 | 0.000 | 7.422 | 7.422 | 0.000 | 29.000 |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 6.394 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 6.394 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.473 | 4.473 | 0.000 | 174.500 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 3.952 | 3.952 | 0.000 | 79.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.083|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.422 | 2.422 | 0.000 | 16.000 |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.083|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 4.243 | 4.243 | 0.000 | 50.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 12.422 | 12.422 | 0.000 | 39.000 |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 4.243 | 4.243 | 0.000 | 50.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 12.422 | 12.422 | 0.000 | 39.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 7.479 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 4.243 | 4.243 | 1.000 | 50.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.996 | 0.000 | 12.422 | 12.422 | 1.500 | 39.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.996 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 6.743 | 6.743 | 6.000 | 54.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 17.422 | 17.422 | 8.500 | 46.000 |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 4.488 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 4.488 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 4.488 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.083|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 4.488 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 1.716 | 6.743 | 6.743 | 41.000 | 54.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 1.716 | 12.422 | 12.422 | 28.500 | 39.000 |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.473 | 4.473 | 0.000 | 174.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 3.952 | 3.952 | 0.000 | 79.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 1.743 | 1.743 | 0.000 | 46.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.422 | 2.422 | 0.000 | 16.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.473 | 4.473 | 5.500 | 174.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 3.952 | 3.952 | 2.500 | 79.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 1.743 | 1.743 | 0.500 | 46.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.422 | 2.422 | 0.500 | 16.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 2.992 | 4.473 | 4.473 | 33.000 | 174.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 3.197 | 2.992 | inf | 53.425 | 26.000 | 137.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 3.432 | 1.743 | 1.743 | 5.500 | 46.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 3.432 | 2.422 | 2.422 | 2.500 | 16.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 2.992 | 4.473 | 4.473 | 147.500 | 174.500 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.083|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 3.432 | 1.743 | 1.743 | 36.500 | 46.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 2 | 2 | 1.000 | 1.00 | 1.000 | 1.00 | 3.197 | 3.432 | 2.422 | 2.422 | 12.000 | 16.000 |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 3.197 | 3.432 | inf | 17.166 | 8.000 | 49.000 |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.083|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 3.197 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.799 | 0.000 | inf | 82.166 | 21.000 | 170.000 |
| main | nv_phenom_v2_p1 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 0.799 | 0.000 | inf | 19.478 | 2.000 | 137.000 |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 3.432 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.496 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.500 | 0.50 | 0.500 | 0.50 | 1.598 | 2.992 | inf | 7.166 | 9.000 | 31.000 |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 2.992 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 1.598 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.083|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 0.000 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| main | nv_phenom_v2_p1 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 2 | 2 | 0.000 | 0.00 | 0.000 | 0.00 | 0.799 | 1.716 | inf |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | const | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 7.230 | 7.230 | 0.000 | 23.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 7.230 | 7.230 | 0.000 | 23.000 |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 7.230 | 7.230 | 0.000 | 23.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 19.730 | 19.730 | 0.000 | 50.000 |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.338 | 4.338 | 0.000 | 16.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.338 | 4.338 | 0.000 | 16.000 |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 10.703 | 10.703 | 14.338 | 14.338 | 0.000 | 39.500 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 10.703 | 10.703 | 14.730 | 14.730 | 0.000 | 39.500 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 116.838 | 0.000 | 230.000 |
| r1r2 | ideal | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 116.838 | 0.000 | 230.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 39.338 | 39.338 | 0.000 | 87.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 31.838 | 31.838 | 0.000 | 76.000 |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 14.338 | 14.338 | 0.000 | 40.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 16.838 | 16.838 | 0.000 | 49.000 |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | endpoint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 17.230 | 17.230 | 0.000 | 49.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 21.838 | 21.838 | 0.000 | 59.000 |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 17.230 | 17.230 | 0.000 | 49.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 21.838 | 21.838 | 0.000 | 59.000 |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 17.230 | 17.230 | 1.000 | 49.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 21.838 | 21.838 | 0.000 | 59.000 |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 8.919 | 8.919 | inf |  |  |  |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 17.230 | 17.230 | 4.000 | 49.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 21.838 | 21.838 | 5.000 | 59.000 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 54.338 | 54.338 | 16.500 | 115.500 |
| r1r2 | ideal | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 61.838 | 61.838 | 18.500 | 128.500 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 17.230 | 17.230 | 22.500 | 49.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 21.838 | 21.838 | 24.500 | 59.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 9.338 | 9.338 | 14.500 | 27.000 |
| r1r2 | ideal | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 8.919 | 8.919 | 4.730 | 4.730 | 8.500 | 16.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 14.338 | 14.338 | 0.000 | 40.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 16.838 | 16.838 | 0.000 | 49.000 |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 14.338 | 14.338 | 0.500 | 40.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 16.838 | 16.838 | 0.000 | 49.000 |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 14.338 | 14.338 | 2.500 | 40.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 16.838 | 16.838 | 3.500 | 49.000 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 54.338 | 54.338 | 16.500 | 115.500 |
| r1r2 | ideal | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 61.838 | 61.838 | 18.500 | 128.500 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 14.338 | 14.338 | 16.000 | 40.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 16.838 | 16.838 | 19.000 | 49.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.730 | 4.730 | 9.500 | 16.000 |
| r1r2 | ideal | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 4.730 | 4.730 | 8.500 | 16.000 |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 49.338 | 3.500 | 108.500 |
| r1r2 | ideal | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 71.838 | 4.500 | 147.500 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 29.338 | 29.338 | 9.500 | 72.000 |
| r1r2 | ideal | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 36.838 | 36.838 | 10.000 | 83.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 49.338 | 3.500 | 108.500 |
| r1r2 | ideal | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 71.838 | 4.500 | 147.500 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 29.338 | 29.338 | 9.500 | 72.000 |
| r1r2 | ideal | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 36.838 | 36.838 | 10.000 | 83.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 49.338 | 3.500 | 108.500 |
| r1r2 | ideal | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 71.838 | 4.500 | 147.500 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.351 | 5.351 | inf | 77.230 | 7.000 | 158.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.351 | 5.351 | inf | 126.446 | 18.000 | 242.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 5.351 | 5.351 | 29.338 | 29.338 | 9.500 | 72.000 |
| r1r2 | ideal | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 5.351 | 5.351 | 36.838 | 36.838 | 10.000 | 83.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 1.784 | 1.784 | inf | 77.230 | 76.500 | 158.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.784 | 1.784 | 109.730 | 109.730 | 110.000 | 215.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.784 | 1.784 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.784 | 1.784 | 2.230 | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 49.338 | 3.500 | 108.500 |
| r1r2 | ideal | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 71.838 | 4.500 | 147.500 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 7.135 | 7.135 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 7.135 | 7.135 | inf |  |  |  |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 7.135 | 7.135 | 29.338 | 29.338 | 9.500 | 72.000 |
| r1r2 | ideal | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 7.135 | 7.135 | 36.838 | 36.838 | 10.000 | 83.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 44.338 | 43.000 | 95.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 84.338 | 83.500 | 172.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 2.230 | 5.000 | 9.000 |
| r1r2 | ideal | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 10.703 | 10.703 | inf | 2.230 | 5.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | const | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.131 | 2.131 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 0.000 | 0.000 | 2.964 | 2.964 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 7.094 | 7.094 | 0.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 7.964 | 7.964 | 0.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 1.787 | 1.787 | inf | 127.932 | 0.000 | 242.000 |
| r1r2 | nv_phenom_v2_p0.9 | cusum_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 1.787 | 1.787 | inf | 126.717 | 0.000 | 242.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 17.865 | 17.865 | inf | 2.094 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 17.865 | 17.865 | inf | 2.943 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 17.865 | 17.865 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | ewma_node_src | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 17.865 | 17.865 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 5.360 | 5.360 | 14.197 | 14.197 | 0.000 | 39.500 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 5.360 | 5.360 | 15.464 | 15.464 | 0.000 | 39.500 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 5.360 | 5.360 | inf | 22.943 | 0.000 | 56.000 |
| r1r2 | nv_phenom_v2_p0.9 | ewma_src | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 5.360 | 5.360 | inf | 22.094 | 0.000 | 56.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | abort | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 21.438 | 21.438 | inf | 2.094 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 21.438 | 21.438 | inf | 2.943 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 21.438 | 21.438 | 70.464 | 70.464 | 0.000 | 141.000 |
| r1r2 | nv_phenom_v2_p0.9 | fail_rate_agg | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | baseline | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 21.438 | 21.438 | 69.197 | 69.197 | 0.000 | 141.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | abort | ctrl_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 4.614 | 4.614 | 0.000 | 16.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_avail | ctrl_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 2.932 | 2.932 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | benign_integ | ctrl_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 102.932 | 0.000 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_ctrl | -1.000 | 0.333|uniform|q1 | operation_success | ctrl_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 101.717 | 0.000 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | abort | endpoint | qnt_glr | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.75 | 23.225 | 23.225 | 12.131 | 7.111 | 0.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_avail | endpoint | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 23.225 | 23.225 | inf | 10.443 | 0.000 | 27.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | benign_integ | endpoint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.912 | 47.912 | 0.000 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_endpoint | -1.000 | 0.333|uniform|q1 | operation_success | endpoint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.114 | 47.114 | 0.000 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.75 | 23.225 | 23.225 | 12.131 | 7.111 | 0.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 23.225 | 23.225 | inf | 10.443 | 0.000 | 27.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.912 | 47.912 | 0.000 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.114 | 47.114 | 0.000 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.75 | 23.225 | 23.225 | 12.131 | 7.111 | 0.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 23.225 | 23.225 | inf | 10.443 | 0.500 | 27.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.912 | 47.912 | 3.500 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.050 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 23.225 | 23.225 | 47.114 | 47.114 | 3.000 | 103.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 13.399 | 13.399 | 4.631 | 4.631 | 1.000 | 16.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 13.399 | 13.399 | 2.964 | 2.964 | 1.500 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 13.399 | 13.399 | inf | 47.932 | 11.500 | 100.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 0.200 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 13.399 | 13.399 | inf | 21.717 | 2.500 | 50.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | abort | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 26.681 | 26.681 | 26.000 | 69.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_avail | joint | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 25.412 | 25.412 | 23.500 | 62.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | benign_integ | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint | 1.000 | 0.333|uniform|q1 | operation_success | joint | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 4.614 | 4.614 | 0.000 | 16.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 2.932 | 2.932 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 102.932 | 0.000 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 101.717 | 0.000 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 4.614 | 4.614 | 0.000 | 16.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 46.449 | 46.449 | 2.932 | 2.932 | 0.000 | 9.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 102.932 | 7.000 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.050 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 46.449 | 46.449 | inf | 101.717 | 7.500 | 207.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 9.826 | 9.826 | 7.094 | 7.094 | 1.500 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 9.826 | 9.826 | 7.964 | 7.964 | 2.000 | 23.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 9.826 | 9.826 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 0.200 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 9.826 | 9.826 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | abort | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 17.094 | 17.094 | 22.000 | 49.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_avail | joint_full | qnt_glr | 4 | 4 | 1.000 | 1.00 | 1.000 | 1.00 | 1.787 | 1.787 | 17.912 | 17.912 | 18.500 | 43.500 |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | benign_integ | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_joint_full | 1.000 | 0.333|uniform|q1 | operation_success | joint_full | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 5.360 | 5.360 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.360 | 5.360 | inf | 97.995 | 2.000 | 200.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.360 | 5.360 | inf | 72.932 | 5.000 | 148.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.050 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.360 | 5.360 | inf | 27.111 | 5.000 | 69.000 |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 0.200 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | abort | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | glr_quantum | 1.000 | 0.333|uniform|q1 | operation_success | quantum | qnt_glr | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 1.787 | 1.787 | inf | 72.150 | 3.000 | 148.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 1.787 | 1.787 | inf | 47.995 | 3.000 | 99.000 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 50.464 | 9.000 | 104.500 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 0.000 | 0.000 | inf | 106.717 | 23.500 | 213.500 |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | parity_cusum_src | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.500 | 0.50 | 0.500 | 0.50 | 5.360 | 5.360 | inf | 44.614 | 2.000 | 98.500 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.750 | 0.75 | 0.750 | 0.75 | 5.360 | 5.360 | 92.964 | 87.932 | 6.000 | 179.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.360 | 5.360 | inf | 17.932 | 1.000 | 49.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 5.360 | 5.360 | inf | 117.150 | 8.000 | 230.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 1.787 | 1.787 | inf | 17.078 | 3.000 | 49.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 1.787 | 1.787 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 1.787 | 1.787 | inf | 107.150 | 17.000 | 210.000 |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | qst_agg | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 0.000 | 0.000 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 3.573 | 3.573 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 3.573 | 3.573 | inf | 97.995 | 2.000 | 200.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 3.573 | 3.573 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.050 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 3.573 | 3.573 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 2.680 | 2.680 | inf | 111.284 | 21.000 | 220.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 2.680 | 2.680 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 2.680 | 2.680 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 0.200 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 2.680 | 2.680 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | abort | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 2.680 | 2.680 | inf | 62.150 | 56.000 | 128.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_avail | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 2.680 | 2.680 | inf |  |  |  |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | benign_integ | quantum | baseline | 4 | 4 | 0.250 | 0.25 | 0.250 | 0.25 | 2.680 | 2.680 | inf | 37.995 | 53.000 | 83.000 |
| r1r2 | nv_phenom_v2_p0.9 | route_anom | 1.000 | 0.333|uniform|q1 | operation_success | quantum | baseline | 4 | 4 | 0.000 | 0.00 | 0.000 | 0.00 | 2.680 | 2.680 | inf |  |  |  |
