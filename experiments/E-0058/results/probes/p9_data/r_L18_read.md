## plate: pass
| arm | success (24) | by wait 2 s / 8 s | by task 2 / 6 / 8 / 9 | completions per minute (failure = 60 s) | median charged s | in-time release (n) -> lost after it | late release | never released | lift->first release s median (min-max) | rel. offset cm median | over 60 s successes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | **16** | 16/24 | 2 / 5 / 3 / 6 | 1.12 | 23.5 | 24 -> 8 | 0 | 0 | 2.42 (1.65-3.5) | 0.68 | 0 |
| TVrel | **20** | 20/24 | 2 / 6 / 6 / 6 | 1.41 | 30.7 | 24 -> 4 | 0 | 0 | 8.22 (5.35-10.45) | 1.71 | 0 |
| TVbc | **19** | 19/24 | 2 / 6 / 5 / 6 | 1.31 | 30.7 | 24 -> 5 | 0 | 0 | 7.5 (5.5-11.0) | 1.13 | 0 |
| OPENPI | **24** | 24/24 | 6 / 6 / 6 / 6 | 2.58 | 23.3 | 24 -> 0 | 0 | 0 | 2.73 (1.7-7.15) | 0.96 | 0 |

### Paired (OURS minus rival, 24 starts; SE of the count difference; exact McNemar p; completions per minute difference with 95% paired bootstrap of starts, 5000 draws, seed 20261201)
- OURS - TVrel: successes -4 (ours-only 2, rival-only 6), SE 2.71, p = 0.289; cpm 1.12 vs 1.41, difference -0.29 [-0.88, +0.40]
- OURS - TVbc: successes -3 (ours-only 1, rival-only 4), SE 2.15, p = 0.375; cpm 1.12 vs 1.31, difference -0.19 [-0.66, +0.33]
- OURS - OPENPI: successes -8 (ours-only 0, rival-only 8), SE 2.31, p = 0.008; cpm 1.12 vs 2.58, difference -1.46 [-1.94, -0.88]
- **fixed rule (>= 2 of 24 more successes than each TurboVLA AND more completions per minute than both): NOT MET -> replan**

### By wait (2 s / 8 s) and task: successes (n = 3 per task and wait) per arm
- wait 16 s, task 2: OURS 2, TVrel 2, TVbc 2, OPENPI 6
- wait 16 s, task 6: OURS 5, TVrel 6, TVbc 6, OPENPI 6
- wait 16 s, task 8: OURS 3, TVrel 6, TVbc 5, OPENPI 6
- wait 16 s, task 9: OURS 6, TVrel 6, TVbc 6, OPENPI 6

### Failure kinds per arm (pass)
- OURS: {'released in time, then lost (hand)': 6, 'released in time, then lost (table)': 2}
- TVrel: {'released in time, then lost (hand)': 3, 'released in time, then lost (table)': 1}
- TVbc: {'released in time, then lost (hand)': 4, 'released in time, then lost (table)': 1}
- OPENPI: {}

