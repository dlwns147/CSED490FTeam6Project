## per execution (ours = E-0039 runner with DECL logging)
| scene | pair | arm | ok | t | cap | holds | decisions | request ticks 8k | applied = request+2 | first close | grip cmd last | desc (instruction) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Backg_t15_i49 | 1 | hef | 1 | 76 | 0 | 2 | 10 | True | True | 37 | 0.97 | pick up the black bowl between the plate and the ramekin and place it  |
| Backg_t15_i49 | 1 | float | 1 | 76 | 0 | 2 | 10 | True | True | 37 | 0.97 | pick up the black bowl between the plate and the ramekin and place it  |
| Backg_t15_i49 | 2 | hef | 1 | 74 | 0 | 2 | 9 | True | True | 35 | 0.98 | pick up the black bowl between the plate and the ramekin and place it  |
| Backg_t15_i49 | 2 | float | 1 | 75 | 0 | 2 | 10 | True | True | 35 | 1.06 | pick up the black bowl between the plate and the ramekin and place it  |
| Robot_t270_i26 | 1 | hef | 1 | 80 | 0 | 2 | 10 | True | True | 40 | 0.98 | pick up the black bowl between the plate and the ramekin and place it  |
| Robot_t270_i26 | 1 | float | 1 | 80 | 0 | 2 | 10 | True | True | 41 | 0.98 | pick up the black bowl between the plate and the ramekin and place it  |
| Robot_t270_i26 | 2 | hef | 1 | 82 | 0 | 2 | 10 | True | True | 40 | 0.99 | pick up the black bowl between the plate and the ramekin and place it  |
| Robot_t270_i26 | 2 | float | 1 | 82 | 0 | 2 | 10 | True | True | 41 | 1.0 | pick up the black bowl between the plate and the ramekin and place it  |

## applied-tick schedule across arms (same scene, pair)
| scene | pair | common decisions | applied ticks identical | request ticks identical | steps hef / float |
|---|---|---|---|---|---|
| Backg_t15_i49 | 1 | 10 | True | True | 76 / 76 |
| Backg_t15_i49 | 2 | 9 | True | True | 74 / 75 |
| Robot_t270_i26 | 1 | 10 | True | True | 80 / 80 |
| Robot_t270_i26 | 2 | 10 | True | True | 82 / 82 |

## reference match: unmodified E-0038 runner (rt_eval_exp31.py, sha256[:16] 3df9335454519569) vs ours, pair 1, same chain scripts, server, seeds
| scene | arm | ref ok / t / acts / holds / first close | ours ok / t / acts / holds / first close | ref implied schedule (decisions = ceil((t-2)/8)) vs ours n decisions | identical |
|---|---|---|---|---|---|
| Backg_t15_i49 | hef | (True, 75, 73, 2, 37) | (True, 76, 74, 2, 37) | 10 vs 10 | False |
| Backg_t15_i49 | float | (True, 76, 74, 2, 37) | (True, 76, 74, 2, 37) | 10 vs 10 | True |
| Robot_t270_i26 | hef | (True, 80, 78, 2, 40) | (True, 80, 78, 2, 40) | 10 vs 10 | True |
| Robot_t270_i26 | float | (True, 80, 78, 2, 41) | (True, 80, 78, 2, 41) | 10 vs 10 | True |

## final state ref vs ours (gripper cmd, object positions of lifted bowl)
- Backg_t15_i49 hef: trace identical = False; fin_all identical = False
- Backg_t15_i49 float: trace identical = True; fin_all identical = False
- Robot_t270_i26 hef: trace identical = True; fin_all identical = False
- Robot_t270_i26 float: trace identical = True; fin_all identical = False
