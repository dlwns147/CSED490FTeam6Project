status: ready        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report {id}
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/finalize.py, smoke.sh, smoke_check.py, launch.sh, finalize.sh, sync_gs09.sh, pull_gs09.sh, test_finalize.py; run_panel.py/score.py unchanged)
- [x] sanity test: scorer known-answer 4/4, finalize known-answer +66.67 pp = expected, replay exact on gs09; **normal-tracking check on a successful nominal trace FAILS** (see Problems)
- [x] smoke on gs09 (t270 pair, draw 0): per_unit.jsonl written, score.py runs (verdict none, problems [], the prereg has no win/kill rows). Code hash 40f3bcd7b44459bbab5e5bc8ce893e2c4d66cd8c003baff9e71ee50df71ccd65. results/smoke/{smoke.md,manifest.md}
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-12 · exec_1 (resume): inventoried 15/180 valid rollouts (nom t270 n0-2, t291 n0-2, t297 n0; pert t270, t291, t297 n0-2; pert t303 n0-1 log only, no valid json; 16 files, 1 invalid) from the 2026-12-02 gs11 run; wrote code for finalize/launch/smoke; copied 17 KB feat/x4dn3_pca.npz gs11->gs09 /SSD/dl_imp_vla/feat; synced code to the gs09 checkout; ran smoke on gs09. Files changed: experiments/E-0024/{report.md,jobs.jsonl,code/*,results/smoke/*}; outside: gs09 /SSD/dl_imp_vla/feat/x4dn3_pca.npz and gs09 checkout experiments/E-0024/code + results/smoke. No full run launched.
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- Pending rollouts: 165 of 180 (30 cells x 2 arms x 3 draws). Complete cells: t270 and t291 (6 each), t297 pert 3 / nom 1. Budget: ~165 x 70 s = ~3.2 GPU-h plus ~0.3 GPU-h already spent, under the 12 GPU-h cap. launch.sh resumes only missing ones (run_panel skips valid outputs), 4 GPUs on gs09, ~1 h wall.
- Checkpoint: gs09 /SSD/dl_imp_vla/ckpt/t2_ours_dagger3bcall.pt md5 bc0799727f2345b2cd5561e375757146 equals the cluster copy; same size/date as the gs11 file; no md5 recorded in the earlier run. gs09 replay of pert t270 n0 matches the gs11 rollout in outcome and length (max trace diff 0.03, not bit-exact).
- Mechanism scorer not calibrated: successful nominal traces give realized/commanded = ~0.21 with the 0.05 m/unit convention, so every opening is classed execution_limited; ncon_max is the whole-scene contact count (87 everywhere); the step-eight reference qualification and frozen tolerances are not implemented (metrics.json reference_qualified=false). Per the prereg, the command/posture rows would be inconclusive as coded. Fix for the PI to decide: calibrate scale and tolerances on calibration traces before scoring test pairs (a source of calibration traces separate from the test cells is not defined). The placement metric is unaffected.
- The prereg has no win/kill-role rows and no "Units per arm" line, so scripts/score.py yields verdict none; replicated_*_tasks rows are written as per-task 0/1 units (the registered threshold is a task count; counts are in metrics.json).
- "Breakdown" line missing in the prereg; per_unit rows carry by={base_task, task}.

## Cleanup
- Deleted: gs09 /tmp/e24_probe.json (probe output), gs09 results/smoke of the failed first attempt (re-created by smoke2), code/__pycache__.
- Left on purpose: results/smoke/* (cited), gs09 /SSD/dl_imp_vla/feat/x4dn3_pca.npz (needed by the full run), gs09 checkout experiments/E-0024/code (used by launch.sh), legacy results/smoke/t270_*.json and results/jobs.jsonl from the gs11 run (data).
<!-- deleted (paths, size); left on purpose (path, why) -->
