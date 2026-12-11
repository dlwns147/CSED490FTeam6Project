status: ready        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0020 (executor call 2: fix round; call 1 below as written)
Code hash (experiments/E-0020): `817aad63ecce32fbd349fcfbe785da9f83ecb843070e609acfafbe99ecd3e923`. Smoke passed on this code; no full run launched. Launch: `bash experiments/E-0020/code/launch.sh`, then `bash experiments/E-0020/code/finalize.sh`.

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

## Calls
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
