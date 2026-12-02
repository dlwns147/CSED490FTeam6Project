# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-02 15:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **On 210 never-used Spatial variants the Pi scores 81.9, matching simulation (−1.0 [−5.7, +3.8]) but 10 points below the teacher (−10.0 [−15.7, −4.8]).** The old panel had understated that gap (−4.8).
3. **The method is simple:** copy π0.5's own runs under perturbations (matched or beat DAgger in 4 / 4 tests). The gain comes from the data; our contribution is speed. **Head-to-head with TurboVLA on the Pi, done: ours is competitive** (81.9 vs. 79.0, +2.9 [−2.9, +8.6]; pre-set bar: lower bound > −5) at 18× fewer parameters and ~1/18 the decision delay. Not shown superior.
4. **Two speed-ups failed** (1-step head −8.6 on the Pi; delay-shifted labels −4 in sim). The 4-step head stays.
5. **Instructions: a data bug was hiding most of the effect.** After the fix, the head *plans* toward the named object on ~85% of frames (was ≤ 48%), and in closed loop it shows the **first real switch gain: +19 [+10, +29] points**. Two costs remain: later re-plans drift back to the usual spot, and normal-task success drops to 74%. A ceiling test shows **choosing the target is the only missing piece for the grasp**. An extra "locate the named object" loss added nothing. **Revised:** the Pi's language gap is mostly *vocabulary* ("dark rounded container" for "black bowl"), not wrong-object shortcuts: with the original wording the same tasks go 21 → 30 / 30 in sim.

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
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went from 57.1 to 85.7. Our claim is **efficiency** (18× fewer parameters, fits the Pi). **On the Pi, final (210 fresh tasks):** ours 81.9% vs. TurboVLA 79.0%, **+2.9 [−2.9, +8.6] → competitive** (the pre-set bar), not superior. We win camera (25 vs. 17) and sensor noise (25 vs. 21); TurboVLA wins reworded instructions (29 vs. 22). TurboVLA acts with ~25 control steps of delay (≈ 1.25 s per decision) vs. 1.4 for ours, and most of its failures are "never lifted anything" (21 / 44).

![turbo_pi](../../figures/turbo_pi.png)


**Why we lose on reworded instructions: the words, not the task.**

![language](../../figures/language.png)

- **Replaying the 8 board language failures in sim:** 5 also fail in sim, and all 5 use descriptive paraphrases ("darkhued rounded container", "dish on the timber storage unit"). Our frozen text table (CLIP-RN50) doesn't map them to "black bowl" / "wooden cabinet"; TurboVLA's BERT encoder does.
- **Same 30 tasks in sim** (my readout of a finished run, not yet in the notebook): reworded 21, mapped to the nearest known instruction by a small sentence model 23, original wording **30 / 30**. Retrieval recovers only 2 and misses the 26 / 30 bar set for the board test (E-0017, running on the Pi). A better text front-end is the lever, within the Pi budget.
 Its language model helps exactly where ours is weakest.
- **(b) Long tasks (LIBERO-10) resist every single fix** (~+5 each, n.s.). Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).

## 4. Instructions: from "ignores the name" to a first real gain

**The problem (on the Pi):** with two objects present, the head lifts whatever sits on its trained target's usual spot. It switched correctly in **1 / 20** pairs. High scores on reworded instructions measure robustness to rewording, not instruction following. The camera features do tell the objects apart (94% of pairs; [identity.png](../../figures/identity.png)).

![name_fix](../../figures/name_fix.png)

- **(a) A data bug hid most of the effect.** When the trainer sampled the first frame of an episode, it attached the *previous* episode's last frame as "history": a different scene, often with the arm over the basket. The first frame is the one where the name is the only cue. Fixed, the plan follows the name on 83-86% of frames (3 seeds), against 41-56% before; the control stays at 0-14%. **All magnitudes in the last two updates were bug-affected;** the direction held.
- **(b) The first move is now right; later re-plans drift back.** In swapped-name episodes the fixed head starts toward the named object in 82% of steps. That falls to 56%, 50%, 39%, then 24% as the episode goes on. Training that drops the normal data before the grasp (P-PHASE, orange) holds ~50% for longer. The likely reason: re-plans after the first frames are trained almost only on normal data, where the usual spot is always right.
- **(c) Closed loop: +19 [+10, +29] points over the control in lifting the named object for both names (21% vs. 2%), at a skill cost.** Normal-task success falls from 100% to 74% in *both* trained heads, so the cost comes from the extra weight on decision frames, not from the decorrelated data. Those frames carry the expert's fast approach (362-403 mm per 8 steps vs. 181 for our head).
- **Example from the rollouts (one swapped layout):** of 42 episodes that started toward the named object, 22 lifted it, 4 went back to the usual spot, 4 lifted another object, and 12 lifted nothing. Before the fix, 7 of 22 lifted it.
- **Ceiling test (E-0012, no training):**

