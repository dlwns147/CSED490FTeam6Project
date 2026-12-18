status: closed         # HOLD (INCONCLUSIVE), audit pass, 2026-12-18; M2 only, "moves until touched"; G-10 not met; no board stage

# Result (PI, 2026-12-18)
G-10 is not met: a touched bowl moves at about 1 cm/s instead of 11, so every statement covers a target that moves until it is touched. D = +6.7 pp [-28.0, +41.5], R_move 2.71 [0.98, 7.68], R_static 3.17 [2.69, 3.74]: INCONCLUSIVE. The gap comes from task 8 alone. Tables: results/full/stage.md; audit and allowed claims: audit.md. The "transport" failure label in stage.md also counts missed grasps (audit). The executor's reports follow, newest first.


# Report E-0038 — exec_4 (last belt change)

## Cause of the 1 cm/s
The PI's guess is right. The exec_3 belt writes the velocity once per 50 ms step (25 substeps of 2 ms). Table friction (about 1 g) stops the bowl after v^2 / (2 mu g) = 0.5 mm, i.e. about 1 cm/s. Scripted one-finger contacts reproduce it (2.8 cm/s).

## New belt, `--m2_belt sub` (mfam.py; exec_3 belt = `--m2_belt step`)
While the gripper touches the bowl, a force along the belt is applied at every substep: F = mu N + m (v - v_bowl) / dt, limited to [0, 2 mu N] (live table friction and normal force). No position or velocity write during contact; off at two-finger contact. It is a force and not a velocity write because writing the velocity every substep pushed the bowl 2-7 mm into a blocking finger in the first g6 trials.

## g6, scripted contacts (code/g6.py, results/g6.json; tasks 0, 1, 2, 6, 8, seeds 18000+100*task+init)
Valid trial: >= 5 steps of contact without a two-finger grasp. Cells: trials with mean bowl speed >= 8 cm/s, (mean speed).
| case | sub, first 2 valid per task | sub, every init 32-49 | step, first 2 per task | step, every init |
|---|---|---|---|---|
| lateral (finger beside) | **9/10** (9.3 cm/s) | 51/56 = 91% (9.2) | **0/10** (2.8) | 0/60 (2.7) |
| trailing (gripper behind) | 5/5 (21.4) | 19/19 (22.1) | 8/8 (11.4) | 48/48 (11.6) |
| blocked (finger ahead) | 9 trials, 0.06 cm/s | | 9 trials, 0.35 cm/s | |
- sub meets g6, narrowly in lateral. Trailing reached only 5 valid trials in the first pass, so it was repeated on every init; 19 more trials had 1-4 contact steps, all >= 8 cm/s.
- Trailing with sub is too fast (22 cm/s, peak 0.84 m/s): the bowl is kicked ahead of the gripper. Already a sign of the g2 failure below.
- Trailing with step is the gripper's own push (it follows at about 13 cm/s), not the belt.
- Blocked, sub: the bowl is held; penetration at most 0.99 mm, peak 0.125 m/s, rise at most 0.5 cm. 9 valid trials were found, not 10.
- Harness changes after seeing development trials: table-contact flicker no longer ends a trial; lateral uses an open gripper moving at 5 cm/s; the bowl counts as on the table up to 3 mm rise during a touch (sub only).

## g1-g5, M2 moving, same inits and seeds for both belts, thresholds unchanged
| gate | sub OURS | sub TV | step OURS | step TV |
|---|---|---|---|---|
| g1 launches before contact = 0 | 0 pass | 0 pass | 0 pass | 0 pass |
| g2 episodes with launch or stuck <= 2/20 | **3/20 FAIL** | **5/20 FAIL** | 0/20 pass | 0/20 pass |
| g3 belt steps in two-finger contact = 0 | 0 of 1148 pass | 0 of 2559 pass | 0 of 939 pass | 0 of 2703 pass |
| g4 pooled holds, >= 90% under 1 cm | 34/38 | 27/29: pooled 61/67 = 91.0% pass | 35/40 | 31/33: pooled 66/73 = 90.4% pass |
| g5 failed closures with an artefact sign <= 10% | 0 of 5 pass | no failed closure, nothing to judge | 0 of 3 pass | 0 of 1 pass |
| bowl speed while touched and driven, cm/s: mean / median | 7.2 / 2.6 | 7.5 / 0.9 | 3.1 / 1.1 | 1.9 / 0.8 |
| share of those steps >= 8 cm/s | 21% | 11% | 11% | 7% |
| success at 60 s, moving | 17/20 | 15/20 | 17/20 | 17/20 |
| success at 60 s, speed 0 (same for both belts) | 20/20 | 19/20 | 20/20 | 19/20 |

