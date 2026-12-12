| check | expected | actual | |
|---|---|---|---|
| A diff_C | 28.571 | 28.571 | PASS |
| A diff_R | 0.0 | 0.0 | PASS |
| A R-C | -28.571 | -28.571 | PASS |
| A decision | GO/C | GO/C | PASS |
| A base rate | 47.619 | 47.619 | PASS |
| A C rate | 76.19 | 76.19 | PASS |
| B decision | FUTILE | FUTILE | PASS |
| B hi both | (0.0, 0.0) | (0.0, 0.0) | PASS |
| C diff_C | 9.524 | 9.524 | PASS |
| C decision | INCONCLUSIVE | INCONCLUSIVE | PASS |
| C lo<=0 | True | True | PASS |
| D cells used/dropped | (100, 5) | (100, 5) | PASS |
| D dropped for all arms (base rate on 100 cells) | 45.0 | 45.0 | PASS |
| E no decision | absent | absent | PASS |
| F tie best arm | C | C | PASS |
| A mech base fails | 55 | 55 | PASS |
| A mech base nolift+lifted=fails | 55 | 55 | PASS |

CI printed (not asserted): {"A": {"diff_C_vs_base": [28.571, 25.0, 32.67], "diff_R_vs_base": [0.0, 0.0, 0.0], "diff_R_minus_C": [-28.571, -32.65, -25.0]}, "B": {"diff_C_vs_base": [0.0, 0.0, 0.0], "diff_R_vs_base": [0.0, 0.0, 0.0], "diff_R_minus_C": [0.0, 0.0, 0.0]}, "C": {"diff_C_vs_base": [9.524, 0.0, 25.93], "diff_R_vs_base": [0.0, 0.0, 0.0], "diff_R_minus_C": [-9.524, -26.17, 0.0]}, "D": {"diff_C_vs_base": [30.0, 25.71, 35.16], "diff_R_vs_base": [0.0, 0.0, 0.0], "diff_R_minus_C": [-30.0, -35.16, -25.74]}, "E": {"diff_C_vs_base": null, "diff_R_vs_base": null, "diff_R_minus_C": null}, "F": {"diff_C_vs_base": [28.571, 25.0, 32.67], "diff_R_vs_base": [28.571, 25.0, 32.67], "diff_R_minus_C": [0.0, 0.0, 0.0]}}

