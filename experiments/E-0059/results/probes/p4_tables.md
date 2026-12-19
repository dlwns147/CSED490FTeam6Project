## Part 1 — the 18 on-the-ramekin cells, (a) replay as recorded (bowl where our stack settles it), (b) bowl put at the release environment's settled pose after the 10 waits
- runs present: 72 of 72; missing: []
- STOP check, start scene of arm (a): bowl position at tick 0 against E-0058 p3's settled pose of our stack (rounded to 4 decimals in the trace): max abs difference over 36 runs 4.83875977055348e-05; against p3's own replay of the cell (4 runs of cells p3 replayed): first trace row equal 4, whole trace equal 4, outcome/acts/ticks equal 4
| cell | family | policy | board ok (acts) | (a) ok / acts / ticks / t_lift / lifted (rise>=2 cm) / nearest at 1st close | (b) same | (c) same pose written back | b vs a | c vs a | b vs c |
|---|---|---|---|---|---|---|---|---|---|
| 173 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / none / ramekin_1@110 | 0 / 280 / 880 / 132 / bowl_1 / ramekin_1@109 | 0 / 280 / 880 / 255 / ramekin_1,bowl_1 / ramekin_1@109 | = | = | = |
| 173 | Backg | ours | 0 (280) | 0 / 280 / 282 / None / ramekin_1 / bowl_1@30 | 1 / 173 / 175 / 73 / bowl_1 / ramekin_1@35 | 0 / 280 / 282 / None / ramekin_1 / bowl_1@30 | gain | = | gain |
| 185 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / ramekin_1 / bowl_1@109 | 1 / 191 / 591 / 110 / bowl_1 / ramekin_1@109 | 0 / 280 / 880 / 138 / ramekin_1 / bowl_1@110 | gain | = | gain |
| 185 | Backg | ours | 0 (280) | 0 / 280 / 282 / 62 / ramekin_1,bowl_1,bowl_2 / bowl_1@30 | 0 / 280 / 282 / 38 / bowl_1 / ramekin_1@30 | 0 / 280 / 282 / 68 / bowl_1 / bowl_1@30 | = | = | = |
| 191 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / none / bowl_1@108 | 1 / 99 / 323 / 145 / bowl_1 / ramekin_1@108 | 0 / 280 / 879 / None / none / ramekin_1@108 | gain | = | gain |
| 191 | Backg | ours | 0 (280) | 0 / 280 / 282 / 49 / ramekin_1 / bowl_1@30 | 0 / 280 / 282 / 32 / bowl_1 / ramekin_1@33 | 0 / 280 / 282 / 49 / ramekin_1 / bowl_1@30 | = | = | = |
| 431 | Robot | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / bowl_2 / cookies_1@140 | 0 / 280 / 880 / None / bowl_2 / cookies_1@140 | 0 / 280 / 880 / None / bowl_2 / cookies_1@140 | = | = | = |
| 431 | Robot | ours | 0 (280) | 0 / 280 / 282 / None / bowl_2 / bowl_2@49 | 0 / 280 / 282 / None / plate_1,bowl_2 / plate_1@49 | 0 / 280 / 282 / None / bowl_2 / bowl_2@49 | = | = | = |
| 432 | Robot | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / bowl_2 / bowl_2@139 | 0 / 280 / 879 / 817 / bowl_1,ramekin_1 / plate_1@140 | 0 / 280 / 879 / None / bowl_2 / cookies_1@138 | = | = | = |
| 432 | Robot | ours | 1 (126) | 1 / 96 / 98 / 49 / bowl_1 / bowl_1@33 | 1 / 90 / 92 / 48 / bowl_1 / ramekin_1@35 | 0 / 280 / 282 / 49 / bowl_1,bowl_2 / bowl_1@33 | = | loss | gain |
| 797 | Camer | rival (adapted TurboVLA) | 1 (96) | 1 / 96 / 295 / 142 / bowl_1 / bowl_1@104 | 0 / 280 / 878 / 242 / bowl_1 / ramekin_1@105 | 1 / 92 / 290 / 140 / bowl_1 / bowl_1@104 | loss | = | loss |
| 797 | Camer | ours | 1 (95) | 1 / 103 / 105 / 43 / bowl_1 / bowl_1@29 | 1 / 103 / 105 / 44 / bowl_1 / ramekin_1@30 | 1 / 101 / 103 / 43 / bowl_1 / bowl_1@29 | = | = | = |
| 1172 | Langu | rival (adapted TurboVLA) | 1 (114) | 1 / 108 / 333 / 142 / bowl_1,bowl_2 / bowl_1@105 | 1 / 128 / 403 / 107 / bowl_1 / ramekin_1@106 | 1 / 88 / 288 / 144 / bowl_1 / bowl_1@106 | = | = | = |
| 1172 | Langu | ours | 1 (83) | 1 / 86 / 88 / 43 / bowl_1 / bowl_1@29 | 1 / 90 / 92 / 45 / bowl_1 / ramekin_1@30 | 1 / 87 / 89 / 43 / bowl_1 / bowl_1@29 | = | = | = |
| 1182 | Langu | rival (adapted TurboVLA) | 1 (89) | 1 / 92 / 292 / 144 / bowl_1,bowl_2 / bowl_1@105 | 1 / 94 / 294 / 142 / bowl_1 / ramekin_1@106 | 1 / 89 / 289 / 144 / bowl_1 / bowl_1@106 | = | = | = |
| 1182 | Langu | ours | 1 (86) | 1 / 87 / 89 / 42 / bowl_1 / bowl_1@29 | 1 / 86 / 88 / 44 / bowl_1 / ramekin_1@30 | 1 / 87 / 89 / 42 / bowl_1 / bowl_1@29 | = | = | = |
| 1189 | Langu | rival (adapted TurboVLA) | 1 (95) | 1 / 94 / 294 / 144 / bowl_1 / bowl_1@105 | 1 / 96 / 297 / 111 / bowl_1 / ramekin_1@105 | 1 / 88 / 288 / 143 / bowl_1 / bowl_1@105 | = | = | = |
| 1189 | Langu | ours | 1 (86) | 1 / 87 / 89 / 45 / bowl_1 / bowl_1@30 | 1 / 87 / 89 / 44 / bowl_1 / ramekin_1@30 | 1 / 87 / 89 / 44 / bowl_1 / bowl_1@30 | = | = | = |
| 1549 | Senso | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / ramekin_1 / bowl_1@106 | 1 / 88 / 288 / 142 / bowl_1 / ramekin_1@105 | 0 / 280 / 879 / 108 / ramekin_1,bowl_1 / bowl_1@106 | gain | = | gain |
| 1549 | Senso | ours | 1 (123) | 1 / 84 / 86 / 43 / bowl_1 / bowl_1@30 | 1 / 93 / 95 / 48 / bowl_1 / ramekin_1@32 | 1 / 83 / 85 / 44 / bowl_1 / bowl_1@30 | = | = | = |
| 1577 | Senso | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / ramekin_1 / plate_1@139 | 1 / 90 / 290 / 144 / bowl_1 / ramekin_1@106 | 1 / 84 / 269 / 144 / bowl_1 / bowl_1@106 | gain | gain | = |
| 1577 | Senso | ours | 1 (82) | 0 / 280 / 282 / 35 / ramekin_1,bowl_1,bowl_2 / bowl_1@31 | 1 / 92 / 94 / 49 / bowl_1 / ramekin_1@33 | 0 / 280 / 282 / 37 / bowl_2,ramekin_1,bowl_1 / bowl_1@30 | gain | = | gain |
| 1996 | Objec | rival (adapted TurboVLA) | 1 (83) | 1 / 81 / 256 / 146 / bowl_1 / bowl_1@107 | 1 / 84 / 272 / 145 / bowl_1 / ramekin_1@109 | 1 / 82 / 257 / 146 / bowl_1 / bowl_1@108 | = | = | = |
| 1996 | Objec | ours | 1 (96) | 0 / 280 / 282 / 50 / bowl_1 / bowl_1@32 | 1 / 88 / 90 / 50 / bowl_1 / bowl_1@35 | 0 / 280 / 282 / 50 / bowl_1 / bowl_1@35 | gain | = | gain |
| 2003 | Objec | rival (adapted TurboVLA) | 1 (89) | 0 / 280 / 881 / 148 / bowl_1 / bowl_1@109 | 1 / 90 / 291 / 176 / bowl_1 / bowl_1@137 | 0 / 280 / 881 / 147 / bowl_1 / bowl_1@109 | gain | = | gain |
| 2003 | Objec | ours | 1 (80) | 1 / 83 / 85 / 49 / bowl_1 / bowl_1@35 | 1 / 90 / 92 / 46 / bowl_1 / ramekin_1@36 | 1 / 83 / 85 / 49 / bowl_1 / bowl_1@35 | = | = | = |
| 2023 | Objec | rival (adapted TurboVLA) | 1 (120) | 1 / 120 / 374 / 255 / bowl_1 / bowl_1@108 | 1 / 92 / 292 / 107 / bowl_1 / ramekin_1@107 | 0 / 280 / 880 / None / ramekin_1 / bowl_1@109 | = | loss | gain |
| 2023 | Objec | ours | 1 (83) | 0 / 280 / 282 / 35 / ramekin_1,bowl_1 / bowl_1@31 | 1 / 89 / 91 / 49 / bowl_1 / ramekin_1@35 | 1 / 139 / 141 / 44 / bowl_1,ramekin_1 / bowl_1@31 | gain | gain | = |
| 2029 | Objec | rival (adapted TurboVLA) | 1 (110) | 1 / 111 / 361 / 253 / bowl_1 / bowl_1@108 | 1 / 117 / 367 / 109 / bowl_1 / ramekin_1@106 | 0 / 280 / 880 / None / ramekin_1 / bowl_1@108 | = | loss | gain |
| 2029 | Objec | ours | 1 (85) | 1 / 85 / 87 / 49 / bowl_1 / bowl_1@31 | 1 / 82 / 84 / 49 / bowl_1 / bowl_1@35 | 1 / 82 / 84 / 50 / bowl_1 / bowl_1@31 | = | = | = |
| 2324 | Light | rival (adapted TurboVLA) | 1 (91) | 1 / 90 / 290 / 141 / bowl_1 / bowl_1@103 | 1 / 96 / 297 / 112 / bowl_1 / ramekin_1@104 | 1 / 91 / 291 / 142 / bowl_1 / bowl_1@104 | = | = | = |
| 2324 | Light | ours | 1 (92) | 1 / 88 / 90 / 43 / bowl_1 / bowl_1@30 | 1 / 87 / 89 / 43 / bowl_1 / ramekin_1@30 | 1 / 89 / 91 / 43 / bowl_1 / bowl_1@30 | = | = | = |
| 2329 | Light | rival (adapted TurboVLA) | 1 (91) | 1 / 104 / 330 / 143 / bowl_1 / bowl_1@103 | 1 / 99 / 325 / 112 / bowl_1 / ramekin_1@104 | 1 / 89 / 290 / 145 / bowl_1 / bowl_1@104 | = | = | = |
| 2329 | Light | ours | 1 (88) | 1 / 89 / 91 / 43 / bowl_1 / bowl_1@30 | 1 / 90 / 92 / 43 / bowl_1 / ramekin_1@31 | 1 / 89 / 91 / 43 / bowl_1 / bowl_1@30 | = | = | = |
| 2344 | Light | rival (adapted TurboVLA) | 1 (91) | 1 / 93 / 293 / 142 / bowl_1 / bowl_1@103 | 1 / 96 / 300 / 113 / bowl_1 / ramekin_1@104 | 0 / 280 / 880 / 141 / bowl_1 / bowl_1@104 | = | loss | gain |
| 2344 | Light | ours | 1 (89) | 1 / 93 / 95 / 43 / bowl_1 / bowl_1@30 | 1 / 91 / 93 / 44 / bowl_1 / ramekin_1@31 | 1 / 92 / 94 / 43 / bowl_1 / bowl_1@30 | = | = | = |
- rival (adapted TurboVLA): replay (a) 10 of 18, (b) 14 of 18, (c) same pose written back 8; paired change b vs a: gains 5, losses 1, unchanged 12; c vs a (the shim alone): gains 1, losses 3, unchanged 14; b vs c (the pose, shim noise held equal): gains 7, losses 1, unchanged 10; recorded board 11 of 18
- ours: replay (a) 11 of 18, (b) 15 of 18, (c) same pose written back 11; paired change b vs a: gains 4, losses 0, unchanged 14; c vs a (the shim alone): gains 1, losses 1, unchanged 16; b vs c (the pose, shim noise held equal): gains 4, losses 0, unchanged 14; recorded board 14 of 18

