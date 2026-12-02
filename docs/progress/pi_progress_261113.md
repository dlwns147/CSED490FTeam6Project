# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-02 06:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **On 210 never-used Spatial variants the Pi scores 81.9, matching simulation (−1.0 [−5.7, +3.8]) but 10 points below the teacher (−10.0 [−15.7, −4.8]).** The old panel had understated that gap (−4.8).
3. **The method is simple:** copy π0.5's own runs under perturbations (matched or beat DAgger in 4 / 4 tests). The gain comes from the data; our contribution is speed. **Head-to-head with TurboVLA on the Pi: tied so far** (84 / 210 tasks, trend only).
4. **Two speed-ups failed** (1-step head −8.6 on the Pi; delay-shifted labels −4 in sim). The 4-step head stays.
5. **Instructions: a data bug was hiding most of the effect.** After the fix, the head *plans* toward the named object on ~85% of frames (was ≤ 48%), and in closed loop it shows the **first real switch gain: +19 [+10, +29] points**. Two costs remain: later re-plans drift back to the usual spot, and normal-task success drops to 74%.

---

## 1. The headline, on the Pi

![headline](../../figures/headline.png)

| On the real Pi (105 LIBERO-Plus tasks per suite) | Spatial | Object | LIBERO-10 |
|---|---|---|---|
| **New head, board** | **86.7** | **81.0** | **62.9** |
| New head, simulation (same tasks) | 82.9 | 79.0 | 57.1 |
| π0.5 teacher, simulation | 90.5 | 88.6 | 81.0 |
| Board − teacher | −3.8 [−9.5, +1.9] | −7.6 [−14.3, −1.0] | −18.1 [−27.6, −8.6] |

- **What the new head is:** π0.5 runs the tasks under all seven perturbation families with the benchmark's exact (often reworded) instructions; our 12M student is trained once to copy those runs, one head per suite. Evaluation tasks were never used in training (overlap 0 / 420).
- **Example of what changed:** on the 15 Spatial tasks with camera sensor noise, the old head scored 2 / 15, the new head 14 / 15 (14 on the board too), the teacher 15 / 15.

**Fresh-task replication on the Pi** (210 Spatial variants never used anywhere, 30 per family):

![replication](../../figures/replication.png)

- **(a) The Pi tracks simulation in every family** (within 3 / 30). **The teacher gap is uneven:** language rewording 22 vs. 29, robot start 20 vs. 25, background 25 vs. 30; on camera the student matches the teacher (25 vs. 24).
- **(b) The pre-set test is inconclusive:** 81.9 [76.7, 86.7] straddles the floor of 79.8 (5 below the old 84.8). π0.5 here runs in simulation with zero delay: a ceiling, not a deployable competitor.
- **Retraining is stable overall, not per family:** two new seeds give 81.0 and 82.4 vs. 82.9, but single families move by up to 27 points ([seed_spread.png](../../figures/seed_spread.png)).

## 2. Speed: the 4-step head stays

![one_step](../../figures/one_step.png)

- **1-step head, on the Pi (105 LIBERO-10 tasks, paired):** the round trip fell from 76 to 57 ms, but success fell too (50.5 vs. 59.0, −8.6 [−18.1, +1.0]). Not adopted.
- **Delay-shifted labels (sim, moving belt): no gain** (−4 [−14, +5]). In 2 steps the belt moves 1 cm, against a typical grasp error of ~5.7 cm, so "the target moved" cannot explain the cost of delay.

## 3. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.** DAgger was never significantly better at equal jobs, and on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs already cover the states the student reaches.
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went from 57.1 to 85.7. Our claim is **efficiency** (18× fewer parameters, fits the Pi). **On the Pi so far (84 / 210 fresh tasks):** both 78.6%, difference 0.0 [−9.5, +9.5]. TurboVLA is better on reworded instructions (23 vs. 16 of 24) and worse on camera shifts (17 vs. 25 of 30). Its language model helps exactly where ours is weakest.
- **(b) Long tasks (LIBERO-10) resist every single fix** (~+5 each, n.s.). Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).

## 4. Instructions: from "ignores the name" to a first real gain

**The problem (on the Pi):** with two objects present, the head lifts whatever sits on its trained target's usual spot. It switched correctly in **1 / 20** pairs. High scores on reworded instructions measure robustness to rewording, not instruction following. The camera features do tell the objects apart (94% of pairs; [identity.png](../../figures/identity.png)).

![name_fix](../../figures/name_fix.png)

