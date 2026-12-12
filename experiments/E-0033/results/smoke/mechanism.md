| family | setting | arm | n fail | approach | grasp | transport | place | no_switch | mean holds (steps) | mean disp tgt obs->act (cm) | mean disp rec (cm) | disp at close tgt (cm) | F2 fired |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | v15 | L0 | 2/2 | 0 | 0 | 1 | 1 | 0 | 1.0 | 0.79 | 0.06 | 0.87 | - |
| F1 | v15 | L1 | 2/2 | 0 | 1 | 1 | 0 | 0 | 7.0 | 3.55 | 0.07 | 0.97 | - |
| F1 | v15 | L2 | 2/2 | 1 | 0 | 1 | 0 | 0 | 160.0 | 5.04 | 0.29 | 15.44 | - |
| F1 | v15 | SAT | 1/2 | 0 | 1 | 0 | 0 | 0 | 636.0 | 6.79 | 0.02 | 6.90 | - |
| F2 | d5-10 | L0 | 1/2 | 0 | 0 | 1 | 0 | 0 | 1.0 | 0.18 | 0.08 | 0.39 | 2/2 |
| F2 | d5-10 | L1 | 2/2 | 0 | 0 | 2 | 0 | 0 | 7.0 | 0.48 | 0.40 | 0.00 | 2/2 |
| F2 | d5-10 | L2 | 2/2 | 0 | 0 | 2 | 0 | 0 | 160.0 | 1.15 | 0.75 | 0.06 | 2/2 |
| F2 | d5-10 | SAT | 1/2 | 0 | 0 | 1 | 0 | 0 | 540.0 | 1.07 | 0.19 | 0.66 | 2/2 |
| F3 | v10 | L0 | 0/2 | 0 | 0 | 0 | 0 | 0 | 1.0 | 0.18 | 0.40 | 0.00 | - |
| F3 | v10 | L1 | 0/2 | 0 | 0 | 0 | 0 | 0 | 7.0 | 1.17 | 2.24 | 0.00 | - |
| F3 | v10 | L2 | 2/2 | 0 | 0 | 2 | 0 | 0 | 160.0 | 1.28 | 2.68 | 0.19 | - |
| F3 | v10 | SAT | 1/2 | 0 | 0 | 0 | 1 | 0 | 541.0 | 0.39 | 3.96 | 0.00 | - |
| F4 | sw1 | L0 | 2/2 | 1 | 0 | 0 | 1 | 0 | 1.0 | 0.07 | 0.00 | 0.00 | - |
| F4 | sw1 | L1 | 1/2 | 1 | 0 | 0 | 0 | 0 | 7.0 | 0.00 | 0.01 | 0.00 | - |
| F4 | sw1 | L2 | 2/2 | 1 | 0 | 0 | 1 | 0 | 160.0 | 1.63 | 0.00 | 0.00 | - |
| F4 | sw1 | SAT | 2/2 | 1 | 0 | 0 | 1 | 0 | 624.0 | 0.26 | 0.00 | 0.00 | - |

Trajectory seeds (full per-step traces of these seeds are in the job jsons rows[].tr):
F1 v15: 0 paired seeds with L0 success and L2 failure; first 5 (task,ep): []
F2 d5-10: 1 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(0, 0)]
   (0, 0): L0 t_ok=79 t_lift=47 | L2 phase=transport t_lift=347 dmin=0.062 disp_close={'tgt': 0.0, 'rec': 0.0005394407610689945}
F3 v10: 2 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(0, 0), (0, 1)]
   (0, 0): L0 t_ok=77 t_lift=50 | L2 phase=transport t_lift=183 dmin=0.077 disp_close={'tgt': 0.0038215678984931914, 'rec': 0.045425863681699014}
   (0, 1): L0 t_ok=176 t_lift=48 | L2 phase=transport t_lift=119 dmin=0.122 disp_close={'tgt': 0.0, 'rec': 0.0}
F4 sw1: 0 paired seeds with L0 success and L2 failure; first 5 (task,ep): []
