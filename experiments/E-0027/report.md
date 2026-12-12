status: done         # code hash 26732b1d2291f8813fc740c87c2ca3a83176fe36404d7ea410581090c4993add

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
- Code hash e3719f4a432d1eb6eb7dcca86dc97e5c992e61388d45e444a81d3bd804ea9774. Fix round 2 after launch_2.md applied: (1) the rollout noise seed (A.seed+ep+1000003*noise_seed) and a per-request step counter go to the pi0.5 server with every request (reset and action); the server calls torch.manual_seed(seed*100003+step) before each chunk, so the policy noise (CUDA default generator inside the compiled sample_actions) is a function of (seed, step) only. Passing noise= explicitly was tried first and rejected (it triggers a torch.compile recompile, no reply within 5+ min). (2) SCENE0 records the effective lighting (sim.model light_* arrays) + agentview camera pose at reset as light_sha; finalize.py requires nonrobot_bodies_sha, nonrobot_qpos_sha and light_sha present (non-empty) on both sides and equal.
- Order test (results/smoke/order_test.json): 2 draws x 2 steps in two client orders on one server -> chunks bit-identical (max abs diff 0.0), the two draws differ.
- Planted tests: g4 lighting-only mismatch with identical descriptions -> 30 unverified, rc 1; g5 light digest missing on both sides -> 30 unverified, rc 1; test_finalize.py ALL PASS.
- GPU smoke (gs09 GPUs 6, 7; cells 412 and 270, all 6 draws each, 12 rollouts, 0 failed; smoke7): both cells verified (scene0 and light_sha equal across all pert/nom pairs), `bash code/finalize.sh smoke` exit 0, finalize.done written, score.py verdict none, problems [].
- Cell 412 perturbed draw 0 across reruns (smoke7 vs smoke7r): success both times (119 vs 120 steps), traces not bit-identical (max abs diff 0.057); 5 of 6 rollout outcomes of cell 412 agree between the reruns (nom draw 1 differs: fail vs success). So the outcome reproduced here, the trajectory does not bit-reproduce.
- Budget: 120-180 s per rollout per GPU observed (gs09 CPU is shared with other users); 90 rollouts per GPU = 3-4.5 h wall, 6-9 GPU-h in total vs cap 8 GPU-h (wall cap 12 h): the upper end exceeds the GPU-h cap. If the run shows it will pass 8 GPU-h, the PI decides.
- Full run = `bash experiments/E-0027/code/launch.sh` (2 detached jobs, gs09 GPUs 6, 7), then `bash experiments/E-0027/code/finalize.sh` and `python scripts/score.py experiments/E-0027 --out experiments/E-0027/verdict.json`.
- Correlation (primary 2): `deferred` unless results/bcall_nom.json exists (T01 panel not on disk).
- Smoke facts: results/smoke/smoke.md (table of the 12 rollouts: 412 pert success/fail/fail, nom fail x3; 270 pert 3/3, nom 2/3).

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
- 2026-12-12 · exec_5 (fix round 2 after launch_2): per-request noise seed to the server (rt_eval_e27.py RemoteP, serve_pi05_e27.py), light_sha in SCENE0 + digest-presence check in finalize.py, test_finalize.py (+g4, g5), code/order_test.py, code/smoke_run_r.sh; GPU smoke smoke7 / smoke7r on gs09 GPUs 6,7; rewrote results/smoke/{smoke.md,manifest.md}, regenerated per_unit/outputs/metrics/pair_check/finalize_sh.out/score.out/test_finalize.out, added order_test.json, rerun/; hash {H} · experiments/E-0027/{report.md,jobs.jsonl,code/*,results/smoke/*}; nothing outside E-0027 changed
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- None blocking. T01 BCall nominal panel not on disk: r stays `deferred` unless results/bcall_nom.json exists when finalize.sh runs. finalize.done run_ids is empty for the smoke by construction.

## Cleanup
- Deleted: smoke6 rollouts/logs (local and gs09), code/__pycache__, gs09 /tmp/e27_* helper files, the order-test and debug servers (stopped by pid). No E-0027 processes left on gs09. Left on purpose: results/ref, results/smoke (evidence incl. rerun/ and order_test.json), gs09 checkout copy of E-0027 (launch syncs it again).

## PI close (2026-12-12)
- Verdict: HOLD (audit_1 pass: true, verdict hold, full run verified). Scope (audit): LIBERO-finetuned pi0.5 checkpoint on 28 verified Spatial Robot-init cells (8 g339 board failures), five actions per decision, zero delay; neither inherited pose sensitivity nor shared scene difficulty meets its registered rule.
- Teacher majority-failure on BCall's g339 board failures 3/8 = 37.5% [25.0, 50.0] (promotion needs >50% with LB >30%; refutation needs <30% with UB <50%: neither). g338 cross-check 3/9 = 33.3% [25, 50], same three cells (297, 412, 562).
- Teacher nominal-start failure 11/28 = 39.3% [14.3, 57.9]: above the 30% prediction, below the 40% decision threshold. Excluded cells 431/432 (unverified scene equality) were board failures and failed all six teacher draws; including them would give 13/30 = 43.3% (audit caveat: sensitivity to the denominator; registered 28-cell exclusion kept).
- Discordance (g339): teacher succeeds where BCall fails on 312, 407, 411, 417, 556; teacher fails where BCall succeeds on 415, 551. Perturbed teacher success .75 on BCall-fail cells vs .88 on BCall-success cells. Stage counts: nominal failures mostly post-lift (19) vs pre-lift (11); perturbed failures pre 6 / post 7.
- Correlation with BCall pose penalty: unscorable (paired coverage incomplete).
- Caveat (audit): the evaluated checkpoint's identity with BCall's label source is unverified.
- Against published work: Libra-VLA pi0.5* LIBERO-Plus Robot 41.7% vs our perturbed 84.5%: not comparable (different checkpoint and Robot-axis population).
