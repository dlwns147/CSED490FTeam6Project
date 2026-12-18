Verdict: **SIM-WIN** (moving, OURS against TV, in simulation with board-measured delays, TurboVLA checkpoint rel). Panel verdicts (LOSS, then WIN, else OPEN): all tasks WIN; without task 5 None. SIM-WIN needs both WIN; SIM-LOSS needs LOSS on all tasks. Ratios of completions per minute, moving: T(TV0)/T(TV) = 0.95 [0.12, 4.30], T(OURS)/T(TV0) = 3.65 [0.94, 28.18].

| contrast | completions per minute, ratio | success difference, pp |
|---|---|---|
| OURS / TV, mov | 3.46 [2.91, 4.07] | +0.0 [+0.0, +0.0] |
| OURS / TV, s0 | 2.34 [1.48, 3.31] | +0.0 [+0.0, +0.0] |
| OURS / PI0, mov | 3.81 [0.86, 29.59] | +25.0 [+0.0, +75.0] |
| OURS / PI0, s0 | 0.76 [0.51, 1.06] | +0.0 [+0.0, +0.0] |
| OURS / TV0, mov | 3.65 [0.94, 28.18] | +25.0 [+0.0, +75.0] |
| OURS / TV0, s0 | 3.59 [1.07, 15.41] | +25.0 [+0.0, +75.0] |
| TV0 / TV, mov | 0.95 [0.12, 4.30] | -25.0 [-75.0, +0.0] |
| TV0 / TV, s0 | 0.65 [0.10, 3.01] | -25.0 [-75.0, +0.0] |
| OURS / TV7, mov | 2.21 [1.45, 3.27] | +0.0 [+0.0, +0.0] |
| OURS / TV7, s0 | 5.00 [2.02, 17.39] | +25.0 [+0.0, +75.0] |
| TV7 / TV, mov | 1.56 [0.94, 2.59] | +0.0 [+0.0, +0.0] |
| TV7 / TV, s0 | 0.47 [0.09, 1.64] | -25.0 [-75.0, +0.0] |
| OURS / TVX, mov | 12.37 [4.39, inf] | +50.0 [+0.0, +100.0] |
| OURS / TVX, s0 | 2.31 [1.50, 3.22] | +0.0 [+0.0, +0.0] |
| TV / TVX, mov | 3.57 [1.43, inf] | +50.0 [+0.0, +100.0] |
| TV / TVX, s0 | 0.99 [0.94, 1.01] | +0.0 [+0.0, +0.0] |

| left out (moving) | ratio | success pp | verdict alone |
|---|---|---|---|
| task 1 | 3.17 [2.97, 3.37] | +0.0 [+0.0, +0.0] | WIN |
| task 6 | 3.67 [2.88, 4.47] | +0.0 [+0.0, +0.0] | WIN |

Window of 3 s charged to each success: {'mov': {'ratio': 2.7871853546910756, 'ratio_ci': [2.3862068965517245, 3.319062181447503]}, 's0': {'ratio': 1.9711316397228633, 'ratio_ci': [1.3880597014925369, 2.5199430199430197]}}
Ratio moving over ratio at speed 0 (no conclusion drawn): {'est': 1.4780437769735442, 'ci': [0.9236735761265906, 2.741833663657051]}

| cell | solved | per min | s when solved | first grasp | offset cm, median / p90 | still on the plate 10 s later | solved by task | failures | delay steps |
|---|---|---|---|---|---|---|---|---|---|
| OURS, mov | 4/4 | 7.57 | 7.9 | 4 | [3.5, 4.35] | [4, 4] | [2, 2] | {} | {'2': 1.0} |
| TV, mov | 4/4 | 2.19 | 27.4 | 4 | [4.32, 5.63] | [4, 4] | [2, 2] | {} | {'24': 0.8788, '25': 0.1212} |
| TV0, mov | 3/4 | 2.08 | 8.9 | 4 | [2.49, 2.54] | [3, 3] | [2, 1] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7, mov | 4/4 | 3.42 | 17.6 | 4 | [2.0, 4.4] | [4, 4] | [2, 2] | {} | {'7': 1.0} |
| TVX, mov | 2/4 | 0.61 | 38.0 | 4 | [3.56, 3.75] | [2, 2] | [0, 2] | {'released on the plate, did not stay 3 s': 2} | {'24': 0.7748, '25': 0.2072, '29': 0.018} |
| PI0, mov | 3/4 | 1.99 | 10.2 | 4 | [4.22, 4.83] | [3, 3] | [2, 1] | {'released on the plate, did not stay 3 s': 1} | {'3': 1.0} |
| OURS, s0 | 4/4 | 7.67 | 7.8 | 4 | [0.6, 1.25] | [0, 0] | [2, 2] | {} | {'2': 1.0} |
| TV, s0 | 4/4 | 3.27 | 18.3 | 4 | [1.29, 1.55] | [0, 0] | [2, 2] | {} | {'24': 0.8667, '25': 0.1333} |
| TV0, s0 | 3/4 | 2.14 | 8.1 | 4 | [1.09, 1.67] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7, s0 | 3/4 | 1.53 | 19.1 | 4 | [1.2, 2.33] | [0, 0] | [1, 2] | {'released on the plate, did not stay 3 s': 1} | {'7': 1.0} |
| TVX, s0 | 4/4 | 3.32 | 18.1 | 4 | [1.97, 2.37] | [0, 0] | [2, 2] | {} | {'24': 0.7727, '25': 0.1818, '29': 0.0455} |
| PI0, s0 | 4/4 | 10.06 | 6.0 | 4 | [1.36, 2.29] | [0, 0] | [2, 2] | {} | {'3': 1.0} |

Runtime identity read from the policy processes (device, GPU, UUID, checkpoint sha256):
- OURS: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', '5735f2a9581d937d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', '5735f2a9581d937d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', '5735f2a9581d937d')]
- TV: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TV0: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TV7: [('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TVX: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- PI0: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', '877b3ec1130548b6'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', '877b3ec1130548b6')]

Decision time reported by the policy server, ms (median, p95, max): GPU servers shared by several clients, NOT the delays used
- OURS | mov: {'dec_ms': [44.5, 61.4, 346.0]}
- OURS | s0: {'dec_ms': [37.5, 47.4, 298.9]}
- TV | mov: {'dec_ms': [66.0, 99.3, 986.9], 'rtt_ms': [70.2, 152.3, 991.2], 'gap_ms': [1298.1, 1491.9, 2169.9]}
- TV | s0: {'dec_ms': [64.5, 86.6, 101.3], 'rtt_ms': [71.5, 131.9, 397.6], 'gap_ms': [1311.3, 1516.6, 1540.0]}
- PI0 | mov: {'dec_ms': [151.5, 208.0, 378.0], 'rtt_ms': [155.8, 268.7, 425.6], 'gap_ms': [412.1, 547.9, 728.7]}
- PI0 | s0: {'dec_ms': [161.7, 194.7, 402.5], 'rtt_ms': [168.8, 256.4, 548.6], 'gap_ms': [448.8, 565.9, 943.3]}

Pairing: {'units': 8, 'start_differs': 0, 'path_differs': 0}
Claim: success-margin claim against released TurboVLA only.
Descriptive, not part of the claim: OURS / TVX moving ratio 12.37 [4.39, inf] (interval reaches 1: False); OURS - TVX success difference +50.0 pp [+0.0, +100.0].
Board logs: None
