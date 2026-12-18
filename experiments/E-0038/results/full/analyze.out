Verdict: **INCONCLUSIVE (families that passed their gates: M2)**

Units per arm and condition: M2 97; units outside the panel ignored: 0; missing units scored as 60 s failures: 0. Intervals: 95% / 97.5% (t over tasks; R_move jackknife).

Primary:
| family | units | eligible tasks | D (pp) | R_move OURS/TV | OURS-TV success moving (pp) | status |
|---|---|---|---|---|---|---|
| M2 | 97 | [0, 1, 2, 6, 8] | +6.7 [-28.0, +41.5] / [-37.0, +50.4] | 2.71 [0.98, 7.68] / [0.75, 10.02] | +8.8 [-27.4, +45.0] / [-36.8, +54.4] | INCONCLUSIVE  |

Without units with a launch or stuck event in OURS or TV:
| family | units | eligible tasks | D (pp) | R_move OURS/TV | OURS-TV success moving (pp) | status |
|---|---|---|---|---|---|---|
| M2 | 92 | [0, 1, 2, 6, 8] | +8.2 [-27.7, +44.2] / [-37.0, +53.5] | 2.96 [0.91, 9.70] / [0.67, 13.18] | +10.4 [-27.0, +47.8] / [-36.7, +57.5] | INCONCLUSIVE  |

Units removed in the sensitivity run: M2 5 [(1, 5), (1, 10), (2, 15), (6, 10), (8, 1)]

Reported only (no decision):
| family | D all tasks (pp) | R_static | I [task bootstrap 95%] | unsmoothed R_move / R_static / I | time retention OURS / TV |
|---|---|---|---|---|---|
| M2 | +6.7 [-28.0, +41.5] / [-37.0, +50.4] | 3.17 [2.69, 3.74] / [2.58, 3.91] | 0.86 [0.50, 1.58] | 2.71 / 3.17 / 0.86 | 0.90 / 0.79 |

| family | cond | arm | successes / units | robot s | success@60 s | mean episode s | (successes + 0.5) / min | episodes with a launch before / after gripper contact | with a stuck event |
|---|---|---|---|---|---|---|---|---|---|
| M2 | mov | OURS | 89 / 97 | 1103 | 91.8 | 11.4 | 4.87 | 0 / 2 | 0 |
| M2 | mov | N | 90 / 97 | 1081 | 92.8 | 11.1 | 5.02 | 0 / 5 | 0 |
| M2 | mov | TV | 80 / 97 | 2691 | 82.5 | 27.7 | 1.79 | 0 / 3 | 0 |
| M2 | mov | PI0 | 91 / 97 | 1194 | 93.8 | 12.3 | 4.60 | 0 / 6 | 0 |
| M2 | s0 | OURS | 97 / 97 | 596 | 100.0 | 6.1 | 9.81 | 0 / 0 | 0 |
| M2 | s0 | TV | 95 / 97 | 1851 | 97.9 | 19.1 | 3.10 | 0 / 0 | 0 |

Secondary, moving (no decision; success difference pp, throughput ratio):
| family | N - OURS | N / OURS | N - TV | N / TV | PI0 - OURS | PI0 / OURS |
|---|---|---|---|---|---|---|
| M2 | +1.1 [-7.1, +9.2] / [-9.2, +11.3] | 1.03 [0.66, 1.60] / [0.59, 1.80] | +9.8 [-28.6, +48.2] / [-38.5, +58.2] | 2.80 [0.93, 8.50] / [0.70, 11.31] | +2.4 [-10.4, +15.2] / [-13.8, +18.5] | 0.94 [0.50, 1.74] / [0.43, 2.05] |

Breakdown per family x cond x arm (all tasks): success 20/30/60 s, t_ok median s, failure phase approach/grasp/transport/place/missing, releases per ep, first-release offset cm (median), re-grasps per ep, speed at success cm/s (median), successes with gripper closed at window start, episodes with goal-while-held, bowl launches per ep, grasp-suspended steps per ep, episodes with another object moved > 1 cm
| fam | cond | arm | s20 | s30 | s60 | t_ok med | fail a/g/t/p/m | rel/ep | off_rel1 | regr/ep | v@ok | closed@win | goal-held eps | launches/ep | g2-susp/ep | oth>1cm eps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M2 | mov | OURS | 91 | 92 | 92 | 6.6 | 0/0/2/6/0 | 3.2 | 1.5 | 1.9 | 0.0 | 0 | 90 | 0.1 | 47.5 | 10 |
| M2 | mov | N | 92 | 93 | 93 | 6.6 | 0/1/1/5/0 | 2.4 | 1.5 | 1.8 | 0.0 | 0 | 89 | 0.2 | 47.1 | 9 |
| M2 | mov | TV | 48 | 78 | 82 | 18.8 | 1/0/10/6/0 | 1.4 | 1.6 | 2.1 | 0.0 | 4 | 76 | 0.1 | 147.4 | 10 |
| M2 | mov | PI0 | 89 | 91 | 94 | 6.8 | 2/0/3/1/0 | 2.3 | 1.6 | 1.9 | 0.0 | 1 | 89 | 0.2 | 51.6 | 11 |
| M2 | s0 | OURS | 100 | 100 | 100 | 6.2 | 0/0/0/0/0 | 1.1 | 0.9 | 1.5 | 0.0 | 0 | 97 | 0.0 | 46.9 | 7 |
| M2 | s0 | TV | 85 | 97 | 98 | 18.6 | 1/0/0/1/0 | 1.1 | 1.3 | 1.6 | 0.0 | 0 | 94 | 0.0 | 151.8 | 5 |

Per task success@60 s (%) / median t_ok (s):
| fam | cond | arm | t0 | t1 | t2 | t6 | t8 |
|---|---|---|---|---|---|---|---|
| M2 | mov | OURS | 83/5.2 | 100/7.0 | 89/6.4 | 95/6.7 | 90/6.4 |
| M2 | mov | N | 83/5.2 | 90/7.0 | 95/7.5 | 100/6.6 | 95/6.4 |
| M2 | mov | TV | 89/17.0 | 95/20.3 | 100/18.7 | 100/18.8 | 30/22.5 |
| M2 | mov | PI0 | 100/5.5 | 95/7.4 | 95/6.5 | 100/6.8 | 80/6.4 |
| M2 | s0 | OURS | 100/5.0 | 100/6.6 | 100/6.2 | 100/6.4 | 100/6.2 |
| M2 | s0 | TV | 100/13.6 | 100/18.8 | 95/17.1 | 100/18.7 | 95/17.2 |
