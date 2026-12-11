# E-0027 smoke manifest (exec_4, code hash 26732b1d2291f8813fc740c87c2ca3a83176fe36404d7ea410581090c4993add)

Units: 30 LIBERO-Plus Spatial Robot-init cells (code/finalize.py:12-13). Smoke cells: 412 (BCall board failure g339/g338) and 270 (BCall success), 6 rollouts each (pert 0,1,2; nom 0,1,2). Split: none. Scorer: the prereg's predictions carry no role win|kill, so scripts/score.py gives verdict none, problems [] (results/smoke/score.out); registered quantities are computed by code/finalize.py into results/smoke/metrics.json and per_unit.jsonl.

## Registered quantity -> computing code -> smoke rows
| quantity | computed at | smoke rows |
|---|---|---|
| teacher_failure_rate_on_board_failures (primary 1) | code/finalize.py:135 (per_unit), :141 loop (value + task-clustered bootstrap boot_ci :50) | cell 412 |
| teacher_nominal_failure_rate (primary 3) | code/finalize.py per_unit block (:130-140) and :141 loop | cells 412, 270 |
| teacher_vs_student_pose_penalty_correlation (primary 2) | finalize.py:162 block, pearson :42; deferred without results/bcall_nom.json | deferred (no T01 panel) |
| secondary: discordant counts, stages (stage :31), g338 cross-check | finalize.py :141-165 | 412, 270 |
| pair verification (sanity e) | finalize.py:84 block -> results/smoke/pair_check.jsonl | both cells, 3x3 pairs, scene0 equal |
| sanity a, b, c(missing arm), f/f2/f3 (scene0), g, h, i, j, k | code/test_finalize.py (synthetic) -> test_finalize.out | - |

## Rollouts
- All 6 draws per cell: code/run_teacher.py PLAN (pert 0,1,2; nom 0,1,2), command built in cmd(): rt_run_e27.sh --policy remote --suite libero_spatial --v 0 --E 5 --d 0 --mode sync --task T --eps 1 --seed 5000 --init0 0 --noise_seed N --trace 1 --rtraj 1 [--armnom 1]. rt_run_e27.sh -> rt_eval_e27.py (copy of E-0024's rt_eval_e24.py: --rtraj records scene0).
- Teacher server: code/serve_pi05_e27.py (copy of baselines/serve_pi05.py without the unused feature-projection load). g360 is not used by finalize any more.

## Launch commands and configuration
- smoke: code/sync_gs09.sh, then smoke_run.sh GPU PORT CELL inside dlimp on gs09 (GPU 6 port 10760 cell 412; GPU 7 port 10761 cell 270; par 6).
- full: bash experiments/E-0027/code/launch.sh -> E-0027-full-s0 / -s1 (gs09 GPUs 6, 7, ports 10750/10751, shard k/2, par 6, 15 cells = 90 rollouts each); then bash experiments/E-0027/code/finalize.sh and python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json.
- configuration: no config files; env /SSD/dl_imp_vla/env (server) and env_plus (clients) via renv.sh.
