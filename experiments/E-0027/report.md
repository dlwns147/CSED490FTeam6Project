status: ready        # code hash 938bdf91db604e43a1f73ff35f1023407595ea4acc90d10404cf14678812af64  -- PI DECISION NEEDED BEFORE LAUNCH: see Problems (scene-state equality is unrecorded, so the current rollouts would leave 0 verified cells)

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

## Status: ready (smoke passed; full run not launched)
- Code hash c6a5180a5b9e303b6c190df1e8719246ed5b3950b0ee46b5ea9ae7cd5ba230d1. Smoke: results/smoke/smoke.md (sanity a, b, e PASS; known-answer contrast PASS; g360 reproduction: outcome identical on both cells, trace not bit-identical; c checkpoint hash recorded, no source record to compare with: NOT VERIFIED; score.py: verdict none, problems [] because the prereg rows have no `role`).
- Full run = `bash experiments/E-0027/code/launch.sh` (2 detached jobs on gs09 GPUs 6, 7; 150 rollouts: pert draws 1,2 + nom draws 0,1,2 for 30 cells; draw 0 pert = g360), then `bash experiments/E-0027/code/finalize.sh` and `python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json`. Estimate: ~320-390 s per rollout at 3 clients per GPU -> ~75 rollouts/GPU ≈ 2.5-3 h wall per GPU (≈ 5-6 GPU-h of the 8 cap) plus ~10 min first-request compile. gs09 GPUs 6 and 7 were idle at the check (watch.py --lanes); recheck before launching. Slurm path not prepared (image absent).
- Smoke facts: perturbed 412 (BCall failure) draws: g360 fail, n1 success, n2 success; 270 3/3 success. Nominal 412 0/3 (post_lift failures), 270 2/3. Outcomes of 412 differ by arm opposite to the C-0043 direction in this single cell (nominal worse than perturbed); 2 cells only, no inference.
- Correlation metric (primary 2) is computed only with `finalize.py --bcall-nom FILE` ({cell: BCall nominal success rate}); E-0024 full panel is not available, so the full run records it as `deferred` (prereg decision row).
- Findings during the call: serve_pi05.py needs /SSD/dl_imp_vla/turbo_ft/pi05feat_spatial.npz (absent on gs09, unused by the teacher): code/serve_pi05_e27.py is a copy that skips that load (the only difference).

## Milestones (update)
- [x] code, launch.sh, finalize.sh/.py, test_finalize.py, repro_*; [x] sanity tests; [x] smoke through finalize + score.py; [ ] full run; [ ] done

## Calls
- 2026-12-12 · exec_2: smoke on gs09 GPU 7 (10 rollouts + g360 draw-0 repro), wrote finalize.py/.sh, launch.sh, test_finalize.py, repro_*.{py,sh}, serve_pi05_e27.py, manifest.md, smoke.md; status ready · experiments/E-0027/{report.md, jobs.jsonl, code/*, results/smoke/*}; nothing outside E-0027 changed (gs09 checkout /NAS/.../E-0027 synced)
- 2026-12-12 · exec_1: read prereg, checked g360, wrote the runner, smoke failed on the missing tokenizer, no GPU job completed, nothing launched · experiments/E-0027/{report.md, code/*, results/ref/, results/smoke/}; no files outside E-0027 changed
- 2026-12-12 · exec_3 (fix round after launch_1): teacher source record search, pair check (instruction/desc/args/target/scene0), board validity, signed penalties + known-r test, T01 forwarding, BCall stages; no GPU job; code hash 938bdf91db604e43a1f73ff35f1023407595ea4acc90d10404cf14678812af64 · experiments/E-0027/{report.md, code/finalize.py, code/finalize.sh, code/test_finalize.py, results/smoke/{smoke.md,manifest.md,test_finalize.out,finalize_sh.out,score.out,pair_check.jsonl,per_unit.jsonl,outputs.jsonl,metrics.json}}; removed results/smoke/finalize.done (stale); nothing outside E-0027 changed
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- **Launching as is gives 0 verified cells.** Fix 2 (full non-robot scene state per reset pair; exclude when equality cannot be established) is implemented strictly. The rollout runner (rt_gate/rt_eval_exp.py via rt_run_plus.sh) does not record the non-robot scene state at reset (no `scene0` key in any smoke or g360 row; only the target object's start position, z0, desc, args), so every cell is `scene_state: unrecorded` -> unverified -> excluded; per prereg, fewer than 20 verifiable pairs = underpowered. Smallest change: record `scene0` at reset (the --rtraj block of experiments/E-0024/code/rt_eval_e24.py:488-498 does it, `nonrobot_bodies_sha` / `nonrobot_qpos_sha`) in a copied runner for the new draws AND rerun pert draw 0 (g360 has no `scene0`, so its pairs stay unverifiable): +30 rollouts, ~+1 GPU-h of the 8 cap, plus a GPU smoke because rollout code changes. Alternative (PI decision): accept the recorded subset (instruction, view/lighting, initstate, args, target start, z0) as the equality check, i.e. drop the scene0 requirement in finalize.py.
- Teacher identity (fix 1): partly verified. Repo id and revision 7152f13e... equal between gs09's download metadata and gs11's HF ref; sha256 877b3ec1... equals the HF LFS etag; gs11 holds only the ref (no blob), and no distillation config/log records a teacher revision or hash. The PI decides whether this suffices.
- T01 BCall nominal panel is not on disk; r stays `deferred` unless results/bcall_nom.json ({cell: nominal success rate}) exists when finalize.sh runs.

## Cleanup
- Deleted: code/__pycache__ (twice, from running tests), stale results/smoke/finalize.done (new rules do not make it valid). Smoke leftovers on gs09 under the checkout experiments/E-0027/results/smoke (same as local copy, a few MB). No E-0027 processes left on gs09 (pgrep empty). Left on purpose: results/ref (g339/g360/g338 Robot-init reference JSONs, small), results/smoke logs (failure evidence). Smoke server process exited on its own; no processes left on gs09. Background find task stopped.
<!-- deleted (paths, size); left on purpose (path, why) -->