- The sub means include the launches, so use the medians: in real episodes the touched bowl is still mostly slow.
- Why sub launches bowls: in 7 of the 8 flagged episodes the event comes while a finger is in one-sided contact with a bowl on the table, at 1.4-4.7 m/s. The force limit 2 mu N grows with how hard the finger presses the bowl down, so a pressed bowl is shot away (inferred from the traces, not tested separately). The eighth (TV, task 1, init 21) is a dropped bowl and not the belt; without it TV is at 4/20 and still fails.
- Speed 0 does not run the new code. 2 sub speed-0 jobs were re-run (7 of 8 episodes identical, the other succeeds one step apart); the rest are the exec_3 episodes.

## An invalid run, kept and not counted
The first sub gate run gave OURS 0/20 and TV 1/20. Cause: a bug of mine in the runner, which passed the plate's body id to the M2 belt, so the force threw the plate away (moved > 5 cm in 39 of 40 episodes). g6 was not affected. One argument was corrected in make_runner.py, mfam.py was not touched, and all moving jobs were re-run: those are the sub numbers above. Files: results/gates_sub_invalid_force_on_plate.*, out/gates2_invalid_force_on_plate.

## Decision and check of the default
- Fallback applied: `--m2_belt step` is the default in rt_eval_e38.py, gen_jobs.py and gate_jobs.py. Claims must be scoped to "the target moves until it is touched"; G-10 is unmet.
- The step gates were re-run with the final code, moving and speed 0 (results/gates_step_final.*): same gate results, 195 of 200 episodes identical step by step, the other 5 with the same outcome (success at most one step apart).

## Smoke through launch.sh (results/smoke4; step belt; tasks 1, 6 x inits 45, 46; 12 jobs, 24 episodes, 0 missing, EXIT 0, finalize.sh ok)
| M2 | OURS | N | TV | PI0 |
|---|---|---|---|---|
| moving | 4/4 | 4/4 | 2/4 | 3/4 |
| speed 0 | 4/4 | | 4/4 | |

## Full run (after the lock)
`bash experiments/E-0038/code/launch.sh full --fams M2` from the project root in dlimp; after EXIT 0 `bash experiments/E-0038/code/finalize.sh`. 60 jobs, 582 episodes, estimate 15-25 min wall, 2-3.5 GPU-h.

## Files and cleanup
results/gates_sub.* (sub gates), gates_step_final.*, g6.json, smoke4/. gates.py now takes an M2-only directory and reports touched speed; gate_jobs.py has --fams and --belt. Work dir about 160 MB; out/g6_dev1 and __pycache__ removed. Nothing committed; prereg.md and review files untouched.

---

# Report E-0038 — exec_3

## Gates (results/gates.json, results/gates.out; 20 moving episodes per family and arm, tasks' first inits from 20, seeds 16000+100*task+init)
| gate | family | OURS moving (speed 0) | TV moving (speed 0) | result |
|---|---|---|---|---|
| g1 launches before contact = 0 | M1 | 0 (0) | 0 (0) | pass, pass |
| g1 | M2 | 0 (0) | 0 (0) | pass, pass |
| g2 episodes with a launch or stuck event <= 2/20 | M1 | **6/20** (2/20): 5 launch, 1 stuck | **6/20** (1/20): 5 launch, 1 stuck | **FAIL, FAIL** |
| g2 | M2 | 0/20 (1/20) | 0/20 (0/20) | pass, pass |
| g3 belt steps during two-finger contact = 0 | M2 | 0 of 939 (0 of 964) | 0 of 2703 (0 of 3104) | pass, pass |
| g4 settled holds, pooled: >= 15 and >= 90% under 1 cm | M2 | 35/40 (17/20) | 31/33 (20/20) | pass: 66/73 = 90.4% (speed 0: 37/40 = 92.5%) |
| g5 failed closures with an artefact sign <= 10% | M2 | 0 of 3 (0 of 1) | 0 of 1 (0 of 1) | pass, pass |

