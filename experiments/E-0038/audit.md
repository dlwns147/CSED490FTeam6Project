audit: pass

# Audit E-0038 (full run, M2, 97 units): independent recomputation from the raw jsons and step traces

**INCONCLUSIVE is confirmed under the locked rule.** The whole positive D comes from task 8. There the traces show a real grasping failure of TV on a displaced bowl, not a belt artefact. They do not show that the 1.2 s pause causes it.
Everything in sections 2-4 is post hoc and descriptive; only section 1 bears on the verdict.

## 1. Recomputation (own code, not analyze.py)
Successes per task (units 18 / 20 / 19 / 20 / 20 = 97):

| cell | t0 | t1 | t2 | t6 | t8 | total | robot s |
|---|---|---|---|---|---|---|---|
| OURS moving | 15 | 20 | 17 | 19 | 18 | 89 | 1102.9 |
| TV moving | 16 | 19 | 19 | 20 | 6 | 80 | 2691.2 |
| OURS speed 0 | 18 | 20 | 19 | 20 | 20 | 97 | 596.1 |
| TV speed 0 | 18 | 20 | 18 | 20 | 19 | 95 | 1850.7 |
| D per task (pp) | -5.6 | +5.0 | -15.8 | -5.0 | +55.0 | | |

| quantity [95%] | primary, 97 units | sensitivity, 92 units |
|---|---|---|
| D (pp) | +6.7 [-28.0, +41.5] | +8.2 [-27.7, +44.2] |
| R_move (task jackknife) | 2.71 [0.98, 7.68] | 2.96 [0.91, 9.70] |
| OURS - TV success, moving (pp) | +8.8 [-27.4, +45.0] | +10.4 [-27.0, +47.8] |

- All 5 tasks are eligible. GO fails on all three conditions (D lower bound, R_move lower bound, margin lower bound). RIVAL fails because the D upper bound is above +10 pp. The sensitivity run gives the same decision, so the verdict stands.
- The 5 removed units are the analyzer's: (1,5), (1,10), (2,15), (6,10), (8,1). All are launches after gripper contact; there are 0 launches before contact and 0 stuck events in OURS and TV.
- All 582 rows of outputs.jsonl match the raw jsons in success and duration. The two per_unit.jsonl copies are identical.

Integrity:
- **Completeness:** all 6 cells hold the same 97 units, equal to the expected set from m2_ranges.json; no duplicates, none missing.
- **Seeds and ranges:** every job has seed 13000 + 100*task + init0. The belt range is identical in all cells for all 97 units, and start poses agree to one belt step (5 mm).
- **Belt motion:** paired in its random draws until the gripper reaches the bowl, not after. Every moving OURS, N and PI0 trace eventually leaves the TV trace (291 comparisons). In all 291 the hand was within 15 cm of the bowl in one of the two traces, and in 290 the belt mode had changed. This follows from the design (contact changes the belt), but "same belt motion" holds for the approach only. OURS also closes at about 2.5 s and TV at about 7-9 s, so they meet different phases of that motion.
- **Code:** the launch hash 24f87bc6541c3d25 is reproduced from the current files, which have no diff against commit 4817059. prereg.md matches its lock in that commit (08:03:58), and the run started at 08:04:11. All 60 jobs used `m2_belt=step` (the exec_3 belt), tau 1, 1.0 s hold, 3 cm lift.

## 2. Task 8: why TV falls to 6/20
**What happens.** TV's first grasp misses, and TV then rarely recovers. "First close works" below means the bowl rises > 3 cm within 4 s of the first close command (my definition, chosen after seeing the data).

| first close works | t0 | t1 | t2 | t6 | t8 | all |
|---|---|---|---|---|---|---|
| TV moving | 8/18 | 14/20 | 13/19 | 18/20 | 3/20 | 56/97 |
| TV speed 0 | 17/18 | 20/20 | 17/19 | 20/20 | 14/20 | 88/97 |
| OURS moving | 17/18 | 19/20 | 18/19 | 20/20 | 19/20 | 93/97 |
| OURS speed 0 | 18/18 | 20/20 | 19/19 | 20/20 | 20/20 | 97/97 |

- 13 of TV's 14 task 8 failures start with a missed first close, but so do 4 of its 6 successes. After a miss TV recovers in 4/17 on task 8 and in 21/24 on the other tasks. So task 8 differs in both the miss rate and the recovery rate.
- The 14 failures:
  - 8 never carry the bowl (inits 0, 1, 2, 8, 11, 14, 16, 19). In 6 of these (0, 1, 2, 8, 11, 19) TV picks up the ramekin instead. TV's single speed-0 failure (8,4) is also a ramekin pick-up.
  - 4 grasp the bowl and release it on the plate off-centre (4, 9, 10, 13).
  - 2 drop it beside or against the plate (3, 6).
- OURS on the same 20 units: 19 first closes work, 18 succeed. Its failures are init 1 (launch after contact) and init 8 (bowl released 3.1 cm off-centre).

