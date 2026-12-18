audit: pass

# Audit of E-0039

Own code on the 150 raw jsons (1,500 episodes); analyze.py was not used. pp = percentage points. Intervals: 95% bootstrap of units within task, tasks equal and fixed. "Bowl shift" = bowl position along the belt minus its start. Sections 1-2 are the registered test; sections 3-4 are post hoc and exploratory.

**KILL is confirmed.** One reading needs correcting: the hands are not aimed at the start position. They follow the bowl late and only in part (section 4).

## 1. Verdict recomputed: KILL

My label agrees with the analyzer's on all 1,500 episodes (success and closing step).

| first grasps of 150 (tasks 0, 1, 2, 6, 8) | moving | speed 0 |
|---|---|---|
| OURS-fast | 97 (18 22 20 20 17) | 149 |
| OURS-pause | 114 (23 20 23 27 21) | 146 |
| TV-fast | 75 (13 13 19 26 4) | 130 |
| TV-pause | 87 (14 17 21 30 5) | 133 |
| OURS-async (reference) | 110 (21 24 22 28 15) | 150 |

| run | policy | units | A_P | M_P | A_P after dropping task 0 / 1 / 2 / 6 / 8 | status |
|---|---|---|---|---|---|---|
| primary | OURS | 150 | -13.3 [-24.0, -3.3] | -11.3 [-21.3, -1.3] | -12.5 / -16.7 / -14.2 / -10.8 / -12.5 | NOT-TIMING |
| primary | TV | 150 | -6.0 [-16.0, +4.0] | -8.0 [-16.7, +0.7] | -5.8 / -3.3 / -5.0 / -4.2 / -11.7 | NOT-TIMING |
| without affected units | OURS | 140 | -10.8 [-21.7, -0.2] | -8.6 [-18.8, +1.7] | -9.2 / -14.3 / -11.7 / -8.1 / -10.6 | NOT-TIMING |
| without affected units | TV | 143 | -6.5 [-16.8, +3.6] | -8.5 [-17.5, +0.5] | -6.4 / -2.5 / -6.3 / -4.8 / -12.4 | NOT-TIMING |
| one-finger lifts counted | OURS | 150 | -8.7 [-18.7, +1.3] | -6.7 [-16.7, +2.7] | -6.7 / -12.5 / -8.3 / -5.8 / -10.0 | NOT-TIMING |
| one-finger lifts counted | TV | 150 | -9.3 [-19.3, +0.7] | -5.3 [-14.7, +4.0] | -9.2 / -8.3 / -10.0 / -8.3 / -10.8 | NOT-TIMING |

- All upper bounds are far below the +17 pp margin, and no A_P estimate is positive, with or without any one task.
- Artefact gate: the worst decision cell has 9 of 150 events (6%, OURS-fast moving), limit 10%. Passed.
- The one-finger variant gives KILL, also without affected units. The INCONCLUSIVE clause does not apply.

## 2. Integrity: no fault found
- Each of the 10 cells has the same 150 units (30 per task, inits 20-49), seeds 19000 + 100*task + init, the same start pose and the same belt ranges.
- Within a policy the only argument that differs is `--d` (1 or 24), besides output file, GPU and server port. Every logged hold is 1 or 24; actions per decision are 8 (OURS) and 12 (TV) in both arms.
- The belt path is identical in all cells of a unit until the hand first touches or blocks the bowl. In 49 units it splits one or more steps before the first logged contact; 48 of the 51 splitting episodes show the belt's own "bowl would enter the gripper" rule at that step, the other 3 a step in which the belt did not drive the bowl (cause not traced).
- prereg.md matches prereg.lock. Lock 08:57:18, launch 08:57:19, first result 09:00:10.
- The launch-time code hash (7712843c8fee8628) equals the hash of the present code, and code/ is unchanged since the lock commit d31096e. results/raw equals the work-dir jsons byte for byte.

## 3. Why does OURS-pause grasp better than OURS-fast?
**Is it real?** Probably for this pair of arms, but weak. 39 units succeed only with the pause, 22 only without it (exact p = 0.04). With one-finger lifts counted, or without affected units, the interval includes 0.

**It is not a general benefit of pausing.** OURS-async, the deployed mode without a pause, is level with OURS-pause: -2.7 pp [-12.0, +6.7], and 0.0 [-9.3, +10.0] with one-finger lifts counted. Async minus fast is +8.7 [-0.7, +18.0].