- g4 is close: one more hold over 1 cm (65/73 = 89.0%) would fail it. Hold tests per arm, moving, 40 episodes: OURS 40 settled; TV 33 settled, 0 failed, 7 never closed. Speed 0: 20/20 settled in both.
- g5 rests on 4 failed closures in all. Closures in the main episodes: OURS 22, TV 22.
- 60 s success on the gate episodes (off-panel, not a result):

  | | OURS moving | OURS speed 0 | TV moving | TV speed 0 |
  |---|---|---|---|---|
  | M1 | 15/20 | 19/20 | 15/20 | 19/20 |
  | M2 | 17/20 | 20/20 | 17/20 | 19/20 |

  M2 counts give a pooled D of (17-17)-(20-19) = -1/20 = -5 pp: no sign here that motion costs TV more. n = 20, 4 per task.
- What fails M1: OURS launches are bowls thrown upward at 1.1-3.4 m/s (tasks 4, 5, 7, 7; all failed episodes) and one sideways (task 1). For TV, 2 of the 5 launches are upward throws (tasks 2, 6); in the other 3 the logged bowl velocity at detection points down or is near zero (consistent with a fall, not traced further). The definition was not changed. Without those 3, TV would be at 3/20 and still fail. All launches came after gripper contact. Likely cause, not proven: the gripper presses the bowl against the pinned heavy plate.
- No threshold or definition was changed after reading gate output. Details the prereg left open (closure, failed closure, 24-step window) were written in gates.py before any output was read.
- When the g1-g5 messages arrived: no g1-g5 number had been seen. exec_2's numbers on the old belt (7 of 20 failures, 4 launches before contact, first (d)) were known, as reported. An exec_3 sanity run on the intermediate belt had finished; it was never opened and is kept in out/sanity7_superseded_belt_unopened.

## Sanity re-run (M2, new belt)
- (a) pass: driven steps that move, after first contact: OURS 2505/2543 (98.5%), TV 4336/4474 (96.9%); after first release: OURS 2035/2045 (99.5%), TV none to judge (the belt never drove after a TV release). Before contact the bowl moves in 99-100% of steps in every task.
- (b) pass: OURS speed 0 20/20, plain LIBERO 20/20, same units.
- Belt alone (no arm, 247 units, 15 s each; results/belt_replay.json): from the start pose 0 launches, no other object moved, bowl never outside its range. Put down at a random contact-free place: 4 of 247 exceed 1 m/s; all 4 are the bowl driven over the table edge near |y| = 0.61 m. The collision-free scan does not know the edge. Not changed; no gate episode showed it.

## Facts the PI should know before locking
1. **While the gripper touches the bowl, the M2 belt nearly stops.** Setting only the velocity gives about 1 cm/s (median OURS 1.1, TV 0.8) instead of 11 cm/s, because table friction stops the bowl within the step. It is what revision (4) asks for, but the claim must say the bowl moves at 10 cm/s until touched, not "keeps moving during contact".
2. M2 alone has 5 task clusters (t multiplier 2.78 at df 4), and at least 4 must be eligible.
3. g4 margin, above.

## Units and belt ranges
- M2: results/m2_ranges.json, per (task, init), 5 mm margin to the obstacle. Dropped (span < 5 cm): (0, 2), (0, 3), (2, 18) -> **97 units**, for every arm and S0.
- M1: 90 units (not run as a decision family). A stricter check of its registered ranges (results/m1_range_check.json) found 3 panel units where the plate touches or moves a bowl inside the range: (0, 3), (0, 6), (4, 5).

