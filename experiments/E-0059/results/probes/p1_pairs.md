# paired outcomes (step 3), 210 cells = E-0029 panel (task variant, init 0, seed 5000)

Records: teacher = pi0.5 in simulation, zero delay (rt/g360, remote policy); ours = t2_ours_para_t on the board (E-0029 g379, 187/210); BCall = retained g339 board run (172/210) and its simulation (rt/g338). Delay/simulator differ: board vs simulation; the teacher has no board delay.
Totals: teacher 193 ours(board) 187 BCall(board) 172 BCall(sim) 174 

## Teacher (pi0.5 sim) vs ours (board): both / teacher only / ours only / neither
| group | n | both | teacher only | ours only | neither |
|---|---|---|---|---|---|
| Backg | 30 | 24 | 6 | 0 | 0 |
| Camer | 30 | 22 | 2 | 5 | 1 |
| Langu | 30 | 28 | 1 | 1 | 0 |
| Light | 30 | 30 | 0 | 0 | 0 |
| Objec | 31 | 29 | 1 | 0 | 1 |
| Robot | 30 | 20 | 5 | 1 | 4 |
| Senso | 29 | 23 | 2 | 4 | 0 |
| all | 210 | 176 | 17 | 11 | 6 |

 by base task
| base task | n | both | teacher only | ours only | neither |
|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 16 | 15 | 0 | 1 | 0 |
| from_table_center | 19 | 19 | 0 | 0 | 0 |
| in_the_top_drawer_of_the_wooden_cabinet | 22 | 14 | 6 | 1 | 1 |
| next_to_the_cookie_box | 21 | 18 | 0 | 2 | 1 |
| next_to_the_plate | 17 | 14 | 1 | 0 | 2 |
| next_to_the_ramekin | 30 | 24 | 3 | 3 | 0 |
| on_the_cookie_box | 27 | 24 | 2 | 1 | 0 |
| on_the_ramekin | 18 | 13 | 3 | 1 | 1 |
| on_the_stove | 25 | 24 | 0 | 1 | 0 |
| on_the_wooden_cabinet | 15 | 11 | 2 | 1 | 1 |

## ours vs BCall (board): both / ours only / BCall only / neither (E-0029: 20 new-only, 5 BCall-only)
(167, 20, 5, 18)

## teacher vs BCall (board)
(163, 30, 9, 8)

## failure stage of ours (board) split by whether teacher solved the cell
{('fail_after_lift', 'teacher ok'): 13, ('fail_no_lift', 'teacher ok'): 4, ('fail_no_lift', 'teacher fails'): 4, ('fail_after_lift', 'teacher fails'): 2}

failure stage of teacher (sim): {'fail_after_lift': 10, 'fail_no_lift': 7} ; ours (board): {'fail_after_lift': 15, 'fail_no_lift': 8}

## ours failures by family and stage (no lift / after lift) and teacher status
| family | ours fails | no lift | after lift | teacher also fails | teacher solves |
|---|---|---|---|---|---|
| Backg | 6 | 3 | 3 | 0 | 6 |
| Camer | 3 | 0 | 3 | 1 | 2 |
| Langu | 1 | 0 | 1 | 0 | 1 |
| Light | 0 | 0 | 0 | 0 | 0 |
| Objec | 2 | 1 | 1 | 1 | 1 |
| Robot | 9 | 3 | 6 | 4 | 5 |
| Senso | 2 | 1 | 1 | 0 | 2 |

Cells: ours fails 23 (bound 10.95 pts); of them teacher solves 17 (8.10 pts, "recoverable if the student matched the teacher on cells it misses"); ours-only cells (teacher fails, ours ok): 11

## BCall: sim vs board per cell (delay and simulator differ)
(159, 15, 13, 23) (both, sim only, board only, neither)

## Same head run twice (E-0029 g378 vs g379, Language 30 cells, same cell, same seed 5000, board): both ok / flips: 29 / 0 of 30
BCall sim seed head 13001 vs the original BCall sim head (retrained head, same 210 cells): flips 24 of 210 ; successes 170 vs 174
BCall sim seed head 13002 vs the original BCall sim head (retrained head, same 210 cells): flips 25 of 210 ; successes 173 vs 174

## E-0049 (board, fresh inits on the same variants): within-arm flips between pair 1 and 2 (same scene, different client/reset seed), and vs init 0
 arm hef: scenes 210; success r1 181, r2 176; pair-flip 31 (0.148)
 arm float: scenes 210; success r1 176, r2 179; pair-flip 27 (0.129)
 hef vs ours-g379 at init 0 on the same task: disagreement r1 24/210, r2 27/210 (different head arm/delay path: E-0049 arm hef; inits fresh)
 float-arm r1 vs ours-g379 init 0: 27/210; hef vs float same scene r1: 19/210
