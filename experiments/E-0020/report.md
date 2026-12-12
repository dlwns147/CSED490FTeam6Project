status: done         # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0020 (executor call 4: fix round 2 after launch_2; earlier calls below as written)
Code hash (experiments/E-0020): `975f589828af3b50e2a9ab3bcf33aaf8c71181946ec961a2f64766b92e8d3b59`. Smoke passed on this code (results/smoke/smoke.md, manifest.md); no full run launched. Launch: `bash experiments/E-0020/code/launch.sh`, then `bash experiments/E-0020/code/finalize.sh`.

## Call 4 (fix round 2, launch_2 issues 1-5)
Code hash `%s` (was `%s`). Planted tests 38 of 38 PASS (results/smoke/test_finalize.out); capture changed, so a 3-episode GPU re-smoke ran (gs09 GPUs 4, 5, about 0.07 GPU-h x 2, jobs E-0020-smoke6; step ids in jobs.jsonl are E-0020-smoke5 / -expert): 22 of 22 records valid, replay max abs 0.0, sidecar capture ids verified; score.py problems [], checks [] / verdict none (prereg rows carry no role, unchanged). Smoke finalize exits 2 by design (incomplete smoke panel).
1. finalize.py `verdict(..., panel)`: a layout whose key panel is incomplete / invalid gets "open: panel ..." for all four horizon actions (estimates stay descriptive); the wrong-reset test asserts it (layout1 open, layout0 above 0.50).
2. Expert rows: one per learner decision, keyed (cell, task, ep, horizon) with t_req, cap_id (sha256 of both views now and previous, both states, pre-plan RNG state, t_req, index; written by rt_eval_probe2.py into the sidecar and record, recomputed by expert_gate.py and finalize.py), executable index and seeds; duplicates rejected in expert_gate.py before aggregation and in finalize.py (gate not counted, no finalize.done). Planted: first gate supplied as last, duplicate row, other seeds, index 0, sidecar with other inputs.
3. Eligibility is decided from the factual first executable action (`_el` in rt_eval_probe2.py, before the name queries; finalize.py also rejects a record whose factual first action closes). `disp1` scores the first returned action directly; the closure cutoff stays on the chunk sum (`disp8`). Planted: closure on the first action (switch 1.0 one-action, 0.0 eight-action).
4. Replay identity compared in namewin.py `controller_input` (clip [-1,1], all 7 components); planted 0.95 vs 0.99 (above the production training bound 0.9375) rejected, 1.2 vs 1.5 (both execute as 1.0) accepted.
5. Trend loss denominator = distinct captured panel episodes (including empty index maps); planted all-ineligible episode: 49 kept, 1 lost.
Launch: `bash experiments/E-0020/code/launch.sh` (unchanged), then `bash experiments/E-0020/code/finalize.sh`. Full-run estimate unchanged (about 2.3 GPU-h, cap 3; spent about 1.1).

## Call 5 (fix round 3, launch_3 issue; code hash 975f589828af3b50e2a9ab3bcf33aaf8c71181946ec961a2f64766b92e8d3b59)
Fix: `code/namewin.py:26 capture_id` now hashes both object names (A, B), ee, posA, posB (planar float64) together with the images, states, RNG state, t_req and i. `code/finalize.py:15 check_rec` recomputes the id from those fields and also requires sidecar A, B, ee, posA, posB to equal the learner record (atol 1e-9); `code/expert_gate.py` recomputes the id with the same fields before scoring (assert). `code/rt_eval_probe2.py` unchanged (its sidecar already held the fields; the id is computed by `capture_id`).
- Planted case added (test_finalize.py): sidecar of task 0 (layout0) with only posA/posB swapped, capture id stored unchanged: records of task 0 rejected (45 of 50 eligible), layout0 action pending (gate open), no finalize.done. test_finalize.out: 40 rows, ALL PASS (the swapped-pose row included).
- The id changed what the capture writes, so the 3-episode GPU smoke was re-run on gs09 GPUs 4, 5 (job E-0020-smoke7 = smoke_run.sh; capture EXIT 0, expert gate EXIT 0). record_check.jsonl: 22 of 22 records valid; 6 of 6 np/nl sidecars pass the recomputed id plus name/pose equality. Launch-free finalize on the smoke: rc 2, no finalize.done by design (smoke panel has 1 task); score.py: no problems.

