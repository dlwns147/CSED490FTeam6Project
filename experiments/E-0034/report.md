status: done        # stage S only (call 1). Decision by the prereg rule: INCONCLUSIVE (no board).

# Report E-0034 — stage S (sim), exec_1

## Milestones
- [x] code written: code/make_runner.py -> rt_eval_e34.py (E-0033 rt_eval_e33b.py + `maxs=10**9`; episode ends at success or env step 1200, holds counted), gen_jobs.py, run_job.sh, pool.sh, servers.sh, run_stage.sh, sync.sh, launch.sh, finalize.sh, analyze.py, test_analyze.py
- [x] sanity + smoke (results/smoke/smoke.md, manifest.md, decision_cases.txt); code hash ccbe8a35ceccffd19a12af880bfdffcc366fbf459bbe281290f278121ce99d3a (same hash for smoke and full run)
- [x] full run: run id `E-0034-stageS` (gs09 GPUs 4-7, 2 clients per GPU), 60 jobs x 10 episodes = 600 episodes, EXIT 0, 2515 s wall (1797089135 -> 1797091650), NJSON 60
- [x] finalize.sh ran (results/finalize.done), results/stageS.md / stageS.json / per_unit.jsonl / outputs.jsonl / metrics.json
- [ ] stage B: not started (rule gives no GO)

## Result (stage-S rule, prereg line 8)
Units: LIBERO-Spatial tasks 0-9 x init states 5-14 (E-0033 used 0-4), seed 8000 + 100 x task, 100 paired seeds per task x arm, none dropped. Success within 20 s = env success at t_ok <= 400 env steps (holds included). Bootstrap over the 10 LIBERO tasks, 20k draws, seed 20261201, 95% percentile.

| task | OURS | TV | PI0 | OURS-TV at 20 s (primary) [95% CI] | OURS-TV at 30 s | OURS-TV no deadline |
|---|---|---|---|---|---|---|
| F2 d8t, success 20 s | 47 | 42 | 41 | **+5.0 [-7.0, +15.0]** | +4.0 [-8, +14] | +3.0 [-9, +13] |
| F3 v10, success 20 s | 46 | 42 | 63 | **+4.0 [-14.0, +22.0]** | -8.0 [-26, +10] | -12.0 [-31, +7] |

GO needs >= +15 pp with lower bound > 0 on at least one task: not met (best point +5.0, lower bound -7.0). FUTILE needs upper bound < +5 pp on both: not met (+15.0, +22.0). **Decision: INCONCLUSIVE** (report, no board).
Facts also in stageS.md: success at 30 s / none: F2 OURS 50 / 52, TV 46 / 49, PI0 47 / 50; F3 OURS 49 / 50, TV 57 / 62, PI0 65 / 68. OURS - PI0 at 20 s: F2 +6.0 [-3, +15], F3 -17.0 [-28, -3].

