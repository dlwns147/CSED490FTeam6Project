## Part 1 — the 18 on-the-ramekin cells, (a) replay as recorded (bowl where our stack settles it), (b) bowl put at the release environment's settled pose after the 10 waits
- runs present: 66 of 72; missing: [1577, 1577, 1577, 2344, 2344, 2344]
- STOP check, start scene of arm (a): bowl position at tick 0 against E-0058 p3's settled pose of our stack (rounded to 4 decimals in the trace): max abs difference over 34 runs 4.83875977055348e-05; against p3's own replay of the cell (4 runs of cells p3 replayed): first trace row equal 4, whole trace equal 4, outcome/acts/ticks equal 4
| cell | family | policy | board ok (acts) | (a) ok / acts / ticks / t_lift / lifted (rise>=2 cm) / nearest at 1st close | (b) same | (c) same pose written back | b vs a | c vs a | b vs c |
|---|---|---|---|---|---|---|---|---|---|
| 173 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / none / ramekin_1@110 | 0 / 280 / 880 / 132 / bowl_1 / ramekin_1@109 | missing | = |  |  |
| 173 | Backg | ours | 0 (280) | 0 / 280 / 282 / None / ramekin_1 / bowl_1@30 | 1 / 173 / 175 / 73 / bowl_1 / ramekin_1@35 | missing | gain |  |  |
| 185 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / ramekin_1 / bowl_1@109 | 1 / 191 / 591 / 110 / bowl_1 / ramekin_1@109 | missing | gain |  |  |
| 185 | Backg | ours | 0 (280) | 0 / 280 / 282 / 62 / ramekin_1,bowl_1,bowl_2 / bowl_1@30 | 0 / 280 / 282 / 38 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 191 | Backg | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / none / bowl_1@108 | 1 / 99 / 323 / 145 / bowl_1 / ramekin_1@108 | missing | gain |  |  |
| 191 | Backg | ours | 0 (280) | 0 / 280 / 282 / 49 / ramekin_1 / bowl_1@30 | 0 / 280 / 282 / 32 / bowl_1 / ramekin_1@33 | missing | = |  |  |
| 431 | Robot | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 880 / None / bowl_2 / cookies_1@140 | 0 / 280 / 880 / None / bowl_2 / cookies_1@140 | missing | = |  |  |
| 431 | Robot | ours | 0 (280) | 0 / 280 / 282 / None / bowl_2 / bowl_2@49 | 0 / 280 / 282 / None / plate_1,bowl_2 / plate_1@49 | missing | = |  |  |
| 432 | Robot | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / bowl_2 / bowl_2@139 | 0 / 280 / 879 / 817 / bowl_1,ramekin_1 / plate_1@140 | missing | = |  |  |
| 432 | Robot | ours | 1 (126) | 1 / 96 / 98 / 49 / bowl_1 / bowl_1@33 | 1 / 90 / 92 / 48 / bowl_1 / ramekin_1@35 | missing | = |  |  |
| 797 | Camer | rival (adapted TurboVLA) | 1 (96) | 1 / 96 / 295 / 142 / bowl_1 / bowl_1@104 | 0 / 280 / 878 / 242 / bowl_1 / ramekin_1@105 | missing | loss |  |  |
| 797 | Camer | ours | 1 (95) | 1 / 103 / 105 / 43 / bowl_1 / bowl_1@29 | 1 / 103 / 105 / 44 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 1172 | Langu | rival (adapted TurboVLA) | 1 (114) | 1 / 108 / 333 / 142 / bowl_1,bowl_2 / bowl_1@105 | 1 / 128 / 403 / 107 / bowl_1 / ramekin_1@106 | missing | = |  |  |
| 1172 | Langu | ours | 1 (83) | 1 / 86 / 88 / 43 / bowl_1 / bowl_1@29 | 1 / 90 / 92 / 45 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 1182 | Langu | rival (adapted TurboVLA) | 1 (89) | 1 / 92 / 292 / 144 / bowl_1,bowl_2 / bowl_1@105 | 1 / 94 / 294 / 142 / bowl_1 / ramekin_1@106 | missing | = |  |  |
| 1182 | Langu | ours | 1 (86) | 1 / 87 / 89 / 42 / bowl_1 / bowl_1@29 | 1 / 86 / 88 / 44 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 1189 | Langu | rival (adapted TurboVLA) | 1 (95) | 1 / 94 / 294 / 144 / bowl_1 / bowl_1@105 | 1 / 96 / 297 / 111 / bowl_1 / ramekin_1@105 | missing | = |  |  |
| 1189 | Langu | ours | 1 (86) | 1 / 87 / 89 / 45 / bowl_1 / bowl_1@30 | 1 / 87 / 89 / 44 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 1549 | Senso | rival (adapted TurboVLA) | 0 (280) | 0 / 280 / 879 / None / ramekin_1 / bowl_1@106 | 1 / 88 / 288 / 142 / bowl_1 / ramekin_1@105 | missing | gain |  |  |
| 1549 | Senso | ours | 1 (123) | 1 / 84 / 86 / 43 / bowl_1 / bowl_1@30 | 1 / 93 / 95 / 48 / bowl_1 / ramekin_1@32 | missing | = |  |  |
| 1577 | Senso | rival (adapted TurboVLA) | 0 (280) | missing | missing | | | | |
| 1577 | Senso | ours | 1 (82) | missing | missing | | | | |
| 1996 | Objec | rival (adapted TurboVLA) | 1 (83) | 1 / 81 / 256 / 146 / bowl_1 / bowl_1@107 | 1 / 84 / 272 / 145 / bowl_1 / ramekin_1@109 | missing | = |  |  |
| 1996 | Objec | ours | 1 (96) | 0 / 280 / 282 / 50 / bowl_1 / bowl_1@32 | 1 / 88 / 90 / 50 / bowl_1 / bowl_1@35 | missing | gain |  |  |
| 2003 | Objec | rival (adapted TurboVLA) | 1 (89) | 0 / 280 / 881 / 148 / bowl_1 / bowl_1@109 | 1 / 90 / 291 / 176 / bowl_1 / bowl_1@137 | missing | gain |  |  |
| 2003 | Objec | ours | 1 (80) | 1 / 83 / 85 / 49 / bowl_1 / bowl_1@35 | 1 / 90 / 92 / 46 / bowl_1 / ramekin_1@36 | missing | = |  |  |
| 2023 | Objec | rival (adapted TurboVLA) | 1 (120) | 1 / 120 / 374 / 255 / bowl_1 / bowl_1@108 | 1 / 92 / 292 / 107 / bowl_1 / ramekin_1@107 | missing | = |  |  |
| 2023 | Objec | ours | 1 (83) | 0 / 280 / 282 / 35 / ramekin_1,bowl_1 / bowl_1@31 | 1 / 89 / 91 / 49 / bowl_1 / ramekin_1@35 | missing | gain |  |  |
| 2029 | Objec | rival (adapted TurboVLA) | 1 (110) | 1 / 111 / 361 / 253 / bowl_1 / bowl_1@108 | 1 / 117 / 367 / 109 / bowl_1 / ramekin_1@106 | missing | = |  |  |
| 2029 | Objec | ours | 1 (85) | 1 / 85 / 87 / 49 / bowl_1 / bowl_1@31 | 1 / 82 / 84 / 49 / bowl_1 / bowl_1@35 | missing | = |  |  |
| 2324 | Light | rival (adapted TurboVLA) | 1 (91) | 1 / 90 / 290 / 141 / bowl_1 / bowl_1@103 | 1 / 96 / 297 / 112 / bowl_1 / ramekin_1@104 | missing | = |  |  |
| 2324 | Light | ours | 1 (92) | 1 / 88 / 90 / 43 / bowl_1 / bowl_1@30 | 1 / 87 / 89 / 43 / bowl_1 / ramekin_1@30 | missing | = |  |  |
| 2329 | Light | rival (adapted TurboVLA) | 1 (91) | 1 / 104 / 330 / 143 / bowl_1 / bowl_1@103 | 1 / 99 / 325 / 112 / bowl_1 / ramekin_1@104 | missing | = |  |  |
| 2329 | Light | ours | 1 (88) | 1 / 89 / 91 / 43 / bowl_1 / bowl_1@30 | 1 / 90 / 92 / 43 / bowl_1 / ramekin_1@31 | missing | = |  |  |
| 2344 | Light | rival (adapted TurboVLA) | 1 (91) | missing | missing | | | | |
| 2344 | Light | ours | 1 (89) | missing | missing | | | | |
- rival (adapted TurboVLA): replay (a) 9 of 16, (b) 12 of 16, (c) same pose written back 0; paired change b vs a: gains 4, losses 1, unchanged 11; c vs a (the shim alone): gains 0, losses 0, unchanged 0; b vs c (the pose, shim noise held equal): gains 0, losses 0, unchanged 0; recorded board 11 of 18
- ours: replay (a) 10 of 16, (b) 13 of 16, (c) same pose written back 0; paired change b vs a: gains 3, losses 0, unchanged 13; c vs a (the shim alone): gains 0, losses 0, unchanged 0; b vs c (the pose, shim noise held equal): gains 0, losses 0, unchanged 0; recorded board 14 of 18

