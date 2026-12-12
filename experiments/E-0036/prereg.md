# E-0036 — Execute through a predicted release on moving-receptacle placing (VREgo commitment rule, project track transfer)

- Id: E-0036
- Track: project (G-5/G-6/G-7; deliverable D2). Known-method transfer, no novelty gate (CHARTER 1.4). Suite: v1 (CHARTER 3b), decision D2; deviations: sim-only adoption screen against the same head without the rule; TurboVLA / pi0.5 not in the decision rule (their E-0034 rows descriptive only).
- Gap: our 12M head fails to place on a moving receptacle (E-0034: 34 of 54 F3 failures in the place phase, run to the 60 s cap). VREgo (arXiv:2611.07272 §5.4, Table 6) executes a chunk through its predicted gripper opening instead of the fixed prefix and removes persistent-holding failures on a static task (18.0 -> 24.8 completion). Not tested on moving receptacles or on a distilled 50 ms head.
- Parent: E-0034 (HOLD, sim), E-0035 (running: DAgger labels; separate intervention). Gate lines: batch 261213-0450-G7b9 K1, Codex gate REJECT moderate as research ("the operation is an existing published rule ... a straightforward VREgo transfer belongs on the project track"); research question under repair separately.
- Premises: F3 base 50% on 100 cells (E-0034 stage S, HOLD, not audited); place-phase failures 34/54 (same).
- Strongest comparator: the deployed loop itself (async E8, method in use t2_ours_para_t). Published reference: VREgo Table 6 commitment row (static stacking, retrained policy, 100 layouts x 4 seeds): 18.0 -> 24.8; not reproduced (different task and policy).
- Estimand: paired difference in F3 v10 success at 60 s (one env clock), release-commit minus E8, same head, same cells.
- Hypothesis: re-deciding every 8 steps keeps pushing the predicted gripper-open beyond the executed prefix while the receptacle moves; executing through it releases on time.
- Rival mechanism: the head trails the receptacle (lag); executing through the release then drops objects beside the receptacle: release-off-target failures rise and the gain is <= 0.
- Code change: small (one flag in the async loop: when the current chunk predicts gripper open (sign flip of the gripper channel) at index k > 8 while the gripper is closed, execute indices up to and including k before the next decision; otherwise E8).
- Inputs: t2_ours_para_t.pt; rt_eval_e35.py / rt_eval_e33b.py F3 v10 and F2 d8t families; LIBERO-Spatial static.
- Units: seed (task x init). Units per arm: 200 (F3 v10, tasks 0-9 x inits 0-19). Pairing: paired, both arms in the same jobs on the same host, interleaved per cell.
- Arms: E8 (incumbent loop) | RC (release-commit). Descriptive extras on the same chain: F2 d8t on the E-0034 stage-S seeds (100) both arms; static LIBERO-Spatial tasks 0-9 x inits 0-9 (100) both arms, 220-step cap.
- Runs on: sim (gs09 dlimp GPUs 0-3, CPU-render reference chain); per_unit rows carry `ran_on`.
- Scorer: env success at 60 s from the sim log; analyze.py (task-cluster bootstrap).
- Breakdown: task, init, family, arm; failure phase at termination; release events (predicted-open index, executed or postponed), release-off-target count, gripper-to-receptacle offset at release.
- Recorded: per decision: predicted chunk gripper channel, executed prefix length, timing; per episode: success, time, phase, poses.
- Sanity test: on static LIBERO-Spatial with no predicted open beyond index 8, RC and E8 give identical action streams on 5 cells (max abs diff 0).
- Sample size: F3 base near 50%; with 20-40% discordance the paired SD of the difference is 0.45-0.63, SE 3.2-4.5 pp at 200 cells, 95% half-width 6-9 pp before clustering (task clustering may widen it; task vectors reported).
- Test: task-cluster bootstrap of the paired difference, 20k, seed 20261201, two-sided 95%, strict bounds.
- Threshold basis: +10 pp is the smallest gain that would change the board decision against TurboVLA (E-0034 F3 ratio 0.83 needs about +10 pp of our success to pass 1.0).
- Decision table (PI, before review):
  | Outcome | Action |
  |--|--|
  | WIN: RC - E8 >= +10 pp, lower bound > 0, static RC - E8 lower bound > -5 pp | RC becomes the deployed loop for D2; board stage (own prereg: E8, RC, TurboVLA on the board chain) |
  | KILL: upper bound < +10 pp | keep E8; record that release postponement is not the F3 limit for this head |
  | otherwise | INCONCLUSIVE: keep E8, no board stage |
- Budget: <= 6 GPU-h (800 episodes at <= 60 s on 4 GPUs x 2 clients, ~1.5-2 h wall); executor $8; readable within 4 h.
- Where: gs09 dlimp GPUs 0-3 (free now; E-0035 holds 4-7).

```predictions
- {role: win, metric: success_60s, group: RC, vs: E8, direction: above, threshold: 0.10}
- {role: kill, metric: success_60s, group: RC, vs: E8, direction: below, threshold: 0.10}
```
