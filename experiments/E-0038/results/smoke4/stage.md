Verdict: **INCONCLUSIVE (families that passed their gates: M2)**

Units per arm and condition: M2 4; units outside the panel ignored: 0; missing units scored as 60 s failures: 0. Intervals: 95% / 97.5% (t over tasks; R_move jackknife).

Primary:
| family | units | eligible tasks | D (pp) | R_move OURS/TV | OURS-TV success moving (pp) | status |
|---|---|---|---|---|---|---|
| M2 | 4 | [1, 6] | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | 9.39 [0.00, 932432555.56] / [0.00, 105286049205942080.00] | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | UNDECIDED 2 eligible tasks (< 4) |

Without units with a launch or stuck event in OURS or TV:
| family | units | eligible tasks | D (pp) | R_move OURS/TV | OURS-TV success moving (pp) | status |
|---|---|---|---|---|---|---|
| M2 | 4 | [1, 6] | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | 9.39 [0.00, 932432555.56] / [0.00, 105286049205942080.00] | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | UNDECIDED 2 eligible tasks (< 4) |

Units removed in the sensitivity run: M2 0 []

Reported only (no decision):
| family | D all tasks (pp) | R_static | I [task bootstrap 95%] | unsmoothed R_move / R_static / I | time retention OURS / TV |
|---|---|---|---|---|---|
| M2 | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | 2.93 [2.50, 3.45] / [2.12, 4.06] | 3.20 [0.81, 26.16] | 10.43 / 2.93 / 3.55 | 0.98 / 0.50 |

| family | cond | arm | successes / units | robot s | success@60 s | mean episode s | (successes + 0.5) / min | episodes with a launch before / after gripper contact | with a stuck event |
|---|---|---|---|---|---|---|---|---|---|
| M2 | mov | OURS | 4 / 4 | 31 | 100.0 | 7.6 | 8.85 | 0 / 0 | 0 |
| M2 | mov | N | 4 / 4 | 75 | 100.0 | 18.8 | 3.59 | 0 / 1 | 0 |
| M2 | mov | TV | 2 / 4 | 159 | 50.0 | 39.8 | 0.94 | 0 / 0 | 0 |
| M2 | mov | PI0 | 3 / 4 | 81 | 75.0 | 20.3 | 2.58 | 0 / 0 | 0 |
| M2 | s0 | OURS | 4 / 4 | 27 | 100.0 | 6.6 | 10.17 | 0 / 0 | 0 |
| M2 | s0 | TV | 4 / 4 | 78 | 100.0 | 19.5 | 3.47 | 0 / 0 | 0 |

Secondary, moving (no decision; success difference pp, throughput ratio):
| family | N - OURS | N / OURS | N - TV | N / TV | PI0 - OURS | PI0 / OURS |
|---|---|---|---|---|---|---|
| M2 | +0.0 [+0.0, +0.0] / [+0.0, +0.0] | 0.41 [0.00, 1056.90] / [0.00, 3588821.87] | +50.0 [-585.3, +685.3] / [-1222.6, +1322.6] | 3.81 [0.00, 985483770399.77] / [0.00, 377852876164066850111488.00] | -25.0 [-342.7, +292.7] / [-661.3, +611.3] | 0.29 [0.00, 32156.28] / [0.00, 4772154383.43] |

Breakdown per family x cond x arm (all tasks): success 20/30/60 s, t_ok median s, failure phase approach/grasp/transport/place/missing, releases per ep, first-release offset cm (median), re-grasps per ep, speed at success cm/s (median), successes with gripper closed at window start, episodes with goal-while-held, bowl launches per ep, grasp-suspended steps per ep, episodes with another object moved > 1 cm
| fam | cond | arm | s20 | s30 | s60 | t_ok med | fail a/g/t/p/m | rel/ep | off_rel1 | regr/ep | v@ok | closed@win | goal-held eps | launches/ep | g2-susp/ep | oth>1cm eps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M2 | mov | OURS | 100 | 100 | 100 | 7.0 | 0/0/0/0/0 | 1.0 | 1.6 | 2.2 | 0.0 | 0 | 4 | 0.0 | 56.2 | 0 |
| M2 | mov | N | 75 | 75 | 100 | 10.2 | 0/0/0/0/0 | 3.5 | 2.1 | 3.2 | 0.0 | 0 | 4 | 0.5 | 81.2 | 1 |
| M2 | mov | TV | 25 | 50 | 50 | 19.5 | 0/0/1/1/0 | 1.5 | 2.5 | 1.0 | 0.0 | 0 | 2 | 0.2 | 93.2 | 1 |
| M2 | mov | PI0 | 75 | 75 | 75 | 7.2 | 0/0/0/1/0 | 7.2 | 1.0 | 1.2 | 0.0 | 0 | 4 | 0.0 | 49.8 | 0 |
| M2 | s0 | OURS | 100 | 100 | 100 | 6.6 | 0/0/0/0/0 | 1.0 | 1.1 | 1.5 | 0.0 | 0 | 4 | 0.0 | 50.2 | 0 |
| M2 | s0 | TV | 50 | 100 | 100 | 19.5 | 0/0/0/0/0 | 1.0 | 1.2 | 1.2 | 0.0 | 0 | 3 | 0.0 | 171.0 | 0 |

Per task success@60 s (%) / median t_ok (s):
| fam | cond | arm | t1 | t6 |
|---|---|---|---|---|
| M2 | mov | OURS | 100/7.0 | 100/8.3 |
| M2 | mov | N | 100/7.1 | 100/30.5 |
| M2 | mov | TV | 0/- | 100/19.5 |
| M2 | mov | PI0 | 100/7.2 | 50/6.9 |
| M2 | s0 | OURS | 100/6.8 | 100/6.5 |
| M2 | s0 | TV | 100/20.2 | 100/18.8 |
