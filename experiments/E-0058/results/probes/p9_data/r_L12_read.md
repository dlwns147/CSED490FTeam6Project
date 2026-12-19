## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **17** | 17/24 | 0 / 6 / 5 / 6 | 1.42 | 17.5 | 24 -> 7 | 0 | 0 | 2.42 (1.65-3.5) | 0.68 | 0 |
| TVrel | **24** | 24/24 | 6 / 6 / 6 / 6 | 2.49 | 23.9 | 24 -> 0 | 0 | 0 | 8.22 (5.35-11.3) | 1.61 | 0 |
| TVbc | **22** | 22/24 | 6 / 6 / 6 / 4 | 2.06 | 23.6 | 24 -> 2 | 0 | 0 | 7.5 (5.5-11.35) | 1.18 | 0 |
| OPENPI | **23** | 23/24 | 6 / 5 / 6 / 6 | 3.02 | 17.3 | 24 -> 1 | 0 | 0 | 2.73 (1.7-7.15) | 0.96 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes -7 (ours-only 0, rival-only 7), SE 2.23, p = 0.016; cpm 1.42 vs 2.49, difference -1.06 [-1.71, -0.13]
- OURS - TVbc: successes -5 (ours-only 2, rival-only 7), SE 2.82, p = 0.180; cpm 1.42 vs 2.06, difference -0.63 [-1.56, +0.53]
- OURS - OPENPI: successes -6 (ours-only 1, rival-only 7), SE 2.55, p = 0.070; cpm 1.42 vs 3.02, difference -1.60 [-2.60, -0.32]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): NOT MET -> replan**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 10 s, task 2: OURS 0, TVrel 6, TVbc 6, OPENPI 6
- wait 10 s, task 6: OURS 6, TVrel 6, TVbc 6, OPENPI 5
- wait 10 s, task 8: OURS 5, TVrel 6, TVbc 6, OPENPI 6
- wait 10 s, task 9: OURS 6, TVrel 6, TVbc 4, OPENPI 6

