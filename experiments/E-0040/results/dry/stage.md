Outcome: **OPEN** (B = +25.0 [+0.0, +50.0] pp, 4 units). First grasp agrees: False; throughput agrees: False.

| contrast | success pp | first grasp pp | throughput ratio | success per task pp | units won / lost |
|---|---|---|---|---|---|
| B: BOARD - SIM, moving | +25.0 [+0.0, +50.0] | +25.0 [+0.0, +50.0] | 3.454 [1.013, 7.771] | t1 +0 t6 +50 | 1 / 0 |
| features: MIX - SIM, moving | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0.999 [0.999, 1.000] | t1 +0 t6 +0 | 0 / 0 |
| delay: BOARD - MIX, moving | +25.0 [+0.0, +50.0] | +25.0 [+0.0, +50.0] | 3.456 [1.013, 7.777] | t1 +0 t6 +50 | 1 / 0 |
| BOARD - SIM, speed 0 | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | 0.996 [0.992, 1.000] | t1 +0 t6 +0 | 0 / 0 |

| cell | success | first grasp | robot s | launch / stuck episodes | success by task | first grasp by task |
|---|---|---|---|---|---|---|
| mov|BOARD | 4/4 | 3/4 | 31 | 1 / 0 | {'1': 2, '6': 2} | {'1': 2, '6': 1} |
| mov|MIX | 3/4 | 2/4 | 83 | 0 / 0 | {'1': 2, '6': 1} | {'1': 2, '6': 0} |
| mov|SIM | 3/4 | 2/4 | 83 | 0 / 0 | {'1': 2, '6': 1} | {'1': 2, '6': 0} |
| s0|BOARD | 4/4 | 4/4 | 27 | 0 / 0 | {'1': 2, '6': 2} | {'1': 2, '6': 2} |
| s0|SIM | 4/4 | 4/4 | 27 | 0 / 0 | {'1': 2, '6': 2} | {'1': 2, '6': 2} |

Delay. ms as median / p95 / max; dec_ms = decision time of the registered formula, e31_ms = NPU-now + head.
| cell | decisions | steps used | dec_ms | e31_ms | NPU now | head | pre + post | round trip | steps by formula | by NPU+head | by full round trip |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mov|BOARD | 78 | {'2': 1.0} | 54.0 / 62.0 / 71.0 | 42.0 / 49.8 / 58.9 | 15.7 / 15.9 / 16.2 | 26.2 / 33.9 / 42.7 | 0.3 | 68.3 / 77.8 / 89.4 | {'2': 1.0} | {'1': 0.9615, '2': 0.0385} | {'2': 1.0} |
| mov|MIX | 209 | {'1': 0.8947, '2': 0.1053} | 53.8 / 60.2 / 70.5 | 41.6 / 48.1 / 58.3 | 15.7 / 15.8 / 15.9 | 25.9 / 32.3 / 42.5 | 0.3 | 67.9 / 95.7 / 280.7 | {'2': 1.0} | {'1': 0.9761, '2': 0.0239} | {'2': 0.9665, '3': 0.0287, '6': 0.0048} |
| mov|SIM | 209 | {'1': 0.8947, '2': 0.1053} | - | - | - | - | - | - | - | - | - |
| s0|BOARD | 70 | {'2': 1.0} | 54.0 / 63.4 / 68.3 | 41.8 / 51.3 / 56.1 | 15.7 / 15.8 / 15.9 | 26.1 / 35.5 / 40.2 | 0.3 | 68.1 / 77.5 / 82.3 | {'2': 1.0} | {'1': 0.9286, '2': 0.0714} | {'2': 1.0} |
| s0|SIM | 70 | {'1': 0.8429, '2': 0.1571} | - | - | - | - | - | - | - | - | - |

Failures on the board only (moving): []
Drift, stored E-0038 rows against SIM (other noise stream): None
