status: done

# Report E-0037 (measurement; no win/kill rows, so score.py/smoke/launch do not apply)

## Milestones
- [x] code written: code/recon.py, code/val_recon.py, code/anatomy.py
- [x] sanity test: receptacle-path reconstruction equals logged final `roff` in 300/300 E-0034 F3 v10 episodes and 80/80 E-0036 p1 episodes (tolerance 1e-6); rec y at 1338 release records in E-0036: median error 0, max 0.092 m (post-release pushes)
- [n/a] smoke / full run / GPU: none needed, all measured from existing traces on CPU (no job launched, jobs.jsonl not created)
- [x] done: results/anatomy.md (all tables, 3 timelines per arm), results/anatomy.json, results/outputs.jsonl (2437 release records)

## Calls
- 2026-12-13 · call 1: reconstructed receptacle pose per step from the seeded belt RNG, analysed E-0034 F3 v10 traces (OURS E8, PI0, TV; 10 tasks x 10 eps, inits 5-14) · created experiments/E-0037/{report.md, code/*, results/*}; nothing outside E-0037 changed.

## Facts (details and per-task tables in results/anatomy.md)
Success at 60 s: OURS 50/100, PI0 68/100, TV 62/100.

1. **Receptacle states (env rule).** The receptacle moves (<=0.1 m/s, +-10 cm, random reversals) only until the first release after lift, then stops for good. So "at rest" in a place phase is entirely after a lifted release; before it, the receptacle was never at rest (no range-end dwell at release: 0 cases).
2. **Lag.** Place-phase y-offset (hand - receptacle, steps after lift, before first lifted release) regressed on receptacle velocity: slope b = -0.14 s (OURS), -0.17 s (PI0), -0.03 s (TV); corr -0.10 / -0.10 / -0.02. Constant part a = -0.07 / -0.07 / -0.06 m. Mean |y offset| 0.125 / 0.122 / 0.113 m; mean |x (across) offset| 0.096 / 0.083 / 0.152 m. Per-task slopes are all between -0.64 and +0.21 s (most -0.01 to -0.23); the offset is not explained by speed-proportional lag (negative slopes, weak correlation); across-belt offset is as large as along-belt.
3. **Releases.** Releases (closed->open command) per episode: OURS 13.4, PI0 7.7, TV 3.3 (mostly repeated open/close after the receptacle stopped: lifted releases in the 'rest' state 1254 / 722 / 261 of 1310 / 771 / 290). First lifted release per episode, n = 64 / 55 / 45: hand-receptacle offset 0.124 / 0.130 / 0.138 m, object-receptacle at release 0.150 / 0.162 / 0.207 m, release-to-contact object displacement 0.002 / 0.004 / 0.005 m (essentially none; the object lands where released). Offset at contact equals offset at release (0.150 / 0.161 / 0.208). corr(object-receptacle offset at contact, receptacle speed at release) = -0.59 / -0.52 / -0.38 (larger offset when the receptacle was slow or reversing).
4. **First lifted release by outcome** (object-receptacle offset at contact, median): success OURS 0.048 (n=15), PI0 0.045 (23), TV 0.083 (11); failure OURS 0.118 (49), PI0 0.095 (32), TV 0.159 (34). Share >0.08 m: failures 0.59 / 0.56 / 0.76; successes 0.13 / 0.22 / 0.55.
5. **State at the first lifted release in failures:** moving steady / <=0.5 s after a reversal: OURS 11 / 38, PI0 14 / 18, TV 17 / 17 (of 49 / 32 / 34 failures that released after lift). Failures that never lifted: 1 / 0 / 3. Failures with >=2 lifted releases: 48 / 31 / 32 (re-grasp after the first release).
6. **Opportunity (receptacle at rest during the place phase).** Every failure with a lifted release (OURS 49/50, PI0 32/32, TV 34/38) had the receptacle at rest for the rest of the episode: median 1092 / 1090 / 884 steps (>= 2 s in all but a few). In that time the gripper command was closed in 36% / 28% / 50% of steps; hand-receptacle xy distance 2 s after the first release 0.136 / 0.184 / 0.189 m, at episode end 0.216 / 0.226 / 0.148 m; object-receptacle at end 0.185 / 0.242 / 0.235 m; episodes ending with the object within 0.08 m of the receptacle but not successful: 18 / 14 / 11.
7. **Successes.** Success counted at the final step: gripper still closed and receptacle still moving (no release yet): OURS 34/50, PI0 41/68, TV 49/62; gripper open after an earlier release (receptacle at rest): 9 / 17 / 4; closed with receptacle at rest: 7 / 10 / 9; open with receptacle moving: 0. Mean object-receptacle at success: 0.022 / 0.024 / 0.025 m. So pi0.5 and ours succeed mostly while still holding with a moving receptacle (leading), not by waiting at rest; pi0.5 has the most rest-open successes (17/68, per task up to 4/9 in tasks 1 and 7).
8. **Per task failures (of 10):** OURS: t5 8, t7 7, t0/t2/t8 6 each, t1 5, t9 4, t4 4, t3 3, t6 1. PI0: t5 5, t8 5, t2/t6/t7 4 each, t0 3, t9 3, t3 2, t1 1, t4 1. TV: t8 9, t5 7, t2/t3 5 each, t6 4, t0/t9 3, t4 1, t7 1, t1 0.

## Where claims do not hold / caveats
- No per-step receptacle pose in any log: reconstructed (exact in offset; y0 from final position, so absolute rec y is exact before the first release and may drift after pushes). No decision-level logits/margins in these traces; contact time estimated from object z.
- Item 2: TV uses sync mode with long hold periods (n steps 16939 vs ~5000), so its place phase includes waiting; tasks 8 (OURS n=23, PI0 n=45, TV n=0) have too few steps for a slope.
- Only E-0034 traces (inits 5-14, 10 per task); E-0036 p1 (inits 40-43) used for validation only; E-0035 base / N results not used. No re-run, no bootstrap (descriptive).

## Data gaps (prereg item 5)
Not in logs: per-step receptacle pose (reconstructed), receptacle yaw, hand orientation, decision-level signals for pi0.5. No re-run was done (GPU use 0 h).

## Breakdown and outputs
Per-arm x task tables for outcomes, lag slope, releases, failure types, success moment and 9 quoted timelines (3 per arm: fail released while moving, success, fail never released/lifted): results/anatomy.md. Per-release records (arm, task, ep, state, offsets, displacement): results/outputs.jsonl.

## Deviations from the prereg
- Items 1-4 for TurboVLA and pi0.5 come from E-0034 logs, not E-0036 (which has E8/RC only); item 5 re-run not needed.
- "2 s endpoint rest" cannot occur before the first lifted release by the env rule (see fact 1); rest was measured after it.

## Problems / what a fix round needs
None.

## Cleanup
Nothing temporary created; no jobs, no remote files. Kept: code/, results/.
