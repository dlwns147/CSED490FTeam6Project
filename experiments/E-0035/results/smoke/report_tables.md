Decision: **KILL**

- F3 v10 (primary) N - base success@60s: -0.500 [-0.500, -0.500] (2 cells, 1 tasks)
- static regression N - base (220-step cap): +0.000 [+0.000, +0.000] (2 cells, 1 tasks)

- F2_d8t (descriptive) N - base: +0.000 [+0.000, +0.000] (2 cells, 1 tasks)

| cell | arm | n | success | t_ok median s | throughput /min | approach | grasp | transport | place | missing |
|---|---|---|---|---|---|---|---|---|---|---|
| F3_v10 | N | 2 | 0.0 | None | 0.000 | 0 | 0 | 0 | 2 | 0 |
| F3_v10 | base | 2 | 50.0 | 18.1 | 0.769 | 0 | 0 | 0 | 1 | 0 |
| F2_d8t | N | 2 | 100.0 | 9.6 | 6.266 | 0 | 0 | 0 | 0 | 0 |
| F2_d8t | base | 2 | 100.0 | 14.7 | 4.082 | 0 | 0 | 0 | 0 | 0 |
| F2_d8t | TV | 2 | 100.0 | 15.1 | 3.987 | 0 | 0 | 0 | 0 | 0 |
| F2_d8t | PI0 | 2 | 100.0 | 24.4 | 2.459 | 0 | 0 | 0 | 0 | 0 |

Per task success (N / base):
- F3_v10: t0=0/50
- F2_d8t: t0=100/100
- REG_static: t0=100/100

Missing cells (scored as failure): {"F3_v10": {"N": 0, "base": 0}, "F2_d8t": {"N": 0, "base": 0}, "REG_static": {"N": 0, "base": 0}}
