## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **22** | 22/24 | 6 / 6 / 4 / 6 | 3.60 | 11.3 | 24 -> 2 | 0 | 0 | 2.42 (1.65-3.5) | 0.68 | 0 |
| TVrel | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| TVbc | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| OPENPI | **21** | 21/24 | 6 / 5 / 5 / 5 | 3.02 | 11.4 | 22 -> 1 | 0 | 2 | 2.7 (1.7-3.6) | 0.95 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes +22 (ours-only 22, rival-only 0), SE 1.35, p = 0.000; cpm 3.60 vs 0.00, difference +3.60 [+2.22, +5.37]
- OURS - TVbc: successes +22 (ours-only 22, rival-only 0), SE 1.35, p = 0.000; cpm 3.60 vs 0.00, difference +3.60 [+2.22, +5.37]
- OURS - OPENPI: successes +1 (ours-only 3, rival-only 2), SE 2.23, p = 1.000; cpm 3.60 vs 3.02, difference +0.58 [-1.75, +3.12]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): MET -> Pi**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 4 s, task 2: OURS 6, TVrel 0, TVbc 0, OPENPI 6
- wait 4 s, task 6: OURS 6, TVrel 0, TVbc 0, OPENPI 5
- wait 4 s, task 8: OURS 4, TVrel 0, TVbc 0, OPENPI 5
- wait 4 s, task 9: OURS 6, TVrel 0, TVbc 0, OPENPI 5

### Failure kinds per arm (pass)
- OURS: {'released in time, then lost (hand)': 2}
- TVrel: {'plate left, bowl never released on plate': 24}
- TVbc: {'plate left, bowl never released on plate': 24}
- OPENPI: {'plate left, bowl never released on plate': 2, 'released in time, then lost (hand)': 1}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 4.0 s, angle -15.0): OURS OK (2.75; 3.3); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.7; 3.35)
- task 2 init 3 (wait 4.0 s, angle -15.0): OURS OK (2.25; 3.8); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.7; 3.35)
- task 2 init 7 (wait 4.0 s, angle 15.0): OURS OK (3.0; 3.05); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.95; 3.1)
- task 2 init 16 (wait 4.0 s, angle 0.0): OURS OK (2.55; 3.5); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.75; 3.3)
- task 2 init 17 (wait 4.0 s, angle 15.0): OURS OK (2.5; 3.55); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.05; 3.0)
- task 2 init 19 (wait 4.0 s, angle 15.0): OURS OK (2.35; 3.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.55; 2.5)
- task 6 init 2 (wait 4.0 s, angle -30.0): OURS OK (2.05; 4.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 3.95)
- task 6 init 3 (wait 4.0 s, angle -30.0): OURS OK (2.45; 3.6); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 16 (wait 4.0 s, angle -15.0): OURS OK (2.4; 3.65); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.95; 4.1)
- task 6 init 17 (wait 4.0 s, angle -15.0): OURS OK (2.35; 3.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 3.95)
- task 6 init 18 (wait 4.0 s, angle -15.0): OURS OK (2.4; 3.65); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.75; 3.3)
- task 6 init 19 (wait 4.0 s, angle 15.0): OURS OK (2.1; 3.95); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.05; 4.0)
- task 8 init 2 (wait 4.0 s, angle -45.0): OURS OK (1.95; 4.1); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI released in time, then lost (hand) (1.85; 4.2)
- task 8 init 3 (wait 4.0 s, angle 0.0): OURS OK (2.0; 4.05); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.0; 4.05)
- task 8 init 16 (wait 4.0 s, angle 15.0): OURS OK (2.5; 3.55); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.7; 4.35)
- task 8 init 17 (wait 4.0 s, angle 15.0): OURS released in time, then lost (hand) (1.8; 4.25); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.95; 4.1)
- task 8 init 18 (wait 4.0 s, angle -45.0): OURS OK (1.65; 4.4); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.0; 4.05)
- task 8 init 19 (wait 4.0 s, angle 15.0): OURS released in time, then lost (hand) (1.8; 4.25); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.7; 4.35)
- task 9 init 2 (wait 4.0 s, angle -30.0): OURS OK (3.1; 2.95); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.4; 2.65)
- task 9 init 3 (wait 4.0 s, angle -30.0): OURS OK (3.2; 2.85); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.2; 2.85)
- task 9 init 16 (wait 4.0 s, angle 0.0): OURS OK (3.15; 2.9); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.1; 2.95)
- task 9 init 17 (wait 4.0 s, angle 0.0): OURS OK (3.05; 3.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.15; 2.9)
- task 9 init 18 (wait 4.0 s, angle -15.0): OURS OK (3.5; 2.55); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 19 (wait 4.0 s, angle -30.0): OURS OK (3.35; 2.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.6; 2.45)