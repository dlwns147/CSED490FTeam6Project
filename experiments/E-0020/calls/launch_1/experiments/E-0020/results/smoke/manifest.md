# E-0020 smoke manifest

Checkpoint: `t2_obj_hmix_unp.pt` (md5 613b5355e0d6dc9b4c057a93f49f2e01 on the gs09 copy /SSD/sj_dl_imp/dl_imp_vla/ckpt and the cluster copy; the gs11 original had no md5 recorded in the prereg or code, so identity with the gs11 run is by the same file name plus the bit-identical rollouts below).

## Registered quantities and where they are computed
| quantity / row | computed at | scorer | units, split | smoke rows carrying it |
|---|---|---|---|---|
| first_action_switch_fraction, decorrelated_layout0 / layout1 (prediction rows, `above 0.5`, no role) | code/score_nameprobe.py:57 `score_rec` (hit :23, disp1 :21), aggregated per task in code/finalize.py (per-task rows) | scripts/score.py (rows have no `role: win/kill`, so it reports `checks: []`, verdict `none`) + code/finalize.py decision | unit = task (task-weighted mean of episode switch; episode switch = mean of 4 noise draws), 10 tasks per layout, no split | results/smoke/per_unit.jsonl (task 0, both layouts) |
| 8-action-sum switch (historical floor) | code/score_nameprobe.py:22 `disp8` | finalize.py | same | per_unit.jsonl metric first_action_switch_fraction_8act |
| reset decision, moving minus reset (paired) | `nr` record from code/rt_eval_probe2.py:739 (`NR=_mk()`); series `ser` :754-757, finalize.py | finalize.py | same units | reset_first_action_switch_fraction, moving_minus_reset_switch |
| eligibility (>= 2 mm from reset, pre-close, bearings >= 15 deg) | code/rt_eval_probe2.py:731-757 (inside the arrival block; `_el` flag at :741) | finalize.py counts exclusions | per episode | results/smoke/finalize_summary.json |
| record check: queue index, clipped factual action within 1e-5 (normalised units), queued prefix, both views, history, poses, flow-noise state | code/rt_eval_probe2.py:724-738 `_mk` (fact, replay from the saved pre-plan RNG state, prefix) + sidecar npz (:747); checked at code/finalize.py:16 `check_rec` | finalize.py | per episode | results/smoke/record_check.jsonl |
| ExpertP gate (H >= 0.75, paired switch >= 0.60, >= 8 tasks per layout) | code/expert_gate.py:35 `main`; server code/serve_pi05_e20.py | finalize.py reads expert_gate.json | per sidecar state | results/smoke/expert_gate.json (3 states; not a qualification) |
| last eligible pre-close decision: first_action_switch (last), last_minus_first, last_minus_reset, first_equals_last | capture `NL=_cur` rt_eval_probe2.py:754 (overwritten at every later eligible, pre-closure decision; sidecar `expL_*` :755); scoring code/finalize.py (`LL` block, per-task rows; layout-level `last_switch_1act` etc.) via S.score_rec (score_nameprobe.py:57) | finalize.py | same units (task-weighted) | per_unit.jsonl metrics last_* (3 episodes) |
| horizon trend (episodes eligible at every compared ordinal, lost count) | `ser` list rt_eval_probe2.py:754-757; finalize.py `horizon_trend_by_J` (J ordinals, n_episodes, n_lost, mean switch by ordinal, task-clustered slope CI) and results/series.jsonl (one row per eligible and record-ok decision) | finalize.py | per episode / task | finalize_summary.json, series.jsonl |
| ExpertP gate at the last decision | code/expert_gate.py (arg 4 `expL`) -> expert_gate_last.json; consumed by finalize.py `--expert_last` (`last_action`) | finalize.py | per sidecar state | results/smoke/expert_gate_last.json |
| planted controls (opposed directed -> switch; duplicated command -> 0; sub-floor -> non-switch) | code/score_nameprobe.py:26 `controls` | itself | synthetic | results/smoke/test_scorer.out |
| decision rule (interval vs 0.50; expert fails -> open; missing arm) | code/finalize.py (`dec` block) | finalize.py + `--done` | per layout | code/test_finalize.py -> results/smoke/test_finalize.out (17 cases incl. last-decision contrast, trend, last gate fail / missing, last replay bad) |

## Launch commands
- Smoke capture: `bash code/smoke_cap.sh` inside dlimp on gs09 (GPUs 4, 5), then `bash code/pull_gs09.sh results/smoke/cap`.
- Smoke expert: `bash code/expert_run.sh results/smoke 4` (serves once, runs expert_gate.py for `exp` and `expL` sidecars) inside dlimp on gs09.
- Smoke finalize: `python3 code/finalize.py --cap results/smoke/cap --out results/smoke --expert results/smoke/expert_gate.json --expert_last results/smoke/expert_gate_last.json --tasks 1 --eps 2`; `python3 scripts/score.py experiments/E-0020 --results results/smoke`.
- Full run: `bash code/launch.sh` (4 capture workers code/cap_worker.sh over code/full/*.jobs, 1 expert driver code/expert_driver.sh); then `bash code/finalize.sh`.

## Loaded files
experiments/E-0020/code/{rt_eval_probe2.py, serve_pi05_e20.py, expert_gate.py, score_nameprobe.py, finalize.py}; /SSD/dl_imp_vla/renv.sh (MuJoCo/EGL env), /SSD/dl_imp_vla/env/bin/python, ckpt/t2_obj_hmix_unp.pt, /SSD/huggingface/lerobot/pi05_libero_finetuned (ExpertP), LIBERO object suite resets 60-64, seed 9500. Run checkout on gs09: /NAS/SJ/POSTECH/dl_imp/project.
