cells 105

## success % per arm x task (plus panel, paired cells)
| task | n | base | C | R | base->C win/loss | C->R win/loss | base->R win/loss |
|--|--|--|--|--|--|--|--|
| 0 | 11 | 72.7 | 54.5 | 54.5 | 1/3 | 0/0 | 1/3 |
| 1 | 13 | 69.2 | 76.9 | 53.8 | 2/1 | 0/3 | 0/2 |
| 2 | 14 | 92.9 | 78.6 | 85.7 | 1/3 | 2/1 | 1/2 |
| 3 | 7 | 14.3 | 0.0 | 28.6 | 0/1 | 2/0 | 1/0 |
| 4 | 8 | 50.0 | 62.5 | 50.0 | 1/0 | 0/1 | 0/0 |
| 5 | 9 | 77.8 | 88.9 | 66.7 | 1/0 | 0/2 | 0/1 |
| 6 | 10 | 80.0 | 90.0 | 90.0 | 1/0 | 0/0 | 1/0 |
| 7 | 7 | 14.3 | 42.9 | 42.9 | 2/0 | 1/1 | 2/0 |
| 8 | 12 | 41.7 | 41.7 | 58.3 | 1/1 | 2/0 | 2/0 |
| 9 | 14 | 35.7 | 42.9 | 35.7 | 2/1 | 1/2 | 2/2 |
| all | 105 | 58.1 | 60.0 | 58.1 | 12/10 | 8/10 | 10/10 |

## success % per arm x perturbation dimension (LIBERO-Plus family)
| family | n | base | C | R | base->C w/l | C->R w/l |
|--|--|--|--|--|--|--|
| Background Textures | 15 | 46.7 | 46.7 | 53.3 | 2/2 | 2/1 |
| Camera Viewpoints | 15 | 33.3 | 40.0 | 33.3 | 2/1 | 0/1 |
| Language Instructions | 15 | 46.7 | 66.7 | 60.0 | 3/0 | 2/3 |
| Light Conditions | 15 | 86.7 | 73.3 | 80.0 | 1/3 | 1/0 |
| Objects Layout | 15 | 86.7 | 80.0 | 80.0 | 1/2 | 1/1 |
| Robot Initial States | 15 | 46.7 | 53.3 | 53.3 | 2/1 | 1/1 |
| Sensor Noise | 15 | 60.0 | 60.0 | 46.7 | 1/1 | 1/3 |

## recovery data per LIBERO-10 task (accepted segments in R, files / frames; std-init segments are keyed by std task, plus-id segments by task_classification)
| task | segments | frames |
|--|--|--|
| 0 | 3 | 585 |
| 1 | 4 | 490 |
| 2 | 6 | 1203 |
| 3 | 7 | 2278 |
| 4 | 1 | 225 |
| 5 | 1 | 264 |
| 6 | 3 | 625 |
| 7 | 10 | 2089 |
| 8 | 12 | 2463 |
| 9 | 1 | 153 |

