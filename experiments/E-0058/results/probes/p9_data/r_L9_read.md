## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **24** | 24/24 | 6 / 6 / 6 / 6 | 4.19 | 14.4 | 24 -> 0 | 0 | 0 | 2.42 (1.65-3.5) | 0.68 | 0 |
| TVrel | **11** | 11/24 | 2 / 3 / 6 / 0 | 0.65 | 60.0 | 12 -> 1 | 0 | 12 | 7.05 (5.35-8.15) | 1.74 | 0 |
| TVbc | **11** | 11/24 | 2 / 4 / 5 / 0 | 0.65 | 60.0 | 13 -> 2 | 0 | 11 | 7.9 (5.5-8.45) | 1.84 | 0 |
| OPENPI | **22** | 22/24 | 5 / 6 / 5 / 6 | 3.05 | 14.4 | 24 -> 2 | 0 | 0 | 2.73 (1.7-7.2) | 0.96 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes +13 (ours-only 13, rival-only 0), SE 2.44, p = 0.000; cpm 4.19 vs 0.65, difference +3.55 [+3.04, +3.90]
- OURS - TVbc: successes +13 (ours-only 13, rival-only 0), SE 2.44, p = 0.000; cpm 4.19 vs 0.65, difference +3.54 [+3.01, +3.90]
- OURS - OPENPI: successes +2 (ours-only 2, rival-only 0), SE 1.35, p = 0.500; cpm 4.19 vs 3.05, difference +1.15 [-0.04, +2.21]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): MET -> Pi**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 7 s, task 2: OURS 6, TVrel 2, TVbc 2, OPENPI 5
- wait 7 s, task 6: OURS 6, TVrel 3, TVbc 4, OPENPI 6
- wait 7 s, task 8: OURS 6, TVrel 6, TVbc 5, OPENPI 5
- wait 7 s, task 9: OURS 6, TVrel 0, TVbc 0, OPENPI 6

### Failure kinds per arm (pass)
- OURS: {}
- TVrel: {'plate left, bowl never released on plate': 12, 'released in time, then lost (table)': 1}
- TVbc: {'plate left, bowl never released on plate': 11, 'released in time, then lost (table)': 2}
- OPENPI: {'released in time, then lost (hand)': 2}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 7.0 s, angle -15.0): OURS OK (2.75; 6.3); TVrel OK (7.3; 1.75); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.7; 6.35)
- task 2 init 3 (wait 7.0 s, angle -15.0): OURS OK (2.25; 6.8); TVrel plate left, bowl never released on plate (None; None); TVbc released in time, then lost (table) (8.05; 1.0); OPENPI released in time, then lost (hand) (2.7; 6.35)
- task 2 init 7 (wait 7.0 s, angle 15.0): OURS OK (3.0; 6.05); TVrel plate left, bowl never released on plate (None; None); TVbc OK (7.9; 1.15); OPENPI OK (2.95; 6.1)
- task 2 init 16 (wait 7.0 s, angle 0.0): OURS OK (2.55; 6.5); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.75; 6.3)
- task 2 init 17 (wait 7.0 s, angle 15.0): OURS OK (2.5; 6.55); TVrel OK (8.15; 0.9); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.05; 6.0)
- task 2 init 19 (wait 7.0 s, angle 15.0): OURS OK (2.35; 6.7); TVrel plate left, bowl never released on plate (None; None); TVbc OK (7.95; 1.1); OPENPI OK (3.55; 5.5)
- task 6 init 2 (wait 7.0 s, angle -30.0): OURS OK (2.05; 7.0); TVrel OK (7.35; 1.7); TVbc OK (8.0; 1.05); OPENPI OK (2.1; 6.95)
- task 6 init 3 (wait 7.0 s, angle -30.0): OURS OK (2.45; 6.6); TVrel plate left, bowl never released on plate (None; None); TVbc released in time, then lost (table) (8.45; 0.6); OPENPI OK (4.9; 4.15)
- task 6 init 16 (wait 7.0 s, angle -15.0): OURS OK (2.4; 6.65); TVrel OK (7.5; 1.55); TVbc OK (8.2; 0.85); OPENPI OK (1.95; 7.1)
- task 6 init 17 (wait 7.0 s, angle -15.0): OURS OK (2.35; 6.7); TVrel released in time, then lost (table) (8.0; 1.05); TVbc OK (8.1; 0.95); OPENPI OK (2.1; 6.95)
- task 6 init 18 (wait 7.0 s, angle -15.0): OURS OK (2.4; 6.65); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.75; 6.3)
- task 6 init 19 (wait 7.0 s, angle 15.0): OURS OK (2.1; 6.95); TVrel OK (7.15; 1.9); TVbc OK (5.9; 3.15); OPENPI OK (2.05; 7.0)
- task 8 init 2 (wait 7.0 s, angle -45.0): OURS OK (1.95; 7.1); TVrel OK (5.65; 3.4); TVbc plate left, bowl never released on plate (None; None); OPENPI released in time, then lost (hand) (1.85; 7.2)
- task 8 init 3 (wait 7.0 s, angle 0.0): OURS OK (2.0; 7.05); TVrel OK (5.35; 3.7); TVbc OK (6.8; 2.25); OPENPI OK (2.0; 7.05)
- task 8 init 16 (wait 7.0 s, angle 15.0): OURS OK (2.5; 6.55); TVrel OK (5.6; 3.45); TVbc OK (5.5; 3.55); OPENPI OK (1.7; 7.35)
- task 8 init 17 (wait 7.0 s, angle 15.0): OURS OK (1.8; 7.25); TVrel OK (5.5; 3.55); TVbc OK (5.75; 3.3); OPENPI OK (1.95; 7.1)
- task 8 init 18 (wait 7.0 s, angle -45.0): OURS OK (1.65; 7.4); TVrel OK (6.95; 2.1); TVbc OK (5.75; 3.3); OPENPI OK (2.0; 7.05)
- task 8 init 19 (wait 7.0 s, angle 15.0): OURS OK (1.8; 7.25); TVrel OK (6.85; 2.2); TVbc OK (5.5; 3.55); OPENPI OK (1.7; 7.35)
- task 9 init 2 (wait 7.0 s, angle -30.0): OURS OK (3.1; 5.95); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.4; 5.65)
- task 9 init 3 (wait 7.0 s, angle -30.0): OURS OK (3.2; 5.85); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.2; 5.85)
- task 9 init 16 (wait 7.0 s, angle 0.0): OURS OK (3.15; 5.9); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.1; 5.95)
- task 9 init 17 (wait 7.0 s, angle 0.0): OURS OK (3.05; 6.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.15; 5.9)
- task 9 init 18 (wait 7.0 s, angle -15.0): OURS OK (3.5; 5.55); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (7.2; 1.85)
- task 9 init 19 (wait 7.0 s, angle -30.0): OURS OK (3.35; 5.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.6; 5.45)