Verdict: **OPEN** (moving, OURS against TV, in simulation with board-measured delays, TurboVLA checkpoint rel). Panel verdicts (LOSS, then WIN, else OPEN): all tasks OPEN; without task 5 OPEN. SIM-WIN needs both WIN; SIM-LOSS needs LOSS on all tasks. Ratios of completions per minute, moving: T(TV0)/T(TV) = 1.25 [0.82, 1.93], T(OURS)/T(TV0) = 1.09 [0.69, 1.77].

| contrast | completions per minute, ratio | success difference, pp |
|---|---|---|
| OURS / TV, mov | 1.37 [0.81, 2.47] | +0.7 [-16.7, +18.7] |
| OURS / TV, s0 | 2.43 [1.89, 3.09] | +0.0 [+0.0, +0.0] |
| OURS / PI0, mov | 0.54 [0.38, 0.77] | -12.7 [-22.7, -3.3] |
| OURS / PI0, s0 | 1.01 [0.74, 1.35] | +0.0 [+0.0, +0.0] |
| OURS / TV0, mov | 1.09 [0.69, 1.77] | +0.7 [-14.0, +15.3] |
| OURS / TV0, s0 | 1.77 [1.00, 3.66] | +6.0 [+0.0, +20.0] |
| TV0 / TV, mov | 1.25 [0.82, 1.93] | +0.0 [-14.7, +14.7] |
| TV0 / TV, s0 | 1.37 [0.75, 2.28] | -6.0 [-20.0, +0.0] |
| OURS / TV7, mov | 1.58 [0.95, 2.92] | +8.7 [-7.3, +27.3] |
| OURS / TV7, s0 | 2.55 [1.49, 4.28] | +8.0 [+0.0, +18.0] |
| TV7 / TV, mov | 0.87 [0.62, 1.22] | -8.0 [-20.0, +4.7] |
| TV7 / TV, s0 | 0.95 [0.62, 1.45] | -8.0 [-18.0, +0.0] |
| OURS / TVX, mov | 1.45 [0.87, 2.64] | +2.0 [-14.7, +20.0] |
| OURS / TVX, s0 | 2.61 [1.84, 3.84] | +4.0 [+0.0, +12.0] |
| TV / TVX, mov | 1.06 [0.75, 1.43] | +1.3 [-11.3, +12.7] |
| TV / TVX, s0 | 1.07 [0.92, 1.37] | +4.0 [+0.0, +12.0] |

| left out (moving) | ratio | success pp | verdict alone |
|---|---|---|---|
| task 0 | 1.51 [0.89, 2.77] | +3.7 [-14.1, +22.2] | OPEN |
| task 1 | 1.46 [0.83, 2.75] | +3.0 [-15.6, +22.2] | OPEN |
| task 2 | 1.35 [0.77, 2.56] | +0.0 [-18.5, +20.0] | OPEN |
| task 3 | 1.53 [0.91, 2.79] | +4.4 [-12.6, +23.0] | OPEN |
| task 4 | 1.39 [0.79, 2.65] | +1.5 [-17.0, +21.5] | OPEN |
| task 5 | 1.14 [0.72, 1.82] | -5.2 [-20.7, +9.6] | OPEN |
| task 6 | 1.32 [0.75, 2.46] | +0.0 [-18.5, +20.0] | OPEN |
| task 7 | 1.46 [0.83, 2.72] | +2.2 [-17.0, +21.5] | OPEN |
| task 8 | 1.36 [0.76, 2.61] | -0.7 [-19.3, +19.3] | OPEN |
| task 9 | 1.25 [0.73, 2.27] | -2.2 [-20.0, +17.0] | OPEN |

Window of 3 s charged to each success: {'mov': {'ratio': 1.3378328675604088, 'ratio_ci': [0.8220316301649656, 2.2944914123834024]}, 's0': {'ratio': 2.0265296590378323, 'ratio_ci': [1.6775442507907927, 2.4138015389186833]}}
Ratio moving over ratio at speed 0 (no conclusion drawn): {'est': 0.5647862184756719, 'ci': [0.33080870042136645, 0.9803648001101071]}