## Milestones
- [x] code written: code/rt_eval_probe2.py (copy of rt_eval_probe.py + factual-noise / prefix / replay records), serve_pi05_e20.py, finalize.py, test_finalize.py, smoke_cap.sh, cap_worker.sh, expert_driver.sh, expert_run.sh, launch.sh, finalize.sh, sync_gs09.sh, pull_gs09.sh, code/full/*.jobs
- [x] sanity test: planted controls 3/3 pass (results/smoke/test_scorer.out)
- [x] smoke through the production scorer: 3 episodes, both layouts, per_unit.jsonl written, score.py ran with problems [] but **checks [] / verdict none: the locked prereg's prediction rows carry no `role: win|kill`**, so score.py reports no row value. The PI should know the verdict comes from finalize.py's decision block (results/finalize_summary.json), not score.py.
- [ ] full run launched (waits for the PI's pre-launch check)
- [ ] done

## Record check (what exists in results/cap, what is missing)
- Existing (gs11, 2026-12-02): 15 sidecar npz (s0B tasks 0-2, ep 0-4) with both views, previous-step views, 8-D state and previous state, ee and object poses, i and arrival step. **No hmu_*.json** (the 3-way capture ended before any json was written; the log shows s0B task 2 episodes only), hence no factual chunk, queue / prefix, nor probe outputs; flow-noise state, clipped commands and execution-index checks were not recorded. They do not satisfy the prereg's record check and score as nothing (0 of 100 episodes).
- Prospective capture (prereg: "capture short prefixes prospectively on the same pinned keys"): same keys (task, resets 60-64, seed 9500, E8 d2 nfe4, ckpt t2_obj_hmix_unp.pt), new code rt_eval_probe2.py additionally records the pre-plan RNG state (sidecar), the queued prefix and a factual replay. Smoke: factual replay matches the recorded chunk exactly (max abs 0.0, tolerance 1e-5), index i = t_arr - t_req = 2; rollout identical to the original code's (t_ok, t_lift, qA / qB / fact equal in 2 of 2 episodes), so the new capture is a re-run of the same trajectories, not a different one. The 15 old sidecars will be overwritten by the identical-key new ones.

## Smoke numbers (results/smoke; 3 episodes, not a result)
first_action_switch_fraction: layout0 0.0 (1 task, 2 eps), layout1 0.0 (1 task, 1 ep). Moving-replan state: bearing 62-110 deg, 1-act commanded 17-45 mm. Expert (pi0.5) smoke: hits only one object per state in 5 of 6 states (e.g. s0B ep0 hA=1, hB=0, 41 / 21 mm); not a qualification (1 task).

## Plan of the full run (code/launch.sh)
4 capture workers (GPU 4: s0B even / odd tasks, GPU 5: s1A even / odd tasks; 5 resets each, 100 episodes) then 1 ExpertP driver on GPU 4 after all four finish. Estimated 1.0-1.5 h wall, about 2 GPU-h (cap 3). Smoke cost about 0.2 GPU-h (captures) + 0.4 GPU-h (three pi0.5 attempts incl. compile).

## Against published work
n/a (diagnostic).

## Call 2 (fix round): what changed
- rt_eval_probe2.py: every eligible pre-close decision (>= 2 mm, bearings >= 15 deg, before first closure / lift) gets the full dual-name record; the last is `nl` (+ sidecar `expL_*.npz`), all go into `ser`. Rows carry `nl`, `ser`.
- finalize.py / score_nameprobe.py: new metrics last_first_action_switch_fraction, last_minus_first_switch, last_minus_reset_switch, first_equals_last_fraction (per_unit), last interval + last decision (`last_action`) with its own expert gate (`--expert_last`), `horizon_trend_by_J` (episodes kept / lost), series.jsonl, last fields in outputs.jsonl. Every captured decision passes the factual-replay check or is rejected (a rejected last record keeps no finalize.done).
- expert_gate.py / expert_run.sh: second pass on `expL_*` sidecars -> expert_gate_last.json (same server session). finalize.sh pulls it. launch.sh unchanged (same arms, same 5 jobs).
- Smoke (3 episodes, both layouts, GPUs 4, 5): factual replay exact (max abs 0.0) at all 23 records incl. every captured decision; rollout identical to the previous smoke code; decisions per episode 4 / 4 / 6, last t_req 32 / 32 / 48; planted-control test 17 of 17 PASS (results/smoke/test_finalize.out). Details results/smoke/smoke.md, manifest.md. Budget: about 0.2 GPU-h this call (total ~0.8 of cap 3; the full-run estimate rises to ~2.3 GPU-h with the extra queries, still below the cap).
- Still true: prereg predictions have no `role`, so score.py gives checks [] and verdict none; the decision comes from finalize_summary.json.

## Call 3 (fix round after launch_1): issues 2-8 (issue 1, the prereg marker, is the PI's: ignored)
Code hash b71e0e96b2b2aa4836a7e990bd8fe4e8662ea29ef8597eef04d975b4f03290e5; GPU use this call about 0.14 GPU-h (smoke jobs E-0020-smoke5 204 s on GPUs 4+5, E-0020-smoke5-expert 106 s on GPU 4); total about 0.95 of cap 3.
2. Displacement on executable env actions: code/namewin.py `commanded_xy` = controller clip [-1,1] x 0.05 m; the checkpoint-normalisation inversion is gone from score_nameprobe.py (`disp1`, `disp8`) and expert_gate.py (same functions imported). Controls use env actions; a control with the production bounds shows the superseded transform gives 31.5 mm where the executable action gives 30.0 mm.
3. Replay check over all seven clipped components of the 8-action window (finalize.py `check_rec`), and the queued prefix is compared with the commands env.step actually received (new `EXE` log and `executed` field in rt_eval_probe2.py). A reset pair is used only when its own record is valid; otherwise the layout's moving-minus-reset comparison is left open (None, no reset rows).
4. ExpertP: expert_gate.py scores the recorded executable index `i` (not chunk 0) with the learner's four noise draws; both names are queried with the same seed (serve_pi05_e20.py accepts `seed`); same 8-action window and scorer as the learner; the gate counts only when its state set equals the learner's record-ok set (mismatch is a problem, no finalize.done).
5. Closure cutoff (`cut_at_closure`, first gripper command > 0) is applied to reset and moving windows alike; `closure_truncated` and `n_exec_8` recorded. finalize.py emits the matched reset 8-action result and moving-minus-reset 8-action; ExpertP has `qualifies` (1-action) and `qualifies_8act`; the decision block has a separate `action_8act` per layout (open unless that horizon qualifies).
6. Horizon trend keyed by captured decision index k: compared set k0..k0+J-1 (k0=1), only episodes with valid records at every index kept, lost count reported; per-index table `per_decision_index`.
7. Planted slotward prefix + opposed post-prefix commands go through namewin.select_window (the function rt_eval_probe2.py now calls) and the production scorer, both in score_nameprobe.py `controls` and in test_finalize.py through finalize.py; a runner scoring the queued action reverses the switch (0 vs 1), shown as a sensitivity control.
8. `panel_check`: exact (layout, task, reset, seed) key set (reset = init0 + ep, seed 9500), duplicates / missing / extra reject the panel (no finalize.done).
Also: bootstrap vectorised (same seed, one `integers` draw per resample; 25 s -> 1 s per finalize run). finalize.sh takes `SUB=results/smoke TASKS=1 EPS=2` for a launch-free smoke run.
Smoke facts (3 episodes, not a result): all 23 records valid (replay max abs 0.0, prefix vs executed 0.0), rollout identical to the previous smoke; moving switch 0 in all 3 (1- and 8-action); matched reset switch 1.0 (1-action), 0.5 (8-action); no closure truncation; real-pi0.5 gate (1 task) does not qualify, as expected. Planted tests: 27 of 27 PASS (results/smoke/test_finalize.out). score.py: problems [], checks [] / verdict none (prereg rows carry no role; unchanged). Launch-free finalize.sh on the smoke exits 2 by design (smoke panel incomplete).
Launch: `bash experiments/E-0020/code/launch.sh` (unchanged), then `bash experiments/E-0020/code/finalize.sh`. Full-run estimate about 2.3 GPU-h (expert gate now 4 draws x 2 names per state: more pi0.5 queries, still under the cap 3 with ~0.95 spent; if the expert driver's 90 min timeout is a concern the PI should know the pi0.5 compile takes ~10 min).

## Calls
- 2026-12-12 call 5 (exec_5): launch_3 fix: capture id binds names + poses, check_rec compares them; planted pos-swap case; re-smoke smoke7. Changed: code/namewin.py, code/finalize.py, code/expert_gate.py, code/test_finalize.py, results/smoke/*, jobs.jsonl, report.md.
- 2026-12-12 · call 1: record check of results/cap; wrote the code above; smoke on gs09 GPUs 4, 5 (capture, expert, finalize, synthetic decision cases); wrote launch.sh / finalize.sh. Files changed in experiments/E-0020/: code/* (new files; edited in place before any launch: score_nameprobe.py `load()` globs hmu_*.json only; expert_gate.py nested defaultdict fix, it raised IndexError in the smoke), results/smoke/*, jobs.jsonl, report.md. Outside: none. gs09 run checkout got code/ and results/smoke by sync.

- 2026-12-12 · call 2: added last-decision / series capture, finalize + expert-gate extension, extended planted tests, re-smoke (3 episodes). Changed in experiments/E-0020/: code/rt_eval_probe2.py, finalize.py, score_nameprobe.py, expert_gate.py, expert_run.sh, finalize.sh, test_finalize.py; results/smoke/* (cap regenerated, expert_gate*.json, per_unit/outputs/series, smoke.md, manifest.md, test_finalize.out), jobs.jsonl, report.md. Outside: none.

## Breakdown and outputs
Smoke only: see results/smoke/outputs.jsonl (per-draw first actions under both names, hits, margins, commanded mm, reset switch, first lift), per task and layout in per_unit.jsonl. Example (s0B task 0 ep 0, bearing 62 deg): name A (alphabet soup) first action xy (0.127, -0.965) -> hit; name B (butter) (0.365, -0.655) -> miss (margin -0.72); switch 0 on all 4 draws; the reset decision of the same episode switched (1.0). Not interpreted.

## Deviations from the prereg
- Prereg's `predictions` rows have no `role`, so scripts/score.py yields no check (see above); not changeable by me.
- Capture re-run with rt_eval_probe2.py rather than the gs11 rt_eval_probe.py (adds records only; rollout identical in smoke).
- ExpertP served by serve_pi05_e20.py (no PCA feature endpoint; turbo_ft/pi05feat_spatial.npz not staged on gs09); chunk endpoint code identical.
- Secondary references (frozen BCall, slot-consistent head) are not in this run (prereg: "subject to checkpoint verification"); not queried.
- (Call 1 gap, closed in call 2) Last eligible pre-close decision and per-decision series are now captured (see Call 2 below).

## Problems / what a fix round needs
- The first pi0.5 query compiles about 10 min on gs09 (expert driver has a 90 min timeout, fine).
- Old gs11 results/cap sidecars lack the new fields; superseded by the new capture.
- None open for the last-decision capture. Cost note: each eligible decision now runs 8 extra plan queries (2 names x 4 draws) + 1 replay, so capture wall time rises a little (smoke: 220 s for 3 episodes, was ~200 s).

## Cleanup
Call 2 deleted: old results/smoke/cap (replaced by the regenerated smoke cap), code/__pycache__, gs09 smoke leftovers none. Call 1 deleted: results/smoke/cap_v2_s0B_only (superseded smoke), code/__pycache__. Left on purpose: results/smoke/cap_v1_unreplayed (evidence for the rollout-identity check, ~3 MB), results/smoke/synthetic (decision cases), gs09 checkout copies of code/ and results/smoke (small; the full run uses them). No background processes running (pi0.5 server stopped by expert_run.sh; verified no E-0020 process on gs09).

- 2026-12-12 · call 3: fix round (launch_1 issues 2-8). Changed in experiments/E-0020/: code/namewin.py (new), code/score_nameprobe.py, code/finalize.py, code/finalize.sh, code/expert_gate.py, code/serve_pi05_e20.py, code/rt_eval_probe2.py (EXE log, executed prefix, shared window selection; rollout unchanged), code/test_finalize.py, code/smoke_run.sh (new); results/smoke/* (regenerated cap, expert_gate*.json, finalize outputs, smoke.md, manifest.md, test_finalize.out, test_scorer.out, logs), jobs.jsonl, report.md. Outside: none. gs09 checkout got code/ by sync and results/smoke/cap.

## Cleanup (call 3)
Deleted: results/smoke/cap (old, regenerated), results/smoke/synthetic old cases (regenerated by the test), code/__pycache__, scratchpad temp files. Left on purpose: results/smoke/cap_v1_unreplayed (rollout-identity evidence), results/smoke/synthetic (decision cases, planted captures; the smoke folder is 53 MB), gs09 checkout copies of code/ and results/smoke (the full run uses them). No background process of mine is running (smoke pi0.5 server stopped by expert_run.sh).

- 2026-12-12 · call 4: fix round 2 (launch_2 issues 1-5). Changed in experiments/E-0020/: code/namewin.py, score_nameprobe.py, finalize.py, expert_gate.py, rt_eval_probe2.py, test_finalize.py; results/smoke/* (regenerated cap, expert_gate*.json, finalize outputs, record_check, test_finalize.out, test_scorer.out, smoke.md, manifest.md, logs), jobs.jsonl, report.md. Outside: none. gs09 checkout got code/ by sync.

## Cleanup (call 4)
Deleted: results/smoke/cap and expert_gate*.json (old, regenerated, here and on gs09), code/__pycache__, scratchpad temp files. Left on purpose: results/smoke/cap_v1_unreplayed, results/smoke/synthetic (decision cases), gs09 copies of code/ and results/smoke (the full run uses them). No background process of mine is running.

## Cleanup (call 5)
Removed the stale call-4 smoke outputs on gs09 and re-created them (results/smoke/cap, nameprobe, expert_gate*.json, logs); local copies overwritten by the pull. Left on purpose: results/smoke/synthetic and logs (audit).

## PI close (2026-12-12)
- Verdict: HOLD (audit_1 pass: true, verdict hold, full run verified). Scope (audit): on the prospective 100-episode simulation panel for t2_obj_hmix_unp.pt at rollout seed 9500, the paired first-action switch score decreased from reset in both crossed layouts; ExpertP failed qualification at first and last decisions on both one- and eight-action measures, so prevalence of name steering and its decline stay open.
- Student switch score (one action; task-bootstrap 95%): reset .750 [.560,.895] / .700 [.460,.905]; first moving replan .285 [.060,.510] / .155 [.030,.345]; first-minus-reset -.465 [-.720,-.205] / -.545 [-.790,-.280]; last pre-close .105 [.025,.220] / .030 [.000,.080] (layout 0 / layout 1). Eight-action measures agree.
- Not uniform by task: four tasks give all 57/200 first-action switches in layout 0; task 2 gives 19 of 31 in layout 1 (but 0/20 at eight actions); layout 0 task 5 rises 0/20 -> 11/20 from first to last decision.
- Registered actions: all eight open (expert gate). No C-0025 answer recorded; the measured-score decline is kept as an observation only.
- Against published work: none comparable (audit `published` empty).
