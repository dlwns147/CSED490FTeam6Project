# E-0027 smoke manifest

Units: 30 LIBERO-Plus Spatial Robot-init cells (ids in code/finalize.py:12-13). Smoke cells: 412 (BCall board failure g339/g338, teacher failed it in g360) and 270 (BCall board success). Split: none (one panel, no train/eval split).
Scorer: the prereg's `predictions` rows carry no `role: win|kill`, so `scripts/score.py` returns verdict `none`, no checks, no problems (smoke: results/smoke/score.out). The registered quantities are computed by code/finalize.py into per_unit.jsonl / metrics.json.

## Registered quantity -> computing function -> smoke rows
| quantity (prereg) | computed at | unit / arm | smoke rows |
|---|---|---|---|
| teacher_failure_rate_on_board_failures (primary 1; group teacher_perturbed) | code/finalize.py:121 (per_unit), :127-131 (value + task-clustered bootstrap, `boot_ci` :49) | one unit per g339 board-failure cell; majority failure of 3 perturbed draws (g360 draw 0 + new draws 1,2) | cell 412 (only g339 failure in the smoke cells) |
| teacher_nominal_failure_rate (primary 3; group teacher_nominal) | code/finalize.py:119 (per_unit), :125 | one unit per verified cell; majority failure of nominal draws 0,1,2 | cells 412, 270 |
| teacher_vs_student_pose_penalty_correlation (primary 2) | code/finalize.py:142-152 (`pearson` :41) | across cells; needs the BCall nominal-start panel (E-0024 / T01), `--bcall-nom FILE`; not available -> recorded `deferred` (prereg decision row "T01 nominal arm unavailable") | none |
| discordant counts, first-missed-milestone, g338 cross-check (secondary) | finalize.py:132-137 (discordant), :31 `stage`, :138, :101-103 + :127 (g338) | cells | 412, 270 |
| pair verification (sanity e) | finalize.py:86-99; results/smoke/pair_check.jsonl | per cell, all 3x3 pert/nom draw pairs | 412, 270 |
| sanity a, b (join, permutation), c (missing arm), complete panel, e | code/test_finalize.py (synthetic, 30 cells) | - | results/smoke/test_finalize.out |
| sanity c (checkpoint) / d (nominal success rate >= 0.5 warning) | see smoke.md | - | - |

## Rollouts
- pert draws 1,2 and nom draws 0,1,2: code/run_teacher.py:17 `PLAN`, command line built at :31-36 (`rt_run_plus.sh --policy remote --suite libero_spatial --v 0 --E 5 --d 0 --mode sync --task T --eps 1 --seed 5000 --init0 0 --noise_seed N --trace 1 [--armnom 1]`; same arguments as g360 apart from `--noise_seed` and `--armnom`).
- pert draw 0 = g360 file results/ref/g360/pi05Sp_Robot_sc5000_t<cell>.json (noise_seed 0, same arguments).
- Teacher server: code/serve_pi05_e27.py (copy of baselines/serve_pi05.py; only change: the unused feature-projection `np.load` is skipped because /SSD/dl_imp_vla/turbo_ft/pi05feat_spatial.npz is absent on gs09). Checkpoint /SSD/huggingface/lerobot/pi05_libero_finetuned.
- Known-answer reproduction of g360 draw 0: code/repro_check.py + repro_run.sh + repro_compare.py -> results/smoke/repro_compare.json.

## Launch commands and configuration
- smoke: `bash experiments/E-0027/code/sync_gs09.sh; ssh gs02-gs09 docker exec dlimp ... bash experiments/E-0027/code/smoke_run.sh` (gs09 GPU 7, port 10737, par 3); repro: code/repro_run.sh (port 10738, par 2).
- full: `bash experiments/E-0027/code/launch.sh` -> two detached jobs E-0027-full-s0 / -s1 (gs09 GPUs 6 and 7, ports 10750/10751, `--shard k/2`, par 3, 15 cells each, 75 rollouts each); finalize: `bash experiments/E-0027/code/finalize.sh` (pulls rollouts, writes results/per_unit.jsonl, outputs.jsonl, metrics.json, pair_check.jsonl, finalize.done), then `python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json`.
- Loaded configuration: no config files; the harness /SSD/dl_imp_vla/rt_run_plus.sh (-> rt_gate/rt_eval_exp.py) with the arguments above, env /SSD/dl_imp_vla/env (server) and env_plus (clients).