### Failure kinds per arm (pass)
- OURS: {'released in time, then lost (hand)': 7}
- TVrel: {}
- TVbc: {'released in time, then lost (table)': 2}
- OPENPI: {'released in time, then lost (hand)': 1}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 10.0 s, angle -15.0): OURS released in time, then lost (hand) (2.75; 9.3); TVrel OK (7.3; 4.75); TVbc OK (7.5; 4.55); OPENPI OK (2.7; 9.35)
- task 2 init 3 (wait 10.0 s, angle -15.0): OURS released in time, then lost (hand) (2.25; 9.8); TVrel OK (8.7; 3.35); TVbc OK (7.5; 4.55); OPENPI OK (2.7; 9.35)
- task 2 init 7 (wait 10.0 s, angle 15.0): OURS released in time, then lost (hand) (3.0; 9.05); TVrel OK (9.05; 3.0); TVbc OK (7.4; 4.65); OPENPI OK (2.95; 9.1)
- task 2 init 16 (wait 10.0 s, angle 0.0): OURS released in time, then lost (hand) (2.55; 9.5); TVrel OK (9.4; 2.65); TVbc OK (8.7; 3.35); OPENPI OK (2.75; 9.3)
- task 2 init 17 (wait 10.0 s, angle 15.0): OURS released in time, then lost (hand) (2.5; 9.55); TVrel OK (7.85; 4.2); TVbc OK (8.8; 3.25); OPENPI OK (3.05; 9.0)
- task 2 init 19 (wait 10.0 s, angle 15.0): OURS released in time, then lost (hand) (2.35; 9.7); TVrel OK (10.05; 2.0); TVbc OK (7.6; 4.45); OPENPI OK (3.55; 8.5)
- task 6 init 2 (wait 10.0 s, angle -30.0): OURS OK (2.05; 10.0); TVrel OK (7.3; 4.75); TVbc OK (7.4; 4.65); OPENPI OK (2.1; 9.95)
- task 6 init 3 (wait 10.0 s, angle -30.0): OURS OK (2.45; 9.6); TVrel OK (8.45; 3.6); TVbc OK (7.2; 4.85); OPENPI OK (4.9; 7.15)
- task 6 init 16 (wait 10.0 s, angle -15.0): OURS OK (2.4; 9.65); TVrel OK (7.45; 4.6); TVbc OK (7.35; 4.7); OPENPI OK (1.95; 10.1)
- task 6 init 17 (wait 10.0 s, angle -15.0): OURS OK (2.35; 9.7); TVrel OK (8.0; 4.05); TVbc OK (7.45; 4.6); OPENPI OK (2.1; 9.95)
- task 6 init 18 (wait 10.0 s, angle -15.0): OURS OK (2.4; 9.65); TVrel OK (8.45; 3.6); TVbc OK (8.9; 3.15); OPENPI OK (2.75; 9.3)
- task 6 init 19 (wait 10.0 s, angle 15.0): OURS OK (2.1; 9.95); TVrel OK (7.15; 4.9); TVbc OK (5.9; 6.15); OPENPI released in time, then lost (hand) (2.05; 10.0)
- task 8 init 2 (wait 10.0 s, angle -45.0): OURS released in time, then lost (hand) (1.95; 10.1); TVrel OK (5.65; 6.4); TVbc OK (8.85; 3.2); OPENPI OK (1.85; 10.2)
- task 8 init 3 (wait 10.0 s, angle 0.0): OURS OK (2.0; 10.05); TVrel OK (5.35; 6.7); TVbc OK (6.8; 5.25); OPENPI OK (2.0; 10.05)
- task 8 init 16 (wait 10.0 s, angle 15.0): OURS OK (2.5; 9.55); TVrel OK (5.6; 6.45); TVbc OK (5.5; 6.55); OPENPI OK (1.7; 10.35)
- task 8 init 17 (wait 10.0 s, angle 15.0): OURS OK (1.8; 10.25); TVrel OK (5.5; 6.55); TVbc OK (5.75; 6.3); OPENPI OK (1.95; 10.1)
- task 8 init 18 (wait 10.0 s, angle -45.0): OURS OK (1.65; 10.4); TVrel OK (6.95; 5.1); TVbc OK (5.75; 6.3); OPENPI OK (2.0; 10.05)
- task 8 init 19 (wait 10.0 s, angle 15.0): OURS OK (1.8; 10.25); TVrel OK (6.85; 5.2); TVbc OK (5.5; 6.55); OPENPI OK (1.7; 10.35)
- task 9 init 2 (wait 10.0 s, angle -30.0): OURS OK (3.1; 8.95); TVrel OK (11.3; 0.75); TVbc OK (10.35; 1.7); OPENPI OK (3.4; 8.65)
- task 9 init 3 (wait 10.0 s, angle -30.0): OURS OK (3.2; 8.85); TVrel OK (10.5; 1.55); TVbc OK (10.55; 1.5); OPENPI OK (3.2; 8.85)
- task 9 init 16 (wait 10.0 s, angle 0.0): OURS OK (3.15; 8.9); TVrel OK (10.45; 1.6); TVbc released in time, then lost (table) (11.35; 0.7); OPENPI OK (3.1; 8.95)
- task 9 init 17 (wait 10.0 s, angle 0.0): OURS OK (3.05; 9.0); TVrel OK (8.95; 3.1); TVbc OK (10.0; 2.05); OPENPI OK (3.15; 8.9)
- task 9 init 18 (wait 10.0 s, angle -15.0): OURS OK (3.5; 8.55); TVrel OK (10.3; 1.75); TVbc released in time, then lost (table) (11.15; 0.9); OPENPI OK (7.15; 4.9)
- task 9 init 19 (wait 10.0 s, angle -30.0): OURS OK (3.35; 8.7); TVrel OK (9.8; 2.25); TVbc OK (10.6; 1.45); OPENPI OK (3.6; 8.45)