## Code changes
- mfam.py: M2 belt of revision (4) (velocity only at gripper contact; a write that makes a new bowl-scene contact is undone and the belt reverses; new collision-free interval after a drop); lift provenance in M2 success. rt_eval_e38.py: per-unit ranges, launch and stuck logs, hold test `--m_test settle24`, trace columns finger opening, belt mode, bowl speed, support contact.
- analyze.py: decision on D, eligibility, t intervals, jackknife R_move, ordered rule, gated families, sensitivity rule, rule_go / rule_rival rows. test_analyze.py: 14 synthetic cases with independently computed values (GO, GO on one family, RIVAL, INCONCLUSIVE, UNDECIDED twice, one family, not gated, none gated, equal fall 100% -> 50%: D = 0, I = 0.40, RIVAL; sensitivity flip and no flip; TV zero; missing unit), plus scripts/score.py reading three of them: ALL PASS.
- gen_jobs.py (base seed 13000, reads both range files), gate_jobs.py, gates.py, clearance_m1.py, clearance_m2.py, launch.sh / finalize.sh (named runs, one-family full run, resume). run_smoke.sh removed.

## Smoke and launch path (results/dry/; tasks 1, 6 x inits 45, 46; seeds 15000+; 12 jobs, 24 episodes, 0 missing)
| M2 | OURS | N | TV | PI0 |
|---|---|---|---|---|
| moving | 4/4 | 4/4 | 2/4 | 4/4 |
| speed 0 | 4/4 | | 4/4 | |

Run with launch.sh on all 8 GPUs and 24 servers, EXIT 0. A second launch during the run was refused; with one json removed finalize.sh refused, launch.sh re-ran only that job (same success steps), and finalize.sh then completed. Verdict line as expected for 2 tasks: UNDECIDED / INCONCLUSIVE.

## Full run (after the lock), M2 alone
- `bash experiments/E-0038/code/launch.sh full --fams M2` from the project root in dlimp; after EXIT 0: `bash experiments/E-0038/code/finalize.sh` (writes results/per_unit.jsonl for scripts/score.py).
- 60 jobs, 582 episodes (97 x 6). Estimate 15-25 min wall, 2-3.5 GPU-h (about 2 min for servers; 10-episode jobs 1.5-4 min, PI0 5-10 min, 10 PI0 jobs on 8 workers).

## Deviations
- 5 mm margin on M2 ranges; a position write that would push the bowl into the gripper is replaced by the velocity-only step.
- Gate M1 inits are the first from 20 without a clearance check; 1 of the 20 (task 2 init 20) has the plate touching the cookie box at the range end.
- The reset seed changes the settled scene slightly (28 of 200 clearance limits differ between seed bases 12000 and 13000); panel ranges were computed with the panel seeds, the gate ranges with seeds other than the gate runs'.

