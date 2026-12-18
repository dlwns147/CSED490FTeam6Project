# Manifest (E-0043 stage S, code hash d2805ea695bcecf9d1edb0d27b4206825079bd869a2613b2abe5a46a632b29e6)
Launch: `bash experiments/E-0043/code/launch.sh full` (after the lock; `launch.sh dry5 --dry 1 --tasks 1,6` for this smoke), then `bash experiments/E-0043/code/finalize.sh full`. Loaded files: results/config.json, units.json, ranges.json, tv_pi_ms.json, tv_pi_ms_rel.json (all hashed into CODE_REV by launch.sh).
Smoke run: `bash experiments/E-0043/code/smoke.sh` (results/smoke/smoke.out).
| registered quantity | computed at | scorer / data | smoke rows |
|---|---|---|---|
| episode time, T = solved / total time per minute | code/analyze.py `load` (q[k]['s'], 'ok') and `rate` | analyze.py reads results of rt_eval_e43.py | results/smoke/per_unit.jsonl metrics success_60s, episode_s |
| R = T(OURS)/T(TV), Dy = Y(OURS) - Y(TV), moving | code/analyze.py `contrast` (X = OURS, Y = TV; ratio = rate(X)/rate(Y), diff = X.ok - Y.ok) via `main` C['OURS / TV | mov'] | 95% two-level bootstrap `Boot`, 20000, seed 20261218 | stage.json contrasts |
| per-panel ordered verdict (LOSS, then WIN, else OPEN) | code/analyze.py `panel` | same | stage.json panel_verdicts |
| rule: SIM-LOSS if full panel LOSS; SIM-WIN only if both panels WIN; else OPEN | code/analyze.py `verdict`, used in `main` (V) | scripts/score.py reads rule_win / rule_loss rows (`unit: rule`) | per_unit.jsonl rows metric rule_win / rule_loss, groups OURS and TV |
| leave-one-task-out | analyze.py `main` loo | same bootstrap | stage.json leave_one_task_out |
| T(TV0)/T(TV), T(OURS)/T(TV0) (no cause sentence) | analyze.py `main` ratios_moving | same | stage.json ratios_moving |
| delay of TV / TVX per decision | code/make_runner.py (patched into rt_eval_e43.py: DDF draw with u = DMR.random()) with --dd_file from code/gen_jobs.py `DF(k)`; allowed steps checked in analyze.py `load` ('delay rule', 'delay file') | tv_pi_ms_rel.json (TV), tv_pi_ms.json (TVX) | result files args.dd_file |
| TV checkpoint | results/config.json board_checkpoint; gen_jobs.py ARM; analyze.py `load` 'checkpoint' (rck) | -- | args.rck |
| units, seeds | code/gen_jobs.py `chunks`, seed = seed_base + 100 task + init0 | results/units.json | analyze.py `load` 'seed' |
| ratio of ratios, moving over speed 0 (secondary) | code/analyze.py:122 (`rr`, `sec`), est = R(mov) / R(s0), interval of the same draws | same bootstrap `Boot` | stage.json secondary.ratio_of_ratios {est, ci}; stage.md line "Ratio moving over ratio at speed 0" |
| success-margin claim: SIM-WIN licenses it against released TurboVLA only, whatever the OURS / TVX interval is; the TVX ratio and success-difference intervals are printed separately as descriptive, the flag tvx_interval_reaches_1 is kept | code/analyze.py:145 (`claim`, with `xm` / `xr` from contrast 'OURS / TVX | mov' on the line before: claim_scope constant CLAIM_WIN; ours_over_tvx_ci, ours_minus_tvx_success_ci_pp, tvx_interval_reaches_1 = lower(OURS / TVX ratio) <= 1) | contrast 'OURS / TVX \| mov' of `main` | stage.json claim; stage.md lines "Claim:" and "Descriptive, not part of the claim:"; fixtures.json cases 'SIM-WIN' (flag false) and 'SIM-WIN, OURS/TVX interval includes 1' (flag true), both with the exact wording asserted (claim_line_ok) |
| runtime identity: device, GPU name and UUID, checkpoint sha256 per arm; GPU name equal over arms | code/rtid.py `identity` called in code/serve_tv43.py (Model.__init__, reply to reset), code/serve_pi05_43.py (RT, reply to reset), code/rt_eval_e43.py SpP.__init__ (in process; patched by make_runner.py); read by code/analyze.py:75 `runtime_of`, analyze.py:84 `runtime_check` | each result file's `runtime` | per_unit.jsonl: every row's `runtime`; stage.json runtime; smoke.md 'Runtime identity' |
| checkpoint and delay-file identity | analyze.py `main` INP / IDS (sha256 of units.json, config.json, tv_pi_ms_rel.json, tv_pi_ms.json as read by this analysis) and `load` (args.rck, args.dd_file) | result files args | per_unit.jsonl: every row's `inputs` {rck, dd_file, dd_sha256, seed} and `runtime.ckpt_sha256`; stage.json inputs |
| decision table end to end (finalize.sh -> score.py -> verdict) | code/fixtures.py (temporary copy, valid lock, full-size fixtures) | scripts/score.py | results/smoke/fixtures.json, fixtures.out, smoke.md 'End-to-end decision fixtures' |

