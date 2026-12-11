# E-0027 smoke (exec_4, 2026-12-12, gs09 GPUs 6 and 7)
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0027): 26732b1d2291f8813fc740c87c2ca3a83176fe36404d7ea410581090c4993add
Runs: E-0027-smoke6-c412 (GPU 6) and E-0027-smoke6-c270 (GPU 7): per cell all 6 rollouts (pert draws 0,1,2 + nom draws 0,1,2) through the production runner (run_teacher.py -> rt_run_e27.sh -> rt_eval_e27.py with --rtraj 1), 12 rollouts, 0 failed, exit 0 (logs results/smoke/E-0027-smoke6-c*.log, logs/). Superseded: smoke5 (stale old-smoke rollouts on gs09 were skipped by the resume check; discarded, rerun clean as smoke6).
Runner change (PI decision a): code/rt_eval_e27.py = copy of E-0024/code/rt_eval_e24.py (itself rt_gate/rt_eval_exp.py plus --rtraj logging; policy/env unchanged), code/rt_run_e27.sh = E-0024 wrapper pointing to it; run_teacher.py passes --rtraj 1 and runs pert draws 0,1,2 (g360 not used any more). Every row carries scene0 (non-robot body and qpos sha, observation hash, arm qpos).

## Sanity tests
| test | expected | actual | tolerance / status |
|---|---|---|---|
| (a) planted 5 discordant cells | exactly the 5 planted | 5, identical set | exact; PASS (test_finalize.out) |
| (b) permuted teacher outcomes | rate 0.5 -> 0.4 | 0.4 | 1e-9; PASS |
| (c) teacher checkpoint identity (PI decision b: accepted as the identity record) | hash equals source record | model.safetensors sha256 877b3ec1130548b69af7f8aeef3ec9d3fc7738040f0b9beb490857ec970997ae; gs09 download revision 7152f13e34c6c115d808aea0e5d08aca74eac14b = gs11 HF ref; sha256 = HF LFS etag. Caveat: no distillation config/log records a teacher revision or hash | accepted by PI; caveat stands |
| (d) teacher nominal success on the 2 smoke cells | >= 0.5 (below = warning) | 412: 0/3; 270: 3/3 -> 3/6 = 0.5 | 2 cells only; warning evaluated on the 30-cell run |
| (e) pair check, real rollouts | both cells verified: instruction/view/initstate, args, target start, z0, arm start differs, scene0 shas equal for all 3x3 pert/nom draw pairs | 412: verified, scene_state [equal]; 270: verified, [equal] (pair_check.jsonl; scene shas 412: fe4002.../0c30cf..., 270: af115b.../4c1e83..., identical across all 6 draws) | exact; PASS |
| finalize.sh smoke | both cells verified, finalize.done written, exit 0 | n_cells 2, unverified [], complete true, finalize.done present (run_ids list empty: smoke rollouts are not jobs.jsonl full-run ids), exit 0 | PASS |
| score.py --results results/smoke | no problems | verdict none, problems [], lock_ok true (prereg rows carry no role) | PASS |

## Known-answer contrast
test_finalize.py (21+2 checks, ALL PASS, synthetic 30 cells, now with pert draw 0 as a rollout carrying scene0): teacher perturbed fails 5 of the 10 planted BCall-failure cells, nominal fails 0 -> teacher_failure_rate_on_board_failures 0.5, teacher_nominal_failure_rate 0.0, penalty/correlation r = +0.7 and -0.7 for the reversed sign (exact formula values).

## Decision cases (finalize.py / finalize.sh)
complete verified panel -> exit 0 + finalize.done (f3); scene0 missing on the perturbed rows (old g360-style) -> all cells unverified, exit 1, no done (f2); scene0 missing on nominal rows (f), scene sha differs (g3), instruction/view differ (g, g2) -> excluded; one missing arm draw -> exit 1, no done; missing g339/g338 record -> incomplete (h, h2); correlation deferred when no T01 panel (j3), partial (j, j2). All PASS. Real smoke: both cells verified.

## Smoke facts (recorded, no inference)
| cell | arm | draws ok (0,1,2) | stage of failures | steps |
|---|---|---|---|---|
| 412 (BCall board failure) | pert | success, fail, fail | 2 pre_lift (no t_lift) | 121, 280, 280 |
| 412 | nom | fail, fail, fail | pre_lift, post_lift (t_lift 93), post_lift (245) | 280 x3 |
| 270 (BCall success) | pert | success x3 | - | 88, 84, 137 |
| 270 | nom | success x3 | - | 261, 252, 213 |
Pert draw 0 of cell 412 succeeded here (g360 draw 0 failed; the earlier smoke found the rerun trace not bit-identical to g360, and draws 1,2 gave success then; outcomes vary across reruns of the same noise seed/draw).
Timing: 6 concurrent clients on one server per GPU, 6 rollouts finished in 590 s (270) and 860 s (412) after a ~75 s server start -> ~130 s/rollout/GPU. Full run: 90 rollouts per GPU = ~3.3 h wall per GPU = ~6.5 GPU-h in total (cap 8; wall cap 12 h), at par 6 (launch.sh updated from par 3).
