status: done        # verdict KILL (results/verdict_record.json)

# Report E-0041
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/make_e41.py (builds rt_eval_e41.py from E-0040 rt_eval_e40.py), rt_eval_e41.py, score41.py, gen_jobs41.py, jobs_smoke.txt, jobs_full.txt, pool.sh, run_job.sh, servers.sh, launch.sh, finalize.sh, build_outputs.py, ref_run.sh
- [x] sanity test: 7/7 fixtures pass (results/fixtures.txt); E-0040 dev re-score b - c = 0/40 (results/e40_rescore/)
- [x] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs; problems []; results/smoke/smoke.md, manifest.md; code hash bc4f85946bba66f39ecd22c611371749ec1a1f055be47d0e22b5fa71eb42936f)
- [x] full run launched: E-0041-full (pid 688467 on gs09 in dlimp, 20 jobs, 4 lanes on GPUs 4-7, started 2026-12-13 ~09:50 host time epoch 1797122987); pi0.5 servers E-0041-servers (pids in gs09 /SSD/dl_imp_vla/work/E-0041/out/servers.pids)
- [x] done: finalize.sh ran, results/per_unit.jsonl complete (1000 rows), verdict.json written by scripts/score.py (problems [], lock_ok true)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->
From audit_1 (pass): no published target (published: []). RoboRecover (arXiv:2609.28952) evaluates recovery from replayed deviation states, not this endogenous trigger; pi0.5 and LIBERO report no moving-receptacle takeover contrast -> not comparable. Open: selective recovery, board deployment, native pi0.5 on F3.

## Calls
- 2026-12-13 · call 1: copied E-0040 code, wrote make_e41.py (episode index = init state so seeds are E-0035's 8000+100*task; branch-state check at the first request after restore for b and c; per-request delay log; snapshot info), score41.py (analyzer of record), job lists, launch/finalize scripts; ran fixtures, E-0040 re-score, smoke (12 cells) and the N reference run, launched the 200-cell run detached. Changed files: only under experiments/E-0041/ (code/, results/, jobs.jsonl, report.md). Nothing outside it changed; no kit, project code or shared helper edited.
- 2026-12-13 · call 2 (finalize): confirmed the 4 pi0.5 server pids (677067-70) were gone and out/full.done = `0 1797122987 1797125895`; ran code/finalize.sh and scripts/score.py (no missing or invalid cells, no rerun); filled this report; removed the gs09 work dir. Changed files: experiments/E-0041/{results/*, verdict.json, jobs.jsonl (E-0041-full end line by finalize.sh), report.md}. Nothing outside it.


## Breakdown and outputs
**Decision of record** (results/verdict_record.json, score41.py; score.py agrees): 200 scheduled cells, 121 eligible (branch point exists), none missing, branch-state check 0 bad of 242 (b and c), mean b - c = 0.03 (6/200), 95% CI [-0.02, 0.085], verdict **KILL**. Successes on the 121 eligible cells: a 30, b (pi0.5 teacher from the snapshot) 37, c (N from the snapshot) 31.

| task | eligible | a | b | c | b - c |
|---|---|---|---|---|---|
| 0 | 11 | 6 | 4 | 6 | -2 |
| 1 | 11 | 4 | 6 | 4 | +2 |
| 2 | 12 | 0 | 2 | 0 | +2 |
| 3 | 7 | 3 | 4 | 4 | 0 |
| 4 | 5 | 1 | 0 | 1 | -1 |
| 5 | 17 | 1 | 3 | 1 | +2 |
| 6 | 11 | 2 | 6 | 2 | +4 |
| 7 | 12 | 3 | 3 | 3 | 0 |
| 8 | 19 | 8 | 7 | 8 | -1 |
| 9 | 16 | 2 | 2 | 2 | 0 |
| all | 121 | 30 | 37 | 31 | +6 |

Per task b - c is positive in 4 tasks (1, 2, 5, 6), zero in 3, negative in 3 (0, 4, 8); task 6 (+4) carries the largest share. Per-task counts are small (5-19 cells), so no per-task claim holds alone.

**Rescues** (results/secondary.json, 30 cells where b and c differ): 18 teacher-only (b succeeds, c fails), 12 N-only (c succeeds, b fails). Gross teacher-only rescues (b succeeds where the uninterrupted a failed): 18 of 18. Net 18 - 12 = 6.
- Teacher-only, steps branch to success (b): 64, 150, 575, 844, 333, 326, 12, 181, 534, 210, 293, 238, 394, 322, 327, 534, 49, 57 (median ~ 299). Re-grasps in b: 2, 4, 8, 23, 10, 7, 1, 2, 5, 3, 8, 6, 10, 5, 11, 4, 1, 3; the failing c arm had 5-54 re-grasps (median ~ 29) and never succeeded.
- N-only, steps branch to success (c): 336, 167, 28, 401, 123, 170, 189, 309, 87, 193, 30, 734 (median ~ 180); c re-grasps 1-17 (most 1-3); the failing b arm made 0-34 re-grasps (median ~ 22).
- Release offset (roff, the snapshot's offset): teacher-only cells span -0.085 to +0.08; N-only cells span -0.035 to +0.08; no separation by sign or size is visible. Full per-cell list (cell, kind, a/b/c outcome, steps, re-grasps, roff, plan arrivals) in results/secondary.json.

**c vs a agreement**: 118/121 (97.5%); the 3 disagreements are cells t3_i24, t4_i34, t4_i39 (a restored-snapshot suffix of N need not repeat the uninterrupted run exactly).

**Branch-state check**: 242/242 (b and c, each cell) match at the first request after restore (snapshot obs hash and state equal; chk_bad = []).

**Delay law check**: b delay histogram over all requests (steps): 2 -> 7178, 3 -> 5026, none outside {2, 3} (mean 2.41 steps; registered law 2 or 3). c (N) delays: 1 -> 11608, 2 -> 862 (native N latency, not the pi0.5 law), a mean 1.07.

**Failure types** counted from outputs.jsonl: in every failing cell the episode ends without success (no crash); failing arms in the rescue cells show many re-grasps and plan arrivals after the branch (about 130-138 in the examples read), not a systematic failure-type count. Examples (results/secondary.json): win for b, cell [1,25]: a fails (36 re-grasps), b succeeds 64 steps after the branch with 2 re-grasps, c fails identically to a (36 re-grasps). Loss for b, cell [1,29]: a and c succeed 28 steps after the branch with 1 re-grasp, b fails with 20 re-grasps and 133 plan arrivals. For c: win [9,41] (c succeeds in 734 steps, 1 re-grasp, b fails with 29 re-grasps); loss [6,34] (c fails with 44 re-grasps, b succeeds in 238 steps with 6).

## Deviations from the prereg
None known. Arm b has no separate unmodified whole-episode pi0.5 reference run (smoke.md). The registered analysis (score41.py, `--sched registered`) was used unchanged.

## Problems / what a fix round needs
- None blocking. gs09 cannot write this jobs.jsonl: the E-0041-servers and smoke end lines were added by hand earlier; the E-0041-full end line came from finalize.sh.
- outputs.jsonl records delays, branch-state check, holds and action logs per cell and arm; no logits or margins were checked in this call.

## Cleanup
- Deleted: gs09 /SSD/dl_imp_vla/work/E-0041 (code, out, smoke, srv; results pulled to results/raw, results/rawjson first). The 4 pi0.5 servers were already stopped (pids 677067-70 absent).
- Left on purpose: results/raw, results/rawjson, actlog (cited by the report and the audit).
