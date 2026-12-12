Decision: **KILL**

- F3 v10 (primary) N - base success@60s: +0.180 [+0.050, +0.280] (200 cells, 10 tasks)
- static regression N - base (220-step cap): -0.130 [-0.190, -0.080] (100 cells, 10 tasks)

- F2_d8t (descriptive) N - base: +0.000 [+0.000, +0.000] (100 cells, 10 tasks)

| cell | arm | n | success | t_ok median s | throughput /min | approach | grasp | transport | place | missing |
|---|---|---|---|---|---|---|---|---|---|---|
| F3_v10 | N | 200 | 68.0 | 6.2 | 1.607 | 0 | 0 | 16 | 48 | 0 |
| F3_v10 | base | 200 | 50.0 | 6.0 | 0.884 | 2 | 0 | 30 | 68 | 0 |
| F3_v10 | TV | 100 | 62.0 | 18.4 | 1.059 | 3 | 0 | 15 | 20 | 0 |
| F3_v10 | PI0 | 100 | 68.0 | 6.2 | 1.607 | 0 | 0 | 8 | 24 | 0 |
| F2_d8t | N | 100 | 0.0 | None | 0.000 | 0 | 0 | 0 | 0 | 100 |
| F2_d8t | base | 100 | 0.0 | None | 0.000 | 0 | 0 | 0 | 0 | 100 |
| F2_d8t | TV | 100 | 49.0 | 16.1 | 0.748 | 23 | 3 | 22 | 3 | 0 |
| F2_d8t | PI0 | 100 | 50.0 | 5.8 | 0.847 | 18 | 5 | 24 | 3 | 0 |

Per task success (N / base):
- F3_v10: t0=70/40 t1=90/50 t2=60/40 t3=80/70 t4=90/60 t5=50/20 t6=60/90 t7=60/30 t8=50/40 t9=70/60
- F2_d8t: t0=0/0 t1=0/0 t2=0/0 t3=0/0 t4=0/0 t5=0/0 t6=0/0 t7=0/0 t8=0/0 t9=0/0
- REG_static: t0=30/40 t1=40/50 t2=20/40 t3=50/70 t4=50/60 t5=20/20 t6=60/90 t7=30/30 t8=30/40 t9=40/60

Missing cells (scored as failure): {"F3_v10": {"N": 0, "base": 0}, "F2_d8t": {"N": 100, "base": 100}, "REG_static": {"N": 0, "base": 0}}
