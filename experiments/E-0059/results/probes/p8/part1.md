- ours: ok 187; t_ok = t in 187 of 187; t = acts + holds in 210 of 210; max acts 280; t_ok min/median/max 74/107/246
- rival: ok 166; t_ok = t in 166 of 166; t = acts + holds in 210 of 210; max acts 280; t_ok min/median/max 224/334/815

## success by tick limit (ours / rival / lead, percent), three weightings; 14 s = 280 ticks of 50 ms
| limit (ticks) | ours n | rival n | only ours | only rival | both | neither | ours cell | rival cell | lead cell | lead family-equal | lead base-equal |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 200 | 185 | 0 | 185 | 0 | 0 | 25 | 88.1 | 0.0 | 88.1 | 88.1 | 87.6 |
| 240 | 185 | 3 | 182 | 0 | 3 | 25 | 88.1 | 1.4 | 86.7 | 86.7 | 85.7 |
| 280 | 187 | 14 | 173 | 0 | 14 | 23 | 89.0 | 6.7 | 82.4 | 82.4 | 80.4 |
| 320 | 187 | 58 | 131 | 2 | 56 | 21 | 89.0 | 27.6 | 61.4 | 61.5 | 59.2 |
| 400 | 187 | 138 | 54 | 5 | 133 | 18 | 89.0 | 65.7 | 23.3 | 23.4 | 22.7 |
| 600 | 187 | 164 | 31 | 8 | 156 | 15 | 89.0 | 78.1 | 11.0 | 11.1 | 9.9 |
| none (run cap 280 actions) | 187 | 166 | 29 | 8 | 158 | 15 | 89.0 | 79.0 | 10.0 | 10.1 | 9.1 |

Note: the run cap is 280 executed actions, so "none" and 600 / 400 for the rival are bounded by that cap (the rival hits 880 ticks at most).

## by family and by base task at limit 280: ours % / rival % / only ours / only rival (n per cell group)
| group | n | ours % | rival % | only ours | only rival |
|---|---|---|---|---|---|
| Backg | 30 | 80.0 | 3.3 | 23 | 0 |
| Camer | 30 | 90.0 | 0.0 | 27 | 0 |
| Langu | 30 | 96.7 | 10.0 | 26 | 0 |
| Light | 30 | 100.0 | 13.3 | 26 | 0 |
| Objec | 31 | 93.5 | 12.9 | 25 | 0 |
| Robot | 30 | 70.0 | 0.0 | 21 | 0 |
| Senso | 29 | 93.1 | 6.9 | 25 | 0 |
| between_the_plate_and_the_ramekin | 16 | 100.0 | 68.8 | 5 | 0 |
| from_table_center | 19 | 100.0 | 0.0 | 19 | 0 |
| in_the_top_drawer_of_the_wooden_cabinet | 22 | 68.2 | 0.0 | 15 | 0 |
| next_to_the_cookie_box | 21 | 95.2 | 0.0 | 20 | 0 |
| next_to_the_plate | 17 | 82.4 | 0.0 | 14 | 0 |
| next_to_the_ramekin | 30 | 90.0 | 0.0 | 27 | 0 |
| on_the_cookie_box | 27 | 92.6 | 7.4 | 23 | 0 |
| on_the_ramekin | 18 | 77.8 | 5.6 | 13 | 0 |
| on_the_stove | 25 | 100.0 | 0.0 | 25 | 0 |
| on_the_wooden_cabinet | 15 | 80.0 | 0.0 | 12 | 0 |

## by family and by base task at limit none: ours % / rival % / only ours / only rival (n per cell group)
| group | n | ours % | rival % | only ours | only rival |
|---|---|---|---|---|---|
| Backg | 30 | 80.0 | 86.7 | 1 | 3 |
| Camer | 30 | 90.0 | 56.7 | 11 | 1 |
| Langu | 30 | 96.7 | 96.7 | 1 | 1 |
| Light | 30 | 100.0 | 93.3 | 2 | 0 |
| Objec | 31 | 93.5 | 90.3 | 1 | 0 |
| Robot | 30 | 70.0 | 60.0 | 5 | 2 |
| Senso | 29 | 93.1 | 69.0 | 8 | 1 |
| between_the_plate_and_the_ramekin | 16 | 100.0 | 100.0 | 0 | 0 |
| from_table_center | 19 | 100.0 | 84.2 | 3 | 0 |
| in_the_top_drawer_of_the_wooden_cabinet | 22 | 68.2 | 54.5 | 6 | 3 |
| next_to_the_cookie_box | 21 | 95.2 | 81.0 | 3 | 0 |
| next_to_the_plate | 17 | 82.4 | 94.1 | 0 | 2 |
| next_to_the_ramekin | 30 | 90.0 | 70.0 | 6 | 0 |
| on_the_cookie_box | 27 | 92.6 | 92.6 | 1 | 1 |
| on_the_ramekin | 18 | 77.8 | 61.1 | 3 | 0 |
| on_the_stove | 25 | 100.0 | 84.0 | 4 | 0 |
| on_the_wooden_cabinet | 15 | 80.0 | 73.3 | 3 | 2 |

## where the time goes (all 210 episodes): rival actions 30591, holds 66121 (share of ticks that are holds 0.684), decisions 2639, holds per decision 25.06, ticks per action 3.16; ours actions 26187, holds 420 (share 0.016), holds per decision 0.12
- rival misses at tick 280: 196; of them success later (t_ok > 280): 152 (t_ok median 345, min 285, max 815); never: 44
  - rival successes with t_ok in (280, 320]: 44
  - rival successes with t_ok in (280, 400]: 124
  - rival successes with t_ok in (280, 600]: 150
  - rival successes with t_ok in (280, 800]: 151
- rival successes at tick <= 280 only 14; t_ok of those: [224, 229, 230, 249, 250, 251, 251, 253, 253, 254, 255, 258, 261, 262]
- rival ticks needed per success: median 334 ticks = 16.7 s of robot time; ours median 107 ticks = 5.4 s
- ours misses at tick 280: 23; success after tick 280: 0 (ours t_ok max 246)
- ours: score(ok, any tick) 187, score(t_ok<=280) 187; difference 0
- rival: score(ok, any tick) 166, score(t_ok<=280) 14; difference 152
- ours: successes with t_ok in 270..290: {}
- rival: successes with t_ok in 270..290: {285: 1, 287: 1, 288: 2, 289: 2, 290: 3}