Verdict: **SIM-WIN** (moving, OURS against TV, in simulation with board-measured delays, TurboVLA checkpoint rel). With all tasks the WIN condition holds: True; without task 5: None. May write "the lead is decision time": False.

| contrast | completions per minute, ratio | success difference, pp |
|---|---|---|
| OURS / TV | mov | 2.94 [2.26, 3.75] | +0.0 [+0.0, +0.0] |
| OURS / TV | s0 | 2.35 [1.49, 3.32] | +0.0 [+0.0, +0.0] |
| OURS / PI0 | mov | 3.42 [0.67, 28.83] | +25.0 [+0.0, +75.0] |
| OURS / PI0 | s0 | 0.80 [0.54, 1.08] | +0.0 [+0.0, +0.0] |
| OURS / TV0 | mov | 3.66 [0.94, 28.18] | +25.0 [+0.0, +75.0] |
| OURS / TV0 | s0 | 3.59 [1.07, 15.41] | +25.0 [+0.0, +75.0] |
| TV0 / TV | mov | 0.80 [0.13, 3.26] | -25.0 [-75.0, +0.0] |
| TV0 / TV | s0 | 0.66 [0.10, 3.02] | -25.0 [-75.0, +0.0] |
| OURS / TV7 | mov | 2.22 [1.46, 3.27] | +0.0 [+0.0, +0.0] |
| OURS / TV7 | s0 | 5.00 [2.02, 17.39] | +25.0 [+0.0, +75.0] |
| TV7 / TV | mov | 1.32 [0.99, 1.80] | +0.0 [+0.0, +0.0] |
| TV7 / TV | s0 | 0.47 [0.09, 1.64] | -25.0 [-75.0, +0.0] |
| OURS / TVX | mov | 5.48 [2.95, 22.41] | +25.0 [+0.0, +75.0] |
| OURS / TVX | s0 | 2.30 [1.48, 3.22] | +0.0 [+0.0, +0.0] |
| TV / TVX | mov | 1.86 [0.91, 7.88] | +25.0 [+0.0, +75.0] |
| TV / TVX | s0 | 0.98 [0.94, 1.00] | +0.0 [+0.0, +0.0] |

| left out (moving) | ratio | success pp | verdict alone |
|---|---|---|---|
| task 1 | 3.49 [2.95, 4.00] | +0.0 [+0.0, +0.0] | WIN |
| task 6 | 2.55 [1.96, 3.14] | +0.0 [+0.0, +0.0] | WIN |

Window of 3 s charged to each success: {'mov': {'ratio': 2.405963302752293, 'ratio_ci': [1.9477993858751275, 2.8910505836575875]}, 's0': {'ratio': 1.9757505773672053, 'ratio_ci': [1.393864013266998, 2.5270655270655262]}}
Ratio moving over ratio at speed 0 (no conclusion drawn): {'est': 1.2510950098529374, 'ci': [0.8120543216605347, 1.9058765197450651]}

| cell | solved | per min | s when solved | first grasp | offset cm, median / p90 | still on the plate 10 s later | solved by task | failures | delay steps |
|---|---|---|---|---|---|---|---|---|---|
| OURS | mov | 4/4 | 7.59 | 7.9 | 4 | [3.94, 4.35] | [4, 4] | [2, 2] | {} | {'2': 1.0} |
| TV | mov | 4/4 | 2.58 | 23.2 | 4 | [1.97, 4.94] | [4, 4] | [2, 2] | {} | {'24': 0.6964, '25': 0.2857, '29': 0.0179} |
| TV0 | mov | 3/4 | 2.08 | 8.9 | 4 | [2.49, 2.54] | [3, 3] | [2, 1] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7 | mov | 4/4 | 3.42 | 17.6 | 4 | [2.0, 4.4] | [4, 4] | [2, 2] | {} | {'7': 1.0} |
| TVX | mov | 3/4 | 1.39 | 23.3 | 4 | [4.9, 4.98] | [3, 3] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'24': 0.6842, '25': 0.2895, '29': 0.0263} |
| PI0 | mov | 3/4 | 2.22 | 7.0 | 4 | [3.45, 4.73] | [3, 3] | [2, 1] | {'released on the plate, did not stay 3 s': 1} | {'3': 1.0} |
| OURS | s0 | 4/4 | 7.67 | 7.8 | 4 | [0.6, 1.25] | [0, 0] | [2, 2] | {} | {'2': 1.0} |
| TV | s0 | 4/4 | 3.26 | 18.4 | 4 | [1.02, 1.34] | [0, 0] | [2, 2] | {} | {'24': 0.7111, '25': 0.2889} |
| TV0 | s0 | 3/4 | 2.14 | 8.1 | 4 | [1.09, 1.67] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7 | s0 | 3/4 | 1.53 | 19.1 | 4 | [1.2, 2.33] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'7': 1.0} |
| TVX | s0 | 4/4 | 3.33 | 18.0 | 4 | [1.54, 2.45] | [0, 0] | [2, 2] | {} | {'24': 0.7045, '25': 0.2955} |
| PI0 | s0 | 4/4 | 9.64 | 6.2 | 4 | [1.76, 2.26] | [0, 0] | [2, 2] | {} | {'3': 1.0} |

Decision time reported by the policy server, ms (median, p95, max): GPU servers shared by several clients, NOT the delays used
- OURS | mov: {'dec_ms': [48.6, 95.4, 467.0]}
- OURS | s0: {'dec_ms': [46.9, 64.5, 518.3]}
- TV | mov: {'dec_ms': [77.8, 153.5, 1104.8], 'rtt_ms': [95.5, 279.7, 1109.5], 'gap_ms': [1610.2, 2065.5, 2637.2]}
- TV | s0: {'dec_ms': [73.3, 145.6, 159.4], 'rtt_ms': [97.8, 180.0, 187.5], 'gap_ms': [1698.9, 2410.8, 2571.4]}
- PI0 | mov: {'dec_ms': [738.6, 1067.0, 2132.4], 'rtt_ms': [778.6, 1440.0, 2900.3], 'gap_ms': [1017.8, 1928.4, 3198.2]}
- PI0 | s0: {'dec_ms': [844.9, 1205.7, 2149.3], 'rtt_ms': [1079.5, 1517.1, 3294.6], 'gap_ms': [1421.9, 2052.9, 3532.9]}

Pairing: {'units': 8, 'start_differs': 0, 'path_differs': 0}
Board logs: None