| cell | solved | per min | s when solved | first grasp | offset cm, median / p90 | still on the plate 10 s later | solved by task | failures | delay steps |
|---|---|---|---|---|---|---|---|---|---|
| OURS, mov | 113/150 | 1.92 | 11.6 | 150 | [2.14, 5.82] | [112, 113] | [9, 11, 15, 9, 10, 13, 12, 8, 12, 14] | {'lifted, never released on the plate': 1, 'released on the plate, did not stay 3 s': 36} | {'2': 1.0} |
| TV, mov | 112/150 | 1.40 | 22.4 | 130 | [2.46, 5.61] | [112, 112] | [13, 14, 14, 14, 11, 5, 11, 10, 10, 10] | {'bowl never lifted': 6, 'lifted, never released on the plate': 11, 'released on the plate, did not stay 3 s': 21} | {'24': 0.9027, '25': 0.0973} |
| TV0, mov | 112/150 | 1.76 | 13.8 | 126 | [2.22, 5.23] | [112, 112] | [13, 8, 14, 12, 12, 8, 11, 10, 9, 15] | {'bowl never lifted': 8, 'released on the plate, did not stay 3 s': 30} | {'0': 1.0} |
| TV7, mov | 100/150 | 1.22 | 19.3 | 126 | [2.44, 5.37] | [99, 100] | [10, 10, 13, 11, 12, 2, 11, 10, 8, 13] | {'bowl never lifted': 11, 'lifted, never released on the plate': 4, 'released on the plate, did not stay 3 s': 35} | {'7': 1.0} |
| TVX, mov | 110/150 | 1.33 | 23.5 | 144 | [2.49, 5.57] | [109, 110] | [10, 13, 14, 12, 10, 4, 12, 10, 15, 10] | {'bowl never lifted': 4, 'lifted, never released on the plate': 6, 'released on the plate, did not stay 3 s': 30} | {'24': 0.7266, '25': 0.2658, '26': 0.001, '27': 0.0028, '29': 0.001, '30': 0.0003, '31': 0.0024} |
| PI0, mov | 132/150 | 3.55 | 8.7 | 146 | [2.23, 4.86] | [132, 132] | [10, 12, 15, 13, 12, 13, 15, 13, 14, 15] | {'bowl never lifted': 2, 'lifted, never released on the plate': 1, 'released on the plate, did not stay 3 s': 15} | {'3': 1.0} |
| OURS, s0 | 50/50 | 7.79 | 7.7 | 50 | [1.22, 2.2] | [0, 0] | [5, 5, 5, 5, 5, 5, 5, 5, 5, 5] | {} | {'2': 1.0} |
| TV, s0 | 50/50 | 3.21 | 18.7 | 44 | [1.58, 2.87] | [0, 0] | [5, 5, 5, 5, 5, 5, 5, 5, 5, 5] | {} | {'24': 0.9138, '25': 0.0862} |
| TV0, s0 | 47/50 | 4.40 | 9.8 | 41 | [1.18, 3.02] | [0, 0] | [5, 5, 5, 5, 5, 2, 5, 5, 5, 5] | {'bowl never lifted': 2, 'released on the plate, did not stay 3 s': 1} | {'0': 1.0} |
| TV7, s0 | 46/50 | 3.06 | 14.4 | 45 | [1.34, 2.18] | [0, 0] | [5, 4, 5, 4, 5, 4, 5, 4, 5, 5] | {'lifted, never released on the plate': 1, 'released on the plate, did not stay 3 s': 3} | {'7': 1.0} |
| TVX, s0 | 48/50 | 2.99 | 17.6 | 48 | [1.34, 2.33] | [0, 0] | [5, 5, 5, 5, 5, 4, 5, 4, 5, 5] | {'bowl never lifted': 1, 'released on the plate, did not stay 3 s': 1} | {'24': 0.6957, '25': 0.2889, '26': 0.0034, '27': 0.0051, '29': 0.0017, '30': 0.0017, '31': 0.0034} |
| PI0, s0 | 50/50 | 7.71 | 7.8 | 49 | [1.12, 2.5] | [0, 0] | [5, 5, 5, 5, 5, 5, 5, 5, 5, 5] | {} | {'3': 1.0} |

Runtime identity read from the policy processes (device, GPU, UUID, checkpoint sha256):
- OURS: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', '5735f2a9581d937d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', '5735f2a9581d937d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', '5735f2a9581d937d')]
- TV: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TV0: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TV7: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- TVX: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', 'd031ad7be05a2f5d'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', 'd031ad7be05a2f5d'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', 'd031ad7be05a2f5d')]
- PI0: [('cuda:1', 'NVIDIA GeForce RTX 3090', '39bbebd8-a574-78ed-6d49-d8ea8a4d25f8', '877b3ec1130548b6'), ('cuda:2', 'NVIDIA GeForce RTX 3090', '6b7254f5-0396-735c-4e47-82ef3abc6b7e', '877b3ec1130548b6'), ('cuda:3', 'NVIDIA GeForce RTX 3090', '9a9f2772-daa4-b7ca-c445-d4f06c74fee6', '877b3ec1130548b6')]

Decision time reported by the policy server, ms (median, p95, max): GPU servers shared by several clients, NOT the delays used
- OURS | mov: {'dec_ms': [42.2, 54.5, 536.7]}
- OURS | s0: {'dec_ms': [42.1, 55.3, 487.6]}
- TV | mov: {'dec_ms': [64.2, 119.6, 1010.9], 'rtt_ms': [71.2, 144.3, 1015.5], 'gap_ms': [1305.2, 2138.3, 3521.6]}
- TV | s0: {'dec_ms': [81.4, 150.5, 195.6], 'rtt_ms': [95.6, 182.5, 388.2], 'gap_ms': [1832.5, 2503.5, 3410.4]}
- PI0 | mov: {'dec_ms': [150.5, 189.0, 574.5], 'rtt_ms': [398.0, 1057.1, 1541.7], 'gap_ms': [801.2, 1410.6, 1968.2]}
- PI0 | s0: {'dec_ms': [167.5, 208.1, 279.8], 'rtt_ms': [202.7, 410.0, 675.7], 'gap_ms': [483.9, 707.0, 982.8]}

Pairing: {'units': 200, 'start_differs': 3, 'path_differs': 0}
Claim: no claim (verdict is not a WIN).
Descriptive, not part of the claim: OURS / TVX moving ratio 1.45 [0.87, 2.64] (interval reaches 1: True); OURS - TVX success difference +2.0 pp [-14.7, +20.0].
Board logs: None
