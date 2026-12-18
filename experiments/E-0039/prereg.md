# E-0039 — Does the decision pause itself cost grasps on a moving target? Timing swapped within each policy (project track, G-7)

- Id: E-0039
- Track: project (G-5/G-6/G-7). Runs on: sim, gs09.
- Gap: E-0038 (hold, audit pass) could not say why TurboVLA loses first grasps when the bowl moves: its 1.2 s pause and its policy are confounded, and no run had TV without the pause or OURS with it. E-0033 swapped timing for an older head only, on the belts that G-10 rejected. The project's case for on-board speed (G-7) rests on this cause.
- Estimand: for each policy P in {OURS, TV}, on the five M2 tasks as a fixed panel: A_P = [G(P, fast) - G(P, pause)] moving - [G(P, fast) - G(P, pause)] at speed 0, where G is the first-grasp success rate. A_P is the part of the pause's cost that exists only because the target moves.
- First grasp (defined from the trace, same code for every arm): the first two-finger contact or the first completed gripper closure after the start, whichever comes first; success = the bowl is then lifted >= 3 cm before the gripper is commanded open. An episode that never closes counts as a failure.
- Hypothesis: a paused policy closes where the bowl was, so A_P > 0 for both policies.
- Rival mechanism: the loss belongs to the policy, not to its timing (E-0038 audit: TV's hand misses even the bowl position it last observed, 5.4 cm, and lies nearer the start position, 2.0 cm). Then removing TV's pause does not restore its moving first grasps and A_TV is about 0.
- Arms, each moving and at speed 0 (8 cells): OURS-fast (E-0038 OURS), OURS-pause (same head, weights and 8 executed actions, but synchronous with a 24-tick hold after each observation), TV-pause (E-0038 TV), TV-fast (same checkpoint and 12-action chunk, no hold, the one-to-two-step delay mix of OURS). Only timing differs within a policy.
- Code change: small, on a copy of experiments/E-0038/code (M2 family, exec_3 belt, unchanged success check and belt ranges method).
- Inputs: ckpt/t2_ours_para_t.pt, the TurboVLA checkpoint and parity config of E-0038, experiments/E-0038/code.
- Units: (task in {0, 1, 2, 6, 8}, init 20-49), seeds 19000 + 100*task, paired over all 8 cells; units without a 5 cm belt range dropped before any arm runs. About 150 per cell. These inits served in E-0038 gates with other seeds; its panel (inits 0-19) is not reused.
- Scorer: code/analyze.py. Interval: two-sided 97.5% (two policies) from a bootstrap of units stratified by task (20k, seed 20261201), tasks weighted equally and treated as fixed, because the claim is about this panel; the t interval over the five tasks is reported beside it and decides only whether the claim may be worded beyond these tasks.
- Rule, per policy: TIMING if A_P lower bound > 0 and the moving difference G(fast) - G(pause) lower bound > 0; NOT-TIMING if A_P upper bound < +10 pp; else OPEN. Experiment: WIN if both policies are TIMING; KILL if TV is NOT-TIMING; else INCONCLUSIVE, reported per policy.
- Secondary (no decision): success@60 s and throughput in all cells; A_P on success@60 s; hand-to-bowl error at first closure against the bowl's current, last observed and start positions; belt direction and distance moved during the pause; per task.
- Sanity test: OURS-fast and TV-pause run through the new code reproduce E-0038 traces step by step on 5 panel units each; the logged hold is 24 ticks per decision in pause arms and 0 in fast arms; the first-grasp labels agree with a hand check of 20 traces, including misses, drops and wrong-object grasps.
- Gates on the data: launch or stuck events <= 10% per cell; the rule recomputed without affected units must agree, else INCONCLUSIVE.
- Breakdown: task, policy, timing, belt condition, belt direction.
- Recorded: E-0038 per-step traces and episode rows plus the first-grasp fields.
- Threshold basis: 10 pp is the smallest first-grasp loss that would matter next to E-0038's post hoc +29 pp; with 150 paired units the standard error of A_P is roughly 5-7 pp.
- Budget: <= 10 GPU-h. Where: gs09 dlimp GPUs 0-7, released when the run ends.
- Actions: WIN -> the on-board speed case is causal on this panel: take it to the board (own prereg). KILL -> drop the speed argument for moving targets; the next project-track question is perception or training of moving targets, for TV and our head alike. INCONCLUSIVE -> report per policy, no larger rerun.
- Scope: the target moves until it is touched (E-0038 limit; G-10 not met).

- Revision after review_1 (2026-12-18, before any data; overrides conflicting lines above). All four issues accepted:
  (1) Decision arms differ by the hold only: `--mode sync --d 1` (fast) against `--mode sync --d 24` (pause), for OURS and for TV, each with its own executed horizon. OURS async (the deployed E-0038 mode) is a reported reference, moving and at speed 0: 10 cells in all.
  (2) First-grasp attempt: starts when the gripper is commanded closed for 3 consecutive steps; succeeds if the target bowl then rises >= 3 cm with two-finger contact before 3 consecutive open steps. Everything else, including no attempt within 60 s, is a failure; there is no time window. Known answer: on the E-0038 traces this label gives an OURS - TV motion effect of about +12 pp (the +29 pp quoted above came from the audit's 4 s window and is withdrawn as a basis).
  (3) Two-sided 95% intervals; the margin is 17 pp, half of TV's own 33 pp first-grasp loss to motion.
  (4) Rule, per policy P, with M_P = moving G(fast) - G(pause). TIMING: A_P and M_P lower bounds > 0 and the A_P estimate stays >= +5 pp after dropping its most influential task. NOT-TIMING: not TIMING, and the upper bounds of A_P and M_P both < +17 pp. Else OPEN. Experiment, in this order: WIN if both are TIMING; KILL if TV is NOT-TIMING and OURS is not TIMING; else INCONCLUSIVE, reported per policy. The 10% artefact gate and its sensitivity rule stay. rule_win and rule_kill are written 0/1 for OURS and 0 for TV.

- Final revision after exec_1 (2026-12-18, before any registered data):
  (1) The registered verdict is the one code/analyze.py writes from the rule above, recomputed independently by the audit. The kit's scripts/score.py (14b8358) marks any single-row rule metric "invalid", so its verdict is not used here.
  (2) The primary label stays as registered (two-finger contact). The hand check agreed on 17 of 20 traces; 2 of the 3 misses are real one-finger carries. The analyzer's one-finger variant is therefore a second sensitivity rule: if it gives another verdict, the result is INCONCLUSIVE.
  (3) The 10% artefact gate covers the 8 decision cells; its sensitivity run drops a unit from all four cells of a policy.
  (4) Limits stated in advance: fast arms still hold one step; the arm comes to rest during the long hold only; pause arms close later (about 8.5-11 s against 2.8 s) and so meet another belt phase. "Pause" means all of this together.
  (5) The PI saw the smoke only as "10 cells complete", not its rates.

```predictions
- {role: win, metric: rule_win, group: OURS, vs: TV, direction: above, threshold: 0.5}
- {role: kill, metric: rule_kill, group: OURS, vs: TV, direction: above, threshold: 0.5}
```