<!-- rescore:begin -->
## Rescore (code/rescore.sh, no GPU, no model call): temporary copy with a valid lock of the prereg.md in the folder at that moment
- prereg.md sha256 read by the scorer: **7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9** (current file: 7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9; stored hashes before this run: {'score_copy.json': '7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9', 'fixtures.json': '7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9', 'rescore.json': '7716888cb900525c4c63629edbf73079634ae5cc956a0821d6fa8f369269fec9'})
- code sha256 (`cd experiments/E-0043 && find code -type f | LC_ALL=C sort | xargs sha256sum | sha256sum`, no __pycache__): **d2805ea695bcecf9d1edb0d27b4206825079bd869a2613b2abe5a46a632b29e6**; score.py sha256 33a8ddde02a7b69d, rows scored: experiments/E-0043/results/dry5/per_unit.jsonl (148 rows, sha256 f0acb2028c8a7c2c): verdict promote, problems [], lock_ok True (results/smoke/score_copy.json)
| fixture | verdict before (p3) | verdict after | score.py before / after | expected | prereg sha256 read by the scorer | code sha256 (copy) | row ok |
|---|---|---|---|---|---|---|---|
| SIM-WIN | SIM-WIN | SIM-WIN | promote / promote | SIM-WIN | 7716888cb900525c | ee2738a667c0d352 | True |
| SIM-LOSS by success | SIM-LOSS | SIM-LOSS | kill / kill | SIM-LOSS | 7716888cb900525c | ee2738a667c0d352 | True |
| SIM-LOSS by rate | SIM-LOSS | SIM-LOSS | kill / kill | SIM-LOSS | 7716888cb900525c | ee2738a667c0d352 | True |
| OPEN | OPEN | OPEN | hold / hold | OPEN | 7716888cb900525c | ee2738a667c0d352 | True |
| full-panel-only WIN | OPEN | OPEN | hold / hold | OPEN | 7716888cb900525c | ee2738a667c0d352 | True |
| SIM-WIN, OURS/TVX interval includes 1 | SIM-WIN | SIM-WIN | promote / promote | SIM-WIN | 7716888cb900525c | ee2738a667c0d352 | True |
| review_2 counterexample | OPEN | OPEN | hold / hold | OPEN | 7716888cb900525c | ee2738a667c0d352 | True |
| partial panel (TV job missing) | none (no stage.json) | none (no stage.json) | no per_unit.jsonl / no per_unit.jsonl | no verdict (finalize stops) | no scorer run (f | - | True |
- status: OK
<!-- rescore:end -->
