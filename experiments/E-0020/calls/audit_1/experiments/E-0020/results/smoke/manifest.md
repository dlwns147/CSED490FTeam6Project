# E-0020 smoke manifest (call 3, fix round; code hash 9807b7ae44760d0558c4e30b0ad4fa69c8fd2dc492a4fdc6b97efc6c8f3d6ead)

Checkpoint: `t2_obj_hmix_unp.pt` (md5 613b5355e0d6dc9b4c057a93f49f2e01 on the gs09 copy /SSD/sj_dl_imp/dl_imp_vla/ckpt and the cluster copy; the gs11 original had no md5 recorded in the prereg or code, so identity with the gs11 run is by the same file name plus the bit-identical rollouts below).

## Registered quantities and where they are computed (line numbers in code/)
| quantity / row | computed at | scorer | units, split | smoke rows carrying it |
|---|---|---|---|---|
| first_action_switch_fraction, layout0 / layout1 (prediction rows, `above 0.5`, no role) | score_nameprobe.py:77 `score_rec` (hit :29, disp1 :25, closure cutoff :24 `exec_win` -> namewin.py:10, controller clip + 0.05 scale namewin.py:15); per task in finalize.py:83 | scripts/score.py (rows have no role: checks []) | task, layout; breakdown task / layout (`by`) | per_unit.jsonl first_action_switch_fraction |
| 8-action-sum switch (closure-truncated window) | score_nameprobe.py:27 `disp8` | finalize.py | same | first_action_switch_fraction_8act, closure_truncated_fraction, n_exec_actions_of_8 |
| reset decision, matched 1- and 8-action results, moving minus reset (paired; open when a reset replay is invalid) | `nr` record rt_eval_probe2.py:741 (`NR=_mk()`); finalize.py:107-115 (reset_switch_1act / _8act, moving_minus_reset_1act / _8act, reset_closure_truncated), per_unit rows finalize.py:93-96 | finalize.py | same | reset_first_action_switch_fraction(_8act), moving_minus_reset_switch(_8act) |
| eligibility (>= 2 mm from reset, pre-close, bearings >= 15 deg) | rt_eval_probe2.py:742 (`_el`) | finalize.py counts exclusions | per episode | finalize_summary.json |
| record check: queue index, ALL SEVEN clipped factual components of the 8-action window within 1e-5 (normalised), queued prefix equal to the executed commands (EXE log, rt_eval_probe2.py:732 / :1051), views, history, poses, noise state | rt_eval_probe2.py:724-735 `_mk`; finalize.py:18 `check_rec` | finalize.py | every captured record | record_check.jsonl (23 records, max replay 0.0, max prefix-vs-executed 0.0) |
| executable window selection (chunk[i : i+8], i = t_arr - t_req) | namewin.py:6 `select_window`, used by rt_eval_probe2.py:363, :726, expert_gate.py and the planted tests | - | - | records `qA`, `qB`, `fact`, `replay` |
| ExpertP gate: same restored decisions (state set must equal the learner's record-ok set), shared noise (same seed for both names), recorded index, same 8-action window, 1-action and 8-action qualification separately | expert_gate.py:34 `main`; serve_pi05_e20.py (`seed`); finalize.py:143 `load_exp`, :158 `verdict` | finalize.py reads expert_gate*.json | per sidecar state | expert_gate.json, expert_gate_last.json (1 task: not a qualification) |
| last eligible pre-close decision + horizon trend keyed by captured decision index k (episodes valid at every requested index, lost count) | rt_eval_probe2.py:742-758 (`NL`, `SER`); finalize.py:126-139 | finalize.py | per episode | series.jsonl, finalize_summary.json `horizon_trend_by_J`, `per_decision_index` |
| panel key set: exact (layout, task, reset, seed), duplicates rejected | finalize.py:41 `panel_check` | finalize.py (done marker) | per layout | finalize_summary.json `panel` |
| planted controls (prefix + opposed post-prefix -> switch; queued action scored -> no switch; duplicate -> 0; sub-floor; controller clip; closure cutoff; production bounds) | score_nameprobe.py:37 `controls` | itself | synthetic | results/smoke/test_scorer.out |
| decision cases and known-answer contrasts | test_finalize.py -> finalize.py + score.py | same scripts as the full run | synthetic captures | results/smoke/test_finalize.out (38 rows after call 4) |

## Launch commands
- Smoke chain (gs09 dlimp, GPUs 4, 5): `bash code/smoke_run.sh` = `code/smoke_cap.sh` (capture, jobs E-0020-smoke5) then `code/expert_run.sh results/smoke 4 10321` (E-0020-smoke5-expert); synced with `code/sync_gs09.sh`.
- Smoke finalize (login node, launch-free): `SUB=results/smoke TASKS=1 EPS=2 bash code/finalize.sh` (pull -> finalize.py -> score.py); exits 2 by design: the smoke panel has 3 of 10 episodes, so the key-set check refuses finalize.done.
- Full run: `bash code/launch.sh` (4 capture workers code/cap_worker.sh over code/full/*.jobs + 1 expert driver code/expert_driver.sh), then `bash code/finalize.sh`.

## Loaded files
experiments/E-0020/code/{rt_eval_probe2.py, namewin.py, serve_pi05_e20.py, expert_gate.py, score_nameprobe.py, finalize.py}; /SSD/dl_imp_vla/renv.sh, /SSD/dl_imp_vla/env/bin/python, ckpt t2_obj_hmix_unp.pt, camframe.py (rt_gate), pi0.5 lerobot/pi05_libero_finetuned (served), open_clip RN50.

## Call 4 additions (hash 9807b7ae44760d0558c4e30b0ad4fa69c8fd2dc492a4fdc6b97efc6c8f3d6ead)
- Replay identity: finalize.py `check_rec` compares namewin.py `controller_input` (all 7 components clipped to [-1,1]) of replay and fact; pre-close eligibility: rt_eval_probe2.py `_el` (`NW.first_action_closes(plan[_i])`, decided before the name queries) and finalize.py `check_rec` `pre_close_ok`.
- First-action score: score_nameprobe.py `disp1` (first returned action, no cutoff); `disp8` keeps `cut_at_closure`.
- Expert rows: expert_gate.py rows carry horizon, t_req, cap_id (recomputed from the sidecar by namewin.py `capture_id`), index i, seeds; duplicates rejected; finalize.py `load_exp` matches (cell, task, ep, horizon) -> (t_req, cap_id, i, seeds) with the learner records.
- Panel gate: finalize.py `verdict(..., panel)` gives "open: panel ..." for all four horizon actions of a layout whose `complete_panel` is false. Trend denominator: finalize.py `ne` = distinct captured panel episodes.

## Call 5 additions (hash 975f589828af3b50e2a9ab3bcf33aaf8c71181946ec961a2f64766b92e8d3b59)
- capture id: code/namewin.py:26 `capture_id` (names, ee, posA, posB, images, states, RNG state, t_req, i); written in rt_eval_probe2.py (`_sc['cap_id']=NW.capture_id(_sc)`, sidecar and record).
- record check: code/finalize.py:15 `check_rec` (id recomputed from the sidecar; sidecar A, B, ee, posA, posB equal the learner record); expert rows: code/expert_gate.py recomputes the id with the same fields.
- planted case: code/test_finalize.py (posswap, row after the sidecar case); results/smoke/test_finalize.out, 40 PASS. Smoke job E-0020-smoke7, same commands (code/smoke_run.sh), no config files changed.