### Explanation A: real effect of motion on the first grasp. SUPPORTED, strongly
- At the first close the bowl is on average 4.2 cm from its start (TV) and 4.0 cm (OURS), so the disturbance is alike. TV's hand is where it would be for a still bowl: mean hand-minus-start offset in y about -8 cm, against -8.3 cm at speed 0.
- Geometry makes task 8 the worst case. The plate blocks one side, so the belt range is one-sided (about 0 to +10 cm, away from the plate), and TV grasps the plate-side rim. Every shift moves the bowl out of the grasp. TV's first close works in 3/6 when the hand is < 2 cm further out than at speed 0, and in 0/14 beyond 2 cm. OURS works in 9/10 beyond 2 cm.
- Task 0 has the same grasp side and shows the same cut (0/9 beyond 2 cm), but its range is two-sided and TV recovers in 8/10. Task 1 has a similar one-sided range, but TV grasps the far side and reaches 19/20.

### Explanation B: the stale observation (the 1.2 s pause) is the cause. NOT ESTABLISHED
- If staleness were the mechanism, TV would close where the bowl was at its last observation. It does not. In task 8 the RMS error in y is 5.4 cm to the observed position, 5.2 cm to the current one and 2.0 cm to the start position. The slope of hand position on observed bowl position is -0.02 (0.06 to 0.23 on the other tasks).
- OURS follows its last observation only partly (slope 0.26 on task 8, 0.26 to 0.42 over all tasks).
- The size of the bowl's motion between observation and close does not predict TV's misses: 19/36 work at < 2 cm, 19/30 at 2-4 cm, 9/18 at 4-7 cm, 9/13 above 7 cm.
- The traces therefore fit "TV hardly follows a displaced bowl" better than "TV acts on an old image". Delay may still contribute (fewer corrections, slower retries). No run had TV without the pause, or the bowl displaced but still, so delay and policy cannot be separated. PI0, at about 120 ms, also has trouble on task 8 (12/20 first closes, 16/20 success), so a short delay alone does not remove it.

### Explanation C: simulator or belt artefact. NOT SUPPORTED as the main cause
- TV on task 8: 0 launches, 0 stuck events, and the bowl never leaves the table.
- One failure has a belt fault: in init 3 the belt was blocked for 437 steps with the bowl against an obstacle. It makes the target still, so it does not explain the failure. Smaller counts: inits 6 (47), 19 (16), 13 (13), 16 (10).
- The one-sided range is a property of the scene and the clearance rule, identical for both arms. It is not a fault, but it makes the size of the task 8 effect specific to this layout.

### Explanation D: success-check artefact. PARTLY, does not explain the gap
- The gripper not letting go, or the lift condition, blocks no success: goal-true steps in the 14 failures are 0 except 6 (init 4) and 4 (init 10), all while still touched.
- The LIBERO goal also needs the bowl centre within 3 cm of the plate centre. A bowl released on the plate 3.1-5 cm off-centre is a failure. This affects both arms, and OURS more.

| bowl released and resting on the plate for 1 s at any time, no centring | OURS moving | TV moving | OURS speed 0 | TV speed 0 |
|---|---|---|---|---|
| successes / 97 | 95 | 86 | 97 | 96 |
| failures that become successes | 6 of 8 | 6 of 17 | 0 | 1 of 2 |

- With that looser check task 8 is still TV 10/20 vs OURS 19/20 and D = +7.9 pp [-14.9, +30.7], still inconclusive. It is not the registered check.

### Analyzer label to correct
stage.md lists 10 TV moving failures as "transport" and 0 as "grasp". That label is misleading: its lift flag fires on a rise of a few mm, when a finger tips the bowl. On task 8 alone, 8 failures never had a two-finger carry. Success, time, D and R_move do not use this label.

## 3. Without task 8 (description only, not a verdict)
- 77 units, tasks 0, 1, 2, 6: moving OURS 71, TV 74; speed 0 OURS 77, TV 76.
- D = -5.3 pp [-18.9, +8.2]. Moving OURS - TV success = -4.0 pp [-14.4, +6.3].
- R_move = 1.91 [1.09, 3.32]; R_static = 3.02 [2.62, 3.48].
- The sign of D depends on one task out of five. Removing the task after seeing it is not a valid test, and its upper bound below +10 pp must not be read as RIVAL.

## 4. Claims
Scope, first: the bowl moves at 10 cm/s only until the gripper touches it. While touched it moves at about 1 cm/s (median 0.8-1.0 OURS, 0.6-0.8 TV). G-10 (motion continues after contact) is not met.

May be claimed:
- The registered test is inconclusive: D = +6.7 pp [-28.0, +41.5] over 5 tasks.
- OURS completes more tasks per minute at speed 0: ratio 3.17 [2.69, 3.74]. Moving, the estimate is 2.71, but its interval [0.98, 7.68] includes 1.
- On one task of five, TV fell from 19/20 to 6/20 with the moving bowl while OURS went from 20/20 to 18/20. Traces: missed first grasps on a displaced bowl, then poor recovery.
- As a post hoc observation to test on new data: motion costs TV more first grasps than OURS on all five tasks (difference-in-differences 44, 25, 16, 10, 50 pp; mean +29 [+7, +51]). On four tasks TV recovers by retrying, which costs time rather than success.

May not be claimed:
- That target motion costs TV more success than OURS in general, or that the two are equivalent.
- That motion creates or widens the speed advantage. The ratio is lower moving (2.71) than at speed 0 (3.17); I = 0.86 [0.50, 1.58].
- That the 1.2 s pause or stale observations caused the task 8 failures.
- Anything about a target that keeps moving during or after contact, about a moving receptacle (M1 failed its gates and was not run), or about the real board (simulation with modelled delays).
- A result "without task 8", or with the looser success check, as a finding.

Separating delay from policy would need TV with no pause on the same units, and a displaced but still bowl for both arms.
