# E-0043 — Our on-board head against TurboVLA on the same Pi, placing on a plate that never stops (project track, D2; G-7, G-0, G-10)

- Id: E-0043. Runs on: pi5-hailo8l for our head and TurboVLA, one gs09 GPU for pi0.5; the environment is simulated on gs09 and waits for the policy.
- Advances: D2 — test. Basis: the acceptance run the user's goals ask for (G-7, G-0; decision D-PI-261218-D2).
- Grounding: E-0039 (audit pass): the pause does not cause missed moving grasps, so no success gain from speed is expected; what speed gives is time. E-0038 (audit pass): completions per minute ours / TurboVLA 3.17 [2.69, 3.74] on still targets in sim, 2.71 [0.98, 7.68] moving. E-0040 (audit pass): for our head the board matches sim in success. E-0041: the plate follows its path within 3 mm through contact and release, and success is the bowl staying on it for 3 s including a reversal (gate g3c: 99.4% agreement with the outcome 10 s later; 22 of 24 unstable releases rejected).
- Question: on the same board, does our head complete more placements per minute than TurboVLA without losing success, when the target keeps moving until success is judged?
- Family: E-0041's moving plate with success check g3c, W = 3 s as its rule chose. The bowl stands still until it is grasped; the plate moves at about 10 cm/s before, during and after release.
- Arms, each moving and at speed 0:
  OURS: t2_ours_para_t on the board, asynchronous, as E-0040's BOARD arm.
  TV: TurboVLA (216M, FP32) run on the Pi CPU, stop-and-think, 12-action chunk. This is its only working deployment on this board (its vision loses its accuracy in int8; docs/PI_RESULTS.md).
  PI0 (reference, not on the board): pi0.5 on an RTX 3090 at its measured time per call, configuration as in E-0038.
- Delay rule, the same for all arms: ceil((image resize + model time + on-device pre and post processing) / 50 ms), measured on the device that runs the policy, for every decision. Network and queue time are left out for all arms and logged.
- Units: all LIBERO-Spatial tasks whose plate path has clearance (up to 10), 10 initial states per task, new plate seeds. The task list and units are fixed by the clearance check, before any policy runs. Same units in every arm.
- Measures: T = completions per minute of robot time (successes divided by total environment time, each episode capped at 60 s; success time = the start of the 3 s window). Y = success at 60 s.
- Primary contrasts, moving: ratio T(OURS) / T(TV) and difference Y(OURS) - Y(TV). Intervals: two-sided 95% bootstrap with tasks resampled, then units within task, 20k, seed 20261218.
- Rule, in this order: LOSS if the interval of the ratio lies below 1, or that of the difference lies below 0. WIN if the interval of the ratio lies above 1 and the lower bound of the difference is above -10 pp. Else OPEN.
- Frozen predictions: ratio moving between 2 and 4 and close to the ratio at speed 0 (ratio of ratios interval contains 1), because the lead is decision time and not handling of motion. Rival: if fast decisions help with motion itself, the ratio moving exceeds the ratio at speed 0. Success difference within +-10 pp.
- Secondary: the same contrasts against PI0; results per task; first-grasp success; placement offset on the plate; failures by stage; delay distribution per arm; the share of successes whose bowl is still on the plate 10 s later.
- Sanity: TV on the Pi gives the same chunk as TV on the GPU for the same input (tolerance reported); TV time per decision near its recorded 1.2 s; 5 plain Spatial episodes per board arm succeed; the scripted gates g1, g2 and g3c hold on tasks not covered in E-0041.
- Board rules: one board job at a time; free space checked first; nothing left on the Pi; the board's server logs are kept this time; access values never written to a file.
- Budget: <= 5 board-h, <= 6 GPU-h.
- Actions: WIN -> D2 is met for a moving receptacle, reported as a whole-system result at deployment timing; a moving object to grasp stays open. LOSS -> the on-board head has no advantage on this family and the goal goes to the user. OPEN -> reported as unresolved; no second run with more units without a new question.
- Scope: a moving receptacle on one axis at one speed, LIBERO-Spatial, simulated environment that waits for the policy. It does not separate speed from the other differences between the two policies.