| explanation | evidence (OURS moving, fast / pause) | reading |
|---|---|---|
| bowl nearer the start at closing | mean absolute bowl shift 3.9 / 4.2 cm; rates standardised for it 63% / 77% | no |
| better aim | RMS hand error along the belt 4.4 / 4.7 cm | no |
| belt stopped by the waiting hand | hand touching or blocking the bowl >= 5 steps before closing: 8 / 86 closures, success 3 of 8 / 68 of 86. The bowl then travels only about 0.4 cm before closing | likely contributor |
| fewer closures just as the hand reaches the bowl | closed 1-4 steps after first touch: 57 / 20 closures, success 30 of 57 / 10 of 20 | the pause arm has fewer of these weak cases |
| arm at rest | median hand speed at closing 6.3 / 2.1 cm/s | possible, not separable |
| bowl untouched at closing | success 64 of 85 (75%) / 36 of 44 (82%) | small remaining difference |

- Misses with two-finger contact but no lift: 25 fast, 11 pause. One-finger contact: 20 and 20.
- The belt stop is a property of this simulator: after a touch the bowl moves at about 1 cm/s. A real belt that keeps pushing would not give this help.
- **Not settled:** contact before closing is itself a result of the timing, so these splits are descriptive. Rest, belt stop and belt phase all change together with the hold.

## 4. What do the hands aim at?
Hand shift = hand position along the belt at closing, minus the same unit's closing position at speed 0. Slopes are within task: 0 = no tracking, 1 = full tracking.

| cell | on the last observation | 8 steps earlier, on the observation then in use | on the mean of all earlier observations | sum of weights, last 4 observations |
|---|---|---|---|---|
| OURS-fast | 0.22 [0.15, 0.29] | 0.30 [0.25, 0.35] | 0.63 [0.59, 0.68] | 0.49 [0.45, 0.54] |
| OURS-pause | 0.04 [-0.03, 0.10] | 0.14 [0.07, 0.20] | 0.61 [0.52, 0.72] | 0.48 [0.40, 0.58] |
| OURS-async | 0.28 [0.22, 0.35] | 0.28 [0.23, 0.32] | 0.66 [0.62, 0.70] | 0.50 [0.45, 0.54] |
| TV-fast | 0.11 [0.01, 0.21] | 0.21 [0.12, 0.30] | 0.44 [0.27, 0.60] | 0.29 [0.07, 0.57] |
| TV-pause | 0.02 [-0.06, 0.11] | 0.13 [0.04, 0.21] | 0.39 [0.24, 0.54] | 0.16 [-0.07, 0.35] |

Other lags, last observation in use at 4 / 16 / 24 steps before closing: OURS-fast 0.26 / 0.24 / 0.15; OURS-pause 0.07 / 0.14 / 0.13; OURS-async 0.30 / 0.17 / 0.08; TV-fast 0.19 / 0.15 / 0.09; TV-pause 0.05 / 0.23 / 0.23.

Per task (0 / 1 / 2 / 6 / 8), 30 units each, so wide intervals:

| cell | last observation | mean of earlier observations |
|---|---|---|
| OURS-fast | 0.23 / 0.11 / 0.29 / 0.13 / 0.25 | 0.47 / 0.67 / 0.78 / 0.84 / 0.69 |
| OURS-pause | -0.02 / 0.02 / 0.05 / 0.08 / 0.16 | 0.38 / 0.20 / 0.83 / 0.77 / 0.81 |
| OURS-async | 0.27 / 0.16 / 0.44 / 0.30 / 0.22 | 0.48 / 0.63 / 0.80 / 0.95 / 0.72 |
| TV-fast | 0.19 / -0.02 / 0.24 / 0.17 / -0.17 | 0.67 / -1.69 / 0.79 / 0.85 / -0.20 |
| TV-pause | 0.00 / -0.03 / 0.04 / 0.24 / -0.02 | 0.86 / -1.01 / 0.75 / 0.80 / 0.08 |

