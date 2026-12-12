# E-0027 smoke manifest (exec_5, code hash e3719f4a432d1eb6eb7dcca86dc97e5c992e61388d45e444a81d3bd804ea9774)

Units: 30 LIBERO-Plus Spatial Robot-init cells (code/finalize.py:12-13). Smoke cells: 412 (BCall board failure g339/g338) and 270 (BCall success), 6 rollouts each (pert 0,1,2; nom 0,1,2). Split: none. Scorer: the prereg's predictions carry no role win|kill, so scripts/score.py gives verdict none, problems [] (results/smoke/score.out); registered quantities are computed by code/finalize.py into results/smoke/metrics.json and per_unit.jsonl.

## Registered quantity -> computing code -> smoke rows
| quantity | computed at | smoke rows |
|---|---|---|
| teacher_failure_rate_on_board_failures (primary 1) | code/finalize.py:135 (per_unit), :141 loop (value + task-clustered bootstrap boot_ci :50) | cell 412 |
| teacher_nominal_failure_rate (primary 3) | code/finalize.py per_unit block (:130-140) and :141 loop | cells 412, 270 |
| teacher_vs_student_pose_penalty_correlation (primary 2) | finalize.py:162 block, pearson :42; deferred without results/bcall_nom.json | deferred (no T01 panel) |
| secondary: discordant counts, stages (stage :31), g338 cross-check | finalize.py :141-165 | 412, 270 |
| pair verification (sanity e) | finalize.py:84 block (digests nonrobot_bodies_sha, nonrobot_qpos_sha, light_sha must be non-empty on both sides and equal; `DIG`/`have` lines) -> results/smoke/pair_check.jsonl | both cells, 3x3 pairs, scene0 equal |
| effective lighting + agentview camera config at reset (fix 2) | code/rt_eval_e27.py: `_LIGHT` dict (sim.model light_* arrays + agentview cam_pos/cam_quat) and SCENE0['light'], ['light_sha'] (written next to SCENE0=dict( at the --rtraj block) | every rollout row (light_sha 99cec2e03ce643a7 in all 12) |
| per-rollout teacher noise (fix 1) | client code/rt_eval_e27.py RemoteP._seed/plan (seed=A.seed+ep+1000003*noise_seed, step=request counter, sent with reset and every action request); server code/serve_pi05_e27.py: torch.manual_seed(seed*100003+step) before each predict_action_chunk | results/smoke/order_test.json (order invariance), smoke7 vs smoke7r reruns |
| sanity a, b, c(missing arm), f/f2/f3 (scene0), g, g2, g3, g4 (lighting-only mismatch), g5 (light digest missing on both sides), h, i, j, k | code/test_finalize.py (synthetic) -> test_finalize.out | - |

## Rollouts
- All 6 draws per cell: code/run_teacher.py PLAN (pert 0,1,2; nom 0,1,2), command built in cmd(): rt_run_e27.sh --policy remote --suite libero_spatial --v 0 --E 5 --d 0 --mode sync --task T --eps 1 --seed 5000 --init0 0 --noise_seed N --trace 1 --rtraj 1 [--armnom 1]. rt_run_e27.sh -> rt_eval_e27.py (copy of E-0024's rt_eval_e24.py: --rtraj records scene0).
- Teacher server: code/serve_pi05_e27.py (copy of baselines/serve_pi05.py without the unused feature-projection load). g360 is not used by finalize any more.

## Launch commands and configuration
- smoke: code/sync_gs09.sh, then smoke_run.sh GPU PORT CELL inside dlimp on gs09 (E-0027-smoke7-c412: GPU 6 port 10760 cell 412; E-0027-smoke7-c270: GPU 7 port 10761 cell 270; par 6); rerun of 412: code/smoke_run_r.sh 7 10762 412 (E-0027-smoke7r-c412, output results/smoke/rerun/); order test: code/order_test.py PORT against serve_pi05_e27.py on GPU 6 port 10790.
- full: bash experiments/E-0027/code/launch.sh -> E-0027-full-s0 / -s1 (gs09 GPUs 6, 7, ports 10750/10751, shard k/2, par 6, 15 cells = 90 rollouts each); then bash experiments/E-0027/code/finalize.sh and python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json.
- configuration: no config files; env /SSD/dl_imp_vla/env (server) and env_plus (clients) via renv.sh.
