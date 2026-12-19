## Success by arm and task (n = 6 per cell)
| arm | plate | task 2 | task 6 | task 8 | task 9 | total |
|---|---|---|---|---|---|---|
| FAST | pass | 1 | 1 | 3 | 5 | **10** of 24 |
| FAST | rest | 6 | 6 | 5 | 6 | **23** of 24 |
| NATQ | pass | 4 | 6 | 6 | 6 | **22** of 24 |
| SLOW | pass | 0 | 0 | 0 | 0 | **0** of 24 |
| SLOW | rest | 6 | 6 | 6 | 6 | **24** of 24 |

## Paired FAST - SLOW (successes; fast-only / slow-only; SE of the count difference; exact McNemar p)
- pass: d = 10 (fast-only 10, slow-only 0), n = 24, SE 2.42 starts, p = 0.002
- rest: d = -1 (fast-only 0, slow-only 1), n = 24, SE 0.98 starts, p = 1.000
- d(pass) - d(rest) = 11
- starts won only by FAST on the passing plate: 10; of them lost by SLOW because the plate had left (miss rule fired): 10; SLOW kinds: {'plate left, bowl never released on plate': 10}
- fixed rule: d(pass) >= 4: True; d(pass)-d(rest) >= 4: True; most fast-only wins lost by the slow arm because the plate left: True -> **reaction counts: YES**

## Per arm: release timing, offsets, holds, age, failures
| cell | success | lift->first release s (median, min-max) | first release before / after plate left | s from first release to plate leaving (median) | release offset cm (median) | releases per episode | holds after first release, steps (median) | obs age steps mean (median of means) | failures |
|---|---|---|---|---|---|---|---|---|---|
| FAST pass | 10/24 | 3.4 (2.15-5.05) | 17 / 0 (no release: 7) | 1.0 | 5.38 | 1 | 12 | 5.47 | {'plate left, bowl never released on plate': 7, 'released in time, then lost (table)': 6, 'released in time, then lost (hand)': 1} |
| FAST rest | 23/24 | 3.17 (1.9-4.7) | 0 / 0 (no release: 0) | None | 0.99 | 2.62 | 14.0 | 5.48 | {'released in time, then lost (hand)': 1} |
| NATQ pass | 22/24 | 2.48 (1.8-3.55) | 22 / 0 (no release: 2) | 1.8 | 1.81 | 1.17 | 20.0 | 5.47 | {'plate left, bowl never released on plate': 2} |
| SLOW pass | 0/24 | None (None-None) | 0 / 0 (no release: 24) | None | None | 0 | None | 27.82 | {'plate left, bowl never released on plate': 24} |
| SLOW rest | 24/24 | 11.1 (6.5-16.1) | 0 / 0 (no release: 0) | None | 1.26 | 1.38 | 49.0 | 27.81 | {} |

## By task (pass): FAST / SLOW / NATQ  success, first release before/after exit, failures
- task 2 FAST: 1/6; i10:OK(rel 3.4s, exit-rel 1.85s), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:released in time, then lost (table)(rel 3.15s, exit-rel 1.35s), i13:released in time, then lost (hand)(rel 3.75s, exit-rel 0.7s), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:released in time, then lost (table)(rel 3.55s, exit-rel 0.7s)
- task 2 SLOW: 0/6; i10:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i13:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:plate left, bowl never released on plate(rel Nones, exit-rel Nones)
- task 2 NATQ: 4/6; i10:OK(rel 2.45s, exit-rel 2.8s), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:OK(rel 2.5s, exit-rel 2.0s), i13:OK(rel 3.45s, exit-rel 1.0s), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:OK(rel 2.55s, exit-rel 1.7s)
- task 6 FAST: 1/6; i10:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:released in time, then lost (table)(rel 3.4s, exit-rel 0.75s), i13:released in time, then lost (table)(rel 3.0s, exit-rel 0.85s), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:OK(rel 3.4s, exit-rel 0.7s)
- task 6 SLOW: 0/6; i10:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i13:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:plate left, bowl never released on plate(rel Nones, exit-rel Nones)
- task 6 NATQ: 6/6; i10:OK(rel 2.75s, exit-rel 1.2s), i11:OK(rel 2.45s, exit-rel 1.15s), i12:OK(rel 2.25s, exit-rel 1.9s), i13:OK(rel 2.6s, exit-rel 1.25s), i14:OK(rel 2.35s, exit-rel 1.5s), i15:OK(rel 2.1s, exit-rel 2.0s)
- task 8 FAST: 3/6; i10:released in time, then lost (table)(rel 2.45s, exit-rel 0.9s), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i13:OK(rel 2.85s, exit-rel 0.9s), i14:OK(rel 2.7s, exit-rel 0.65s), i15:OK(rel 2.15s, exit-rel 1.45s)
- task 8 SLOW: 0/6; i10:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i13:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:plate left, bowl never released on plate(rel Nones, exit-rel Nones)
- task 8 NATQ: 6/6; i10:OK(rel 2.15s, exit-rel 1.2s), i11:OK(rel 1.8s, exit-rel 1.45s), i12:OK(rel 1.8s, exit-rel 1.5s), i13:OK(rel 1.8s, exit-rel 1.95s), i14:OK(rel 2.35s, exit-rel 1.0s), i15:OK(rel 1.9s, exit-rel 1.7s)
- task 9 FAST: 5/6; i10:released in time, then lost (table)(rel 4.35s, exit-rel 1.0s), i11:OK(rel 4.45s, exit-rel 1.5s), i12:OK(rel 4.4s, exit-rel 1.15s), i13:OK(rel 5.05s, exit-rel 1.3s), i14:OK(rel 4.3s, exit-rel 1.2s), i15:OK(rel 4.1s, exit-rel 1.45s)
- task 9 SLOW: 0/6; i10:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i11:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i12:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i13:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i14:plate left, bowl never released on plate(rel Nones, exit-rel Nones), i15:plate left, bowl never released on plate(rel Nones, exit-rel Nones)
- task 9 NATQ: 6/6; i10:OK(rel 3.4s, exit-rel 1.95s), i11:OK(rel 3.3s, exit-rel 2.65s), i12:OK(rel 3.35s, exit-rel 2.2s), i13:OK(rel 3.55s, exit-rel 2.8s), i14:OK(rel 3.25s, exit-rel 2.25s), i15:OK(rel 3.05s, exit-rel 2.5s)

## Where both speeds fail (pass)
- task 2 init 11: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 2 init 12: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate
- task 2 init 13: FAST released in time, then lost (hand); SLOW plate left, bowl never released on plate
- task 2 init 14: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 2 init 15: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate
- task 6 init 10: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 6 init 11: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 6 init 12: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate
- task 6 init 13: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate
- task 6 init 14: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 8 init 10: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate
- task 8 init 11: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 8 init 12: FAST plate left, bowl never released on plate; SLOW plate left, bowl never released on plate
- task 9 init 10: FAST released in time, then lost (table); SLOW plate left, bowl never released on plate