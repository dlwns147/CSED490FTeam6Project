Stage-S decision: **INCONCLUSIVE**   (GO tasks: [])

| task | arm | n | success 20 s | 30 s | none (1200 steps) |
|---|---|---|---|---|---|
| F2_d8t | OURS | 100 | 47.0 | 50.0 | 52.0 |
| F2_d8t | TV | 100 | 42.0 | 46.0 | 49.0 |
| F2_d8t | PI0 | 100 | 41.0 | 47.0 | 50.0 |
| F3_v10 | OURS | 100 | 46.0 | 49.0 | 50.0 |
| F3_v10 | TV | 100 | 42.0 | 57.0 | 62.0 |
| F3_v10 | PI0 | 100 | 63.0 | 65.0 | 68.0 |

Paired differences, pp [95% CI], task-cluster bootstrap:
| task | OURS-TV 20 s (primary) | OURS-TV 30 s | OURS-TV none | OURS-PI0 20 s | OURS-PI0 none |
|---|---|---|---|---|---|
| F2_d8t | +5.0 [-7.0, +15.0] (n=100) | +4.0 [-8.0, +14.0] (n=100) | +3.0 [-9.0, +13.0] (n=100) | +6.0 [-3.0, +15.0] (n=100) | +2.0 [-7.0, +12.0] (n=100) |
| F3_v10 | +4.0 [-14.0, +22.0] (n=100) | -8.0 [-26.0, +10.0] (n=100) | -12.0 [-31.0, +7.0] (n=100) | -17.0 [-28.0, -3.0] (n=100) | -18.0 [-28.0, -5.0] (n=100) |

Dropped seeds (missing in some arm):
- F2_d8t: expected 100, kept 100, dropped []
- F3_v10: expected 100, kept 100, dropped []

Time to success (s, successes only) and failure phase (failures at 1200 steps / none):
| task | arm | n succ | t_ok median | p25 | p75 | max | fail approach | grasp | transport | place | disp at close tgt (cm, mean) | mean holds | mean ninf |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F2_d8t | OURS | 52 | 7.3 | 5.3 | 10.2 | 54.6 | 24 | 3 | 9 | 12 | 0.24 | 1 | 85 |
| F2_d8t | TV | 49 | 16.1 | 14.5 | 19.4 | 43.2 | 23 | 3 | 22 | 3 | 0.09 | 528 | 22 |
| F2_d8t | PI0 | 50 | 5.8 | 4.8 | 11.5 | 46.0 | 18 | 5 | 24 | 3 | 1.43 | 2 | 89 |
| F3_v10 | OURS | 50 | 6.0 | 4.8 | 6.7 | 32.8 | 1 | 0 | 15 | 34 | 0.12 | 1 | 85 |
| F3_v10 | TV | 62 | 18.4 | 16.1 | 20.8 | 58.6 | 3 | 0 | 15 | 20 | 0.17 | 472 | 19 |
| F3_v10 | PI0 | 68 | 6.2 | 4.9 | 8.8 | 48.1 | 0 | 0 | 8 | 24 | 0.02 | 2 | 64 |

Per LIBERO task, success 20 s / none (%, n per cell in the cluster):
| task | arm | t0 | t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F2_d8t | OURS | 60/70[10] | 70/70[10] | 80/80[10] | 20/30[10] | 0/0[10] | 0/0[10] | 90/90[10] | 40/60[10] | 70/80[10] | 40/40[10] |
| F2_d8t | TV | 50/70[10] | 40/40[10] | 80/80[10] | 60/70[10] | 0/0[10] | 0/0[10] | 70/80[10] | 40/40[10] | 50/70[10] | 30/40[10] |
| F2_d8t | PI0 | 40/70[10] | 70/80[10] | 70/70[10] | 30/50[10] | 0/0[10] | 10/10[10] | 90/90[10] | 10/20[10] | 80/80[10] | 10/30[10] |
| F3_v10 | OURS | 40/40[10] | 40/50[10] | 40/40[10] | 70/70[10] | 50/60[10] | 20/20[10] | 90/90[10] | 20/30[10] | 40/40[10] | 50/60[10] |
| F3_v10 | TV | 70/70[10] | 70/100[10] | 40/50[10] | 50/50[10] | 10/90[10] | 30/30[10] | 50/60[10] | 60/90[10] | 0/10[10] | 40/70[10] |
| F3_v10 | PI0 | 70/70[10] | 80/90[10] | 60/60[10] | 80/80[10] | 80/90[10] | 40/50[10] | 50/60[10] | 50/60[10] | 50/50[10] | 70/70[10] |

Paired trajectories (success within 20 s in one arm only; first 3 each way, by (task, ep)):
- F2_d8t: OURS-only 17, TV-only 12
    OURS-only (0, 3): OURS t_ok=106 | TV ok=True t_ok=683 phase=None t_lift=475 dmin=0.031 disp_close=0.0
    OURS-only (0, 7): OURS t_ok=140 | TV ok=False t_ok=None phase=place t_lift=141 dmin=0.030 disp_close=0.0
    OURS-only (1, 2): OURS t_ok=109 | TV ok=False t_ok=None phase=transport t_lift=177 dmin=0.099 disp_close=0.0010438410311899848
    TV-only (0, 0): TV t_ok=244 | OURS ok=True t_ok=471 phase=None t_lift=49 dmin=0.015 disp_close=0.0
    TV-only (2, 7): TV t_ok=322 | OURS ok=False t_ok=None phase=place t_lift=45 dmin=0.023 disp_close=0.0
    TV-only (3, 1): TV t_ok=284 | OURS ok=False t_ok=None phase=place t_lift=468 dmin=0.019 disp_close=6.391992928342784e-08
- F3_v10: OURS-only 26, TV-only 22
    OURS-only (0, 5): OURS t_ok=71 | TV ok=False t_ok=None phase=place t_lift=169 dmin=0.001 disp_close=0.0
    OURS-only (1, 8): OURS t_ok=145 | TV ok=True t_ok=465 phase=None t_lift=210 dmin=0.011 disp_close=0.0
    OURS-only (3, 0): OURS t_ok=126 | TV ok=False t_ok=None phase=place t_lift=172 dmin=0.018 disp_close=3.292670515138176e-12
    TV-only (0, 0): TV t_ok=222 | OURS ok=False t_ok=None phase=place t_lift=51 dmin=0.009 disp_close=0.0
    TV-only (0, 6): TV t_ok=247 | OURS ok=False t_ok=None phase=transport t_lift=48 dmin=0.002 disp_close=0.0
    TV-only (0, 7): TV t_ok=341 | OURS ok=False t_ok=None phase=place t_lift=46 dmin=0.002 disp_close=0.0
