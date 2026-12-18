## p2: 30 cells complete of 30; chain order (randomized) [['hef', 1], ['float', 2], ['hef', 2], ['float', 1]]
| arm | pair | success | mean steps |
|---|---|---|---|
| hef | 1 | 25/30 | 142.4 |
| float | 2 | 25/30 | 135.7 |
| hef | 2 | 25/30 | 139.7 |
| float | 1 | 26/30 | 130.8 |

V_hat = mean(D1*D2) = 0.0000; task-cluster bootstrap (10 tasks, 20k, seed 20261201) 95% [0.0000, 0.0000], half-width 0.0000; bootstrap SE 0.0000
mean D by pair: pair1 -0.033, pair2 +0.000; mean(D^2) 0.050; cells with any nonzero D 3; cells with both nonzero 0; product +1 0, -1 0

### per family
| family | cells | V_hat | mean D1 | mean D2 | nonzero-D cells |
|---|---|---|---|---|---|
| Backg | 4 | +0.000 | +0.00 | +0.00 | 0 |
| Camer | 4 | +0.000 | +0.00 | +0.00 | 0 |
| Langu | 4 | +0.000 | +0.00 | +0.00 | 0 |
| Light | 4 | +0.000 | +0.00 | +0.00 | 0 |
| Objec | 4 | +0.000 | -0.25 | +0.00 | 1 |
| Robot | 5 | +0.000 | +0.20 | +0.00 | 1 |
| Senso | 5 | +0.000 | -0.20 | +0.00 | 1 |

### per task (cluster)
| base task | cells | V_hat | mean D1 | mean D2 |
|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 3 | +0.000 | +0.00 | +0.00 |
| from_table_center | 3 | +0.000 | -0.33 | +0.00 |
| in_the_top_drawer_of_the_wooden_cabinet | 3 | +0.000 | +0.00 | +0.00 |
| next_to_the_cookie_box | 3 | +0.000 | +0.00 | +0.00 |
| next_to_the_plate | 3 | +0.000 | +0.00 | +0.00 |
| next_to_the_ramekin | 3 | +0.000 | -0.33 | +0.00 |
| on_the_cookie_box | 3 | +0.000 | +0.00 | +0.00 |
| on_the_ramekin | 3 | +0.000 | +0.33 | +0.00 |
| on_the_stove | 3 | +0.000 | +0.00 | +0.00 |
| on_the_wooden_cabinet | 3 | +0.000 | +0.00 | +0.00 |

### every cell with a nonzero D (Y: HEF p1, float p1, HEF p2, float p2; steps)
| cell | task | Y_hef1 | Y_flt1 | Y_hef2 | Y_flt2 | D1 | D2 | steps h1/f1/h2/f2 |
|---|---|---|---|---|---|---|---|---|
| Objec_t1947 | next_to_the_ramekin | 0 | 1 | 1 | 1 | -1 | +0 | 282/119/151/152 |
| Robot_t432 | on_the_ramekin | 1 | 0 | 0 | 0 | +1 | +0 | 260/282/282/282 |
| Senso_t1463 | from_table_center | 0 | 1 | 1 | 1 | -1 | +0 | 282/100/97/98 |

outcome flips (cells of 30): HEF p1 vs HEF p2 6; float p1 vs float p2 3; HEF vs float same pair p1 3, p2 0

### projection (variance components of the cell product P=D1*D2 over 10 task clusters): between-task var 0.0000, within-task var 0.0000 (MSB 0.0000, MSW 0.0000)
- dev 30 cells (3 per task): model SE 0.0000 (bootstrap SE 0.0000)
- 210 fresh cells (21 per task): clustered 95% half-width 0.0000 (with the between-task component 0.0000); 0.0000 if the between-task component is 0 (within-cell noise only); upper bound if between-task var were as large as the largest-plausible (MSB/n0 = 0.0000): 0.0000
- under V=0 with independent D1, D2: SD(P) = E[D^2] = 0.050; SE over 210 cells ignoring clustering 0.0035, half-width 0.0068
- V is bounded by the rate of cells where both pairs show D!=0 (E[D1*D2]=E[d_i^2]<=P(both nonzero) when |D|<=1): observed 0/30; one-sided 95% upper bound on that rate (rule of three) 0.100; the bootstrap interval is degenerate (every cell product is 0), so it carries no information beyond this

### timing (s per execution)
| chain | wall / execution |
|---|---|
| 5-client screening chain hef pair 1 | 2.63 |
| 5-client screening chain float pair 2 | 8.93 |
| 5-client screening chain hef pair 2 | 2.58 |
| 5-client screening chain float pair 1 | 8.36 |
| single-client hef (3 episodes, chain wall incl. startup / n; in-process episode mean 10.2 s; mean steps 101) | 10.7 |
| single-client float (3 episodes, chain wall incl. startup / n; in-process episode mean 15.4 s; mean steps 102) | 15.9 |

board-h for 1,380 executions (900 HEF-type: 210x2 HEF + 420 calibrated arm + 60 dev; 480 float: 210x2 + 60 dev), screening chain: 1.80 h  (HEF 2.61 s, float 8.64 s per execution; excludes per-chain startup ~1-1.5 min)
single-client chain: 4.79 h with chain wall / n (includes per-chain startup spread over 3 episodes); 4.61 h with in-process episode time (no startup)
