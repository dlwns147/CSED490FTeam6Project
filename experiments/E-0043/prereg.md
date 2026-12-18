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

```predictions
- {role: win, metric: rule_win, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
- {role: kill, metric: rule_loss, group: OURS, vs: TV, direction: above, threshold: 0.5, rule: true, analyzer: code/analyze.py}
```
