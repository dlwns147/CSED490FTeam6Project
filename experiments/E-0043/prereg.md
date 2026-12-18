# E-0043 — Our on-board head against TurboVLA at Pi timing, placing on a plate that never stops; stage S, simulation (project track, D2; G-7, G-0, G-10)

- Id: E-0043
- Author: claude (reviewer: Codex). Revises: none. Design route: none (user goal G-7 / G-0; decision D-PI-261218-D2). Contribution: none — a comparison of two complete systems.
- Advances: D2 — test.
- Question: at the decision time each policy has on the Pi, does our head complete more placements per minute than TurboVLA without losing success, when the target keeps moving until success is judged?
- Two stages. **This prereg registers stage S only**: every arm runs in simulation on GPUs, with the delay measured on its own device. Stage S cannot meet D2. Stage B (our head and TurboVLA on the Pi, same units, once, after SIM-WIN) gets its own review and lock (user direction D-022: the board last).
- Grounding: E-0039 (audit pass): the pause does not cause missed moving grasps, so no success gain from speed is expected; speed gives time. E-0038 (audit pass): completions per minute ours / TurboVLA 3.17 [2.69, 3.74] at rest, 2.71 [0.98, 7.68] moving. E-0040 (audit pass): our head's success on the board is within 10 pp of simulation. E-0041 (gates, 5 tasks): the plate follows its path within 3 mm through contact and release; success check g3c agrees with the outcome 10 s later in 99.4%.
- Premises: for TurboVLA, "simulation stands in for the board" rests only on output parity (61 decisions, largest difference 2.7e-6) and timing of the BC checkpoint, not on board episodes.
- Contrast: kind = comparison of complete systems, no attribution | varies: policy together with its own decision time and execution mode | fixed: units, scenes, plate paths, 60 s limit, success check.
- Reference: TurboVLA, the released checkpoint, FP32, unmodified.
- Family: the bowl stands still until it is grasped; the plate moves on one axis at about 10 cm/s before, during and after release. Success = the bowl stays on the plate for 3 s, including a reversal (g3c). Success time = the start of that window.
- Arms, each moving and at speed 0:
  - OURS: t2_ours_para_t, asynchronous, 2 steps per decision (E-0040: 4,576 of 4,576 board decisions).
  - TV: TurboVLA released checkpoint (216M), stop-and-think, 12-action chunk. Delay drawn per decision from 667 timed decisions on the Pi (median 1198 ms, 24-31 steps), same draws in TV and TVX. The timing is of the BC checkpoint: same architecture. This is the only deployment we could make work on this board.
  - References outside the verdict: TV0 (TV at zero delay), TV7 (TV at 7 steps, 0.34 s, an upper bound for a Hailo deployment), TVX (TurboVLA-BC, fine-tuned on the pi0.5 rollouts our head learned from, at the Pi delay), PI0 (pi0.5 at a constant 3 steps: 120.7 ms on an RTX 3090).
- TV checkpoint choice: made before this lock by the rule of review_1 on off-panel inits 35-37 (30 units each): released 22/30 solved, 1.32 completions per minute; BC 20/30, 1.17. This does not show that the released one is better; TVX on the full panel is reported beside TV.
- Delay rule: ceil((image resize + model time + on-device pre and post processing) / 50 ms) for every decision. Network and queue time are left out for all arms.
- Units: results/units.json, fixed by a clearance check before any policy ran. All 10 LIBERO-Spatial tasks, 15 units per task moving (150 per arm), 5 per task at speed 0 (50 per arm), new plate seeds, same units in every arm. Inits are from 2-19; 0-1 and 20-29 are excluded (our head was trained on them), 31-34 too (results known). In tasks 0, 1, 2, 6 and 8 these states were used in E-0038 with a moving bowl and a still plate.
- Pairing: paired. Runs on: sim (GPU).
- Measures: T = successes divided by total environment time, each episode capped at 60 s, per minute. Y = success at 60 s.
- Verdict quantities, moving units only: R = T(OURS) / T(TV); Dy = Y(OURS) - Y(TV). Two-sided 95% bootstrap, tasks resampled, then units within task, 20,000 draws, seed 20261218.
- **Rule, in this order:**
  1. SIM-LOSS if the interval of R lies below 1, or the interval of Dy lies below 0.
  2. SIM-WIN if the interval of R lies above 1 and the lower bound of Dy is above -10 pp, **and** both also hold with task 5 left out.
  3. OPEN otherwise.
  No verdict from an incomplete panel.
