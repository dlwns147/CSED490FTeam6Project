# E-0043 — Our on-board head against TurboVLA at Pi timing, placing on a plate that never stops; stage S, simulation (project track, D2; G-7, G-0, G-10)

- Id: E-0043
- Author: claude (reviewer: Codex). Revises: none. Design route: none (user goal G-7 / G-0; decision D-PI-261218-D2). Contribution: none — a comparison of two complete systems.
- Advances: D2 — test.
- Question: at the decision time each policy has on the Pi, does our head complete more placements per minute than TurboVLA without losing success, when the target keeps moving until success is judged?
- Two stages. **This prereg registers stage S only**: every arm runs in simulation on GPUs, with the delay measured on its own device. Stage S cannot meet D2. Stage B (our head and TurboVLA on the Pi, same units, once, after SIM-WIN) gets its own review and lock (user direction D-022: the board last).
- Grounding: E-0039 (audit pass): the pause does not cause missed moving grasps, so no success gain from speed is expected; speed gives time. E-0038 (audit pass): completions per minute ours / TurboVLA 3.17 [2.69, 3.74] at rest, 2.71 [0.98, 7.68] moving. E-0040 (audit pass): our head's success on the board is within 10 pp of simulation. E-0041 (gates, 5 tasks): the plate follows its path within 3 mm through contact and release; success check g3c agrees with the outcome 10 s later in 99.4%.
- Premises: for TurboVLA, "simulation stands in for the board" rests only on output parity and timing on the Pi, both measured with the released checkpoint itself (61 decisions, largest difference 1.55e-6, 0 of 732 gripper signs differ; 667 timed decisions), not on board episodes.
- Contrast: kind = comparison of complete systems, no attribution | varies: policy together with its own decision time and execution mode | fixed: units, scenes, plate paths, 60 s limit, success check.
- Reference: TurboVLA, the released checkpoint, FP32, unmodified.
- Suite: v1, with these deviations and their reasons:
  - task: a plate that moves until success is judged, instead of F2 d8t / F3 v10, whose target stops (G-10: the stop makes the last part static);
  - harness: code/rt_eval_e43.py, built on the E-0041 runner, because the suite's harness has no plate that keeps moving; scene and plate seeds in results/units.json, new because the suite's cells have no plate path, so there is no suite seed to reuse;
  - bootstrap seed 20261218 instead of the suite's 20261201: it was written into this prereg and its analyzer before any registered unit and there is no substantive reason for the difference; it is kept so that the analyzer and its tests stay the checked ones, and it only changes the Monte Carlo error of 20,000 draws;
  - TurboVLA in FP32 in simulation instead of bf16, because FP32 is what runs on the Pi; its delay is drawn from its own Pi times;
  - TurboVLA's parity with its paper is not met on clean Spatial: 44/50 here (E-0038) against 99.2% in the paper (arXiv:2607.27205, Table 1). Task 5 fails 0/5, the other tasks give 44/45. This is why the verdict is also computed without task 5; the result is about this checkpoint in our setup and not a reproduction of the paper;
  - image: container dlimp (actquant:261212slim, the suite's actquant image without unused parts) on gs09, because the assets, the NVIDIA rendering and every dry run of this experiment are there; one image and one GPU type for all arms.
- Family: the bowl stands still until it is grasped; the plate moves on one axis at about 10 cm/s before, during and after release. Success = the bowl stays on the plate for 3 s, including a reversal (g3c). Success time = the start of that window.
- Arms, each moving and at speed 0:
  - OURS: t2_ours_para_t, asynchronous, 2 steps per decision (E-0040: 4,576 of 4,576 board decisions).
  - TV: TurboVLA released checkpoint (216M, FP32), stop-and-think, 12-action chunk. Delay drawn per decision from results/tv_pi_ms_rel.json: 667 decisions of this checkpoint timed on the Pi (median 1191.9 ms; 24 steps in 90.6%, 25 in 9.4%). This is the only deployment we could make work on this board.
  - References outside the verdict: TV0 (TV at zero delay), TV7 (TV at 7 steps, 0.34 s, an upper bound for a Hailo deployment), TVX (TurboVLA-BC, a **local variant, not a reproduction** of a published model: fine-tuned on the pi0.5 rollouts our head learned from, with its own 667 Pi times, results/tv_pi_ms.json: median 1198.2 ms, 24-31 steps; TV and TVX use the same random position per decision, each in its own file), PI0 (pi0.5 served by our own runtime, a **local variant, not a reproduction** of its published evaluation, at a constant 3 steps: 120.7 ms on an RTX 3090).
- TV checkpoint choice: made before this lock by the rule of review_1 on off-panel inits 35-37 (30 units each): released 22/30 solved, 1.32 completions per minute; BC 20/30, 1.17. This does not show that the released one is better; TVX on the full panel is reported beside TV.
- Delay rule: ceil((image resize + model time + on-device pre and post processing) / 50 ms) for every decision. Network and queue time are left out for all arms.
- Units: results/units.json, fixed by a clearance check before any policy ran. All 10 LIBERO-Spatial tasks, 15 units per task moving (150 per arm), 5 per task at speed 0 (50 per arm), new plate seeds, same units in every arm. Inits are from 2-19; 0-1 and 20-29 are excluded (our head was trained on them), 31-34 too (results known). In tasks 0, 1, 2, 6 and 8 these states were used in E-0038 with a moving bowl and a still plate.
- Pairing: paired. Runs on: sim (GPU).
- Measures: T = successes divided by total environment time, each episode capped at 60 s, per minute. Y = success at 60 s.
- Verdict quantities, moving units only: R = T(OURS) / T(TV); Dy = Y(OURS) - Y(TV). Two-sided 95% bootstrap, tasks resampled, then units within task, 20,000 draws, seed 20261218.
- **Rule.** The panel verdict, in this order: LOSS if the interval of R lies below 1 or the interval of Dy lies below 0; else WIN if the interval of R lies above 1 and the lower bound of Dy is above -10 pp; else OPEN. It is computed on two panels: all moving units, and the moving units without task 5.
  1. SIM-LOSS if the full panel gives LOSS.
  2. SIM-WIN only if **both** panels give WIN.
  3. OPEN otherwise; this includes a full-panel WIN with LOSS or OPEN without task 5.
  No verdict from an incomplete panel.
- Why task 5 is handled apart: TurboVLA solves 0/5 of it at zero delay with nothing moving (E-0038), so it must neither produce the win alone nor hide a loss elsewhere. Every leave-one-task-out result is reported.
- Threshold basis: 10 pp is the loss the user's success goal can tolerate and the margin E-0040 used for board against simulation.
- Sample size: model of review_1 at 15 units per task: true success 85 / 75 (ours / TV) gives WIN in about 77%, 85 / 85 in about 32%, else OPEN. A WIN is therefore informative; an OPEN is not evidence of equality.
- Frozen prediction: R between 2 and 4; Dy within +-10 pp.
- No cause is concluded. T(TV0) / T(TV), the measured effect of removing the pause from TurboVLA, and T(OURS) / T(TV0), the lead that remains without it, are reported side by side with their intervals, and so is the ratio of ratios (moving over speed 0).
- Decision table:

| Outcome | Action |
|---|---|
| SIM-WIN | the comparison goes to stage B once the method to report is settled; D2 stays not met until then |
| SIM-LOSS | no board run; no advantage of the on-board head on this family; the goal goes to the user |
| OPEN (a win on the full panel only included) | no board run and no rerun with more units; D2 returns to its missing link |
| SIM-WIN, but TVX has R's interval reaching 1 against OURS | as SIM-WIN, and the claim names the released checkpoint only |

- Claim allowed on SIM-WIN: "in simulation with board-measured delays, more completions per minute than the released TurboVLA, with a success loss of 10 pp or more ruled out, when the plate moves until success is judged and the object to grasp stands still". Not "equal success", not "moving objects", not "on the board".
- Always stated with the result: our head was trained on moving bowls, the released TurboVLA on demonstrations, BC on pi0.5 rollouts plus demonstrations; text features of both policies are computed off the board; TurboVLA has no board episodes behind it.
- Secondary, descriptive: the contrasts against TVX and PI0; per task; first-grasp success; placement offset; failures by stage; delay distribution; share of successes still on the plate 10 s later; R with the 3 s window charged to each success.
- Known repeatability (dry runs of the same 8 units per arm; results/probes/p1.md, p3.md, p3_diag.txt): OURS does **not** repeat exactly: 8 of 8 episodes identical in one pair of runs, 6 of 8 in another, and one job repeated 9 times gave several traces, with and without the runtime logging. Its outcomes were equal in 16 of 16. A cause is not established; the NVIDIA renderer is known not to be bit-exact (results/render_check.json). TV, TV7 and TVX: 48 of 48 identical; TV0 14 of 16, outcomes equal; PI0 8 of 16, two outcomes changed. The registered panel is run once; this variation is part of its noise and is stated with the result.
- Sanity, done: scripted gates pass on the tasks not covered in E-0041; GPU and Pi outputs of TurboVLA agree; 5 plain Spatial episodes: OURS 5/5, TV 4/5 (task 3 init 38, wrong grasp; a policy failure as far as the signals show).
- Code: the code/ hash recorded in results/smoke/smoke.md and confirmed by the passing launch check, unchanged until the run ends. Analyzer code/analyze.py (known-answer tests pass); score.py reads its two rule rows (p1).
- Recorded per unit: outcome, times, state trace, every decision with its delay; per arm the device, GPU name and checkpoint sha256 read from the running policy.
- Where: gs09 GPUs, one GPU type, container dlimp. Budget: 4 GPU-h (expected 1.5-2.5), 30-50 min.
- Verdict of record: code/analyze.py, scored by score.py through the rule rows.
- Reviewed: review_2 (ok_to_lock: false; 3 blocking issues, all accepted below)
- Fix-checked: fixcheck_1, sha256 52617e31571eeba0b7520e6a39e257015c336f1bed12e4dc6bc4f12ce0c5f898 (revision 4); revision 5 not passed (fixcheck_2: wording gaps 6 and 7); revision 6 pending fixcheck_3

```predictions
- {role: win, metric: rule_win, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
- {role: kill, metric: rule_loss, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
```

## Review dispositions
- Review 1 issue 1 (checkpoint): accepted — "TV checkpoint choice", arm TVX.
- Review 1 issue 2 (task 5): accepted — rule 2 and "Why task 5 is handled apart".
- Review 1 issue 3 (initial states): accepted — "Units".
- Review 1 issue 4 (cause): accepted — arms TV0, TV7; "Cause wording".
- Review 1 issue 5 (power): accepted — 15 units per task, "Sample size".
- Review 1 issue 6 (board time): removed — stage S uses no board; stage B gets its own budget.
- Review 1 issue 7 (claim): accepted — "Claim allowed".
- Review 2 issue 1 (task 5 can hide a loss): accepted — "Rule": the full ordered verdict on both panels; its counterexample gives OPEN (results/test_analyze_S.txt).
- Review 2 issue 2 (BC timing for the released checkpoint): accepted — "Arms", TV: the released checkpoint timed and checked on the Pi (results/probes/p2.md).
- Review 2 issue 3 (decision time as the cause): accepted — "No cause is concluded".

## Revision history
- Revision 1 (2026-12-18, before the build): the fixes of review_1. Revision 2 (2026-12-18, D-022): split into stages S and B. Full texts: prereg.r1.md, prereg.r2.md.
- Revision 3 (2026-12-18, before any registered unit): one clean body for stage S; the open points of report.md settled (D-PI-261218-E43); p1 results added.
- Revision 4 (2026-12-18, before any registered unit): the three fixes review_2 asked for, nothing else. Reviewed version: prereg.r3.md.
- Revision 5 (2026-12-18, before any registered unit): asked by launch_1: the Suite line with its deviations, the runtime identity in the records, the code hash by reference. The repeatability line is corrected from p3. No arm, unit, measure or rule changed. Previous version: prereg.r4.md.
- Revision 6 (2026-12-19, before any registered unit): wording asked by fixcheck_2: TVX and PI0 named local variants, reasons for the seeds and the image. No arm, unit, measure or rule changed. Previous version: prereg.r5.md.
