# E-0059 dev70 screen (S2) read, call 1

Rows 140 (expected 140), cells 70. Old analyzer verdict: status `open_s3`, open_s3 1; amended analyzer on the same rows: status `open_s3`.
Old and amended analyzer give the same ratio, intervals, own-end ratio and success counts: **True**.

- Rate ratio (60 s charge) 2.146; base-task CI [1.4288702770240693, 3.584754420190843], family CI [1.7723478444632292, 2.760675881385861]
- Own-end charge ratio 3.4786354670131914; CIs {'base_task': [2.89240006705426, 4.249628462635989], 'family': [2.9611703717621336, 4.121882241424366]}
- Success: ours 62/70, rival 59/70; only ours 6, only rival 3, ties 61; equal-family difference 4.29 pp, CIs {'base_task': [-4.285714285714293, 12.857142857142879], 'family': [-2.857142857142847, 11.428571428571432]}
- Hold-terminal successes: 14; timing {"ours": {"median_success_s": 5.275, "p95_success_s": 7.907499999999996, "median_end_s": 5.375, "p95_end_s": 14.05}, "rival": {"median_success_s": 16.7, "p95_success_s": 22.029999999999998, "median_end_s": 17.525000000000002, "p95_end_s": 44.0}}
- **Split of the log rate ratio** (order p, a, k): log ratio 0.7637 = success fraction 0.1292 + actions per success 0.0006 + ticks per action 0.6338; rival (p,a,k) = (0.843, 108.7, 3.169), ours = (0.886, 108.6, 1.012)

## By family / base task (success counts, rate per robot-minute, discordance)


### family

| group | n | ours ok | rival ok | rate ours | rate rival | only ours | only rival |
|---|---|---|---|---|---|---|---|
| Backg | 10 | 9 | 10 | 4.73 | 3.14 | 0 | 1 |
| Camer | 10 | 7 | 6 | 1.92 | 1.04 | 3 | 2 |
| Langu | 10 | 9 | 9 | 4.78 | 2.57 | 0 | 0 |
| Light | 10 | 10 | 10 | 11.63 | 3.35 | 0 | 0 |
| Objec | 10 | 9 | 9 | 4.86 | 2.53 | 0 | 0 |
| Robot | 10 | 8 | 6 | 2.98 | 1.08 | 2 | 0 |
| Senso | 10 | 10 | 9 | 11.68 | 2.68 | 1 | 0 |

### base_task

| group | n | ours ok | rival ok | rate ours | rate rival | only ours | only rival |
|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 7 | 7 | 7 | 15.76 | 4.46 | 0 | 0 |
| from_table_center | 7 | 7 | 7 | 12.05 | 3.76 | 0 | 0 |
| in_the_top_drawer_of_the_wooden_cabinet | 7 | 5 | 5 | 1.95 | 1.36 | 0 | 0 |
| next_to_the_cookie_box | 7 | 7 | 7 | 11.20 | 3.2 | 0 | 0 |
| next_to_the_plate | 7 | 4 | 5 | 1.16 | 1.41 | 0 | 1 |
| next_to_the_ramekin | 7 | 7 | 6 | 9.41 | 2.25 | 1 | 0 |
| on_the_cookie_box | 7 | 7 | 7 | 12.19 | 3.7 | 0 | 0 |
| on_the_ramekin | 7 | 5 | 6 | 2.11 | 2.18 | 1 | 2 |
| on_the_stove | 7 | 6 | 4 | 3.66 | 0.96 | 2 | 0 |
| on_the_wooden_cabinet | 7 | 7 | 5 | 9.96 | 1.38 | 2 | 0 |

## Curve: equal-family cumulative success by time (all cells in the denominator)

| s | ours | rival |
|---|---|---|
| 5 | 0.371 | 0.000 |
| 10 | 0.857 | 0.000 |
| 15 | 0.886 | 0.271 |
| 20 | 0.886 | 0.686 |
| 30 | 0.886 | 0.829 |
| 40 | 0.886 | 0.843 |
| 50 | 0.886 | 0.843 |
| 60 | 0.886 | 0.843 |

## Failures by kind (heuristic from the episode files: `rise` of objects (m) by the end, `target`; not a registered classification)

| arm | family | n fail | target_never_lifted | wrong_object_moved | lifted_not_delivered |
|---|---|---|---|---|---|
| ours | Backg | 1 | 0 | 1 | 0 |
| ours | Camer | 3 | 1 | 0 | 2 |
| ours | Langu | 1 | 0 | 1 | 0 |
| ours | Objec | 1 | 0 | 0 | 1 |
| ours | Robot | 2 | 2 | 0 | 0 |
| rival | Camer | 4 | 2 | 1 | 1 |
| rival | Langu | 1 | 0 | 1 | 0 |
| rival | Objec | 1 | 1 | 0 | 0 |
| rival | Robot | 4 | 1 | 3 | 0 |
| rival | Senso | 1 | 0 | 1 | 0 |

All failures are cap failures (280 executed actions) by the analyzer rules; an aborted or early-ended row would have made the verdict invalid.

## Holds, delays, timing per arm

| arm | n | mean decisions | mean hold ticks | delay values (ticks) | mean episode wall s | hold-terminal |
|---|---|---|---|---|---|---|
| ours | 70 | 16.7 | 1.3 | {1: 901, 2: 266} | 112 | 0 |
| rival | 70 | 11.9 | 293.0 | {25: 833} | 282 | 14 |

## Discordant episodes (9): two shown (first of each direction when present)

### cell (619, 48) Camer / next_to_the_ramekin: ours succeeded, rival failed
- ours: ok True, t_ok 110, ticks 110, actions 109, decisions 14, delay values [1], holds 1, target `akita_black_bowl_1`, t_lift 66, min distance 0.017681219546122746, objects risen >=1 cm {'akita_black_bowl_1': 0.171}
- rival: ok False, t_ok None, ticks 880, actions 280, decisions 24, delay values [25], holds 600, target `akita_black_bowl_1`, t_lift 184, min distance 0.028249078322459126, objects risen >=1 cm {'akita_black_bowl_1': 0.05}

### cell (189, 47) Backg / on_the_ramekin: rival succeeded, ours failed
- ours: ok False, t_ok None, ticks 281, actions 280, decisions 36, delay values [1], holds 1, target `akita_black_bowl_1`, t_lift None, min distance 0.026098919940153845, objects risen >=1 cm {'glazed_rim_porcelain_ramekin_1': 0.199}
- rival: ok True, t_ok 326, ticks 326, actions 101, decisions 9, delay values [25], holds 225, target `akita_black_bowl_1`, t_lift 176, min distance 0.03175250169304591, objects risen >=1 cm {'akita_black_bowl_1': 0.141, 'glazed_rim_porcelain_ramekin_1': 0.017}