### The recorded 210 with the 18 cells replaced
- recorded (board): ours 187, rival 166, both 158, only ours 29, only rival 8, neither 15, net wins +21, lead +10.0 points
    - Backg: n 30, ours 24, rival 26, only ours 1, only rival 3, net -2
    - Camer: n 30, ours 27, rival 17, only ours 11, only rival 1, net +10
    - Langu: n 30, ours 29, rival 29, only ours 1, only rival 1, net +0
    - Light: n 30, ours 30, rival 28, only ours 2, only rival 0, net +2
    - Objec: n 31, ours 29, rival 28, only ours 1, only rival 0, net +1
    - Robot: n 30, ours 21, rival 18, only ours 5, only rival 2, net +3
    - Senso: n 29, ours 27, rival 20, only ours 8, only rival 1, net +7
- the 18 replaced by their replay (a) (the simulator's own start scene): ours 184, rival 165, both 155, only ours 29, only rival 10, neither 16, net wins +19, lead +9.0 points
    - Backg: n 30, ours 24, rival 26, only ours 1, only rival 3, net -2
    - Camer: n 30, ours 27, rival 17, only ours 11, only rival 1, net +10
    - Langu: n 30, ours 29, rival 29, only ours 1, only rival 1, net +0
    - Light: n 30, ours 30, rival 28, only ours 2, only rival 0, net +2
    - Objec: n 31, ours 27, rival 27, only ours 2, only rival 2, net +0
    - Robot: n 30, ours 21, rival 18, only ours 5, only rival 2, net +3
    - Senso: n 29, ours 26, rival 20, only ours 7, only rival 1, net +6
- the 18 replaced by (b) (bowl at the release environment's pose): ours 188, rival 169, both 159, only ours 29, only rival 10, neither 12, net wins +19, lead +9.0 points
    - Backg: n 30, ours 25, rival 28, only ours 2, only rival 5, net -3
    - Camer: n 30, ours 27, rival 16, only ours 12, only rival 1, net +11
    - Langu: n 30, ours 29, rival 29, only ours 1, only rival 1, net +0
    - Light: n 30, ours 30, rival 28, only ours 2, only rival 0, net +2
    - Objec: n 31, ours 29, rival 28, only ours 1, only rival 0, net +1
    - Robot: n 30, ours 21, rival 18, only ours 5, only rival 2, net +3
    - Senso: n 29, ours 27, rival 22, only ours 6, only rival 1, net +5
- the 18 replaced by (c) (same pose written back: the shim alone): ours 184, rival 163, both 153, only ours 31, only rival 10, neither 16, net wins +21, lead +10.0 points
    - Backg: n 30, ours 24, rival 26, only ours 1, only rival 3, net -2
    - Camer: n 30, ours 27, rival 17, only ours 11, only rival 1, net +10
    - Langu: n 30, ours 29, rival 29, only ours 1, only rival 1, net +0
    - Light: n 30, ours 30, rival 27, only ours 3, only rival 0, net +3
    - Objec: n 31, ours 28, rival 25, only ours 4, only rival 1, net +3
    - Robot: n 30, ours 20, rival 18, only ours 4, only rival 2, net +2
    - Senso: n 29, ours 26, rival 21, only ours 7, only rival 2, net +5
- on the 18 alone: (a) both 8, only ours 3, only rival 2, neither 5; (b) both 12, only ours 3, only rival 2, neither 1

## Part 1 controls — ten other used cells, the shim writes back the same pose; against p3's replay of the same cell
| cell | family | policy | p3 replay ok / acts / ticks | same-pose ok / acts / ticks | whole trace equal | outcome equal |
|---|---|---|---|---|---|---|
| 15 | Backg | rival (adapted TurboVLA) | 1 / 175 / 550 | 1 / 129 / 404 | False | False |
| 15 | Backg | ours | 1 / 74 / 76 | 1 / 79 / 81 | False | False |
| 919 | Camer | rival (adapted TurboVLA) | 1 / 111 / 361 | 1 / 105 / 330 | False | False |
| 919 | Camer | ours | 1 / 159 / 161 | 1 / 153 / 155 | False | False |
| 1072 | Langu | rival (adapted TurboVLA) | 1 / 96 / 299 | 1 / 96 / 304 | False | False |
| 1072 | Langu | ours | 1 / 92 / 94 | 1 / 92 / 94 | False | True |
| 2169 | Light | rival (adapted TurboVLA) | 1 / 96 / 297 | 1 / 96 / 298 | False | False |
| 2169 | Light | ours | 1 / 93 / 95 | 1 / 94 / 96 | False | False |
| 2103 | Objec | rival (adapted TurboVLA) | 1 / 120 / 371 | 1 / 121 / 396 | False | False |
| 2103 | Objec | ours | 1 / 119 / 121 | 1 / 118 / 120 | False | False |
| 397 | Robot | rival (adapted TurboVLA) | 0 / 280 / 879 | 0 / 280 / 879 | False | True |
| 397 | Robot | ours | 1 / 122 / 124 | 1 / 123 / 125 | False | False |
| 1587 | Senso | rival (adapted TurboVLA) | 1 / 113 / 363 | 1 / 112 / 362 | False | False |
| 1587 | Senso | ours | 1 / 103 / 105 | 1 / 104 / 106 | False | False |
| 722 | Camer | rival (adapted TurboVLA) | 1 / 104 / 329 | 1 / 95 / 295 | False | False |
| 722 | Camer | ours | 1 / 93 / 95 | 1 / 93 / 95 | False | False |
| 2282 | Light | rival (adapted TurboVLA) | 1 / 114 / 364 | 1 / 111 / 361 | False | False |
| 2282 | Light | ours | 1 / 110 / 112 | 1 / 109 / 111 | False | False |
| 367 | Robot | rival (adapted TurboVLA) | 1 / 92 / 292 | 1 / 87 / 287 | False | False |
| 367 | Robot | ours | 1 / 84 / 86 | 1 / 84 / 86 | False | True |
- same-pose runs with the whole trace equal to p3's replay: 0 of 20; outcome, actions, ticks and lift tick equal: 3 of 20

## Part 5 — drawing only the pictures a decision reads (6 cells, both policies, recorded delays)
| cell | policy | draw: ok / acts / ticks | nodraw: ok / acts / ticks | hash equal | draw trace = p3 replay | loop s draw | loop s nodraw | saved s | ticks not drawn | render s in draw run (hooked) |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 | rival (adapted TurboVLA) | 1 / 175 / 550 | 1 / 175 / 550 | True (last-step state equal: True; first differing state tick None) | True | 261 | 48 | 213 | 492/550 | 25 |
| 15 | ours | 1 / 74 / 76 | 1 / 74 / 76 | True (last-step state equal: True; first differing state tick None) | True | 45 | 25 | 20 | 45/76 | 13 |
| 919 | rival (adapted TurboVLA) | 1 / 111 / 361 | 1 / 111 / 361 | True (last-step state equal: True; first differing state tick None) | True | 213 | 39 | 174 | 323/361 | 20 |
| 919 | ours | 1 / 159 / 161 | 1 / 159 / 161 | True (last-step state equal: True; first differing state tick None) | True | 101 | 50 | 51 | 93/161 | 35 |
| 1072 | rival (adapted TurboVLA) | 1 / 96 / 299 | 1 / 96 / 299 | True (last-step state equal: True; first differing state tick None) | True | 158 | 31 | 127 | 267/299 | 15 |
| 1072 | ours | 1 / 92 / 94 | 1 / 92 / 94 | True (last-step state equal: True; first differing state tick None) | True | 56 | 30 | 26 | 55/94 | 17 |
| 2103 | rival (adapted TurboVLA) | 1 / 120 / 371 | 1 / 120 / 371 | True (last-step state equal: False; first differing state tick 370) | True | 198 | 38 | 160 | 331/371 | 18 |
| 2103 | ours | 1 / 119 / 121 | 1 / 119 / 121 | True (last-step state equal: False; first differing state tick 120) | True | 70 | 35 | 35 | 72/121 | 21 |
| 1587 | rival (adapted TurboVLA) | 1 / 113 / 363 | 1 / 113 / 363 | True (last-step state equal: False; first differing state tick 362) | True | 512 | 359 | 152 | 325/363 | 17 |
| 1587 | ours | 1 / 103 / 105 | 1 / 103 / 105 | True (last-step state equal: False; first differing state tick 104) | True | 164 | 138 | 26 | 53/105 | 23 |
| 722 | rival (adapted TurboVLA) | 1 / 104 / 329 | 1 / 104 / 329 | True (last-step state equal: False; first differing state tick 328) | True | 166 | 33 | 133 | 295/329 | 15 |
| 722 | ours | 1 / 93 / 95 | 1 / 93 / 95 | True (last-step state equal: False; first differing state tick 94) | True | 54 | 29 | 25 | 55/95 | 17 |
- rival (adapted TurboVLA): identical on every tick (executed action, full qpos/qvel after every step except the terminal one, pictures read by every decision, outcome, trace) 6 of 6; terminal-step state (the env auto-resets inside it) equal in 3 of 6; mean loop seconds per episode draw 251.3, nodraw 91.3, saved 160.0 s (64%); ticks without a drawn picture 89%
- ours: identical on every tick (executed action, full qpos/qvel after every step except the terminal one, pictures read by every decision, outcome, trace) 6 of 6; terminal-step state (the env auto-resets inside it) equal in 3 of 6; mean loop seconds per episode draw 81.6, nodraw 51.3, saved 30.3 s (37%); ticks without a drawn picture 57%

## Part 4 — success forced on the step that executes action N (scripted state, no policy)
| runner settings | N forced | ok | executed actions at the end | ticks | tick of success | hold ticks | how the loop scored it |
|---|---|---|---|---|---|---|---|
| ours: async, E 8, delays 1-2 | never (control) | 0 | 280 | 281 | None | 1 | not counted |
| ours: async, E 8, delays 1-2 | 100 | 1 | 100 | 101 | 101 | 1 | success |
| ours: async, E 8, delays 1-2 | 279 | 1 | 279 | 280 | 280 | 1 | success |
| ours: async, E 8, delays 1-2 | 280 | 1 | 280 | 281 | 281 | 1 | success |
| ours: async, E 8, delays 1-2 | 281 | 0 | 280 | 281 | None | 1 | not counted |
| ours: async, E 8, delays 1-2 | 300 | 0 | 280 | 281 | None | 1 | not counted |
| rival: sync, E 12, delay 25 | never (control) | 0 | 280 | 880 | None | 600 | not counted |
| rival: sync, E 12, delay 25 | 100 | 1 | 100 | 325 | 325 | 225 | success |
| rival: sync, E 12, delay 25 | 279 | 1 | 279 | 879 | 879 | 600 | success |
| rival: sync, E 12, delay 25 | 280 | 1 | 280 | 880 | 880 | 600 | success |
| rival: sync, E 12, delay 25 | 281 | 0 | 280 | 880 | None | 600 | not counted |
| rival: sync, E 12, delay 25 | 300 | 0 | 280 | 880 | None | 600 | not counted |

## Board hours with part 5
- rival (adapted TurboVLA): nodraw/draw loop-seconds ratio: five non-Sensor cells 0.19 (per cell 0.18, 0.18, 0.20, 0.19, 0.20), Sensor cell 1587 0.70; family-weighted 0.34
- ours: nodraw/draw loop-seconds ratio: five non-Sensor cells 0.52 (per cell 0.56, 0.50, 0.54, 0.50, 0.54), Sensor cell 1587 0.84; family-weighted 0.62
- mean seconds per pair of episodes (p3 part 5): now 320 (rival 207 + ours 113); with part 5 166 (ratio applied to loop seconds minus the Pi time; per-episode overhead outside the loop kept)
- 70 pairs: now 6.3 h (2 stages; p3 bootstrap 6.4 h), with part 5 3.3 h (1 stages)
- 140 pairs: now 12.7 h (4 stages; p3 bootstrap 12.7 h), with part 5 6.6 h (2 stages)
- 210 pairs: now 19.0 h (5 stages; p3 bootstrap 19.0 h), with part 5 9.9 h (3 stages)