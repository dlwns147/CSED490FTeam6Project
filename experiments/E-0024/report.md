status: done        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report {id}
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/finalize.py, smoke.sh, smoke_check.py, launch.sh, finalize.sh, sync_gs09.sh, pull_gs09.sh, test_finalize.py; run_panel.py/score.py unchanged)
- [x] sanity test: scorer known-answer 4/4, finalize known-answer +66.67 pp = expected, replay exact on gs09; **normal-tracking check on a successful nominal trace FAILS** (see Problems)
- [x] smoke on gs09 (t270 pair, draw 0 + no-op replay), fix round 3 (launch_2 issues 1-4; smoke5, 2 draws): per_unit.jsonl written, score.py verdict none, problems [] (the prereg has no win/kill rows). Code hash 62b6948daadd1244f9cc2f8e02fb7fbabd5f01c7d8714912d783d985038d3fad. results/smoke/{smoke.md,manifest.md,smoke_check.json}
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-12 · exec_1 (resume): inventoried 15/180 valid rollouts (nom t270 n0-2, t291 n0-2, t297 n0; pert t270, t291, t297 n0-2; pert t303 n0-1 log only, no valid json; 16 files, 1 invalid) from the 2026-12-02 gs11 run; wrote code for finalize/launch/smoke; copied 17 KB feat/x4dn3_pca.npz gs11->gs09 /SSD/dl_imp_vla/feat; synced code to the gs09 checkout; ran smoke on gs09. Files changed: experiments/E-0024/{report.md,jobs.jsonl,code/*,results/smoke/*}; outside: gs09 /SSD/dl_imp_vla/feat/x4dn3_pca.npz and gs09 checkout experiments/E-0024/code + results/smoke. No full run launched.
- 2026-12-12 · exec_2 (fix round, launch_1 issues 1-6): added code/rt_eval_e24.py (copy of rt_gate/rt_eval_exp.py + extra --rtraj logging: tr3 per opening step with decision/execution indices, raw + clipped command, applied OSC goal, pre/post eef pose, robot contact body/geom pairs, observation hash; scene0 settled non-robot state; ctrl constants) and code/rt_run_e24.sh (wrapper); run_panel.py (new wrapper, strict out_ok); score.py (tr3 opening metrics, cell-weighted bootstrap, discordance); finalize.py (strict load, pair eligibility, discordance, pair_check.jsonl); smoke_check.py, smoke.sh, test_finalize.py, legacy_compare.py, finalize.sh; moved results/rollouts (16 gs11 files) to results/legacy_gs11/rollouts (also on gs09); smoke on gs09 (smoke3, smoke4); results/smoke/*. No full run launched. Outside E-0024: none in the repo (rt_gate/rt_eval_exp.py untouched); gs09 checkout experiments/E-0024/{code,results} synced/moved. Issue 7 (prereg marker) left to the PI.
- 2026-12-12 · exec_3 (fix round 3, launch_2 issues 1-4): run_panel.py trace_status/out_ok (timestamps, execution indices, required tr3 fields; early termination kept, opening inconclusive), smoke_check.py post-step 8th-execution hash, finalize.py start_across_draws in pair_check + inconclusive openings, finalize.sh (set -euo pipefail, separate commands, FIN_* overrides), test_finalize.py planted cases (1)(3)(4), smoke.sh draws 0,1; re-smoke E-0024-smoke5 on gs09; results/smoke/*, jobs.jsonl. Outside E-0024: gs09 checkout code/results synced. No full run launched.
<!-- one line per executor call -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- Full run: all 180 rollouts rerun (30 cells x 2 arms x 3 draws; ~73 s each on gs09 => ~3.7 GPU-h, cap 12). The 15 legacy gs11 rollouts are kept as data in results/legacy_gs11/rollouts; finalize.sh runs code/legacy_compare.py (results/legacy_compare.json: do legacy and new placement outcomes match on the same keys). On the two smoke keys (nom/pert t270 n0) they match 2/2.
- finalize.sh ran end to end on the smoke (local, FIN_SKIP_PULL=1: pull step not exercised; its ssh pull and panel.done.0 check first run at the full output). Planted failing finalize stops before the scorer.
- Mechanism scorer NOT calibrated (PI prereg revision, as instructed): successful nominal trace realized/commanded = 82/383 mm = 0.21 (OSC applied goal = ee_pre + 0.05 x clipped command confirmed, so the shortfall is in realized motion per 50 ms step), every opening classed execution_limited, reference_qualified=false; ncon (whole scene) is 87 in every step, robot-contact pairs are now logged separately (none in the smoke openings).
- Prereg has no win/kill rows and no "Units per arm"/"Breakdown" line: score.py gives verdict none; per_unit rows carry by={base_task, task}.
- Checkpoint md5 bc0799727f2345b2cd5561e375757146 (gs09 = cluster copy). gs09 GPU 1 has a foreign process (254 MiB); the smoke used GPUs 0,2,3; launch.sh uses 0-3 (the PI should confirm GPU 1 is free or edit the lane).
- Issue 7 (prereg fix-check marker): PI's.

- 2026-12-12 · exec_4 (fix round 4, launch_3 issue): run_panel.py trace_status requires len(tr) == len(tr2) == r['t'] and len(tr3) == min(r['t'], 40); test_finalize.py (fixture t = saved steps; new case t=80 with 6 saved steps rejected, t=6 kept); re-ran test_scorer, test_finalize and finalize.sh on smoke5 (rc 0, unchanged outputs); updated results/smoke/{smoke.md,manifest.md,finalize_sh.out,verdict_smoke.json}, report.md. New code hash 62b6948daadd1244f9cc2f8e02fb7fbabd5f01c7d8714912d783d985038d3fad. No files outside experiments/E-0024.

## Cleanup
- Deleted: code/__pycache__ (also this call); temporary dirs of test_finalize (auto). gs09 results/smoke/{rollouts,replay,logs} of earlier smokes (regenerated by smoke4).
- Left on purpose: results/smoke/* (cited; includes legacy t270_*.json and smoke_attempt1.log), results/legacy_gs11/ (legacy data, moved from results/rollouts), results/jobs.jsonl (gs11 run), gs09 /SSD/dl_imp_vla/feat/x4dn3_pca.npz and gs09 checkout code (used by launch.sh).

## PI close (2026-12-12)
- Verdict: HOLD (audit_1 pass: true, verdict hold). Scope (audit): for frozen BCall Spatial at four flow evaluations and a fixed two-step delay, the 28 eligible immediate-post-reset simulation cells yielded 60/84 placements in each arm, eight discordances each way; equivalence, failure mechanism, task-composition attribution and deployment effects remain unresolved.
- Placement pose penalty (nominal - perturbed): 0.00 pp, paired base-task-clustered 95% [-10.26, +8.70] (28 cells, 7 base tasks). Neither the >= 10 pp row nor the within +-10 pp row qualifies (lower bound -10.26).
- By base task (pairs; nominal-only / perturbed-only / both / neither): next to ramekin 15 (3/1/7/4); top drawer 21 (2/4/4/11); next to plate 18 (3/1/13/1); on stove 6 (0/2/4/0); next to cookie box 15 (0/0/15/0); on cookie box 6 (0/0/6/0); between plate and ramekin 3 (0/0/3/0). Shared difficulty concentrates in the top-drawer task (11/21 fail in both arms).
- Mechanism rows: unqualified (scorer reference not calibrated; only cell 303 passes the two-of-three rescue prerequisite, so at most one base task could qualify). - Audit 1 finding 1: caveat — both mechanism counts recorded as unqualified, one-task upper bound kept.
- Against published work: not comparable (audit `published` lines: LIBERO-Plus OFT Robot 31.9%, G-PSMR +5.8 pp are different policies / interventions).
- Calibration revision (mechanism scorer) not pursued: with no placement deficit there is nothing for the mechanism readout to attribute.