- Why task 5 is handled apart: TurboVLA solves 0/5 of it at zero delay with nothing moving (E-0038), so it must not produce the win alone. Every leave-one-task-out result is reported.
- Threshold basis: 10 pp is the loss the user's success goal can tolerate and the margin E-0040 used for board against simulation.
- Sample size: model of review_1 at 15 units per task: true success 85 / 75 (ours / TV) gives WIN in about 77%, 85 / 85 in about 32%, else OPEN. A WIN is therefore informative; an OPEN is not evidence of equality.
- Frozen prediction: R between 2 and 4; Dy within +-10 pp. Rival: our lead comes from TurboVLA's failures and not from decision time; then T(OURS) / T(TV0) stays above 1 when moving.
- Cause wording: "the lead is decision time" may be written only if, moving, the interval of T(OURS) / T(TV0) contains 1 and that of T(TV0) / T(TV) lies above 1. The ratio of ratios (moving over speed 0) is reported without a conclusion.
- Decision table:

| Outcome | Action |
|---|---|
| SIM-WIN | the comparison goes to stage B once the method to report is settled; D2 stays not met until then |
| SIM-LOSS | no board run; no advantage of the on-board head on this family; the goal goes to the user |
| OPEN | no board run and no rerun with more units; D2 returns to its missing link |
| SIM-WIN, but TVX has R's interval reaching 1 against OURS | as SIM-WIN, and the claim names the released checkpoint only |

- Claim allowed on SIM-WIN: "in simulation with board-measured delays, more completions per minute than the released TurboVLA, with a success loss of 10 pp or more ruled out, when the plate moves until success is judged and the object to grasp stands still". Not "equal success", not "moving objects", not "on the board".
- Always stated with the result: our head was trained on moving bowls, the released TurboVLA on demonstrations, BC on pi0.5 rollouts plus demonstrations; text features of both policies are computed off the board; TurboVLA has no board episodes behind it.
- Secondary, descriptive: the contrasts against TVX and PI0; per task; first-grasp success; placement offset; failures by stage; delay distribution; share of successes still on the plate 10 s later; R with the 3 s window charged to each success.
- Known repeatability (results/probes/p1.md; 48 episodes run twice): OURS, TV, TVX, TV7 identical in 32 of 32; TV0 in 7 of 8; PI0 in 4 of 8, with one outcome changed. PI0 is read with that limit.
- Sanity, done: scripted gates pass on the tasks not covered in E-0041; GPU and Pi outputs of TurboVLA agree; 5 plain Spatial episodes: OURS 5/5, TV 4/5 (task 3 init 38, wrong grasp; a policy failure as far as the signals show).
- Code: code/ at code_rev 56ba2ad694d39403, unchanged until the run ends. Analyzer code/analyze.py (known-answer tests pass); score.py reads its two rule rows (p1).
- Recorded per unit: outcome, times, state trace, every decision with its delay.
- Where: gs09 GPUs, one GPU type, container dlimp. Budget: 4 GPU-h (expected 1.5-2.5), 30-50 min.
- Verdict of record: code/analyze.py, scored by score.py through the rule rows.
- Reviewed: pending review_2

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

## Revision history
- Revision 1 (2026-12-18, before the build): the fixes of review_1. Revision 2 (2026-12-18, D-022): split into stages S and B. Full texts: prereg.r1.md, prereg.r2.md.
- Revision 3 (2026-12-18, before any registered unit): one clean body for stage S; the open points of report.md settled (D-PI-261218-E43); p1 results added.