## R - C by recovery group (cells; point estimate pp, paired; no CI, descriptive)
- tasks WITH accepted recovery (tasks [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 105 cells): base 58.1, C 60.0, R 58.1; R-C -1.9; R-base +0.0; C-base +1.9; C->R win/loss (8, 10)
- R-C bootstrap 95% (with, 10 task clusters): [-10.9, 7.1]

All 10 tasks have >= 1 accepted segment, so the registered with/without split is empty. Post-hoc descriptive split (not registered): HIGH = tasks with >= 1000 accepted recovery frames, LOW = fewer.
- HIGH (tasks [2, 3, 7, 8], 40 cells, 8033 recovery frames): base 50.0, C 47.5, R 60.0; R-C +12.5 (boot95 [4.8,21.4]); R-base +10.0; C-base -2.5; C->R win/loss (7, 2)
- LOW (tasks [0, 1, 4, 5, 6, 9], 65 cells, 2342 recovery frames): base 63.1, C 67.7, R 56.9; R-C -10.8 (boot95 [-18.6,-3.2]); R-base -6.2; C-base +4.6; C->R win/loss (1, 8)

## failure types per arm (plus panel, all 105)
| arm | fails | no_lift | lifted_not_completed | closes/ep | closes per no_lift fail | mean steps |
|--|--|--|--|--|--|--|
| base | 44 | 37 | 7 | 5.93 | 11.24 | 367 |
| C | 42 | 27 | 15 | 5.30 | 10.48 | 362 |
| R | 44 | 32 | 12 | 5.97 | 12.09 | 367 |

## no-lift failures per arm x task (n of base/C/R)
| task | base | C | R |
|--|--|--|--|
| 0 | 3 | 5 | 5 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 5 | 4 | 5 |
| 4 | 3 | 1 | 2 |
| 5 | 2 | 1 | 2 |
| 6 | 2 | 0 | 1 |
| 7 | 6 | 4 | 4 |
| 8 | 7 | 6 | 5 |
| 9 | 9 | 6 | 8 |

## outcome patterns (base,C,R) -> cells
(False, False, False): 28; (False, False, True): 4; (False, True, False): 6; (False, True, True): 6; (True, False, False): 6; (True, False, True): 4; (True, True, False): 4; (True, True, True): 47

## example cells (quoted from outputs.jsonl; task, family)
- R win (base fail, R ok): p1266 (task 7, Language Instructions): base: ok=False t=522 closes=6 lifts=0 phase=no_lift | C: ok=True t=214 closes=2 lifts=0 phase=success | R: ok=True t=239 closes=3 lifts=0 phase=success
- R win (base fail, R ok): p128 (task 3, Background Textures): base: ok=False t=522 closes=8 lifts=2 phase=lifted_not_completed | C: ok=False t=522 closes=12 lifts=2 phase=lifted_not_completed | R: ok=True t=394 closes=6 lifts=2 phase=success
- R win (base fail, R ok): p1317 (task 9, Language Instructions): base: ok=False t=522 closes=12 lifts=0 phase=no_lift | C: ok=False t=522 closes=9 lifts=2 phase=lifted_not_completed | R: ok=True t=255 closes=2 lifts=1 phase=success
- R loss (base ok, R fail): p1229 (task 1, Language Instructions): base: ok=True t=438 closes=3 lifts=2 phase=success | C: ok=True t=222 closes=1 lifts=1 phase=success | R: ok=False t=522 closes=4 lifts=1 phase=lifted_not_completed
- R loss (base ok, R fail): p1519 (task 5, Sensor Noise): base: ok=True t=264 closes=4 lifts=1 phase=success | C: ok=True t=295 closes=6 lifts=2 phase=success | R: ok=False t=522 closes=15 lifts=4 phase=lifted_not_completed
- R loss (base ok, R fail): p1734 (task 9, Sensor Noise): base: ok=True t=198 closes=2 lifts=2 phase=success | C: ok=True t=230 closes=2 lifts=2 phase=success | R: ok=False t=522 closes=6 lifts=4 phase=lifted_not_completed
- C win: p1266 (task 7, Language Instructions): base: ok=False t=522 closes=6 lifts=0 phase=no_lift | C: ok=True t=214 closes=2 lifts=0 phase=success | R: ok=True t=239 closes=3 lifts=0 phase=success
- C win: p1282 (task 7, Language Instructions): base: ok=False t=522 closes=2 lifts=0 phase=no_lift | C: ok=True t=218 closes=2 lifts=0 phase=success | R: ok=False t=522 closes=6 lifts=0 phase=no_lift
- C loss: p100 (task 2, Background Textures): base: ok=True t=248 closes=2 lifts=1 phase=success | C: ok=False t=522 closes=3 lifts=1 phase=lifted_not_completed | R: ok=True t=242 closes=2 lifts=1 phase=success
- C loss: p1907 (task 2, Sensor Noise): base: ok=True t=266 closes=3 lifts=2 phase=success | C: ok=False t=522 closes=2 lifts=2 phase=lifted_not_completed | R: ok=True t=235 closes=2 lifts=2 phase=success