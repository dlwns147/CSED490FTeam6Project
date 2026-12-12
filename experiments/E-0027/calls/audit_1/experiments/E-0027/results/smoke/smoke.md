# E-0027 smoke (exec_5, 2026-12-12, gs09 GPUs 6 and 7)
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0027): e3719f4a432d1eb6eb7dcca86dc97e5c992e61388d45e444a81d3bd804ea9774
Runs: E-0027-smoke7-c412 (GPU 6) and E-0027-smoke7-c270 (GPU 7): per cell all 6 rollouts (pert draws 0,1,2 + nom draws 0,1,2) through the production runner (run_teacher.py -> rt_run_e27.sh -> rt_eval_e27.py with --rtraj 1), 12 rollouts, 0 failed, exit 0 (logs results/smoke/E-0027-smoke7-c*.log, logs/); rerun E-0027-smoke7r-c412 (GPU 7, results/smoke/rerun/) = the same 6 rollouts of cell 412 again. Fix round 2 (launch_2.md) applied: (1) the rollout noise seed goes to the server with every request and the server re-seeds its torch/CUDA stream from (seed, step) before each chunk; (2) SCENE0 records the effective lighting + agentview camera config at reset (light_sha), finalize requires bodies, qpos and light digests on both sides.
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
| cell | arm | draw | ok | steps | stage (t_lift) |
|---|---|---|---|---|---|
| 412 | pert | 0 | True | 119 | none (56) |
| 412 | pert | 1 | False | 280 | pre_lift (None) |
| 412 | pert | 2 | False | 280 | post_lift (251) |
| 412 | nom | 0 | False | 280 | post_lift (93) |
| 412 | nom | 1 | False | 280 | post_lift (96) |
| 412 | nom | 2 | False | 280 | post_lift (95) |
| 270 | pert | 0 | True | 146 | none (121) |
| 270 | pert | 1 | True | 133 | none (47) |
| 270 | pert | 2 | True | 148 | none (43) |
| 270 | nom | 0 | True | 194 | none (164) |
| 270 | nom | 1 | True | 210 | none (185) |
| 270 | nom | 2 | False | 280 | post_lift (279) |

## Fix round 2 checks (exec_5)
| check | expected | actual |
|---|---|---|
| order invariance (results/smoke/order_test.json, code/order_test.py; one server, GPU 6): draws seed 5000 and 1005003, steps 0 and 1, sent interleaved (A0,B0,A1,B1) and sequentially reversed (B0,B1,A0,A1) | first chunks (and step-1 chunks) bit-identical across orders; the two draws differ | identical_across_orders true, max_abs_diff 0.0, seeds_differ true |
| planted g4: lighting-only mismatch (light_sha differs, identical descriptions, all else equal) | all 30 cells unverified, exit 1 | 30 unverified, rc 1 (PASS) |
| planted g5: light digest missing on both sides (other scene0 data present) | all 30 cells unverified, exit 1 | 30 unverified, rc 1 (PASS) |
| real rollouts: light_sha present and equal on all 12 rows | pair_check scene_state equal for 412 and 270 | 99cec2e03ce643a7 on all 12 rows; both cells verified, equal |
| finalize.sh smoke | exit 0, finalize.done | exit 0, finalize.done written; score.py verdict none, problems [] |
| test_finalize.py | all pass | ALL PASS (includes g4, g5) |

## Does cell 412 perturbed draw 0 reproduce across reruns? (smoke7 vs smoke7r, same code, same seeds)
| rollout | smoke7 ok / steps | smoke7r ok / steps | trace bit-identical |
|---|---|---|---|
| pert 412 n0 | success / 119 | success / 120 | no (max abs trace diff 0.057) |
| pert 412 n1 | fail / 280 | fail / 280 | no |
| pert 412 n2 | fail / 280 | fail / 280 | no |
| nom 412 n0 | fail | fail | no |
| nom 412 n1 | fail | success | no (outcome differs) |
| nom 412 n2 | fail | fail | no |
Pert draw 0 of 412: same outcome (success) and near-identical length in both reruns; 5 of 6 rollout outcomes agree between reruns, nom n1 does not. Traces are not bit-identical: the server-side noise is now fixed by (seed, step) and equal across client orders (order test), but the rest (concurrent clients on a shared GPU, MuJoCo/rendering float differences, other jobs on gs09) is not bit-reproducible. Previous smoke (old seeding, exec_4): pert 412 success/fail/fail, nom fail x3 (pert draw 0 outcome agrees; pert 1,2 and nom agree).
Smoke7 facts: 412 pert success/fail/fail (fail stage: see per_unit/outputs.jsonl), nom fail x3; 270 pert success x3 (146, 133, 148 steps), nom success, success, fail (194, 210, 280 steps).
Timing: smoke7 6 rollouts finished in ~730 s (270) and ~990 s (412) with par 6 after a ~70 s server start; the rerun (one job alone, but gs09 CPU shared with other users) took 1060 s -> 120-180 s per rollout per GPU; 90 rollouts per GPU = 3-4.5 h wall, 6-9 GPU-h in total (cap 8): the upper end exceeds the cap.