## Breakdown and outputs
Full tables in results/stageS.md (per task and arm: success at 20 / 30 s / none, time to success, failure phase, displacement at close, per-LIBERO-task success, paired trajectories). Per-episode records (t_ok, t_end, t_lift, phase, holds, ninf, dmin, disp, delays `dd`) in results/outputs.jsonl; per-step traces in results/raw/*.json rows[].tr; logs results/raw/*.log.
- Time to success (successes only, s): F2 OURS median 7.3 (p25-p75 5.3-10.2, max 54.6), TV 16.1 (14.5-19.4, max 43.2), PI0 5.8 (4.8-11.5, max 46.0). F3 OURS 6.0 (4.8-6.7, max 32.8), TV 18.4 (16.1-20.8, max 58.6), PI0 6.2 (4.9-8.8, max 48.1). TV's median success time is 16-18 s, so the 20 s deadline cuts TV's successes only partly (F3: TV 42% at 20 s, 57% at 30 s, 62% no deadline).
- Failure phase (failures; approach / grasp / transport / place): F2 OURS 24/3/9/12, TV 23/3/22/3, PI0 18/5/24/3; F3 OURS 1/0/15/34, TV 3/0/15/20, PI0 0/0/8/24. OURS's F3 failures are mostly place (34 of 54).
- Per LIBERO task (20 s / none, %, 10 seeds each): F2 tasks 4 and 5 are 0% for OURS and TV (PI0 10% on task 5); F2 OURS vs TV at 20 s differs most on task 3 (20 vs 60), task 8 (70 vs 50), task 9 (40 vs 30), task 1 (70 vs 40). F3 OURS vs TV at 20 s: task 0 40 vs 70, task 3 70 vs 50, task 4 50 vs 10, task 6 90 vs 50, task 8 40 vs 0; TV task 4 is 10% at 20 s but 90% with no deadline. The cluster CIs are wide because the per-task rates differ by up to 60 pp.
- Holds / inferences per episode: OURS 1 hold, 85 inferences; TV 472-528 hold steps, 19-22 inferences; PI0 2 holds, 64-89 inferences.
- Paired seeds at 20 s: F2 OURS-only 17, TV-only 12; F3 OURS-only 26, TV-only 22. Examples (stageS.md): F2 (0,3) OURS t_ok 106 steps, TV succeeds at 683 steps (34 s); F2 (0,0) TV t_ok 244, OURS t_ok 471 (23.6 s, outside 20 s); F3 (0,5) OURS t_ok 71, TV fails (place, dmin 0.001); F3 (0,0) TV t_ok 222, OURS fails (place, t_lift 51).
- Facts (no interpretation): F2 teleport fired in the smoke episodes for all three arms (fired logged per episode in outputs.jsonl). The runs are not bit-reproducible between repeats (E-0033 note), arms are paired by scene and torch seed.

## Deviations from the prereg
- prereg.md has no `predictions` block, so `scripts/score.py` returns verdict none with the problem "no predictions block" (lock_ok true); it cannot evaluate the rule. The stage-S rule is applied by code/analyze.py (stageS.json). No verdict.json written.
- OURS checkpoint t2_ours_para_t.pt (prereg), delay distribution of E-0033's L0 (1 step 93%, 2 steps 7%) as "E-0031 fast-chain distribution" — the prereg names no numbers; used E-0033's.
- "Missing seed -> re-run once": none missing, no re-run.
- F3 shares the same seed per (task, ep) across arms; init states 5-14 (disjoint from E-0033's 0-4).
- A seed-dropped or missing-arm case yields `INCOMPLETE` in analyze.py (tested), not a GO from one task.

## Problems / what a fix round needs
- None blocking. Stage B would need the PI's decision, since the rule gives INCONCLUSIVE.

## Calls
- 2026-12-13 · exec_1: wrote code/, smoke (6 episodes), synthetic decision cases, launched and finished the stage-S run (600 episodes), finalize + analyze · files changed: experiments/E-0034/{code/*, results/*, jobs.jsonl, report.md}; nothing outside experiments/E-0034/. On gs09: /SSD/dl_imp_vla/work/E-0034/.

## Cleanup
- Deleted: gs09 /SSD/dl_imp_vla/work/E-0034/out (46 MB: smoke + full outputs, server logs; copies are in results/raw and results/smoke/raw); scratchpad synthetic test dirs; code/__pycache__. Servers stopped by run_stage.sh (no rt_eval process left).
- Left on purpose: gs09 /SSD/dl_imp_vla/work/E-0034/{code, gl_nv} (92 MB, needed if stage B is started; remove with process/site_cleanup.sh at close). results/raw (45 MB) kept: the audit's per-episode record. No files on the Pi (no board used).

## PI close (2026-12-13 01:20)
- Rev 1 rule (throughput, results/pi_rescore/throughput.md, PI re-score of the same 600 episodes): F2 OURS/TV 1.23 [0.82, 1.76], success@60 s +3 [-9, +13]; F3 0.83 [0.48, 1.49], -12 [-30, +6]. Both INCONCLUSIVE; no board stage. (The v0 20 s rule also gave INCONCLUSIVE.)
- Reading: against the real TurboVLA (its own policy, 12-action chunk, stop-and-think 1.2 s) the speed advantage does not carry: TurboVLA's median success time is 16-18 s, not 30-40 s as our head in stop-and-think mode (E-0033's proxy). Our throughput is limited by failures that run to the 60 s cap (mean episode 33.9 s) and, on F3, by place failures (34 of 54). pi0.5 at 120.7 ms is best on F3 (68%, 1.61 / min).
- Outcome: HOLD. The deployment advantage needs a better head on dynamic tasks (place under a moving receptacle; failures that end early), not only speed.