**Reading**
- **"Aims at the start position" is rejected** for OURS in all three timings, and for TV when tasks are pooled. A hand aimed at the start would give 0 in every column.
- **OURS lags and tracks partly.** Each past observation shifts the hand by 0.11-0.20 of the bowl shift, spread evenly over the last 2-4 observations, and the newest one has almost no effect (0.01-0.05). Lag alone would make the weights sum to 1; over the last 5 observations they reach 0.54-0.55 (upper bounds 0.60-0.64). Pausing changes neither the pattern nor the sum.
- The low slope on the newest observation is partly mechanical: closing comes about 3 moving steps after it. It must not be quoted alone as "no tracking".
- **TV depends on the task.** It follows like OURS on tasks 0, 2 and 6 (0.67-0.86). On tasks 1 and 8 there is no useful tracking. On task 1 the hand closes more than 8 cm from its speed-0 spot in 12 (fast) and 6 (pause) of 30 episodes, all misses; in several TV-fast episodes it lifts the ramekin instead. On task 8 the slope is near 0 and 4-5 of 30 first grasps succeed.
- The hands look anchored to the start because the belt reverses around it: an average of past positions, scaled by about 0.6, stays near the start.
- For the pause arms, staying near the start is also close to the best use of an old observation. The last one is about 28 steps old at closing and predicts the bowl with a slope of only 0.46 (OURS) and 0.28 (TV), against 0.90 and 0.87 in the fast arms.

**Are the failures explained by low tracking? Partly.**
- Misses go with hand error along the belt: 50 of 53 OURS-fast, 35 of 36 OURS-pause, 37 of 40 OURS-async, 64 of 75 TV-fast and 55 of 63 TV-pause misses have an error of 2 cm or more. Below 1 cm OURS succeeds in 75 of 75, TV in 35 of 39.
- Error alone is not enough to fail: 49 of 97 OURS-fast successes also have 2 cm or more.
- Rough estimate from success rates binned by error: full tracking of the last observation, same scatter, would raise first grasps only from 65 to 71% (OURS-fast), 73 to 77% (OURS-async) and 50 to 56% (TV-fast); hitting it exactly gives 78, 86 and 63%. This is a model, not a test. It suggests that bowl motion after the observation, scatter and contact also matter.

**Do retries track better than first attempts? No evidence of it.**

| slope on the last observation, same episodes | failed first attempt | second attempt | n |
|---|---|---|---|
| OURS-fast | 0.02 [-0.20, 0.26] | 0.08 [-0.05, 0.26] | 40 |
| OURS-pause | 0.03 [-0.12, 0.24] | -0.03 [-0.29, 0.21] | 31 |
| OURS-async | 0.38 [0.17, 0.56] | 0.19 [0.02, 0.39] | 28 |
| TV-fast | 0.25 [0.07, 0.40] | 0.30 [0.13, 0.44] | 66 |
| TV-pause | 0.07 [-0.10, 0.22] | 0.07 [-0.07, 0.23] | 55 |

- The hand-to-bowl error does not fall reliably from first to second attempt (paired median changes -0.5 to +0.1 cm, all intervals include 0).
- Retries close near the previous closing spot: the weight on it is 0.82-0.91 (four cells; not estimated for TV-pause), the weight on the bowl about 0. Retries seem to succeed by repeated chances, not by better aim.
- Limits: few units, retries exist only after misses, a touched bowl may have moved, and a few episodes supply most retries (TV-fast task 8: 366 of 567).

## 5. Claims

May be claimed (simulation, these five tasks, a bowl that moves at 10 cm/s only until touched):
- Removing the 1.2 s hold does not restore moving first grasps in either policy. Any motion-specific gain is below 17 pp; the upper bounds are -3.3 (OURS) and +4.0 pp (TV).
- TV's loss of first grasps to motion remains without the pause: 130 to 75 of 150 fast, 133 to 87 paused.
- Post hoc: at closing, both hands reflect a partial average of earlier bowl positions rather than the newest one. OURS does so on all tasks in the fast and async arms, TV on three of five.

May not be claimed:
- That decision speed is useless. **Success at 60 s hardly differs between timings:** fast minus pause, moving, +1.3 pp [-5.3, +8.0] OURS and +0.7 [-6.7, +8.0] TV. That is not evidence for speed either, because 60 s leaves room for retries (43 OURS-fast and 23 OURS-pause episodes recover from a first miss). Fast arms do finish sooner (OURS median 7.6 against 24.8 s, TV 7.4 against 18.8 s), but they do so at speed 0 too.
- That pausing helps grasping in general. OURS-async matches OURS-pause, and the gain over OURS-fast may come from the simulated belt stopping on contact.
- That either policy "aims at the start position" or "ignores the bowl's motion".
- That better tracking would fix the failures: no arm with better tracking was run.
- That the hold was isolated from closing time, belt phase or arm rest; the prereg states this limit.
- Anything about other speeds, predictable motion, a bowl that keeps moving after contact, or the real board.

For the next step: the tracking result is exploratory and needs its own test, for example a bowl displaced and then still. A full tracker has slope 1 there; a lagging one gets there with time, a partial one does not.
