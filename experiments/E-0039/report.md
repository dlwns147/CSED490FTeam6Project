status: done

# Report E-0039 — exec_1

## Must decide before the lock
1. **scripts/score.py turns a WIN or KILL into "invalid".** Its current version reports a problem for any rule metric with a single unit in the full run ("one aggregate row gives no interval"), and rule_win / rule_kill are single rows by design. Checked with a correct lock file on the synthetic WIN and KILL: both come out "invalid" instead of promote / kill. Not worked around (scripts/ is being edited by the PI, and faking per-unit rule rows would defeat the check). Fix: exempt registered rule rows in score.py, or register per-unit rows.
2. **Lifts held by one finger only.** The registered label needs two-finger contact. Some bowls are lifted 14-18 cm and carried with contact logged on one finger only, and count as failures. E-0038 moving: OURS 5 of 97 (4 on task 8), TV 0. Smoke: OURS-fast moving 1 of 10, TV-fast speed 0 2 of 10, TV-pause speed 0 1 of 10 (those three on task 8). Counting them moves E-0038's OURS - TV motion effect from +11.7 to +16.7 pp. The label is built as registered; analyze.py also prints the estimates with these lifts counted (no decision). Keep or change the label before the lock.
3. Two readings of the rule I had to choose: (a) the 10% launch / stuck gate covers the 8 decision cells, not the OURS-async reference, and one failing cell makes the experiment INCONCLUSIVE; (b) the sensitivity run removes a unit from a policy's four cells if any of those four had an event.

## Arms (10 cells; code/gen_jobs.py)
| arm | flags | per decision |
|---|---|---|
| OURS-fast / OURS-pause | sync, E 8, d 1 / d 24 | hold d, then actions 0-7 |
| TV-fast / TV-pause | sync, E 12, d 1 / d 24 | hold d, then actions 0-11 |
| OURS-async (reference) | async, E 8, 1 step (93%) or 2 | as in E-0038 |

Remaining differences between fast and pause, besides --d (no other flag, weight, seed or belt draw differs):
- The fast arms still hold 1 step (50 ms) per decision; the contrast is 24 against 1, not 24 against 0.
- During 24 steps the arm comes to rest before the plan starts; after 1 step it still has some motion.
- The pause arms close later (smoke, moving, median first close: OURS 10.9 s against 2.9 s, TV 8.5 s against 2.8 s), so they meet another phase of the same belt motion and fit fewer attempts into 60 s.
- analyze.py stops if any sync episode has a hold other than d or other than d + E steps between observations.

## Units
150 per cell, 30 per task, none dropped (results/m2_ranges.json, computed with the registered seeds, no policy run). Smallest span 6.0 cm (task 6). 47 of the 150 ranges differ slightly from E-0038's file, which used other seeds.

## Sanity
| check | result |
|---|---|
| E-0038 traces reproduced step by step (OURS async, TV pause; 10 panel units per arm, moving and speed 0) | pass: 39 of 40 episodes identical; the other (TV, moving, task 8, init 1) first differs by 0.0001 at step 64, same outcome |
| hold per decision | pass: 24 in every pause decision, 1 in every fast decision; 8 (OURS) and 12 (TV) actions per decision in both arms |
| label known answer on E-0038 (code/label_known.py) | pass: OURS 97 / 76 of 97, TV 88 / 56, effect +11.7 pp |
| label against my reading of 20 traces (read before seeing the labels; misses, drops, wrong objects) | 17 of 20. Two differences are one-finger lifts (point 2); one is a slip at about 3 cm that I had marked as borderline |
| analyzer known answers (code/test_analyze.py) | all pass: WIN, KILL, INCONCLUSIVE (5 ways), one-task carry, gate, sensitivity flip, missing cell refused, wrong hold refused, score.py row statuses |

## Smoke (launch.sh; 10 cells, tasks 0, 1, 2, 6, 8 x inits 40, 41, seeds 15000+; 50 jobs, 100 episodes, 0 missing)
First grasps of 10, then 60 s success of 10:
| | OURS-fast | OURS-pause | TV-fast | TV-pause | OURS-async |
|---|---|---|---|---|---|
| moving | 7, 10 | 6, 9 | 4, 6 | 5, 6 | 7, 9 |
| speed 0 | 10, 10 | 10, 10 | 8, 9 | 8, 10 | 10, 10 |

10 units per cell: not evidence for either hypothesis. Inits 40 and 41 are registered inits, run here with other seeds. Launch events: 1 (OURS-fast moving, after contact); stuck 0.

## Launcher
Resume tested both ways: simulated GPU loss (EXIT 4, finished jobs kept) and SIGKILL of the whole run; the same command then ran only the unfinished jobs and the finished files were unchanged. Named runs refuse seeds 19000-19999; `full` takes no arguments.

## Full run (after the lock)
`bash experiments/E-0039/code/launch.sh` from the project root in dlimp; after EXIT 0 `bash experiments/E-0039/code/finalize.sh`. 150 jobs, 1500 episodes. Estimate from smoke timings: 20-25 min wall, about 3 GPU-h (budget 10).

## What was built (code/)
- rt_eval_e39.py: E-0038's runner plus one logged field, the bowl and hand position at every observation (make_runner.py shows the patch). No behaviour change.
- first_grasp.py (label), label_known.py, analyze.py, test_analyze.py, gen_jobs.py, clearance_m2.py (inits 20-49, seeds 19000+). Launcher, pool, servers, mfam.py: copies of E-0038.
- Hand error at the first close = hand minus bowl, compared with the policy's own usual offset (median over its speed-0 good grasps on that task), against the bowl now, as last observed, and at the start.

## Notes
- The first build (async TV-fast with a special replan flag, label with a contact rule) was replaced after "Revision after review_1"; nothing of it is left in code/.
- Work dir /SSD/dl_imp_vla/work/E-0039 (out/repro2, out/smoke, out/rng, gl_nv). First reproduction run and resume-test outputs deleted. No servers or jobs left running. Nothing committed; prereg.md, review_1.md and E-0038 untouched.

## Full run (PI, 2026-12-18)
EXIT 0, 150/150 jobs, 1,500 episodes, nothing missing. Verdict KILL (results/full/stage.md), recomputed by the audit (pass). No verdict.json: scripts/score.py cannot score single-row rules (kit issue 261218-0857-project-7da2), so the registered analyzer and the audit are the record.

## Breakdown and outputs
- By policy, task and condition: audit.md section 1. By closing time, contact and hand speed: section 3. Hand position against bowl position, per cell and task, and retries: section 4 (post hoc).
- 60 s success, moving (of 150): OURS fast 134, pause 132, async 140; TV fast 115, pause 114.

## Against published work
Not compared by the audit. Published delay studies (process/frontier.md, VLALagBench) use fixed delays and controlled target paths, so their numbers are not comparable with a randomly reversing belt that stops on contact.

## Cleanup
Kept: /SSD/dl_imp_vla/work/E-0039/out/full (198 MB; cited by the audit) and its git-ignored copy.
