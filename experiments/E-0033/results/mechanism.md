| family | setting | arm | n fail | approach | grasp | transport | place | no_switch | mean holds (steps) | mean disp tgt obs->act (cm) | mean disp rec (cm) | disp at close tgt (cm) | F2 fired |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | v15 | L0 | 40/50 | 4 | 10 | 23 | 3 | 0 | 1.1 | 0.63 | 0.02 | 0.98 | - |
| F1 | v15 | L1 | 48/50 | 5 | 11 | 30 | 2 | 0 | 7.0 | 3.32 | 0.07 | 4.90 | - |
| F1 | v15 | L2 | 50/50 | 12 | 5 | 32 | 1 | 0 | 160.0 | 6.63 | 0.14 | 4.08 | - |
| F1 | v15 | SAT | 45/50 | 7 | 8 | 30 | 0 | 0 | 788.1 | 4.70 | 0.09 | 5.38 | - |
| F2 | d5-10 | L0 | 20/50 | 5 | 3 | 5 | 7 | 0 | 1.1 | 0.27 | 0.00 | 0.29 | 48/50 |
| F2 | d5-10 | L1 | 32/50 | 11 | 4 | 14 | 3 | 0 | 7.0 | 1.04 | 0.04 | 1.19 | 47/50 |
| F2 | d5-10 | L2 | 50/50 | 21 | 5 | 18 | 6 | 0 | 160.0 | 0.98 | 0.11 | 0.95 | 50/50 |
| F2 | d5-10 | SAT | 14/50 | 5 | 4 | 4 | 1 | 0 | 497.6 | 0.81 | 0.02 | 0.30 | 50/50 |
| F3 | v10 | L0 | 19/50 | 0 | 0 | 4 | 15 | 0 | 1.1 | 0.26 | 0.44 | 0.00 | - |
| F3 | v10 | L1 | 31/50 | 1 | 0 | 8 | 22 | 0 | 7.0 | 1.30 | 1.78 | 0.09 | - |
| F3 | v10 | L2 | 49/50 | 15 | 6 | 27 | 1 | 0 | 159.0 | 0.59 | 3.92 | 0.63 | - |
| F3 | v10 | SAT | 20/50 | 0 | 0 | 7 | 13 | 0 | 536.1 | 0.60 | 4.24 | 0.06 | - |
| F4 | sw1 | L0 | 44/50 | 14 | 3 | 0 | 27 | 0 | 1.1 | 0.14 | 0.00 | 0.02 | - |
| F4 | sw1 | L1 | 46/50 | 17 | 9 | 0 | 20 | 0 | 7.0 | 0.67 | 0.00 | 0.05 | - |
| F4 | sw1 | L2 | 50/50 | 31 | 9 | 0 | 10 | 0 | 160.0 | 0.43 | 0.00 | 0.23 | - |
| F4 | sw1 | SAT | 44/50 | 19 | 3 | 0 | 22 | 0 | 698.2 | 0.21 | 0.00 | 0.08 | - |

Trajectory seeds (full per-step traces of these seeds are in the job jsons rows[].tr):
F1 v15: 10 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(0, 0), (0, 4), (1, 4), (2, 1), (4, 1)]
   (0, 0): L0 t_ok=230 t_lift=96 | L2 phase=approach t_lift=None dmin=0.073 disp_close={'tgt': 0.10270918582036542, 'rec': 0.0}
   (0, 4): L0 t_ok=66 t_lift=48 | L2 phase=transport t_lift=257 dmin=0.018 disp_close={'tgt': 0.11991492356245397, 'rec': 0.0043271018723738475}
   (1, 4): L0 t_ok=145 t_lift=38 | L2 phase=transport t_lift=38 dmin=0.055 disp_close={'tgt': 0.0, 'rec': 0.0}
   (2, 1): L0 t_ok=174 t_lift=95 | L2 phase=transport t_lift=154 dmin=0.015 disp_close={'tgt': 0.01801072982254423, 'rec': 0.00128773525641797}
   (4, 1): L0 t_ok=122 t_lift=3 | L2 phase=transport t_lift=3 dmin=0.054 disp_close={'tgt': 0.03841895378245219, 'rec': 0.0}
F2 d5-10: 30 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(0, 0), (0, 2), (1, 1), (1, 2), (2, 1)]
   (0, 0): L0 t_ok=79 t_lift=47 | L2 phase=transport t_lift=347 dmin=0.062 disp_close={'tgt': 0.0, 'rec': 0.0005394407610689945}
   (0, 2): L0 t_ok=77 t_lift=27 | L2 phase=place t_lift=50 dmin=0.030 disp_close={'tgt': 0.0, 'rec': 0.0}
   (1, 1): L0 t_ok=108 t_lift=49 | L2 phase=transport t_lift=421 dmin=0.026 disp_close={'tgt': 1.933363739337985e-12, 'rec': 0.0}
   (1, 2): L0 t_ok=102 t_lift=7 | L2 phase=transport t_lift=30 dmin=0.024 disp_close={'tgt': 9.532089007004092e-05, 'rec': 0.0}
   (2, 1): L0 t_ok=97 t_lift=41 | L2 phase=approach t_lift=None dmin=0.042 disp_close={'tgt': 0.0, 'rec': 0.002863198995933171}
F3 v10: 30 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(0, 0), (0, 1), (0, 3), (0, 4), (1, 0)]
   (0, 0): L0 t_ok=76 t_lift=50 | L2 phase=transport t_lift=183 dmin=0.077 disp_close={'tgt': 0.0038215678984931914, 'rec': 0.045425863681699014}
   (0, 1): L0 t_ok=176 t_lift=48 | L2 phase=transport t_lift=119 dmin=0.122 disp_close={'tgt': 0.0, 'rec': 0.0}
   (0, 3): L0 t_ok=78 t_lift=52 | L2 phase=transport t_lift=254 dmin=0.069 disp_close={'tgt': 0.005240373400886481, 'rec': 0.04089093157243254}
   (0, 4): L0 t_ok=121 t_lift=26 | L2 phase=transport t_lift=26 dmin=0.072 disp_close={'tgt': 0.0, 'rec': 0.005410638596900065}
   (1, 0): L0 t_ok=106 t_lift=64 | L2 phase=approach t_lift=None dmin=0.030 disp_close={'tgt': 0.0, 'rec': 0.021051282672918743}
F4 sw1: 6 paired seeds with L0 success and L2 failure; first 5 (task,ep): [(1, 2), (4, 0), (4, 3), (6, 3), (7, 3)]
   (1, 2): L0 t_ok=None t_lift=None | L2 phase=approach t_lift=None dmin=0.172 disp_close={'tgt': 0.0, 'rec': 6.071532165918825e-18}
   (4, 0): L0 t_ok=None t_lift=None | L2 phase=approach t_lift=None dmin=0.119 disp_close={'tgt': 0.0, 'rec': 0.0}
   (4, 3): L0 t_ok=None t_lift=None | L2 phase=approach t_lift=None dmin=0.118 disp_close={'tgt': 0.0, 'rec': 1.8214596497756474e-17}
   (6, 3): L0 t_ok=None t_lift=None | L2 phase=approach t_lift=None dmin=0.100 disp_close={'tgt': 0.0, 'rec': 0.0}
   (7, 3): L0 t_ok=None t_lift=None | L2 phase=approach t_lift=None dmin=0.089 disp_close={'tgt': 0.0, 'rec': 0.0}
