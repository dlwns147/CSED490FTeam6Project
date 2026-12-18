Decision: **INCONCLUSIVE**   (GO families: []; units M1 2, M2 2 per arm and condition; units outside the panel ignored: 0; missing units scored as 60 s failures: 0)

| family | I = R_mov / R_s0 | R_mov OURS/TV | R_s0 OURS/TV | OURS-TV success@60 s mov (pp) | GO | RIVAL |
|---|---|---|---|---|---|---|
| M1 | 0.10 [0.10, 0.10] | 0.34 [0.34, 0.34] | 3.34 [3.34, 3.34] | -50.0 [-50.0, -50.0] | False | True |
| M2 | inf | inf | 2.97 [2.97, 2.97] | +100.0 [+100.0, +100.0] | False | False |

| family | cond | arm | success@60 s | mean episode s | successes / min |
|---|---|---|---|---|---|
| M1 | mov | OURS | 50.0 | 33.6 | 0.89 |
| M1 | mov | N | 100.0 | 7.4 | 8.16 |
| M1 | mov | TV | 100.0 | 22.9 | 2.62 |
| M1 | mov | PI0 | 100.0 | 8.1 | 7.45 |
| M1 | s0 | OURS | 100.0 | 7.0 | 8.57 |
| M1 | s0 | TV | 100.0 | 23.4 | 2.57 |
| M2 | mov | OURS | 100.0 | 9.2 | 6.49 |
| M2 | mov | N | 100.0 | 7.2 | 8.33 |
| M2 | mov | TV | 0.0 | 60.0 | 0.00 |
| M2 | mov | PI0 | 100.0 | 12.7 | 4.73 |
| M2 | s0 | OURS | 100.0 | 6.8 | 8.82 |
| M2 | s0 | TV | 100.0 | 20.2 | 2.97 |

Secondary (no decision):
| family | N-OURS succ pp | N/OURS thr | N/TV thr | N-TV succ pp | PI0/OURS thr | PI0-OURS succ pp | OURS mov/s0 thr | TV mov/s0 thr |
|---|---|---|---|---|---|---|---|---|
| M1 | +50.0 [+50.0, +50.0] | 9.14 [9.14, 9.14] | 3.12 [3.12, 3.12] | +0.0 [+0.0, +0.0] | 8.34 [8.34, 8.34] | +50.0 [+50.0, +50.0] | 0.10 [0.10, 0.10] | 1.02 [1.02, 1.02] |
| M2 | +0.0 [+0.0, +0.0] | 1.28 [1.28, 1.28] | inf | +100.0 [+100.0, +100.0] | 0.73 [0.73, 0.73] | +0.0 [+0.0, +0.0] | 0.74 [0.74, 0.74] | 0.00 [0.00, 0.00] |

Breakdown per family x cond x arm (all tasks): success 20/30/60 s, t_ok median s, failure phase approach/grasp/transport/place/missing, releases per ep, first-release offset cm (median), re-grasps per ep, speed at success cm/s (median), successes with gripper closed at window start, episodes with goal-while-held, bowl launches per ep, grasp-suspended steps per ep, episodes with another object moved > 1 cm
| fam | cond | arm | s20 | s30 | s60 | t_ok med | fail a/g/t/p/m | rel/ep | off_rel1 | regr/ep | v@ok | closed@win | goal-held eps | launches/ep | g2-susp/ep | oth>1cm eps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | mov | OURS | 50 | 50 | 50 | 7.2 | 0/0/0/1/0 | 4.5 | 4.2 | 1.5 | 10.0 | 0 | 2 | 0.0 | 0.0 | 1 |
| M1 | mov | N | 100 | 100 | 100 | 7.4 | 0/0/0/0/0 | 1.0 | 2.5 | 1.5 | 10.0 | 0 | 2 | 0.0 | 0.0 | 0 |
| M1 | mov | TV | 0 | 100 | 100 | 22.9 | 0/0/0/0/0 | 1.0 | 3.1 | 10.5 | 10.0 | 0 | 2 | 1.0 | 0.0 | 1 |
| M1 | mov | PI0 | 100 | 100 | 100 | 8.1 | 0/0/0/0/0 | 3.0 | 2.6 | 4.0 | 10.0 | 0 | 2 | 0.0 | 0.0 | 1 |
| M1 | s0 | OURS | 100 | 100 | 100 | 7.0 | 0/0/0/0/0 | 1.0 | 0.8 | 2.0 | 0.0 | 0 | 2 | 0.5 | 0.0 | 0 |
| M1 | s0 | TV | 0 | 100 | 100 | 23.4 | 0/0/0/0/0 | 2.0 | 0.6 | 3.0 | 0.0 | 0 | 2 | 0.0 | 0.0 | 0 |
| M2 | mov | OURS | 100 | 100 | 100 | 9.2 | 0/0/0/0/0 | 1.5 | 0.8 | 3.0 | 0.0 | 0 | 2 | 0.0 | 62.5 | 1 |
| M2 | mov | N | 100 | 100 | 100 | 7.2 | 0/0/0/0/0 | 1.5 | 0.9 | 3.0 | 0.0 | 0 | 2 | 0.0 | 57.0 | 0 |
| M2 | mov | TV | 0 | 0 | 0 | - | 0/0/1/1/0 | 7.5 | 1.8 | 0.0 | - | 0 | 1 | 0.0 | 0.0 | 2 |
| M2 | mov | PI0 | 100 | 100 | 100 | 12.7 | 0/0/0/0/0 | 1.0 | 2.9 | 2.0 | 0.0 | 0 | 2 | 0.0 | 60.5 | 0 |
| M2 | s0 | OURS | 100 | 100 | 100 | 6.8 | 0/0/0/0/0 | 1.0 | 0.9 | 2.0 | 0.0 | 0 | 2 | 0.0 | 52.5 | 0 |
| M2 | s0 | TV | 0 | 100 | 100 | 20.2 | 0/0/0/0/0 | 1.0 | 1.1 | 1.5 | 0.0 | 0 | 2 | 0.0 | 170.5 | 0 |

Per task success@60 s (%) / median t_ok (s):
| fam | cond | arm | t1 |
|---|---|---|---|
| M1 | mov | OURS | 50/7.2 |
| M1 | mov | N | 100/7.4 |
| M1 | mov | TV | 100/22.9 |
| M1 | mov | PI0 | 100/8.1 |
| M1 | s0 | OURS | 100/7.0 |
| M1 | s0 | TV | 100/23.4 |
| M2 | mov | OURS | 100/9.2 |
| M2 | mov | N | 100/7.2 |
| M2 | mov | TV | 0/- |
| M2 | mov | PI0 | 100/12.7 |
| M2 | s0 | OURS | 100/6.8 |
| M2 | s0 | TV | 100/20.2 |
