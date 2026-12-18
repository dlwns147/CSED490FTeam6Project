## recovered rival (own text encoder), cuda graph, recorded delays: 3 of 20 cells done
- outcome agrees with the board row: 3 of 3; replay successes 3, board successes (same cells) 3
- board ok -> replay ok: 3; board ok -> replay fail: 0; board fail -> replay ok: 0; board fail -> replay fail: 0
- lift step (both lifted: 3): replay - board median -30.0, max |diff| 139; lifted in replay but not on the board 0, on the board but not in replay 0
- end step (both ok: 3): replay - board median 14.0; executed actions replay - board median 3.0
- first step where the trajectory parts from the board trace (>5 mm or gripper command): none in 0; values [154, 210, 221]
- decisions: same count as the board 1 of 3; recorded delays used as recorded (prefix equal) 2 of 3; decisions beyond the recorded list (fallback = median delay): total 0
| cell | family | base | board ok/lift/t | replay ok/lift/t | first part | decisions board/replay |
|---|---|---|---|---|---|---|
| 15 | Backg | te_and_the_ramekin | 1/433/516 | 1/294/550 | 221 | 14/15 |
| 25 | Backg | te_and_the_ramekin | 1/288/366 | 1/258/363 | 210 | 10/10 |
| 919 | Camer | next_to_the_plate | 1/251/347 | 1/251/361 | 154 | 9/10 |
- agreement by family: Backg 2/2, Camer 1/1
- agreement by recorded outcome: board ok 3/3
## ours (t2_ours_para_t, simulation), recorded delays: 5 of 20 cells done
- outcome agrees with the board row: 5 of 5; replay successes 5, board successes (same cells) 5
- board ok -> replay ok: 5; board ok -> replay fail: 0; board fail -> replay ok: 0; board fail -> replay fail: 0
- lift step (both lifted: 5): replay - board median 0.0, max |diff| 10; lifted in replay but not on the board 0, on the board but not in replay 0
- end step (both ok: 5): replay - board median -2.0; executed actions replay - board median -2.0
- first step where the trajectory parts from the board trace (>5 mm or gripper command): none in 0; values [5, 6, 7, 9, 19]
- decisions: same count as the board 5 of 5; recorded delays used as recorded (prefix equal) 5 of 5; decisions beyond the recorded list (fallback = median delay): total 0
| cell | family | base | board ok/lift/t | replay ok/lift/t | first part | decisions board/replay |
|---|---|---|---|---|---|---|
| 15 | Backg | te_and_the_ramekin | 1/50/76 | 1/51/76 | 5 | 10/10 |
| 25 | Backg | te_and_the_ramekin | 1/54/82 | 1/53/82 | 6 | 11/11 |
| 1072 | Langu | from_table_center | 1/52/96 | 1/51/94 | 7 | 12/12 |
| 2169 | Light | from_table_center | 1/49/97 | 1/49/95 | 19 | 12/12 |
| 397 | Robot | the_wooden_cabinet | 1/51/126 | 1/61/124 | 9 | 16/16 |
- agreement by family: Backg 2/2, Langu 1/1, Light 1/1, Robot 1/1
- agreement by recorded outcome: board ok 5/5