## Calls
- 2026-12-18 · exec_3: the above · files changed: experiments/E-0038/{code/*, results/*, jobs.jsonl, report.md}; nothing else in the repo, nothing committed.

## Cleanup
- No process of mine is left. Work dir out/: gates, dry, rng, sanity, smoke, parity and the unopened superseded run are kept; gl_nv is needed by every run.

# Earlier calls: exec_1 + exec_2 (kept for the record; every M2 number, the decision list, the full-run section and the analyzer below are superseded by exec_3)

## Milestones
- [x] prereg revision applied (panels, velocity removal, analyzer units)
- [x] sanity (0), (a), (b): pass; (c): scripted cases pass, held case has 2 successes after the bowl slipped out; (d): FAIL
- [x] smoke, all arms, no missing unit; resume and GPU-loss path tested
- [x] TV parity 44/50 = 88%
- [ ] full run: not launched (brief)

## Must decide before the lock
1. **M2 belt collisions.** The M2 bowl has no clearance rule (+-10 cm for all). In the registered panel 72 of 100 (task, init) units have an obstacle inside +-10 cm (task 0: 5/20, 1: 20/20, 2: 8/20, 6: 20/20, 8: 19/20; results/m2_clearance.json; stops: ramekin, plate, second bowl, cookie box, cabinet). The qpos-written bowl is pushed into it and launched. In sanity (a) 7 of 20 OURS episodes failed, at v = 0 none; every failure contains a bowl step speed > 0.5 m/s, and in 4 of the 7 that launch came before the gripper had touched the bowl (t1 step 6, t2 step 17, t6 step 14, t8 step 3). Run as is, M2 partly measures simulator launches, in every arm. Options: (A) a per-(task, init) belt range from the measured clearance, dropping the units with a span under 5 cm: [(0, 2), (0, 3), (2, 18)], 97 units left; (B) a per-task range as in M1: spans task 0 0.0 cm, task 1 10.2 cm, task 2 0.5 cm, task 6 5.0 cm, task 8 10.0 cm, which drops tasks 0 and 2 and leaves task 6 at the limit; (C) a physical belt. None is implemented or tested. Any of them changes the registered family; the M2 parts of (a), (b), (d) and the smoke would have to be re-run.
2. **(d) fails** (below). Not a closing transient: speed 0 looks different. Decide whether (d) should be redefined, or M2 accepted with its failed grasp attempts as part of the task.
3. **Ratio when TV has no success.** M2 has 5 task clusters; TV was 0/2 on M2 in the smoke. If TV scores 0 in a bootstrap draw, R is infinite and analyze.py leaves the draw out of the percentiles (`nboot_finite` is reported). The prereg does not say how to treat this; fix it before the lock.

## Sanity results (seeds 13000+100*task; M2 inits 20-23 and 30-35, M1 10-12 and 30, scripted 20+: outside the panel)
- (0) M1 clearance: pass (exec_1; results/m1_ranges.json; lo / hi m per task: 0 -.0475/.10, 1 -.04/.10, 2 -.05/0, 3 -.045/.10, 4 -.045/.10, 5 -.04/.10, 6 -.0475/.10, 7 -.0375/.10, 9 -.0475/.10; task 8 dropped, 4 cm).
- Bowl on the table (env only, inits 0-19, no policy, 100 belt steps = 5 s; results/table_check.json): tasks 0, 1, 2, 6, 8: on the table in 20/20 inits each; tasks 3, 4, 5, 7, 9: 0/20. Steps in which the bowl moved (mean / worst init, %): task 0 98 / 60, task 1 93 / 30, task 2 95 / 43, task 6 85 / 21, task 8 75 / 17. Inits in which another object was displaced > 1 cm within the 5 s: task 0 2/20, task 1 17/20, task 2 2/20, task 6 13/20, task 8 19/20.
- M2 share of steps before the first two-finger contact in which the bowl moves (OURS, 4 episodes per task): task 0 99%, 1 15%, 2 13%, 6 99.9%, 8 99% (pooled steps). The low tasks 1 and 2 come from one episode each in which the belt threw the bowl off the table at step 6 / 17, followed by 60 s of a lost bowl; in their other 6 episodes it moved in 98-100% of the pre-grasp steps (grasp at step 40-66). Task 8 includes two episodes that never grasped.
- (a) Motion: pass. M1 (27 episodes, exec_1; the M1 code path is unchanged): 4922/4922 steps after the first contact and 3248/3248 after the first release move, median 10.0 cm/s. M2 (20 episodes, re-run): 99.9% of driven steps after the first contact (n = 1605 of 3488 steps driven) and 100% after the first release, median 11.0 cm/s. The M2 check covers only the steps in which the belt is on.
- (b) v = 0 against plain LIBERO, same seeds: pass. M1 27/27 vs 27/27 (exec_1), M2 20/20 vs 20/20 (re-run).
- (c) Scripted (results/sanity_c.json), all as expected: released onto the moving plate 10/10 success; ride 10/10 stay >= 3 s (criterion 9/10); bumped on without a lift 0/10; pushed by the plate 0/10; beside 0/10.
  - Held (M1, gripper commanded closed after the lift, 9 episodes, one per task): goal predicate true while gripped in 183 steps over 9/9 episodes; 2 successes (tasks 0 and 3). Read literally ("held -> not success") this is 7/9. In both the bowl had slipped out of the closed gripper (last gripper contact at step 220 and 301, success at 240 and 328, the 20-step window has no contact after its start): the detector scored a bowl resting on the plate, not a held one.
- (d) M2 grasp hold, velocity fix on, 30 episodes each (results/sanity_abd.json, per episode): **FAIL**.

  | | holds reached | max change cm | median cm | over 1 cm | max after hold step 5 | steps the belt drove |
  |---|---|---|---|---|---|---|
  | moving | 21/30 | 6.27 | 2.95 | 14/21 | 5.20 | 86 |
  | speed 0 | 30/30 | 1.19 | 0.53 | 2/30 | 0.59 | 0 |

  - The velocity removal did not help and the exec_1 explanation (kept belt momentum) was wrong: the velocity left at the stop was already <= 0.8 cm/s in every hold episode (largest single removal in the 20 (a) episodes: 7 cm/s).
  - What the traces show: in the 11 holds that start with the bowl centre under 3 cm from the hand along y, all 11 exceed 1 cm; in the 10 that start at 3 cm or more (the normal rim grasp, as in every speed-0 hold printed), 3 exceed it (1.1, 1.55, 2.01). So on the moving bowl the first two-finger contact is often not a grasp; the bowl slides between the fingers, and in 6 holds it loses both fingers and the belt takes it again (the 86 steps). This split was made after seeing the data.
  - The 9 moving episodes without a hold never got a two-finger closing contact in 60 s.

## Smoke (results/smoke/; run_smoke.sh = the full-run path; task 1, inits 45-46, seeds 15145-15146; 12 jobs, 24 episodes, 0 missing units)
| family, condition | OURS | N | TV | PI0 |
|---|---|---|---|---|
| M1 moving | 1/2 (7.2 s) | 2/2 (7.4 s) | 2/2 (22.9 s) | 2/2 (8.1 s) |
| M1 speed 0 | 2/2 (7.0 s) | | 2/2 (23.4 s) | |
| M2 moving | 2/2 (9.2 s) | 2/2 (7.2 s) | 0/2 | 2/2 (12.7 s) |
| M2 speed 0 | 2/2 (6.8 s) | | 2/2 (20.2 s) | |

Times = median time to success. n = 2: plumbing check only, the analyzer's decision line on it means nothing.
- Seeds: exec_1's smoke (task 1, inits 0-1, seeds from 12100) was **not** disjoint: it ran registered units of task 1 (OURS, N, TV, PI0). exec_1's M2 sanity inits 10-11 are also now panel inits (other seeds, OURS only). table_check, clearance and clearance_m2 use panel inits without any policy. All exec_2 policy runs are disjoint in init and seed.

## Full run
- 114 jobs, 1140 episodes (M1 90 x 6 + M2 100 x 6), 16 workers on GPUs 0-7.
- Estimate about 45-75 min wall, 6-10 GPU-h, from wall time per 1000 env steps (OURS / N about 30 s, TV 25-35 s, PI0 170-190 s in exec_1) plus 20-45 s setup per job. PI0 sets the length: 19 jobs on 8 workers; more 60 s failures push it up.
- Command (from the project root in dlimp, after the lock): `bash experiments/E-0038/code/launch.sh`; end = /SSD/dl_imp_vla/work/E-0038/out/full.end; after EXIT 4: restart the container, same command; after EXIT 0: `bash experiments/E-0038/code/finalize.sh`.

## What was built (experiments/E-0038/code/)
- `mfam.py` — the two families, shared by the runner and the sanity scripts:
  - `Contacts`: per-step contact flags from MuJoCo contacts (bowl-plate, bowl-gripper, bowl-table, left / right finger, plate-gripper, plate-other, bowl-any-support), memoised per env step.
  - `make_carriage` (M1): the plate floats on an invisible frictionless carriage: no plate-table contact (collision bit 2 for the plate, bit 2 added to every other colliding non-table geom; visual geoms untouched), gravity compensation by an upward xfrc_applied = m g each step (runtime body_gravcomp is ignored by MuJoCo 3.8: ngravcomp is compile-time), mass and inertia x20. Contacts with bowls, other objects and the robot stay physical. Needed because the E-0033 qpos-write belt neither carries a bowl resting on the plate (friction velocity dies within a step) nor survives a grasped bowl on its path (dev run: plate launched to z = 1.40 m, bowl thrown 1.5 m).
  - `Belt`: random reversal (prob dt/tau per step, tau = 1 s), reflect at the range ends. M1 (carriage): each step re-pins the plate pose (start x, z, orientation; y = start + offset) and sets its velocity to 10 cm/s along y, so the physics step carries the plate and what rests on it. M2: E-0033 qpos write + velocity on the bowl; exec_2: when the grasp latch stops the belt, what is left of the belt velocity is removed from the bowl (along the last belt direction, at most 10 cm/s, once per stop; amounts logged in `m.ev.v_removed`).
  - `Success` (replaces the env latch for M1 and M2; patches `R._check_success` and the wrapper's `check_success`, so the episode ends only when the custom check passes; counted once per env step): M1 rest = bowl-plate contact, bowl origin not > 1 cm below the plate origin, no bowl-gripper contact (any gripper geom), no bowl-table contact, AND provenance "lifted" = bowl >= 3 cm above its start height, or carried 5 steps in a two-finger grasp touching nothing else (needed: bowls in tasks 3, 4, 5, 7, 9 start above the plate on the cookie box / drawer / ramekin / stove / cabinet). M2 rest = LIBERO goal predicate On(bowl, plate) AND no bowl-gripper contact AND no bowl-table contact. Success = 20 consecutive rest steps (1.0 s); t_ok = last step of the window (time to success includes the 1 s).
  - `free_range`: clearance sweep (sanity 0).
- `make_runner.py` -> `rt_eval_e38.py` (E-0034 rt_eval_e34.py + string patches; defaults unchanged). New flags: `--m1 1` / `--m2 1`, `--m1_ranges` (per-task range json), `--m2_on table|rest`, `--m_hold 20`, `--m_lift 0.03`, `--mtrace 1` (per-step row: bowl pose, plate pose, ee position + rotation matrix, executed gripper, belt velocities, 7 contact flags, rest counter, lift flag), `--m_test held|hold24` (sanity hooks). M2 belt: drives the bowl only while it touches the table (`--m2_on table`), is not grasped, and is < 3 cm above its start height. Grasp = latch: set by a two-finger contact, held while either finger still touches the bowl (a plain two-finger test flickered during closing and let the belt drag a grasped bowl 4-11 cm: pre-latch (d) data). Per-episode `rows[].m`: events (first contacts, closes, releases + bowl-plate offset at each release, plate-other contact steps, plate-target contacts before lift, grasp-suspended steps, driven steps, bowl launches > 0.5 m/s, max displacement of every non-target object), decision arrivals `arr` (obs step, arrival step) and `dd` delays, success stats (t_goal, steps the LIBERO goal held while gripped, rest steps).
- `clearance.py` (0), `test_c.py` (c scripted), `sanity_jobs.py` + `sanity.py` ((a), (b), (c-held), (d)), `analyze.py` (estimand + rule of the revised prereg, breakdown, per_unit.jsonl, missing -> 60 s failure), `gen_jobs.py`, `pool.py` (replaces pool.sh: GPU watchdog, GPU_LOST marker, FAILED_JOBS), `gpu_ok.sh`, `bg.sh` (detached start, .end file), `run_py.sh`, `table_check.py` (bowl on the table / belt drive, env only), `clearance_m2.py` (measurement only, not used by the runner), `servers.sh`, `run_stage.sh`, `run_job.sh`, `env.sh`, `run_smoke.sh`, `launch.sh`, `finalize.sh`.

- exec_2 changes: `gen_jobs.py` uses the registered panels (M1 90, M2 100 units per arm and condition; M2 split in two 10-episode jobs per task, seed 12000+100*task+init, file names `..._t<T>_i<first init>.json`); checked: 1140 units, each once, seeds 12000-12909. `analyze.py` expects 90 / 100 units, refuses a directory with a GPU_LOST marker. `sanity.py` (d) uses the prereg criterion (< 1 cm in every hold; exec_1 had a looser rule).
- Resume / GPU loss: the runner writes its json to a .tmp file and renames it, and writes nothing if the GPU is gone at that moment (exit 75). `pool.py` tests each GPU every 20 s and after each failed job; on a loss it writes `out/full/GPU_LOST`, kills the running jobs, starts no more, stage ends `EXIT 4`. `launch.sh` again = resume (finished jsons kept; refuses if a run is alive, the GPU is lost, or the code hash changed). `finalize.sh` refuses with a marker, without EXIT 0, or with any json missing. Stage and servers run in their own sessions (setsid): they survive a session end, not a container restart (then: launch.sh again).
  Tested on the smoke with a simulated loss: EXIT 4, marker written, 11 of 12 jsons kept, the analyzer refused; second start: only the missing job ran, 12 of 12, EXIT 0, same t_ok as before (141, 139). launch.sh itself was only syntax-checked (running it starts the full run).
## TV parity (prereg: cite or measure)
- No parity number is recorded in E-0034 (its report does not give one). Measured here: TurboVLA official checkpoint, official stats (serve_turbovla2.py), 12-action chunk, zero added delay, clean LIBERO-Spatial, 280-step cap, tasks 0-9 x init 40-44: **44/50 = 88%**; task 5 ("bowl on the ramekin") 0/5, task 8 4/5, all other tasks 5/5. Paper Table 1 Spatial (97.0%, as review_1 states): gap 9 pp, inside the 10 pp tolerance. Outputs results/parity/TVclean_t*.json.

## Deviations from the prereg
- M1 plate on a frictionless gravity-compensated carriage (pose re-pinned every step), not a qpos-written plate on the table: without it the plate does not carry a resting bowl and penetration launches objects. Also used at v = 0 (S0).
- M1 lift provenance: ">= 3 cm above start" OR "carried 5 steps in a two-finger grasp touching nothing else" (bowls that start above the plate).
- M1 "bowl on the plate": bowl-plate contact + bowl origin not > 1 cm below the plate origin (resting bowl origin sits ~0.1 mm below the plate origin, so the literal "above" test fails).
- M2 grasp = latch (two-finger contact sets it, either finger keeps it); prereg says "while both fingers contact it".
- Clearance: range intersected over inits 0-9 per task; drop rule applied to the span hi - lo (task 2 kept at exactly 5.0 cm).
- TV parity measured with zero added delay and the 280-step cap (no parity record existed).

- exec_2: velocity removal limited to the velocity still present along the belt direction, so a bowl the robot moves is not pushed backwards.

## Problems
- exec_1: the container lost the GPUs (~06:22); everything was killed. The stall of test_c3 was the same loss.
- exec_2: the first clearance_m2.py tested contacts only after the physics step and missed bowls already thrown clear (it gave 51 limited units); fixed to test the written pose and displaced objects too, then re-run.
- exec_2: sanity4, test_c5 and table_check were killed by a manual container restart (~06:49) and relaunched; finished jsons were kept.

## Calls
- 2026-12-18 · exec_1: built code/, clearance, sanity (a)(b)(c-A/R/held)(d partial), smoke (partial), TV parity; stopped by the container's GPU loss · files changed: experiments/E-0038/{code/*, results/{m1_ranges.json, sanity_abd.json, sanity_abd_prelatch.json, smoke/, parity/}, jobs.jsonl, report.md}; nothing else in the repo. Work dir /SSD/dl_imp_vla/work/E-0038/.
- 2026-12-18 · exec_2: prereg revision applied, sanity finished, smoke, resume / GPU-loss handling · files changed: experiments/E-0038/{code/*, results/*, jobs.jsonl, report.md}; nothing else in the repo.

## Cleanup
- No process of mine is left; GPUs idle. Deleted: superseded exec_1 outputs (out/sanity_old, sanity_exec1, smoke_exec1), server logs, code/__pycache__, scratch files.
- Left on purpose in /SSD/dl_imp_vla/work/E-0038/: gl_nv (EGL copy, needed by every run), out/{sanity, smoke, parity} (source of results/). Remove with process/site_cleanup.sh at close.
- /SSD/dl_imp_vla/work/E-0034/gl_nv/vendor/10_nvidia.json points to the missing work/E-0031 path; not touched.