![ceiling](../../figures/ceiling.png)

  - **What was tested:** our frozen head's own grasp, steered in the expert's direction toward the named object.
  - **The grasp works:** the first lift is the named object in the hardest swapped layout in **84%** of episodes (+0.84 [+0.62, +1.00] over the control); every trained head reached 0-17%. Grasp precision is our head's own (1.1 cm).
  - **Placement fails:** only 2% of normal tasks succeed. Part of that is a construction artefact (the steering never lets go after the lift).
  - **A follow-up hint:** our head's height and gripper commands seem tied to *which object it believes is the target*. If so, "direction from the expert, motor commands from our head" cannot simply be spliced together. This is a hypothesis (5 smoke episodes; Codex downgraded it).
- **Auxiliary "locate the named object" loss (E-0014): no benefit.**
  - **Closed loop:** +2 [−3, +8] points over the same head without it (1,800 episodes).
  - **The features do encode the named object** (readout 60-64%), so *the representation knows, the controller doesn't use it*.
  - **Free replication:** decorrelated data's closed-loop gain reproduced on fresh data (+21 to +23 vs. E-0010's +19).
  - **Mechanism, now confirmed in a pre-planned test:** at a mid-episode name swap, later re-plans almost never turn *away* from the usual spot (0-2%).
- **New link to the Pi benchmark gap:** among the board's fresh Spatial failures on tasks the teacher solves, the Pi head lifted the *wrong bowl* in 9 cases. That covers 4 / 8 language, 4 / 10 robot-start and 1 / 5 background failures.
  - **Example:** "the black bowl that's on the ramekin": two identical bowls, told apart only by a relation in words. Every Spatial training scene pairs one layout with one target, the same shortcut as above.
  - **Caveat:** 9 wrong lifts are worth at most ~4 board points; the full blind audit of all 38 failures is pending.
- **Teacher check for the next experiment (E-0015):** π0.5 was given the *other* bowl's relation in each of the 10 layouts.
  - **6 / 10 accepted:** it picks and places the other bowl in 57 / 57 runs.
  - **3 rejected** ("next to the ramekin / plate"): it takes the usual bowl 10 / 10, even though that instruction is itself in the training set. **The teacher has the same shortcut.**
  - **1 ambiguous.**
- **Crossed-bowl training (E-0016): not qualified, and its premise weakened.** The deployed head *already* picks the bowl a familiar relation names (25 / 30 other-bowl first lifts); the extra data adds +10 [0, +30] and costs 3 points of skill. The board's Spatial failures are paraphrase failures (above), not relation shortcuts. **Object-suite grounding and Spatial language are different problems.**
- **Hardware check (E-0013): the name decision survives the Hailo NPU exactly.** On 272 matched frames, int8 features change the plan-follows-name rate by ≤ 0.8 points (84 / 81% float → 84 / 81% NPU).
- **A mid-episode name swap (E-0011) was inconclusive.** Swapping toward the usual-spot object drew a larger response than swapping away from it (≈ +0.22 in every head), but that split was not planned in advance. The team retracted its stronger "slot-gated" wording.

## 5. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| The Pi reproduces simulation on fresh tasks | **Yes, descriptively**: −1.0 [−5.7, +3.8] on 210 new variants |
| …and 84.8 holds on fresh tasks | **Inconclusive**: 81.9 [76.7, 86.7] vs. floor 79.8; teacher gap −10 |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| Ours ≈ TurboVLA at 18× fewer parameters, on the Pi | **Yes, competitive** (+2.9 [−2.9, +8.6]); not superior |
| The Pi's language gap is a text-vocabulary problem | **Likely (sim)**: original wording 30 / 30 vs. reworded 21 |
| A 1-step head or delay-shifted labels buy speed for free | **No** (−8.6 on the Pi; −4 in sim) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| With the right direction, our head's own grasp lifts the named object | **Yes, privileged sim test**: 84% in the hardest cell; placement not solved |
| Decorrelated data + decision-frame weight make the *plan* follow the name | **Yes in sim**, ~85% after the bug fix (3 seeds) |
| …and the robot then lifts the named object | **Partly, in sim**: +19 [+10, +29] over control, but only 21% overall and skill drops to 74% |

## 6. Constructive criticism

