# Operating regime: share of requests rejected, failed at a swap, timed out and delivered



| exp | profile | exposure | condition | n_scenarios | rejected | fail_swap | timeout | delivered |
|---|---|---|---|---|---|---|---|---|
| main | ideal | 0.083|uniform|q1 | abort | 24 | 0.131 | 0.060 | 0.000 | 0.808 |
| main | ideal | 0.083|uniform|q1 | benign_avail | 24 | 0.131 | 0.057 | 0.000 | 0.812 |
| main | ideal | 0.083|uniform|q1 | benign_integ | 24 | 0.131 | 0.056 | 0.000 | 0.813 |
| main | ideal | 0.083|uniform|q1 | none | 24 | 0.131 | 0.056 | 0.000 | 0.813 |
| main | ideal | 0.083|uniform|q1 | operation_success | 24 | 0.131 | 0.056 | 0.000 | 0.813 |
| main | ideal | 0.333|via_attacker|q0.5 | abort | 24 | 0.177 | 0.092 | 0.000 | 0.731 |
| main | ideal | 0.333|via_attacker|q0.5 | benign_avail | 24 | 0.177 | 0.087 | 0.000 | 0.736 |
| main | ideal | 0.333|via_attacker|q0.5 | benign_integ | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | ideal | 0.333|via_attacker|q0.5 | none | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | ideal | 0.333|via_attacker|q0.5 | operation_success | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | ideal | 0.333|via_attacker|q1 | abort | 24 | 0.177 | 0.138 | 0.000 | 0.685 |
| main | ideal | 0.333|via_attacker|q1 | benign_avail | 24 | 0.177 | 0.130 | 0.000 | 0.693 |
| main | ideal | 0.333|via_attacker|q1 | benign_integ | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | ideal | 0.333|via_attacker|q1 | none | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | ideal | 0.333|via_attacker|q1 | operation_success | 24 | 0.177 | 0.063 | 0.000 | 0.761 |
| main | nv_phenom_v2_p0.9 | 0.083|uniform|q1 | abort | 8 | 0.136 | 0.029 | 0.006 | 0.830 |
| main | nv_phenom_v2_p0.9 | 0.083|uniform|q1 | benign_avail | 8 | 0.136 | 0.026 | 0.007 | 0.831 |
| main | nv_phenom_v2_p0.9 | 0.083|uniform|q1 | benign_integ | 8 | 0.136 | 0.022 | 0.008 | 0.834 |
| main | nv_phenom_v2_p0.9 | 0.083|uniform|q1 | none | 8 | 0.136 | 0.022 | 0.008 | 0.834 |
| main | nv_phenom_v2_p0.9 | 0.083|uniform|q1 | operation_success | 8 | 0.136 | 0.022 | 0.008 | 0.834 |
| main | nv_phenom_v2_p0.9 | 0.333|via_attacker|q1 | abort | 8 | 0.182 | 0.106 | 0.020 | 0.692 |
| main | nv_phenom_v2_p0.9 | 0.333|via_attacker|q1 | benign_avail | 8 | 0.182 | 0.105 | 0.020 | 0.694 |
| main | nv_phenom_v2_p0.9 | 0.333|via_attacker|q1 | benign_integ | 8 | 0.182 | 0.035 | 0.015 | 0.768 |
| main | nv_phenom_v2_p0.9 | 0.333|via_attacker|q1 | none | 8 | 0.182 | 0.035 | 0.015 | 0.768 |
| main | nv_phenom_v2_p0.9 | 0.333|via_attacker|q1 | operation_success | 8 | 0.182 | 0.035 | 0.015 | 0.768 |
| main | nv_phenom_v2_p1 | 0.083|uniform|q1 | abort | 16 | 0.126 | 0.005 | 0.004 | 0.864 |
| main | nv_phenom_v2_p1 | 0.083|uniform|q1 | benign_avail | 16 | 0.126 | 0.002 | 0.004 | 0.868 |
| main | nv_phenom_v2_p1 | 0.083|uniform|q1 | benign_integ | 16 | 0.126 | 0.000 | 0.005 | 0.868 |
| main | nv_phenom_v2_p1 | 0.083|uniform|q1 | none | 16 | 0.126 | 0.000 | 0.005 | 0.868 |
| main | nv_phenom_v2_p1 | 0.083|uniform|q1 | operation_success | 16 | 0.126 | 0.000 | 0.005 | 0.868 |
| main | nv_phenom_v2_p1 | 0.333|via_attacker|q1 | abort | 16 | 0.171 | 0.087 | 0.014 | 0.729 |
| main | nv_phenom_v2_p1 | 0.333|via_attacker|q1 | benign_avail | 16 | 0.171 | 0.074 | 0.012 | 0.744 |
| main | nv_phenom_v2_p1 | 0.333|via_attacker|q1 | benign_integ | 16 | 0.171 | 0.000 | 0.010 | 0.819 |
| main | nv_phenom_v2_p1 | 0.333|via_attacker|q1 | none | 16 | 0.171 | 0.000 | 0.010 | 0.819 |
| main | nv_phenom_v2_p1 | 0.333|via_attacker|q1 | operation_success | 16 | 0.171 | 0.000 | 0.010 | 0.819 |
| ood | ideal | 0.083|uniform|q1 | abort | 3 | 0.091 | 0.038 | 0.000 | 0.871 |
| ood | ideal | 0.083|uniform|q1 | benign_avail | 3 | 0.091 | 0.041 | 0.000 | 0.868 |
| ood | ideal | 0.083|uniform|q1 | benign_integ | 3 | 0.091 | 0.036 | 0.000 | 0.873 |
| ood | ideal | 0.083|uniform|q1 | none | 3 | 0.091 | 0.036 | 0.000 | 0.873 |
| ood | ideal | 0.083|uniform|q1 | operation_success | 3 | 0.091 | 0.036 | 0.000 | 0.873 |
| ood | ideal | 0.333|via_attacker|q1 | abort | 3 | 0.145 | 0.087 | 0.000 | 0.768 |
| ood | ideal | 0.333|via_attacker|q1 | benign_avail | 3 | 0.145 | 0.079 | 0.000 | 0.776 |
| ood | ideal | 0.333|via_attacker|q1 | benign_integ | 3 | 0.145 | 0.037 | 0.000 | 0.818 |
| ood | ideal | 0.333|via_attacker|q1 | none | 3 | 0.145 | 0.037 | 0.000 | 0.818 |
| ood | ideal | 0.333|via_attacker|q1 | operation_success | 3 | 0.145 | 0.037 | 0.000 | 0.818 |
| r1r2 | ideal | 0.333|uniform|q1 | abort | 32 | 0.257 | 0.150 | 0.000 | 0.592 |
| r1r2 | ideal | 0.333|uniform|q1 | benign_avail | 32 | 0.257 | 0.142 | 0.000 | 0.601 |
| r1r2 | ideal | 0.333|uniform|q1 | benign_integ | 32 | 0.257 | 0.094 | 0.000 | 0.649 |
| r1r2 | ideal | 0.333|uniform|q1 | none | 32 | 0.257 | 0.094 | 0.000 | 0.649 |
| r1r2 | ideal | 0.333|uniform|q1 | operation_success | 32 | 0.257 | 0.094 | 0.000 | 0.649 |
