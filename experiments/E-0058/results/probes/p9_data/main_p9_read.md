## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **17** | 6/12 / 11/12 | 2 / 6 / 6 / 3 | 1.58 | 15.4 | 20 -> 3 | 0 | 4 | 2.35 (1.65-3.35) | 0.99 | 0 |
| TVrel | **7** | 0/12 / 7/12 | 0 / 3 / 3 / 1 | 0.36 | 60.0 | 9 -> 2 | 0 | 15 | 7.85 (5.35-9.4) | 1.82 | 0 |
| TVbc | **7** | 0/12 / 7/12 | 2 / 3 / 2 / 0 | 0.36 | 60.0 | 9 -> 2 | 0 | 15 | 7.2 (5.5-8.8) | 1.29 | 0 |
| OPENPI | **18** | 7/12 / 11/12 | 3 / 6 / 6 / 3 | 1.82 | 15.4 | 21 -> 3 | 0 | 3 | 2.6 (1.7-4.9) | 1.13 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes +10 (ours-only 10, rival-only 0), SE 2.42, p = 0.002; cpm 1.58 vs 0.36, difference +1.22 [+0.57, +2.38]
- OURS - TVbc: successes +10 (ours-only 11, rival-only 1), SE 2.80, p = 0.006; cpm 1.58 vs 0.36, difference +1.22 [+0.49, +2.43]
- OURS - OPENPI: successes -1 (ours-only 1, rival-only 2), SE 1.72, p = 1.000; cpm 1.58 vs 1.82, difference -0.24 [-1.19, +0.56]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): MET -> Pi**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 2 s, task 2: OURS 0, TVrel 0, TVbc 0, OPENPI 1
- wait 2 s, task 6: OURS 3, TVrel 0, TVbc 0, OPENPI 3
- wait 2 s, task 8: OURS 3, TVrel 0, TVbc 0, OPENPI 3
- wait 2 s, task 9: OURS 0, TVrel 0, TVbc 0, OPENPI 0
- wait 8 s, task 2: OURS 2, TVrel 0, TVbc 2, OPENPI 2
- wait 8 s, task 6: OURS 3, TVrel 3, TVbc 3, OPENPI 3
- wait 8 s, task 8: OURS 3, TVrel 3, TVbc 2, OPENPI 3
- wait 8 s, task 9: OURS 3, TVrel 1, TVbc 0, OPENPI 3

### Failure kinds per arm (pass)
- OURS: {'released in time, then lost (table)': 2, 'released in time, then lost (hand)': 1, 'plate left, bowl never released on plate': 4}
- TVrel: {'plate left, bowl never released on plate': 15, 'released in time, then lost (table)': 2}
- TVbc: {'plate left, bowl never released on plate': 15, 'released in time, then lost (table)': 1, 'released in time, then lost (hand)': 1}
- OPENPI: {'released in time, then lost (table)': 2, 'plate left, bowl never released on plate': 3, 'released in time, then lost (hand)': 1}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 2.0 s, angle -15.0): OURS released in time, then lost (table) (3.25; 0.8); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI released in time, then lost (table) (3.45; 0.6)
- task 2 init 3 (wait 8.0 s, angle -15.0): OURS OK (2.25; 7.8); TVrel released in time, then lost (table) (9.4; 0.65); TVbc OK (7.5; 2.55); OPENPI OK (2.7; 7.35)
- task 2 init 7 (wait 2.0 s, angle 15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 16 (wait 2.0 s, angle 0.0): OURS released in time, then lost (table) (2.65; 1.4); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.6; 1.45)
- task 2 init 17 (wait 8.0 s, angle 15.0): OURS OK (2.5; 7.55); TVrel released in time, then lost (table) (7.85; 2.2); TVbc released in time, then lost (table) (8.8; 1.25); OPENPI released in time, then lost (table) (3.05; 7.0)
- task 2 init 19 (wait 8.0 s, angle 15.0): OURS released in time, then lost (hand) (2.35; 7.7); TVrel plate left, bowl never released on plate (None; None); TVbc OK (7.6; 2.45); OPENPI OK (3.55; 6.5)
- task 6 init 2 (wait 2.0 s, angle -30.0): OURS OK (2.05; 2.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 1.95)
- task 6 init 3 (wait 8.0 s, angle -30.0): OURS OK (2.45; 7.6); TVrel OK (8.75; 1.3); TVbc OK (7.2; 2.85); OPENPI OK (4.9; 5.15)
- task 6 init 16 (wait 2.0 s, angle -15.0): OURS OK (2.7; 1.35); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.95; 2.1)
- task 6 init 17 (wait 8.0 s, angle -15.0): OURS OK (2.35; 7.7); TVrel OK (8.0; 2.05); TVbc OK (7.45; 2.6); OPENPI OK (2.1; 7.95)
- task 6 init 18 (wait 2.0 s, angle -15.0): OURS OK (2.7; 1.35); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.85; 1.2)
- task 6 init 19 (wait 8.0 s, angle 15.0): OURS OK (2.1; 7.95); TVrel OK (7.15; 2.9); TVbc OK (5.9; 4.15); OPENPI OK (2.05; 8.0)
- task 8 init 2 (wait 2.0 s, angle -45.0): OURS OK (1.95; 2.1); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.85; 2.2)
- task 8 init 3 (wait 8.0 s, angle 0.0): OURS OK (2.0; 8.05); TVrel OK (5.35; 4.7); TVbc OK (6.8; 3.25); OPENPI OK (2.0; 8.05)
- task 8 init 16 (wait 2.0 s, angle 15.0): OURS OK (2.15; 1.9); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.7; 2.35)
- task 8 init 17 (wait 8.0 s, angle 15.0): OURS OK (1.8; 8.25); TVrel OK (5.5; 4.55); TVbc OK (5.75; 4.3); OPENPI OK (1.95; 8.1)
- task 8 init 18 (wait 2.0 s, angle -45.0): OURS OK (1.65; 2.4); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.0; 2.05)
- task 8 init 19 (wait 8.0 s, angle 15.0): OURS OK (1.8; 8.25); TVrel OK (6.85; 3.2); TVbc released in time, then lost (hand) (5.5; 4.55); OPENPI OK (1.7; 8.35)
- task 9 init 2 (wait 2.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 3 (wait 8.0 s, angle -30.0): OURS OK (3.2; 6.85); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.2; 6.85)
- task 9 init 16 (wait 2.0 s, angle 0.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI released in time, then lost (hand) (3.3; 0.75)
- task 9 init 17 (wait 8.0 s, angle 0.0): OURS OK (3.05; 7.0); TVrel OK (9.0; 1.05); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.15; 6.9)
- task 9 init 18 (wait 2.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 19 (wait 8.0 s, angle -30.0): OURS OK (3.35; 6.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.6; 6.45)