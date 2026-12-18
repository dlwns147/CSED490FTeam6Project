## recovered rival (own text encoder), cuda graph, recorded delays: 20 of 20 cells done
- outcome agrees with the board row: 17 of 20; replay successes 12, board successes (same cells) 11
- board ok -> replay ok: 10; board ok -> replay fail: 1; board fail -> replay ok: 2; board fail -> replay fail: 7
- lift step (both lifted: 14): replay - board median 0.0, max |diff| 146; lifted in replay but not on the board 0, on the board but not in replay 2
- end step (both ok: 10): replay - board median 1.5; executed actions replay - board median 1.0
- first step where the trajectory parts from the board trace (>5 mm or gripper command): none in 0; values [138, 142, 144, 145, 147, 147, 154, 173, 178, 180, 185, 210, 211, 214, 215, 215, 216, 221, 259, 263]
- decisions: same count as the board 13 of 20; recorded delays used as recorded (prefix equal) 17 of 20; decisions beyond the recorded list (fallback = median delay): total 0
| cell | family | base | board ok/lift/t | replay ok/lift/t | first part | decisions board/replay |
|---|---|---|---|---|---|---|
| 15 | Backg | te_and_the_ramekin | 1/433/516 | 1/294/550 | 221 | 14/15 |
| 25 | Backg | te_and_the_ramekin | 1/288/366 | 1/258/363 | 210 | 10/10 |
| 1072 | Langu | from_table_center | 1/178/301 | 1/178/299 | 263 | 8/8 |
| 2169 | Light | from_table_center | 0/178/880 | 1/163/297 | 214 | 24/8 |
| 397 | Robot | the_wooden_cabinet | 1/185/395 | 0/None/879 | 144 | 11/24 |
| 407 | Robot | the_wooden_cabinet | 0/None/880 | 0/None/880 | 211 | 24/24 |
| 1587 | Senso | _to_the_cookie_box | 1/215/361 | 1/215/363 | 259 | 10/10 |
| 113 | Backg | _to_the_cookie_box | 0/180/879 | 0/180/879 | 215 | 24/24 |
| 919 | Camer | next_to_the_plate | 1/251/347 | 1/251/361 | 154 | 9/10 |
| 551 | Robot | next_to_the_plate | 0/368/880 | 0/None/880 | 145 | 24/24 |
| 2282 | Light | ext_to_the_ramekin | 1/216/346 | 1/214/364 | 180 | 9/10 |
| 297 | Robot | ext_to_the_ramekin | 0/436/883 | 0/582/883 | 216 | 24/24 |
| 367 | Robot | on_the_cookie_box | 1/177/294 | 1/177/292 | 215 | 8/8 |
| 722 | Camer | on_the_cookie_box | 0/176/880 | 1/147/329 | 147 | 24/9 |
| 797 | Camer | on_the_ramekin | 1/141/294 | 1/142/295 | 173 | 8/8 |
| 431 | Robot | on_the_ramekin | 0/None/880 | 0/None/880 | 185 | 24/24 |
| 1248 | Langu | on_the_stove | 1/141/360 | 1/141/364 | 147 | 10/10 |
| 495 | Robot | on_the_stove | 0/None/880 | 0/None/880 | 138 | 24/24 |
| 2103 | Objec | the_wooden_cabinet | 1/158/401 | 1/152/371 | 142 | 11/10 |
| 1707 | Senso | the_wooden_cabinet | 0/None/881 | 0/None/881 | 178 | 24/24 |
- agreement by family: Backg 3/3, Camer 2/3, Langu 2/2, Light 1/2, Objec 1/1, Robot 6/7, Senso 2/2
- agreement by recorded outcome: board ok 10/11, board fail 7/9
## ours (t2_ours_para_t, simulation), recorded delays: 20 of 20 cells done
- outcome agrees with the board row: 16 of 20; replay successes 17, board successes (same cells) 15
- board ok -> replay ok: 14; board ok -> replay fail: 1; board fail -> replay ok: 3; board fail -> replay fail: 2
- lift step (both lifted: 18): replay - board median -0.5, max |diff| 139; lifted in replay but not on the board 0, on the board but not in replay 0
- end step (both ok: 14): replay - board median 0.0; executed actions replay - board median 0.0
- first step where the trajectory parts from the board trace (>5 mm or gripper command): none in 0; values [5, 6, 6, 6, 6, 6, 7, 7, 9, 9, 9, 9, 11, 12, 15, 19, 25, 38, 45, 48]
- decisions: same count as the board 11 of 20; recorded delays used as recorded (prefix equal) 16 of 20; decisions beyond the recorded list (fallback = median delay): total 0
| cell | family | base | board ok/lift/t | replay ok/lift/t | first part | decisions board/replay |
|---|---|---|---|---|---|---|
| 15 | Backg | te_and_the_ramekin | 1/50/76 | 1/51/76 | 5 | 10/10 |
| 25 | Backg | te_and_the_ramekin | 1/54/82 | 1/53/82 | 6 | 11/11 |
| 1072 | Langu | from_table_center | 1/52/96 | 1/51/94 | 7 | 12/12 |
| 2169 | Light | from_table_center | 1/49/97 | 1/49/95 | 19 | 12/12 |
| 397 | Robot | the_wooden_cabinet | 1/51/126 | 1/61/124 | 9 | 16/16 |
| 407 | Robot | the_wooden_cabinet | 0/113/282 | 1/55/133 | 9 | 36/17 |
| 1587 | Senso | _to_the_cookie_box | 1/62/110 | 1/65/105 | 38 | 14/13 |
| 113 | Backg | _to_the_cookie_box | 1/61/111 | 1/63/113 | 48 | 14/14 |
| 919 | Camer | next_to_the_plate | 0/265/282 | 1/126/161 | 6 | 35/20 |
| 551 | Robot | next_to_the_plate | 0/None/282 | 0/None/282 | 9 | 36/36 |
| 2282 | Light | ext_to_the_ramekin | 1/65/110 | 1/64/112 | 11 | 14/14 |
| 297 | Robot | ext_to_the_ramekin | 0/62/282 | 1/62/109 | 9 | 36/14 |
| 367 | Robot | on_the_cookie_box | 1/54/86 | 1/53/86 | 6 | 11/11 |
| 722 | Camer | on_the_cookie_box | 1/57/85 | 1/55/95 | 25 | 11/12 |
| 797 | Camer | on_the_ramekin | 1/43/97 | 1/43/105 | 15 | 12/13 |
| 431 | Robot | on_the_ramekin | 0/None/282 | 0/None/282 | 12 | 35/35 |
| 1248 | Langu | on_the_stove | 1/47/118 | 1/46/118 | 6 | 15/15 |
| 495 | Robot | on_the_stove | 1/46/122 | 1/47/121 | 45 | 16/15 |
| 2103 | Objec | the_wooden_cabinet | 1/56/126 | 1/56/121 | 7 | 16/15 |
| 1707 | Senso | the_wooden_cabinet | 1/47/128 | 0/46/282 | 6 | 16/35 |
- agreement by family: Backg 3/3, Camer 2/3, Langu 2/2, Light 2/2, Objec 1/1, Robot 5/7, Senso 1/2
- agreement by recorded outcome: board ok 14/15, board fail 2/5