- Revision after review_1 (2026-12-18, before any build; overrides conflicting lines above; prereg.r1.md is the reviewed version). All seven issues accepted:
  (1) TV CHECKPOINT: chosen before the lock by a GPU pilot at the Pi's delay, moving plate, off-panel inits 30-39, 3 units per task, the released checkpoint against TurboVLA-BC (fine-tuned on the pi0.5 rollouts our head learned from). The one with more completions per minute runs on the board. The other runs on the GPU at the same delay on the full panel and is reported beside it. The training data of each policy is stated in the report, including that our head was trained on moving bowls.
  (2) TASK 5 stays in the panel, because the panel is fixed by clearance. A WIN also requires that the WIN rule holds with task 5 left out; otherwise the verdict is OPEN. Every leave-one-task-out result is reported, and TurboVLA's clean result on task 5 (0/5 at zero delay, E-0038).
  (3) UNITS: 15 per task moving (inits 10-19, then 2-6) and 5 per task at speed 0 (inits 10-14). A unit without clearance is replaced by the next unused of inits 2-19, in order. Plate seeds are new. Inits 0-1 and 20-29 are excluded because our head was trained on them, 31-34 because both policies' results there are known. In tasks 0, 1, 2, 6 and 8 these states were used in E-0038 with a moving bowl and a still plate. The verdict uses only the moving units.
  (4) CAUSE: two more reference arms on the GPU, same units, TV checkpoint as on the board, moving and speed 0: TV at zero delay and TV at 7 steps (0.34 s, float weights: an upper bound for a Hailo deployment). They do not enter the verdict. "The lead is decision time" may be written only if, moving, the interval of T(OURS) / T(TV at zero delay) contains 1 and that of T(TV at zero delay) / T(TV on the Pi) lies above 1. The ratio of ratios is reported without a conclusion. TurboVLA's mode is described as "the only deployment we could make work on this board".
  (5) POWER, modelled in review_1 for 15 units per task: at true success 85 / 75 (ours / TV) WIN about 77%; at 85 / 85 about 32%, otherwise OPEN.
  (6) BUDGET: <= 8 board-h, <= 12 GPU-h. Both board arms run in blocks of one task (ours, then TurboVLA). No verdict is computed from an incomplete panel. The TurboVLA server's lifetime is set above the run time.
  (7) CLAIM: a WIN is worded "more completions per minute, with a success loss of 10 pp or more ruled out, when the plate moves until success is judged; the object to grasp stands still". "Equal success" and "moving objects" are not used.
  Also: image and state preparation of both policies is timed on the Pi and added to the delay; the ratio with the 3 s window charged to each success is reported as a secondary number. Both policies get their text features from outside the board; the report says so.

- Revision 2 (2026-12-18, user direction D-022 "보드는 최종적으로 측정하면되잖아"; before any registered unit; overrides conflicting lines above): two stages with the same units, arms, measures and rule.
  STAGE S (now): all arms in simulation on gs09 GPUs, each with the delay measured on its own device. OURS: 2 steps per decision (E-0040: 4,576 of 4,576). TV: the steps from its timing on the Pi in this build. Its verdict is SIM-WIN, SIM-LOSS or OPEN by the rule above, and it says nothing more than "in simulation with board-measured delays". It does not meet D2. Basis: E-0040 (audit pass) found our head's success on the board within 10 pp of sim; for TurboVLA only the chunk and timing parity of this build supports it, and the report says so.
  STAGE B (final, once): OURS and TV on the Pi, on the same units, when the method to be reported is settled. Run only after SIM-WIN. The D2 verdict is stage B's alone. If the head changes before then, stage S is repeated for the new head and stage B uses that one.
  After SIM-LOSS or OPEN: no board run; the result goes back to the D2 cycle.
  The predictions below are scored on stage S; stage B gets the same rows in its own run. Budget: stage S <= 20 GPU-h and only timing and parity on the board; stage B <= 8 board-h.

```predictions
- {role: win, metric: rule_win, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
- {role: kill, metric: rule_loss, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
```