### The recorded 210 with the 18 cells replaced
- recorded (board): ours 187, rival 166, both 158, only ours 29, only rival 8, neither 15, net wins +21, lead +10.0 points
    - Backg: n 30, ours 24, rival 26, only ours 1, only rival 3, net -2
    - Camer: n 30, ours 27, rival 17, only ours 11, only rival 1, net +10
    - Langu: n 30, ours 29, rival 29, only ours 1, only rival 1, net +0
    - Light: n 30, ours 30, rival 28, only ours 2, only rival 0, net +2
    - Objec: n 31, ours 29, rival 28, only ours 1, only rival 0, net +1
    - Robot: n 30, ours 21, rival 18, only ours 5, only rival 2, net +3
    - Senso: n 29, ours 27, rival 20, only ours 8, only rival 1, net +7

## Part 1 controls — ten other used cells, the shim writes back the same pose; against p3's replay of the same cell
| cell | family | policy | p3 replay ok / acts / ticks | same-pose ok / acts / ticks | whole trace equal | outcome equal |
|---|---|---|---|---|---|---|
| 15 | Backg | rival (adapted TurboVLA) | - | missing | | |
| 15 | Backg | ours | - | missing | | |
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
| 1587 | Senso | rival (adapted TurboVLA) | - | missing | | |
| 1587 | Senso | ours | - | missing | | |
| 722 | Camer | rival (adapted TurboVLA) | 1 / 104 / 329 | 1 / 95 / 295 | False | False |
| 722 | Camer | ours | 1 / 93 / 95 | 1 / 93 / 95 | False | False |
| 2282 | Light | rival (adapted TurboVLA) | 1 / 114 / 364 | 1 / 111 / 361 | False | False |
| 2282 | Light | ours | 1 / 110 / 112 | 1 / 109 / 111 | False | False |
| 367 | Robot | rival (adapted TurboVLA) | 1 / 92 / 292 | 1 / 87 / 287 | False | False |
| 367 | Robot | ours | 1 / 84 / 86 | 1 / 84 / 86 | False | True |
- same-pose runs with the whole trace equal to p3's replay: 0 of 16; outcome, actions, ticks and lift tick equal: 3 of 16

## Part 5 — drawing only the pictures a decision reads (6 cells, both policies, recorded delays)
| cell | policy | draw: ok / acts / ticks | nodraw: ok / acts / ticks | hash equal | draw trace = p3 replay | loop s draw | loop s nodraw | saved s | ticks not drawn | render s in draw run (hooked) |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 15 | ours | missing | | | | | | | | |
| 919 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 919 | ours | missing | | | | | | | | |
| 1072 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 1072 | ours | missing | | | | | | | | |
| 2103 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 2103 | ours | missing | | | | | | | | |
| 1587 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 1587 | ours | missing | | | | | | | | |
| 722 | rival (adapted TurboVLA) | missing | | | | | | | | |
| 722 | ours | missing | | | | | | | | |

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