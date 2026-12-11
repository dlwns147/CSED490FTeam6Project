status: ready        # code hash 26732b1d2291f8813fc740c87c2ca3a83176fe36404d7ea410581090c4993add

# Report E-0027
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (run_teacher.py, serve_pi05_e27.py, finalize.py/.sh, launch.sh, test_finalize.py, repro_*, sync/pull)
- [x] sanity tests (smoke.md)
- [x] smoke through finalize.sh + score.py (per_unit.jsonl written; score.py runs, no problems)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Status: ready (smoke passed on the current code; full run not launched)
- Code hash 26732b1d2291f8813fc740c87c2ca3a83176fe36404d7ea410581090c4993add. PI decisions applied: (a) scene0 recorded in a copied runner (code/rt_eval_e27.py, from E-0024 --rtraj; code/rt_run_e27.sh), pert draw 0 rerun for all cells (g360 no longer used): 180 rollouts = 30 cells x (pert 0-2 + nom 0-2); (b) teacher identity accepted (revision 7152f13e = gs11 HF ref, sha256 = LFS etag; caveat: no distillation config records a revision), written in smoke.md.
- GPU smoke (gs09 GPUs 6, 7; cells 412 and 270, all 6 draws each, 12 rollouts, 0 failed): both cells verified (scene0 equal across all pert/nom pairs), `bash code/finalize.sh smoke` exit 0, finalize.done written, score.py verdict none, problems []. test_finalize.py ALL PASS.
- Budget estimate: ~130 s per rollout per GPU at par 6 -> 90 rollouts per GPU = ~3.3 h wall, ~6.5 GPU-h total (cap 8, wall cap 12 h). If the run shows it will exceed 8 GPU-h it must be stopped (not expected).
- Full run = `bash experiments/E-0027/code/launch.sh` (2 detached jobs, gs09 GPUs 6, 7; checked idle by watch.py --lanes before the smoke), then `bash experiments/E-0027/code/finalize.sh` and `python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json`.
- Correlation (primary 2): `deferred` unless results/bcall_nom.json exists (T01 panel not on disk).
- Smoke facts (no inference): 412 pert draws success/fail/fail (fail = pre_lift), nom fail x3 (pre_lift, post_lift, post_lift); 270 pert 3/3, nom 3/3. Pert draw 0 of 412 succeeded now while g360 draw 0 failed (same noise seed; reruns are not bit-identical).

## Milestones (update)
- [x] code, launch.sh, finalize.sh/.py, test_finalize.py, repro_*; [x] sanity tests; [x] smoke through finalize + score.py; [ ] full run; [ ] done

## Calls
- 2026-12-12 · exec_2: smoke on gs09 GPU 7 (10 rollouts + g360 draw-0 repro), wrote finalize.py/.sh, launch.sh, test_finalize.py, repro_*.{py,sh}, serve_pi05_e27.py, manifest.md, smoke.md; status ready · experiments/E-0027/{report.md, jobs.jsonl, code/*, results/smoke/*}; nothing outside E-0027 changed (gs09 checkout /NAS/.../E-0027 synced)
- 2026-12-12 · exec_1: read prereg, checked g360, wrote the runner, smoke failed on the missing tokenizer, no GPU job completed, nothing launched · experiments/E-0027/{report.md, code/*, results/ref/, results/smoke/}; no files outside E-0027 changed
- 2026-12-12 · exec_3 (fix round after launch_1): teacher source record search, pair check (instruction/desc/args/target/scene0), board validity, signed penalties + known-r test, T01 forwarding, BCall stages; no GPU job; code hash 938bdf91db604e43a1f73ff35f1023407595ea4acc90d10404cf14678812af64 · experiments/E-0027/{report.md, code/finalize.py, code/finalize.sh, code/test_finalize.py, results/smoke/{smoke.md,manifest.md,test_finalize.out,finalize_sh.out,score.out,pair_check.jsonl,per_unit.jsonl,outputs.jsonl,metrics.json}}; removed results/smoke/finalize.done (stale); nothing outside E-0027 changed
- 2026-12-12 · exec_4: PI decision applied: copied runner with scene0 (rt_eval_e27.py, rt_run_e27.sh), run_teacher.py (pert 0-2, --rtraj), finalize.py (pert draw 0 from rollouts), test_finalize.py (+f2, f3), launch.sh (180 rollouts, par 6), smoke_run.sh; GPU smoke on gs09 GPUs 6,7; rewrote results/smoke/{smoke.md,manifest.md}, regenerated per_unit/outputs/metrics/pair_check/finalize_sh.out/score.out/test_finalize.out; removed repro_*; hash above · experiments/E-0027/{report.md,jobs.jsonl,code/*,results/smoke/*}; nothing outside E-0027 changed
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- None blocking. T01 BCall nominal panel not on disk: r stays `deferred` unless results/bcall_nom.json exists when finalize.sh runs. finalize.done run_ids is empty for the smoke by construction.

## Cleanup
- Deleted: old smoke outputs (smoke4/repro rollouts, logs, repro/, smoke.log, repro_compare.json, code/repro_*), superseded smoke5 logs and gs09 copies of them, code/__pycache__. No E-0027 processes left on gs09. Left on purpose: results/ref (reference JSONs), results/smoke (evidence, 1.5 MB), gs09 checkout copy of E-0027 (the launch syncs it again).
