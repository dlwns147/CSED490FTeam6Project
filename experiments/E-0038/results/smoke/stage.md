Decision: **INCONCLUSIVE**   (GO families: []; M1 dropped tasks [8]; missing units scored as 60 s failures: 10)

| family | I = R_mov / R_s0 | R_mov OURS/TV | R_s0 OURS/TV | OURS-TV success@60 s mov (pp) | GO | RIVAL |
|---|---|---|---|---|---|---|
| M1 | nan | 0.28 [0.28, 0.28] | nan | -50.0 [-50.0, -50.0] | False | False |
| M2 | nan | inf | nan | +50.0 [+50.0, +50.0] | False | False |

| family | cond | arm | success@60 s | mean episode s | successes / min |
|---|---|---|---|---|---|
| M1 | mov | OURS | 50.0 | 38.4 | 0.78 |
| M1 | mov | N | 50.0 | 33.7 | 0.89 |
| M1 | mov | TV | 100.0 | 21.4 | 2.80 |
| M1 | mov | PI0 | 100.0 | 7.7 | 7.77 |
| M1 | s0 | OURS | 0.0 | 60.0 | 0.00 |
| M1 | s0 | TV | 0.0 | 60.0 | 0.00 |
| M2 | mov | OURS | 50.0 | 33.5 | 0.90 |
| M2 | mov | N | 50.0 | 33.6 | 0.89 |
| M2 | mov | TV | 0.0 | 60.0 | 0.00 |
| M2 | mov | PI0 | 0.0 | 60.0 | 0.00 |
| M2 | s0 | OURS | 0.0 | 60.0 | 0.00 |
| M2 | s0 | TV | 0.0 | 60.0 | 0.00 |

Secondary (no decision):
| family | N-OURS succ pp | N/OURS thr | N/TV thr | N-TV succ pp | PI0/OURS thr | PI0-OURS succ pp | OURS mov/s0 thr | TV mov/s0 thr |
|---|---|---|---|---|---|---|---|---|
| M1 | +0.0 [+0.0, +0.0] | 1.14 [1.14, 1.14] | 0.32 [0.32, 0.32] | -50.0 [-50.0, -50.0] | 9.94 [9.94, 9.94] | +50.0 [+50.0, +50.0] | inf | inf |
| M2 | +0.0 [+0.0, +0.0] | 1.00 [1.00, 1.00] | inf | +50.0 [+50.0, +50.0] | 0.00 [0.00, 0.00] | -50.0 [-50.0, -50.0] | inf | nan |

Breakdown per family x cond x arm (all tasks): success 20/30/60 s, t_ok median s, failure phase approach/grasp/transport/place/missing, releases per ep, first-release offset cm (median), re-grasps per ep, speed at success cm/s (median), successes with gripper closed at window start, episodes with goal-while-held, bowl launches per ep, grasp-suspended steps per ep, episodes with another object moved > 1 cm
| fam | cond | arm | s20 | s30 | s60 | t_ok med | fail a/g/t/p/m | rel/ep | off_rel1 | regr/ep | v@ok | closed@win | goal-held eps | launches/ep | g2-susp/ep | oth>1cm eps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | mov | OURS | 50 | 50 | 50 | 16.8 | 0/0/0/1/0 | 17.0 | 5.9 | 4.5 | 10.0 | 0 | 2 | 5.5 | 0.0 | 2 |
| M1 | mov | N | 50 | 50 | 50 | 7.5 | 0/0/0/1/0 | 18.0 | 9.8 | 3.5 | 10.0 | 0 | 2 | 3.0 | 0.0 | 1 |
| M1 | mov | TV | 0 | 100 | 100 | 21.4 | 0/0/0/0/0 | 1.0 | 5.3 | 4.0 | 10.0 | 0 | 2 | 0.0 | 0.0 | 0 |
| M1 | mov | PI0 | 100 | 100 | 100 | 7.7 | 0/0/0/0/0 | 2.0 | 4.2 | 5.0 | 10.0 | 1 | 2 | 0.0 | 0.0 | 0 |
| M1 | s0 | OURS | 0 | 0 | 0 | - | 0/0/0/0/2 | - | - | - | - | 0 | 0 | - | - | 0 |
| M1 | s0 | TV | 0 | 0 | 0 | - | 0/0/0/0/2 | - | - | - | - | 0 | 0 | - | - | 0 |
| M2 | mov | OURS | 50 | 50 | 50 | 7.0 | 0/0/1/0/0 | 14.0 | 8.6 | 1.0 | 0.0 | 0 | 1 | 4.0 | 28.5 | 1 |
| M2 | mov | N | 50 | 50 | 50 | 7.2 | 0/0/1/0/0 | 8.5 | 12.3 | 0.5 | 0.0 | 0 | 1 | 0.5 | 14.0 | 1 |
| M2 | mov | TV | 0 | 0 | 0 | - | 0/0/2/0/0 | 15.5 | 31.1 | 0.0 | - | 0 | 0 | 10.0 | 0.0 | 2 |
| M2 | mov | PI0 | 0 | 0 | 0 | - | 0/0/0/0/2 | - | - | - | - | 0 | 0 | - | - | 0 |
| M2 | s0 | OURS | 0 | 0 | 0 | - | 0/0/0/0/2 | - | - | - | - | 0 | 0 | - | - | 0 |
| M2 | s0 | TV | 0 | 0 | 0 | - | 0/0/0/0/2 | - | - | - | - | 0 | 0 | - | - | 0 |

Per task success@60 s (%) / median t_ok (s):
| fam | cond | arm | t1 |
|---|---|---|---|
| M1 | mov | OURS | 50/16.8 |
| M1 | mov | N | 50/7.5 |
| M1 | mov | TV | 100/21.4 |
| M1 | mov | PI0 | 100/7.7 |
| M1 | s0 | OURS | 0/- |
| M1 | s0 | TV | 0/- |
| M2 | mov | OURS | 50/7.0 |
| M2 | mov | N | 50/7.2 |
| M2 | mov | TV | 0/- |
| M2 | mov | PI0 | 0/- |
| M2 | s0 | OURS | 0/- |
| M2 | s0 | TV | 0/- |

Missing units (scored as 60 s failures): M1/s0/OURS/1/0, M1/s0/OURS/1/1, M1/s0/TV/1/0, M1/s0/TV/1/1, M2/mov/PI0/1/0, M2/mov/PI0/1/1, M2/s0/OURS/1/0, M2/s0/OURS/1/1, M2/s0/TV/1/0, M2/s0/TV/1/1
