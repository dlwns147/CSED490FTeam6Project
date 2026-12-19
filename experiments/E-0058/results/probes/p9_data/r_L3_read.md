## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **5** | 5/24 | 0 / 0 / 5 / 0 | 0.25 | 60.0 | 6 -> 1 | 0 | 18 | 2.3 (1.65-2.95) | 4.45 | 0 |
| TVrel | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| TVbc | **0** | 0/24 | 0 / 0 / 0 / 0 | 0.00 | 60.0 | 0 -> 0 | 0 | 24 | None (None-None) | None | 0 |
| OPENPI | **2** | 2/24 | 0 / 0 / 2 / 0 | 0.09 | 60.0 | 2 -> 0 | 0 | 22 | 2.12 (2.1-2.15) | 4.96 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes +5 (ours-only 5, rival-only 0), SE 1.99, p = 0.062; cpm 0.25 vs 0.00, difference +0.25 [+0.04, +0.55]
- OURS - TVbc: successes +5 (ours-only 5, rival-only 0), SE 1.99, p = 0.062; cpm 0.25 vs 0.00, difference +0.25 [+0.04, +0.55]
- OURS - OPENPI: successes +3 (ours-only 3, rival-only 0), SE 1.62, p = 0.250; cpm 0.25 vs 0.09, difference +0.16 [+0.00, +0.42]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): MET -> Pi**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 1 s, task 2: OURS 0, TVrel 0, TVbc 0, OPENPI 0
- wait 1 s, task 6: OURS 0, TVrel 0, TVbc 0, OPENPI 0
- wait 1 s, task 8: OURS 5, TVrel 0, TVbc 0, OPENPI 2
- wait 1 s, task 9: OURS 0, TVrel 0, TVbc 0, OPENPI 0

### Failure kinds per arm (pass)
- OURS: {'plate left, bowl never released on plate': 18, 'released in time, then lost (hand)': 1}
- TVrel: {'plate left, bowl never released on plate': 24}
- TVbc: {'plate left, bowl never released on plate': 24}
- OPENPI: {'plate left, bowl never released on plate': 22}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 3 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 7 (wait 1.0 s, angle 15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 16 (wait 1.0 s, angle 0.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 17 (wait 1.0 s, angle 15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 2 init 19 (wait 1.0 s, angle 15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 2 (wait 1.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 3 (wait 1.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 16 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 17 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 18 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 6 init 19 (wait 1.0 s, angle 15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 8 init 2 (wait 1.0 s, angle -45.0): OURS released in time, then lost (hand) (2.95; 0.1); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 8 init 3 (wait 1.0 s, angle 0.0): OURS OK (2.3; 0.75); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 8 init 16 (wait 1.0 s, angle 15.0): OURS OK (2.3; 0.75); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 8 init 17 (wait 1.0 s, angle 15.0): OURS OK (2.35; 0.7); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.15; 0.9)
- task 8 init 18 (wait 1.0 s, angle -45.0): OURS OK (1.65; 1.4); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 8 init 19 (wait 1.0 s, angle 15.0): OURS OK (2.0; 1.05); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI OK (2.1; 0.95)
- task 9 init 2 (wait 1.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 3 (wait 1.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 16 (wait 1.0 s, angle 0.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 17 (wait 1.0 s, angle 0.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 18 (wait 1.0 s, angle -15.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)
- task 9 init 19 (wait 1.0 s, angle -30.0): OURS plate left, bowl never released on plate (None; None); TVrel plate left, bowl never released on plate (None; None); TVbc plate left, bowl never released on plate (None; None); OPENPI plate left, bowl never released on plate (None; None)