status: done

# Report E-0039 — does the int8 Hailo encoder redistribute which scenes succeed? (C-0055)
Code hash (experiments/E-0039/code, 16 hex): 20b7af09e31e445d (smoke and full run use this code).

## Milestones
- [x] code written: code/score39.py (dispatch validity check added), collect39.py, gen_jobs39.py, chains39.sh, env_{full,smoke,ref}.env, finalize.sh, launch.sh, smoke_cases39.py, smoke_analyze39.py, fixtures_gen.py, jobs/*.jobs
- [x] sanity test: identical applied-tick schedules across arms, 4/4 (scene, pair) — results/smoke/smoke.md
- [x] smoke through the production scorer: 2 scenes x 2 arms x 2 pairs, 8/8 keys, 0 dispatch faults; score.py runs (see Problems 1) — results/smoke/{smoke.md,manifest.md,analysis.md,decision_cases.json}
- [x] full run launched: E-0039-full (jobs.jsonl), 4 chains, launched 2026-12-13 (epoch 1797117900)
- [x] done (call 2): when the 4 chains end, run `bash experiments/E-0039/code/finalize.sh` from the project root (pulls the chain folders from gs09, writes results/{executions,outputs,per_unit}.jsonl, metrics.json, verdict_record.json, runs scripts/score.py, writes verdict.json and results/finalize.done only if a verdict was issued)

## Calls
- 2026-12-13 call 1: added the dispatch validity check to code/score39.py (function `dispatch_faults`, `check_dispatch` argument; default off so the p1 fixtures are unchanged); wrote the launch kit and finalize code; ran smoke (E-0039-smoke2, 6 chains, 366 s) and 9 decision cases; launched E-0039-full on gs09. Files changed: experiments/E-0039/{code/*, report.md, jobs.jsonl, results/smoke/**}; `chmod +x` on code/*.sh changed the file mode of board_chain39.sh, run_plus39.sh, launch_p2probe.sh (content unchanged). Nothing outside experiments/E-0039 changed. On gs09: /SSD/dl_imp_vla/work/E-0039/{code,ref,out,*.env,smoke_launch.log,full_launch.log}.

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
From audit_1 (pass): no published value matches this estimand. NPU Offloading of a Frozen Visual Encoder (arXiv:2608.15002): 91.44-92.89% NPU vs 93.33% GPU, training-time offloading on another NPU and policy -> not comparable (ours HEF 85.00% vs float 84.52%). Same Policy, Different Artifacts (workshop, unverified): not comparable. Claim scope: C-0055 refuted only for the fixed panel and configuration; family-level exclusion, calibration persistence and corrective-data equivalence stay open.

## Breakdown and outputs
Result (results/verdict_record.json, verdict.json): decision **KILL**. 840/840 keys present, 0 missing, 0 duplicates, 0 dispatch faults. V_hat = -0.01395, stratified bootstrap 95% CI [-0.03259, +0.00002] (20k draws, seed 20261201); task-cluster secondary CI [-0.02807, -0.00036]. mean D1 = +0.0238, mean D2 = -0.0143. Scenes with both D nonzero: 3 of 210 (1.4%), all with opposite signs (0 same sign).

Success per arm and pair: HEF 0.862 / 0.838, float 0.838 / 0.852; aggregate HEF-float +0.0048. Within-arm flip rate (pair 1 vs pair 2 outcome differs): HEF 0.148, float 0.129. Cap terminations: HEF 63, float 65 (of 420 each).

Per family (n=30 each): V_hat / mean D1 / mean D2 / scenes with nonzero D
- Backg -0.0011 / +0.033 / +0.033 / 4
- Camer -0.0233 / +0.100 / -0.100 / 11
- Langu -0.0300 / +0.100 / -0.033 / 5
- Light 0.0 / 0 / 0 / 0
- Objec 0.0 / 0 / -0.033 / 3
- Robot +0.0067 / -0.100 / +0.067 / 5
- Senso -0.0322 / +0.033 / -0.033 / 5

Per base task (n=21 each): V_hat; only these are nonzero: next_to_the_ramekin -0.0408; on_the_cookie_box -0.0499; on_the_wooden_cabinet -0.0476; on_the_ramekin -0.0045; next_to_the_cookie_box +0.0023; the other five 0.0 (full table with D means in verdict_record.json per_base_task). Signs are mixed across families (Camer, Langu, Senso negative; Robot slightly positive), so the negative V_hat is not carried by one consistent direction beyond the three scenes below.

Scenes with both D nonzero (all three: D1 and D2 opposite sign; each is a success in one pair and a cap termination (282 steps) in the other, in each arm; the arm that fails flips between pairs):
- Langu t1041 i20 (next_to_the_ramekin), D1=+1, D2=-1. float p1: fail cap t282, first close 53, final grip cmd -0.98, held 0. float p2: success t147, first close 53. hef p1: success t99, first close 52. hef p2: fail cap t282, first close 53, final grip -0.9.
- Camer t706 i9 (on_the_cookie_box), D1=-1, D2=+1. float p1 success t153 (close 41); float p2 fail cap (close 39, grip -0.98); hef p1 fail cap (close 41, grip -0.8); hef p2 success t114 (close 39).
- Senso t1701 i38 (on_the_wooden_cabinet), D1=+1, D2=-1. float p1 fail cap (close 89); float p2 success t185 (close 49); hef p1 success t182 (close 88); hef p2 fail cap (close 48). Bowl rise 0.15-0.18 m in all four executions.
- In all four executions of each scene the held_last field is 0 at termination; the failing executions end with a negative (open) gripper command. The decision schedules (decl) differ between arms in all 6 (scene, pair) comparisons because the runs have different lengths (n_dec 13 vs 35 etc.); the per-decision first divergent action was not recorded by the runner (only the first-close tick, which is within 1 tick in 4 of 6 comparisons), so I give no first divergent decision.

Outputs per execution: results/outputs.jsonl (success, cap, t, first_close, grip_cmd_last, held_last, rise, final object positions); raw chain folders results/raw/full/ (35 MB with per-chain log archives).

## Deviations from the prereg
- None in design. The chain order and scene order were not stored in the manifest; I derived both from seed 20261213 (code/gen_jobs39.py) and recorded them in code/jobs/order.json.

## Problems / what a fix round needs
1. scripts/score.py cannot show a win / kill row for this prereg: the registered ```predictions row (V_hat, hef_minus_float, above 0.04) has no `role: win|kill`, so score.py returns verdict "none" with no problems and no checks (results/smoke/score_py.out). The decision is score39.py's `decision` (verdict_record.json), as the prereg's Metrics / Pseudocode specify. The per-unit value for V_hat is D1 D2 - mean(D1) mean(D2) per scene, so score.py's group mean equals V_hat. The PI should decide how verdict.json is to be read.
2. Reference-match residual (1 step in 1 of 4 units) above.
3. Smoke and the full run ran on the same two scenes (Backg_t15_i49, Robot_t270_i26 are panel scenes), so the full run also shows whether those 8 keys reproduce the smoke (not a registered check).

## Cleanup
- Deleted: results/smoke/cases/*/raw (synthetic chain folders), code/__pycache__. Left on purpose: results/smoke (16 MB: raw chain folders as json + per-chain log archives, cited), gs09 /SSD/dl_imp_vla/work/E-0039/{code,ref,out,smoke chains} (needed by the running job and for finalize; to delete at close per D-019), Pi: servers are stopped by the chain script after each chain; at the end of the run delete on the Pi ~/llm_cost/e39/ (onnx copy) and ~/llm_cost/vla_rt/pi_policy_server39.py (still needed while chains run).

- 2026-12-13 call 2: appended E-0039-full end line to jobs.jsonl; ran code/finalize.sh (840/840 keys, 0 dispatch faults, decision KILL); filled this report; cleanup. Files changed: experiments/E-0039/{report.md, jobs.jsonl, verdict.json, results/{executions,outputs,per_unit}.jsonl, metrics.json, verdict_record.json, score_py.*, finalize.done, raw/full/}. Nothing outside experiments/E-0039.

## Cleanup (call 2)
- Deleted: gs09 dlimp /SSD/dl_imp_vla/work/E-0039 (48 MB); Pi ~/llm_cost/e39/, pi_policy_server39.py, pi_policy_server_e39.log, npu_server_e39.log. Left: results/raw/full (35 MB, cited), results/smoke.