### Per start (pass): arm: OK/kind (lift->release s; release minus exit s)
- task 2 init 2 (wait 16.0 s, angle -15.0): OURS OK (2.75; 15.3); TVrel released in time, then lost (hand) (7.3; 10.75); TVbc OK (7.5; 10.55); OPENPI OK (2.7; 15.35)
- task 2 init 3 (wait 16.0 s, angle -15.0): OURS released in time, then lost (hand) (2.25; 15.8); TVrel OK (8.7; 9.35); TVbc OK (7.5; 10.55); OPENPI OK (2.7; 15.35)
- task 2 init 7 (wait 16.0 s, angle 15.0): OURS released in time, then lost (table) (3.0; 15.05); TVrel released in time, then lost (hand) (9.05; 9.0); TVbc released in time, then lost (hand) (7.4; 10.65); OPENPI OK (2.95; 15.1)
- task 2 init 16 (wait 16.0 s, angle 0.0): OURS released in time, then lost (hand) (2.55; 15.5); TVrel released in time, then lost (hand) (9.4; 8.65); TVbc released in time, then lost (hand) (8.7; 9.35); OPENPI OK (2.75; 15.3)
- task 2 init 17 (wait 16.0 s, angle 15.0): OURS released in time, then lost (hand) (2.5; 15.55); TVrel OK (7.85; 10.2); TVbc released in time, then lost (table) (8.8; 9.25); OPENPI OK (3.05; 15.0)
- task 2 init 19 (wait 16.0 s, angle 15.0): OURS OK (2.35; 15.7); TVrel released in time, then lost (table) (10.05; 8.0); TVbc released in time, then lost (hand) (7.6; 10.45); OPENPI OK (3.55; 14.5)
- task 6 init 2 (wait 16.0 s, angle -30.0): OURS OK (2.05; 16.0); TVrel OK (7.3; 10.75); TVbc OK (7.4; 10.65); OPENPI OK (2.1; 15.95)
- task 6 init 3 (wait 16.0 s, angle -30.0): OURS OK (2.45; 15.6); TVrel OK (8.45; 9.6); TVbc OK (7.2; 10.85); OPENPI OK (4.9; 13.15)
- task 6 init 16 (wait 16.0 s, angle -15.0): OURS OK (2.4; 15.65); TVrel OK (7.45; 10.6); TVbc OK (7.35; 10.7); OPENPI OK (1.95; 16.1)
- task 6 init 17 (wait 16.0 s, angle -15.0): OURS OK (2.35; 15.7); TVrel OK (8.0; 10.05); TVbc OK (7.45; 10.6); OPENPI OK (2.1; 15.95)
- task 6 init 18 (wait 16.0 s, angle -15.0): OURS released in time, then lost (hand) (2.4; 15.65); TVrel OK (8.45; 9.6); TVbc OK (8.9; 9.15); OPENPI OK (2.75; 15.3)
- task 6 init 19 (wait 16.0 s, angle 15.0): OURS OK (2.1; 15.95); TVrel OK (7.15; 10.9); TVbc OK (5.9; 12.15); OPENPI OK (2.05; 16.0)
- task 8 init 2 (wait 16.0 s, angle -45.0): OURS released in time, then lost (table) (1.95; 16.1); TVrel OK (5.65; 12.4); TVbc released in time, then lost (hand) (8.85; 9.2); OPENPI OK (1.85; 16.2)
- task 8 init 3 (wait 16.0 s, angle 0.0): OURS released in time, then lost (hand) (2.0; 16.05); TVrel OK (5.35; 12.7); TVbc OK (6.8; 11.25); OPENPI OK (2.0; 16.05)
- task 8 init 16 (wait 16.0 s, angle 15.0): OURS released in time, then lost (hand) (2.5; 15.55); TVrel OK (5.6; 12.45); TVbc OK (5.5; 12.55); OPENPI OK (1.7; 16.35)
- task 8 init 17 (wait 16.0 s, angle 15.0): OURS OK (1.8; 16.25); TVrel OK (5.5; 12.55); TVbc OK (5.75; 12.3); OPENPI OK (1.95; 16.1)
- task 8 init 18 (wait 16.0 s, angle -45.0): OURS OK (1.65; 16.4); TVrel OK (6.95; 11.1); TVbc OK (5.75; 12.3); OPENPI OK (2.0; 16.05)
- task 8 init 19 (wait 16.0 s, angle 15.0): OURS OK (1.8; 16.25); TVrel OK (6.85; 11.2); TVbc OK (5.5; 12.55); OPENPI OK (1.7; 16.35)
- task 9 init 2 (wait 16.0 s, angle -30.0): OURS OK (3.1; 14.95); TVrel OK (10.45; 7.6); TVbc OK (10.25; 7.8); OPENPI OK (3.4; 14.65)
- task 9 init 3 (wait 16.0 s, angle -30.0): OURS OK (3.2; 14.85); TVrel OK (10.3; 7.75); TVbc OK (10.35; 7.7); OPENPI OK (3.2; 14.85)
- task 9 init 16 (wait 16.0 s, angle 0.0): OURS OK (3.15; 14.9); TVrel OK (10.4; 7.65); TVbc OK (10.4; 7.65); OPENPI OK (3.1; 14.95)
- task 9 init 17 (wait 16.0 s, angle 0.0): OURS OK (3.05; 15.0); TVrel OK (8.95; 9.1); TVbc OK (10.0; 8.05); OPENPI OK (3.15; 14.9)
- task 9 init 18 (wait 16.0 s, angle -15.0): OURS OK (3.5; 14.55); TVrel OK (10.25; 7.8); TVbc OK (11.0; 7.05); OPENPI OK (7.15; 10.9)
- task 9 init 19 (wait 16.0 s, angle -30.0): OURS OK (3.35; 14.7); TVrel OK (9.8; 8.25); TVbc OK (10.5; 7.55); OPENPI OK (3.6; 14.45)