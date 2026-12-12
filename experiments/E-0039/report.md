status: running        # full run launched on gs09 (run id E-0039-full); not finished when this call ended

# Report E-0039 — does the int8 Hailo encoder redistribute which scenes succeed? (C-0055)
Code hash (experiments/E-0039/code, 16 hex): 20b7af09e31e445d (smoke and full run use this code).

## Milestones
- [x] code written: code/score39.py (dispatch validity check added), collect39.py, gen_jobs39.py, chains39.sh, env_{full,smoke,ref}.env, finalize.sh, launch.sh, smoke_cases39.py, smoke_analyze39.py, fixtures_gen.py, jobs/*.jobs
- [x] sanity test: identical applied-tick schedules across arms, 4/4 (scene, pair) — results/smoke/smoke.md
- [x] smoke through the production scorer: 2 scenes x 2 arms x 2 pairs, 8/8 keys, 0 dispatch faults; score.py runs (see Problems 1) — results/smoke/{smoke.md,manifest.md,analysis.md,decision_cases.json}
- [x] full run launched: E-0039-full (jobs.jsonl), 4 chains, launched 2026-12-13 (epoch 1797117900)
- [ ] done: when the 4 chains end, run `bash experiments/E-0039/code/finalize.sh` from the project root (pulls the chain folders from gs09, writes results/{executions,outputs,per_unit}.jsonl, metrics.json, verdict_record.json, runs scripts/score.py, writes verdict.json and results/finalize.done only if a verdict was issued)

## Calls
- 2026-12-13 call 1 (this): added the dispatch validity check to code/score39.py (function `dispatch_faults`, `check_dispatch` argument; default off so the p1 fixtures are unchanged); wrote the launch kit and finalize code; ran smoke (E-0039-smoke2, 6 chains, 366 s) and 9 decision cases; launched E-0039-full on gs09. Files changed: experiments/E-0039/{code/*, report.md, jobs.jsonl, results/smoke/**}; `chmod +x` on code/*.sh changed the file mode of board_chain39.sh, run_plus39.sh, launch_p2probe.sh (content unchanged). Nothing outside experiments/E-0039 changed. On gs09: /SSD/dl_imp_vla/work/E-0039/{code,ref,out,*.env,smoke_launch.log,full_launch.log}.

## Run state at the end of this call
- E-0039-full: `docker exec -d dlimp bash chains39.sh code/jobs/full.chains` on gs09 (render GPUs 0,1, checked idle before; E-0035 uses GPU 3, untouched). Log: gs09 dlimp /SSD/dl_imp_vla/work/E-0039/full_launch.log (lines `chain <tag> enc <arm> rc <rc> <epoch>` per chain, `EXIT <rc> <epoch>` at the end). The job cannot see the project folder, so its end line in jobs.jsonl is not written by it: append `{"run_id":"E-0039-full","status":"done|failed","rc":..,"start":1797117900,"end":<EXIT epoch>}` from that log.
- Chain order (code/jobs/full.chains, random.Random(20261213) shuffle of the four chains): hef_r1, float_r2, hef_r2, float_r1; 210 scenes each in one shuffled order (same seed), `--dauto 0 --d 2 --E 8 --nfe 4`, seeds from manifest/panel.json; one board job at a time.
- Progress at +130 s: hef_r1 had 26 of 210 scenes done (about 2.7 s per scene including startup). Expected wall (p2: HEF 2.6 s, float 8.6 s per execution): HEF chains ~10 min each, float chains ~30 min each, about 1.3 h total; cap 4 board-h.
- Missing or failed keys: rerun only the missing keys with the same seeds (jobs files per chain in code/jobs/<tag>.jobs; finalize reports n_missing and dispatch faults in verdict_record.json). Any dispatch fault or missing key -> "no verdict" until rerun.

## Smoke facts (full detail in results/smoke/smoke.md)
- Schedule: HEF and float applied-tick lists identical on the common prefix in 4/4 scene-pairs; request ticks 8k, applied = request+2, holds 2 in all 8 executions.
- Reference match (unmodified E-0038 runner, same server and seeds, pair 1, both arms, 2 scenes): success identical 4/4; steps / first close identical 3/4; Backg_t15_i49 HEF t 75 (ref) vs 76 (ours), both success, robot trace diverges from tick 10. Cause not found (the E-0039 runner differs from the E-0038 runner only by DECL / cap logging); the same 1-step effect appeared in 1 of 12 executions in p2. Not fixed: left as recorded run-to-run variation. Static objects (cabinet, stove) end 0.3-1.0 cm apart between ref and ours in one float case with identical robot trace and outcome; not investigated.
- Token ids of the rendered input were not dumped; instruction text is identical in logged `desc`. Model/head/HEF/onnx hashes match the frozen ones (board_chain39.sh checks the HEF hash before every chain).
- Known-answer contrast: 10 scenes with D1 = D2 = +1 -> V_hat 0.045351 = 10/210 - (10/210)^2 as the formula predicts.
- Decision cases: noise KILL; constant shift KILL (not WIN); diffuse inconclusive; concentrated WIN; all-zero KILL; planted tick mismatch and applied tick = request+3 -> "no verdict (dispatch fault)"; missing arm chain and one missing key -> "no verdict (incomplete)". All as expected.

## Against published work
(not applicable at this stage)

## Breakdown and outputs
Not yet: no scored results (full run still running). finalize.sh will produce per-family and per-base-task V_hat in results/verdict_record.json (per_family, per_base_task), outputs per execution in results/outputs.jsonl, and the scene-level list for the scenes with both D nonzero from results/executions.jsonl (steps t, first divergent decision, gripper and placement fields). The report sections for those (scenes with both D nonzero: steps, first divergent decision, gripper / placement state; within-arm flip rates) are to be filled after finalize.

## Deviations from the prereg
- None in design. The chain order and scene order were not stored in the manifest; I derived both from seed 20261213 (code/gen_jobs39.py) and recorded them in code/jobs/order.json.

## Problems / what a fix round needs
1. scripts/score.py cannot show a win / kill row for this prereg: the registered ```predictions row (V_hat, hef_minus_float, above 0.04) has no `role: win|kill`, so score.py returns verdict "none" with no problems and no checks (results/smoke/score_py.out). The decision is score39.py's `decision` (verdict_record.json), as the prereg's Metrics / Pseudocode specify. The per-unit value for V_hat is D1 D2 - mean(D1) mean(D2) per scene, so score.py's group mean equals V_hat. The PI should decide how verdict.json is to be read.
2. Reference-match residual (1 step in 1 of 4 units) above.
3. Smoke and the full run ran on the same two scenes (Backg_t15_i49, Robot_t270_i26 are panel scenes), so the full run also shows whether those 8 keys reproduce the smoke (not a registered check).

## Cleanup
- Deleted: results/smoke/cases/*/raw (synthetic chain folders), code/__pycache__. Left on purpose: results/smoke (16 MB: raw chain folders as json + per-chain log archives, cited), gs09 /SSD/dl_imp_vla/work/E-0039/{code,ref,out,smoke chains} (needed by the running job and for finalize; to delete at close per D-019), Pi: servers are stopped by the chain script after each chain; at the end of the run delete on the Pi ~/llm_cost/e39/ (onnx copy) and ~/llm_cost/vla_rt/pi_policy_server39.py (still needed while chains run).