- **(a) A data bug hid most of the effect.** When the trainer sampled the first frame of an episode, it attached the *previous* episode's last frame as "history": a different scene, often with the arm over the basket. The first frame is the one where the name is the only cue. Fixed, the plan follows the name on 83-86% of frames (3 seeds), against 41-56% before; the control stays at 0-14%. **All magnitudes in the last two updates were bug-affected;** the direction held.
- **(b) The first move is now right; later re-plans drift back.** In swapped-name episodes the fixed head starts toward the named object in 82% of steps. That falls to 56%, 50%, 39%, then 24% as the episode goes on. Training that drops the normal data before the grasp (P-PHASE, orange) holds ~50% for longer. The likely reason: re-plans after the first frames are trained almost only on normal data, where the usual spot is always right.
- **(c) Closed loop: +19 [+10, +29] points over the control in lifting the named object for both names (21% vs. 2%), at a skill cost.** Normal-task success falls from 100% to 74% in *both* trained heads, so the cost comes from the extra weight on decision frames, not from the decorrelated data. Those frames carry the expert's fast approach (362-403 mm per 8 steps vs. 181 for our head).
- **Example from the rollouts (one swapped layout):** of 42 episodes that started toward the named object, 22 lifted it, 4 went back to the usual spot, 4 lifted another object, and 12 lifted nothing. Before the fix, 7 of 22 lifted it.
- **A mid-episode name swap (E-0011) was inconclusive.** Swapping toward the usual-spot object drew a larger response than swapping away from it (≈ +0.22 in every head), but that split was not planned in advance. The team retracted its stronger "slot-gated" wording.

## 5. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| The Pi reproduces simulation on fresh tasks | **Yes, descriptively**: −1.0 [−5.7, +3.8] on 210 new variants |
| …and 84.8 holds on fresh tasks | **Inconclusive**: 81.9 [76.7, 86.7] vs. floor 79.8; teacher gap −10 |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| Ours ≈ TurboVLA at 18× fewer parameters, on the Pi | **Trend only** (84 / 210 tasks: tied) |
| A 1-step head or delay-shifted labels buy speed for free | **No** (−8.6 on the Pi; −4 in sim) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| Decorrelated data + decision-frame weight make the *plan* follow the name | **Yes in sim**, ~85% after the bug fix (3 seeds) |
| …and the robot then lifts the named object | **Partly, in sim**: +19 [+10, +29] over control, but only 21% overall and skill drops to 74% |

## 6. Constructive criticism

1. **Two data-pipeline bugs in two days** (reset index, then the history boundary). Each one silently changed effect sizes. The second was caught only because a robustness check was pre-registered, which is good practice. But both were invariants a 20-line test can assert: episode k starts from reset k, and frame 0's history is its own frame. Write a sampler-invariants test and run it before every fit. Post the audit of which older numbers are affected.
2. **The skill cost is the next bottleneck, and it has a clear suspect.** Both trained heads lose 26 points regardless of the data, which points at the up-weighted expert chunks and their speed. The running ceiling test (E-0012: expert direction, our head's speed) has the right control. Report all four cells, not only the one primary cell, so a pass can't hide a nominal-skill loss.
3. **Stop reading exploratory cell splits as mechanisms.** The "slot-gated" story was retracted within 10 minutes. That was the right call, but it was the second over-read in a day (my own previous diagnosis was the first). Pre-register the toward-vs-away comparison before the next run.
4. **Lead with the fresh panel, not the old one.** The teacher gap doubled on fresh tasks (−10 vs. −4.8). The headline −3.8 on the old Spatial panel is optimistic; quote both.
5. **The automated research loop stopped at its cost cap** ($26.8 of $25) with a budget decision pending. Decide it explicitly (raise the cap, or run manual review rounds only) so the lead candidate doesn't stall. Set the cap per claim rather than per session.
6. **LIBERO-10 has had no training arm for ~2.5 days** (−18 on the board, the largest gap). The write-up still says DAgger and lacks the failed speed-ups and the instruction findings. Equivalence margins for the next replication are still unfixed.

## 7. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **TurboVLA vs. ours, on the Pi** (Q-Pi40) | Proper baseline on the fresh panel | ours − TurboVLA CI lower > −5 (competitive), > 0 (superior) | **running on the Pi, 84 / 210**; π0.5 reference done (91.9) |
| Ceiling test (E-0012, sim, no training) | Can the expert's *direction* + our head's *speed* lift the named object and keep skill? | hardest swapped cell ≥ 60% named lifts, +15 over the matched-speed control, skill within 5 | **running, ~180 / 600 episodes** |
| Factorized student (C-0019, lead candidate) | Learn the direction from the expert over *all* pre-grasp re-plans, speed / grasp from our head | same closed-loop rule + skill retained | fit only if E-0012 passes |
| Hailo replay of the reset decision | Does the name decision survive int8 on the NPU? | same plan gate per layout | next Pi slot after Q-Pi40 |
| Combined LIBERO-10 arm (#6) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites, fresh-panel board ≈ sim, π0.5 fresh-panel reference.
- Closed Dec 1-2: 1-step head, depth scheduler, delay-shifted labels, scripted-teacher re-audit, destination correction, object selector, identity-loss location, 14×14 grid, P-USE, P-CONF / REACH / NCON, P-DOSE, P-MIX (legacy), P-PHASE (switch heading up, skill down to 38%), history-fix robustness (E-0009: effect robust, larger), P-MIX fixed (E-0010: plan gate passed, +19 closed loop, skill −26), mid-episode name swap (E-0011: inconclusive).
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
