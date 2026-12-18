Verdict: **SIM-WIN** (moving, OURS against TV, in simulation with board-measured delays, TurboVLA checkpoint rel). Panel verdicts (LOSS, then WIN, else OPEN): all tasks WIN; without task 5 None. SIM-WIN needs both WIN; SIM-LOSS needs LOSS on all tasks. Ratios of completions per minute, moving: T(TV0)/T(TV) = 0.95 [0.12, 4.30], T(OURS)/T(TV0) = 3.65 [0.94, 28.18].

| contrast | completions per minute, ratio | success difference, pp |
|---|---|---|
| OURS / TV, mov | 3.47 [2.93, 4.06] | +0.0 [+0.0, +0.0] |
| OURS / TV, s0 | 2.34 [1.48, 3.31] | +0.0 [+0.0, +0.0] |
| OURS / PI0, mov | 1.85 [0.87, 3.54] | +0.0 [+0.0, +0.0] |
| OURS / PI0, s0 | 0.77 [0.51, 1.07] | +0.0 [+0.0, +0.0] |
| OURS / TV0, mov | 3.65 [0.94, 28.18] | +25.0 [+0.0, +75.0] |
| OURS / TV0, s0 | 3.59 [1.07, 15.41] | +25.0 [+0.0, +75.0] |
| TV0 / TV, mov | 0.95 [0.12, 4.30] | -25.0 [-75.0, +0.0] |
| TV0 / TV, s0 | 0.65 [0.10, 3.01] | -25.0 [-75.0, +0.0] |
| OURS / TV7, mov | 2.22 [1.46, 3.27] | +0.0 [+0.0, +0.0] |
| OURS / TV7, s0 | 5.00 [2.02, 17.39] | +25.0 [+0.0, +75.0] |
| TV7 / TV, mov | 1.56 [0.94, 2.59] | +0.0 [+0.0, +0.0] |
| TV7 / TV, s0 | 0.47 [0.09, 1.64] | -25.0 [-75.0, +0.0] |
| OURS / TVX, mov | 12.39 [4.39, inf] | +50.0 [+0.0, +100.0] |
| OURS / TVX, s0 | 2.31 [1.50, 3.22] | +0.0 [+0.0, +0.0] |
| TV / TVX, mov | 3.57 [1.43, inf] | +50.0 [+0.0, +100.0] |
| TV / TVX, s0 | 0.99 [0.94, 1.01] | +0.0 [+0.0, +0.0] |

| left out (moving) | ratio | success pp | verdict alone |
|---|---|---|---|
| task 1 | 3.17 [2.97, 3.37] | +0.0 [+0.0, +0.0] | WIN |
| task 6 | 3.68 [2.91, 4.45] | +0.0 [+0.0, +0.0] | WIN |

Window of 3 s charged to each success: {'mov': {'ratio': 2.7903780068728516, 'ratio_ci': [2.3972286374133946, 3.315682281059063]}, 's0': {'ratio': 1.9711316397228633, 'ratio_ci': [1.3880597014925369, 2.5199430199430197]}}
Ratio moving over ratio at speed 0 (no conclusion drawn): {'est': 1.4803787592436446, 'ci': [0.9236735761265906, 2.7381384700402616]}

| cell | solved | per min | s when solved | first grasp | offset cm, median / p90 | still on the plate 10 s later | solved by task | failures | delay steps |
|---|---|---|---|---|---|---|---|---|---|
| OURS, mov | 4/4 | 7.58 | 7.9 | 4 | [3.82, 4.28] | [4, 4] | [2, 2] | {} | {'2': 1.0} |
| TV, mov | 4/4 | 2.19 | 27.4 | 4 | [4.32, 5.63] | [4, 4] | [2, 2] | {} | {'24': 0.8788, '25': 0.1212} |
| TV0, mov | 3/4 | 2.08 | 8.9 | 4 | [2.49, 2.54] | [3, 3] | [2, 1] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7, mov | 4/4 | 3.42 | 17.6 | 4 | [2.0, 4.4] | [4, 4] | [2, 2] | {} | {'7': 1.0} |
| TVX, mov | 2/4 | 0.61 | 38.0 | 4 | [3.56, 3.75] | [2, 2] | [0, 2] | {'released on the plate, did not stay 3 s': 2} | {'24': 0.7748, '25': 0.2072, '29': 0.018} |
| PI0, mov | 4/4 | 4.10 | 14.6 | 4 | [4.42, 5.34] | [4, 4] | [2, 2] | {} | {'3': 1.0} |
| OURS, s0 | 4/4 | 7.67 | 7.8 | 4 | [0.6, 1.25] | [0, 0] | [2, 2] | {} | {'2': 1.0} |
| TV, s0 | 4/4 | 3.27 | 18.3 | 4 | [1.29, 1.55] | [0, 0] | [2, 2] | {} | {'24': 0.8667, '25': 0.1333} |
| TV0, s0 | 3/4 | 2.14 | 8.1 | 4 | [1.09, 1.67] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7, s0 | 3/4 | 1.53 | 19.1 | 4 | [1.2, 2.33] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'7': 1.0} |
| TVX, s0 | 4/4 | 3.32 | 18.1 | 4 | [1.97, 2.37] | [0, 0] | [2, 2] | {} | {'24': 0.7727, '25': 0.1818, '29': 0.0455} |
| PI0, s0 | 4/4 | 10.02 | 6.0 | 4 | [1.19, 2.23] | [0, 0] | [2, 2] | {} | {'3': 1.0} |

Decision time reported by the policy server, ms (median, p95, max): GPU servers shared by several clients, NOT the delays used
- OURS | mov: {'dec_ms': [42.7, 56.8, 357.3]}
- OURS | s0: {'dec_ms': [37.5, 49.9, 316.2]}
- TV | mov: {'dec_ms': [61.5, 82.9, 990.1], 'rtt_ms': [65.8, 148.4, 994.0], 'gap_ms': [1256.0, 1492.6, 2157.9]}
- TV | s0: {'dec_ms': [59.8, 72.0, 77.5], 'rtt_ms': [65.5, 92.4, 575.5], 'gap_ms': [1252.3, 1471.0, 1685.8]}
- PI0 | mov: {'dec_ms': [159.3, 187.5, 225.1], 'rtt_ms': [162.9, 195.4, 336.7], 'gap_ms': [425.9, 472.8, 611.9]}
- PI0 | s0: {'dec_ms': [159.5, 193.6, 199.0], 'rtt_ms': [166.0, 214.6, 351.7], 'gap_ms': [433.0, 500.3, 633.3]}

Pairing: {'units': 8, 'start_differs': 0, 'path_differs': 0}
Board logs: None
