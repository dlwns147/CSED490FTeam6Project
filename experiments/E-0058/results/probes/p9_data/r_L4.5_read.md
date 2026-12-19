## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **23** | 23/24 | 6 / 6 / 6 / 5 | 4.86 | 9.8 | 24 -> 1 | 0 | 0 | 2.42 (1.65-3.65) | 1.09 | 0 |
| TVrel | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| TVbc | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| OPENPI | **21** | 21/24 | 6 / 5 / 5 / 5 | 3.27 | 9.9 | 22 -> 1 | 0 | 2 | 2.73 (1.7-4.15) | 1.19 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes +23 (ours-only 23, rival-only 0), SE 0.98, p = 0.000; cpm 4.86 vs 0.00, difference +4.86 [+3.27, +6.21]
- OURS - TVbc: successes +23 (ours-only 23, rival-only 0), SE 0.98, p = 0.000; cpm 4.86 vs 0.00, difference +4.86 [+3.27, +6.21]
- OURS - OPENPI: successes +2 (ours-only 2, rival-only 0), SE 1.35, p = 0.500; cpm 4.86 vs 3.27, difference +1.58 [+0.00, +3.43]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): MET -> Pi**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 2 s, task 2: OURS 6, TVrel 0, TVbc 0, OPENPI 6
- wait 2 s, task 6: OURS 6, TVrel 0, TVbc 0, OPENPI 5
- wait 2 s, task 8: OURS 6, TVrel 0, TVbc 0, OPENPI 5
- wait 2 s, task 9: OURS 5, TVrel 0, TVbc 0, OPENPI 5

### Failure kinds per arm (pass)
- OURS: {'released in time, then lost (hand)': 1}
- TVrel: {'plate left, bowl never released on plate': 24}
- TVbc: {'plate left, bowl never released on plate': 24}
- OPENPI: {'plate left, bowl never released on plate': 2, 'released in time, then lost (hand)': 1}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 2.5 s, angle -15.0): OURS OK (2.75; 1.8); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.5; 1.05)
- task 2 init 3 (wait 2.5 s, angle -15.0): OURS OK (2.25; 2.3); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.7; 1.85)
- task 2 init 7 (wait 2.5 s, angle 15.0): OURS OK (3.65; 0.9); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.8; 1.75)
- task 2 init 16 (wait 2.5 s, angle 0.0): OURS OK (2.55; 2.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.75; 1.8)
- task 2 init 17 (wait 2.5 s, angle 15.0): OURS OK (2.5; 2.05); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.55; 1.0)
- task 2 init 19 (wait 2.5 s, angle 15.0): OURS OK (2.35; 2.2); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (4.15; 0.4)
- task 6 init 2 (wait 2.5 s, angle -30.0): OURS OK (2.05; 2.5); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 2.45)
- task 6 init 3 (wait 2.5 s, angle -30.0): OURS OK (2.45; 2.1); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 16 (wait 2.5 s, angle -15.0): OURS OK (2.4; 2.15); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.95; 2.6)
- task 6 init 17 (wait 2.5 s, angle -15.0): OURS OK (2.35; 2.2); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 2.45)
- task 6 init 18 (wait 2.5 s, angle -15.0): OURS OK (2.4; 2.15); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.1; 1.45)
- task 6 init 19 (wait 2.5 s, angle 15.0): OURS OK (2.1; 2.45); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.05; 2.5)
- task 8 init 2 (wait 2.5 s, angle -45.0): OURS OK (1.95; 2.6); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.85; 2.7)
- task 8 init 3 (wait 2.5 s, angle 0.0): OURS OK (2.0; 2.55); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.0; 2.55)
- task 8 init 16 (wait 2.5 s, angle 15.0): OURS OK (2.5; 2.05); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI released in time, then lost (hand) (1.7; 2.85)
- task 8 init 17 (wait 2.5 s, angle 15.0): OURS OK (1.8; 2.75); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.95; 2.6)
- task 8 init 18 (wait 2.5 s, angle -45.0): OURS OK (1.65; 2.9); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.0; 2.55)
- task 8 init 19 (wait 2.5 s, angle 15.0): OURS OK (1.85; 2.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (1.7; 2.85)
- task 9 init 2 (wait 2.5 s, angle -30.0): OURS OK (3.3; 1.25); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.7; 0.85)
- task 9 init 3 (wait 2.5 s, angle -30.0): OURS OK (3.35; 1.2); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.65; 0.9)
- task 9 init 16 (wait 2.5 s, angle 0.0): OURS OK (3.4; 1.15); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.45; 1.1)
- task 9 init 17 (wait 2.5 s, angle 0.0): OURS OK (3.25; 1.3); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.55; 1.0)
- task 9 init 18 (wait 2.5 s, angle -15.0): OURS released in time, then lost (hand) (3.55; 1.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 19 (wait 2.5 s, angle -30.0): OURS OK (3.55; 1.0); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (3.6; 0.95)