status: done        # probe calls p0, p1, p2 (feasibility); no full run, no verdict

# Report E-0042 (feasibility probes p0, p1, p2, p3 — facts only; the PI decides the table row)

## Milestones
- [x] p0 code reading -> results/probes/p0.md
- [x] p1 stored-trace census -> results/probes/p1.md (no re-run needed; receptacle motion and request ticks reconstructed, receptacle reconstruction checked 200/200)
- [x] p2 paired replay on 19 fresh dev states -> results/probes/p2.md (gs09 GPUs 0-3; 351 GPU-s for the final run)
- [x] p3 four-arm replay at the release-producing request (200 dev episodes, gs09 GPUs 0-3, 0.55 GPU-h) -> results/probes/p3.md
- (no smoke / launch.sh / finalize.sh / per_unit.jsonl: probe call, rules 0 and 7 do not apply)

## Facts (one line each; details in the probe files)
- p0: the deployed head gets arm velocity only through its 2-frame history (state and images at request tick r and r-1, hgap 1); no action-prefix conditioning in the N eval (`--inpaint` unused); each plan uses the observation of its request tick, delay dd 1-2 ticks, requests every 8 ticks. (`train_sp.py:18-31`, `rt_eval_e35.py:702,708-712,738,765`)
- p1 (200 N F3 cells): (a) 65/119 first lifted releases (54.6%; 32.5% of episodes) within 10 ticks after a reversal; (b) of those, 35/65 (53.8%) came from a request with a post-reversal source frame (36.9% with the 2-tick rule), per task 1-8 of 2-11; (c) eligible exposure 152/200 = 76.0% of episodes (per task 3-20 of 20; task 8: 3/20). -> (b) < 90%, (c) >= 10%.
- p2 (19 eligible pairs of 33 episodes): restored replay identical to native (positions 0.0 diff, 19/19; state checks match 19/19); same-state re-render not pixel-equal to native frames (max 74-188 /255, mean 0.1-1.9) with chunk diff <= 0.011; continued-motion vs control gripper-chunk difference median 0.005 (max 0.021), all chunks closed-gripper (min 0.958); **0/19 discordant, 0/19 releases in the window**; cost 18.5 GPU-s per eligible pair incl. rejects -> 200 pairs ~1.03 GPU-h, ~15 min on 4 GPUs; projected half-width <= 5.8 pp (iid) / 6.7 pp (10 clusters) at the worst-case discordance 0.176.
- p3 (200 dev episodes, tasks 0-9 x inits 300-319): 117 native releases, 23 eligible (11.5% of episodes; off-support 7, on-support 16; only tasks 1,5,8,9 have off-support units); Nat and S reproduce the native release 23/23; S-C discordance 4/0 (off 1/0 of 7, on 3/0 of 16), S-V 0/0; C chunks keep the gripper closed in all 4 discordant units; 9.8 GPU-s per episode started; projected S-C half-width ~10.9 pp at ~53 off-support units (1500 episodes ~4.1 GPU-h); task-cluster half-width not estimable (4 tasks with off-support units).
- Selection caveat: the first eligible turn is mostly a wall bounce (13/19) early in carry; states near a release were not sampled; this is why 0/19 says little about the event rate where the screen would operate.

## Against published work
n/a (feasibility probe).

## Calls
- 2026-12-13 · executor p1: p0 code reading, p1 trace census (CPU), p2 harness + 19-pair replay on gs09 (GPUs 0-3) · created in E-0042: code/{make_e42.py, rt_eval_e41_base.py (copy of E-0041), rt_eval_e42.py, run_job42.sh, p2_lane.sh, p1_traces.py, p1_tables.py, p2_analyze.py}, results/probes/{p0.md,p1.md,p2.md,p1_*,p2_*}, results/p2raw/*, jobs.jsonl, report.md. Outside E-0042: none in the repo; on gs09 only /SSD/dl_imp_vla/work/E-0042 (deleted).

- 2026-12-13 · executor p3: made rt_eval_e42b.py (ring snapshots, command/request log, 4 arms), ran 200 dev episodes on gs09 GPUs 0-3 · created in E-0042: code/{make_e42b.py, rt_eval_e42b.py, run_job42b.sh, p3_lane.sh, p3_analyze.py}, results/p3raw/*, results/probes/{p3.md,p3_analysis.txt,p3_analysis.json}, jobs.jsonl lines; changed report.md. Outside E-0042: none.

## Cleanup
- p3: deleted gs09 /SSD/dl_imp_vla/work/E-0042 (code copy, out/, gl_nv vendor json) after pulling results; deleted the 3-episode smoke outputs (sm_t0). Left: results/p3raw (5.3 MB, cited by p3.md); harness code for E-0043.

## Breakdown and outputs
Per-task tables: p1.md (per task a / b / c), p2.md and `results/probes/p2_cells.json` (per cell: chunk, image, replay, divergence, rejection reason). Real examples of eligible states (task, init, snapshot tick, turn tick): (0,44,56,49) (1,47,80,73) (3,45,80,79) (8,46,64,63); in all, truthful and continued-motion gripper chunk values are 0.96-1.0 over 16 steps (`grip_T`, `grip_C` in the cells), no release in A, B or native. Releases without an eligible request (12 episodes): first lifted release came before any post-turn request with the object off support (p2_analysis.txt). No scored arms: no per_unit.jsonl, no verdict.

## Deviations from the prereg
- p1: receptacle trajectory and request ticks were reconstructed from the seed stream and loop schedule instead of re-running 40 cells (stored traces lack them); reconstruction verified against stored final offset 200/200. Request ticks not checked against an E-0035 request log (none exists), only against E-0041's logged pattern.
- p2: native frame vs re-render are not pixel-equal (finding, not fixed); "outside support" = xy >= 0.07 m (my definition); window = 10 ticks from the request tick; first eligible turn per episode only; one earlier harness (render before snapshot) was replaced by the R/A/B design because rendering perturbed the later replay; its results (`p2raw_v1`) were deleted.

## Problems / what a fix round needs
- Sham pixel mismatch: native obs appear one physics substep behind a same-state render. A screen should use re-rendered frames for both arms (the `R` pipeline here), or capture the pre-substep state; chunk effect is <= 0.025 either way.
- To measure the screen's event rate, states must be selected near release (or all eligible turns used, not the first); the first-turn selection yields 0/19 releases.

## Cleanup
- Deleted: gs09 /SSD/dl_imp_vla/work/E-0042 (outputs pulled first; size printed above), gs09 /tmp/e42_*.log, local scratch gl/diag files, results/p2raw_v1 (superseded harness output, 0.9 MB).
- Left on purpose: results/p2raw (2.1 MB, cited), code/, jobs.jsonl. gs09 EGL vendor file pointed at the E-0034 gl_nv library (E-0034 work dir still on gs09; not modified).