1. **Two data-pipeline bugs in two days** (reset index, then the history boundary). Each one silently changed effect sizes. The second was caught only because a robustness check was pre-registered, which is good practice. But both were invariants a 20-line test can assert: episode k starts from reset k, and frame 0's history is its own frame. Write a sampler-invariants test and run it before every fit. Post the audit of which older numbers are affected.
2. **The crossed-bowl pivot didn't survive, and the reason was checkable in advance.** A zero-cost sim replay with the original wording (run *after* E-0016) would have shown the failures were vocabulary. Run the cheap counterfactual replay before preregistering a training arm. The blind audit of all 38 board failures is still owed. **Earlier: good pivot, keep it honest.** Linking the grounding line to a measured board gap is the strongest move in days. But only 9 wrong lifts (≤ 4 points) are documented so far. Blind-score all 38 failures *before* E-0016 results come in, as the reviewer required, or "explains the gap" will be fit to the result. Note too that E-0014 was locked within minutes of a result that questioned its premise, and it then came out null. **Earlier:** the ceiling test changed the plan, and that should be said plainly. The lead candidate (direction from the expert, motor commands from our head) assumed the two are separable; E-0012 suggests they may not be, yet the next experiment (E-0014) was locked within 15 minutes. Before more arms, run the cheap audit Codex asked for (align trajectories at the first grasp-ready pose) to settle whether motor commands depend on the believed target.
3. **Stop reading exploratory cell splits as mechanisms.** The "slot-gated" story was retracted within 10 minutes. That was the right call, but it was the second over-read in a day (my own previous diagnosis was the first). Pre-register the toward-vs-away comparison before the next run.
4. **Lead with the fresh panel, not the old one.** The teacher gap doubled on fresh tasks (−10 vs. −4.8). The headline −3.8 on the old Spatial panel is optimistic; quote both.
5. **Good: the related-work check (17 / 17 references verified) names what is new** (separating slot-name correlation from decision-frame dose, on embedded hardware), plus two proper baselines (CAG-style inference mixing, PerturBot training). Add them before any instruction-following claim. **The automated research loop also stopped at its cost cap** ($26.8 of $25) with a budget decision pending. Decide it explicitly (raise the cap, or run manual review rounds only) so the lead candidate doesn't stall. Set the cap per claim rather than per session.
6. **LIBERO-10 has had no training arm for ~2.5 days** (−18 on the board, the largest gap). The write-up still says DAgger and lacks the failed speed-ups and the instruction findings. Equivalence margins for the next replication are still unfixed.

## 7. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **TurboVLA vs. ours, on the Pi** (Q-Pi40) | Proper baseline on the fresh panel | ours − TurboVLA CI lower > −5 (competitive), > 0 (superior) | **done: competitive**, +2.9 [−2.9, +8.6]; π0.5 reference done (91.9) |
| **Instruction front-end on the Pi (E-0017)** | Does mapping paraphrases to known instructions fix the language family? | retrieved ≥ 26 / 30 and ≥ 4 net over raw | **running on the Pi** (sim companion: 23 / 30, below the bar) |
| Text-encoder upgrade (proposal) | Close the paraphrase gap inside the Pi budget (distilled sentence encoder or a paraphrase-augmented text table) | language family ≥ 26 / 30 on the board, others unchanged | proposal |
| Factorized student (C-0019) | Direction from the expert, motor from our head | same rule + skill | **on hold**: E-0012 inconclusive, premise in doubt |
| Hailo replay of the reset decision | Does the name decision survive int8 on the NPU? | same plan gate per layout | next Pi slot after Q-Pi40 |
| Combined LIBERO-10 arm (#6) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites, fresh-panel board ≈ sim, π0.5 fresh-panel reference.
- Closed Dec 1-2: 1-step head, depth scheduler, delay-shifted labels, scripted-teacher re-audit, destination correction, object selector, identity-loss location, 14×14 grid, P-USE, P-CONF / REACH / NCON, P-DOSE, P-MIX (legacy), P-PHASE (switch heading up, skill down to 38%), history-fix robustness (E-0009: effect robust, larger), P-MIX fixed (E-0010: plan gate passed, +19 closed loop, skill −26), mid-episode name swap (E-0011: inconclusive), privileged ceiling (E-0012: grasp yes, placement no; inconclusive), target-position aux loss (E-0014: no benefit), teacher relation check (E-0015: 6 / 10 layouts usable), crossed-bowl Spatial (E-0016: not qualified), NPU replay of the name decision (E-0013: transfers), **TurboVLA head-to-head (competitive)**.
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
