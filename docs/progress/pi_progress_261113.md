# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-03 03:50 UTC, for readers outside the day-to-day work.*

> **Status: paused by the PI since Dec 2 21:55 UTC.** No jobs are running; the Pi and GPUs are idle. The full 210-task re-check of the new language head had started (1-3 / 210) and was stopped with no result.
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **On 210 never-used Spatial variants the Pi scores 81.9, matching simulation (−1.0 [−5.7, +3.8]) but 10 points below the teacher (−10.0 [−15.7, −4.8]).** The old panel had understated that gap (−4.8).
3. **The method is simple:** copy π0.5's own runs under perturbations (matched or beat DAgger in 4 / 4 tests). The gain comes from the data; our contribution is speed. **Head-to-head with TurboVLA on the Pi, done: ours is competitive** (81.9 vs. 79.0, +2.9 [−2.9, +8.6]; pre-set bar: lower bound > −5) at 18× fewer parameters and ~1/18 the decision delay. Not shown superior.
4. **Two speed-ups failed** (1-step head −8.6 on the Pi; delay-shifted labels −4 in sim). The 4-step head stays.
5. **Instructions: a data bug was hiding most of the effect.** After the fix, the head *plans* toward the named object on ~85% of frames (was ≤ 48%), and in closed loop it shows the **first real switch gain: +19 [+10, +29] points**. Two costs remain: later re-plans drift back to the usual spot, and normal-task success drops to 74%. A ceiling test shows **choosing the target is the only missing piece for the grasp**. An extra "locate the named object" loss added nothing. **Language on the Pi: diagnosed and fixed.** The gap was vocabulary: the head solves all 30 reworded tasks with the original wording. Paraphrase mappers top out at 79%, but **training the head on π0.5 runs under rewordings gives 29 / 30 on the Pi** (was 22-24), level with TurboVLA, **qualified on every pre-set clause** (6 wins, 0 losses vs. the deployed head).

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

- **(a) Copying the perturbed teacher is enough.** DAgger was never significantly better at equal jobs; on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs cover the states the student reaches.
- **(b) Long tasks (LIBERO-10) resist every single fix** (~+5 each, n.s.). Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).
- **Ours vs. TurboVLA (216M), both on the Pi, 210 fresh tasks: 81.9 vs. 79.0, +2.9 [−2.9, +8.6] → competitive** (pre-set bar), not superior, at 18× fewer parameters. TurboVLA acts ~25 control steps late (≈ 1.25 s per decision, ours 1.4 steps); most of its failures never lift anything (21 / 44).

![turbo_pi](../../figures/turbo_pi.png)

## 4. Reworded instructions on the Pi: diagnosed and fixed

TurboVLA's one clear win above was reworded instructions (29 vs. 22). Why, and the fix:

![language](../../figures/language.png)

- **(a) It is the words, not the task.** On the same 30 reworded tasks on the Pi, our head succeeds on **30 / 30** when given the original training wording (24 reworded; 6 wins, 0 losses). **Example:** "pick up the darkhued rounded container…" fails; "pick up the black bowl…" in the same scene succeeds. Our frozen text table (CLIP-RN50) doesn't map such descriptions; TurboVLA's BERT does.
- **(b) Mapping rewordings to known commands doesn't work.** On 360 held-out rewordings the best model maps 79% exactly right (a 7B LLM: 72%; needed 95%). The rewordings change the *object description* while the 10 commands differ only in the *relation*, so mappers confuse relations; a wrong mapping almost always fails (1 / 8).
- **The fix: train the head on π0.5 runs under 240 rewordings** (control: same runs, original wording).

![paraphrase](../../figures/paraphrase.png)

  - **(a) Sim, 120 held-out rewordings:** 111 vs. 92 (control) vs. 83 (deployed): **+19 net [+8, +31] from the wording itself**, +9 from more data; original wording unchanged (120 / 120).
  - **(b) On the Pi, 30 locked reworded tasks: 29 / 30** vs. 23 (deployed head, same session) and 21 (control); **6 wins, 0 losses → qualified on all four pre-set clauses**, level with TurboVLA and π0.5. Same 12M head, same ~50 ms decision.

## 5. Choosing the named object (Object suite, simulation)

**The problem (Pi):** with two objects present, the head lifts whatever sits on its target's usual spot; it switched correctly in **1 / 20** pairs, although its camera features tell the objects apart (94%; [identity.png](../../figures/identity.png)).

![name_fix](../../figures/name_fix.png)

- **(a) Data that breaks the name-spot link + weight on the first frames makes the plan follow the name ~85%** (after fixing a sampler bug that had hidden half the effect). The Hailo NPU preserves this exactly (≤ 0.8 points float vs. int8).
- **(b) Later re-plans drift back** to the usual spot (82% → 24% of steps toward the named object).
- **(c) Closed loop: +19 [+10, +29] over control, but only 21% overall and normal skill falls to 74%.** **Example:** of 42 episodes that started toward the named object, 22 lifted it, 4 returned to the usual spot, 12 lifted nothing.

![ceiling](../../figures/ceiling.png)

- **Ceiling test (no training):** steering our own head in the expert's direction lifts the named object in **84%** of the hardest layout, so target choice is the missing piece for the grasp; placement still fails (2%).
- **Closed with no gain:** a "locate the named object" loss (+2 [−3, +8]; the features know, the controller doesn't use it) and crossed-bowl Spatial data (the Spatial failures turned out to be wording, §4). Pre-planned test: later re-plans almost never turn *away* from the usual spot (0-2%).

## 6. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| The Pi reproduces simulation on fresh tasks | **Yes, descriptively**: −1.0 [−5.7, +3.8] on 210 new variants |
| …and 84.8 holds on fresh tasks | **Inconclusive**: 81.9 [76.7, 86.7] vs. floor 79.8; teacher gap −10 |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| Ours ≈ TurboVLA at 18× fewer parameters, on the Pi | **Yes, competitive** (+2.9 [−2.9, +8.6]); not superior |
| The Pi's language gap is a text-understanding problem | **Yes, board-measured**: original wording 30 / 30 vs. reworded 24 |
| An off-the-shelf paraphrase mapper fixes it | **No**: best 79% exact (needed 95%); on the Pi 23 vs. 24 |
| Training on π0.5 runs under rewordings fixes it | **Yes in sim** (+19 net vs. control); **Yes on the Pi**: 29 / 30, qualified (6-0 vs. deployed head) |
| A 1-step head or delay-shifted labels buy speed for free | **No** (−8.6 on the Pi; −4 in sim) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| With the right direction, our head's own grasp lifts the named object | **Yes, privileged sim test**: 84% in the hardest cell; placement not solved |
| Decorrelated data + decision-frame weight make the *plan* follow the name | **Yes in sim**, ~85% after the bug fix (3 seeds) |
| …and the robot then lifts the named object | **Partly, in sim**: +19 [+10, +29] over control, but only 21% overall and skill drops to 74% |

## 7. Constructive criticism

1. **Two data-pipeline bugs in two days** (reset index, then the history boundary). Each one silently changed effect sizes. The second was caught only because a robustness check was pre-registered, which is good practice. But both were invariants a 20-line test can assert: episode k starts from reset k, and frame 0's history is its own frame. Write a sampler-invariants test and run it before every fit. Post the audit of which older numbers are affected.
2. **Good: the language line went from diagnosis to a board-level fix in ~6 hours,** with a control that separates "more data" (+9) from "the wording" (+19). Three cautions:
   - **Fairness of the headline:** the fix uses 240 new π0.5 runs on Spatial. Compare against TurboVLA fine-tuned on the same runs before claiming we beat it on language.
   - **A process slip:** the deployed-head arm was missing from the board run because its file had been deleted from the Pi. Add a pre-flight check that every arm's file exists on the board.
   - **Re-run the full 210-task fresh panel:** the language fix must not cost other families before it replaces the deployed head.
   - **Still owed:** the blind audit of all 38 board failures.
7. **Before resuming, settle the open PI decisions** listed in ESCALATIONS.md: the automated loop's budget (it spent $147 of $200 and its queue E-0020…E-0028 is half-run, with E-0024 interrupted mid-run: discard its partial results), the provenance audit of E-0005 / E-0009, and whether to publish the vendored loop code. **Priority on restart:** the 210-task re-check, since the language head can't replace the deployed one until it shows no loss elsewhere.
3. **Stop reading exploratory cell splits as mechanisms.** The "slot-gated" story was retracted within 10 minutes. That was the right call, but it was the second over-read in a day (my own previous diagnosis was the first). Pre-register the toward-vs-away comparison before the next run.
4. **Lead with the fresh panel, not the old one.** The teacher gap doubled on fresh tasks (−10 vs. −4.8). The headline −3.8 on the old Spatial panel is optimistic; quote both.
5. **Good: the related-work check (17 / 17 references verified) names what is new** (separating slot-name correlation from decision-frame dose, on embedded hardware), plus two proper baselines (CAG-style inference mixing, PerturBot training). Add them before any instruction-following claim. **The automated research loop also stopped at its cost cap** ($26.8 of $25) with a budget decision pending. Decide it explicitly (raise the cap, or run manual review rounds only) so the lead candidate doesn't stall. Set the cap per claim rather than per session.
6. **LIBERO-10 has had no training arm for ~2.5 days** (−18 on the board, the largest gap). The write-up still says DAgger and lacks the failed speed-ups and the instruction findings. Equivalence margins for the next replication are still unfixed.

## 8. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **TurboVLA vs. ours, on the Pi** (Q-Pi40) | Proper baseline on the fresh panel | ours − TurboVLA CI lower > −5 (competitive), > 0 (superior) | **done: competitive**, +2.9 [−2.9, +8.6]; π0.5 reference done (91.9) |
| **Paraphrase training (E-0019)** | Teach the head the rewordings directly | Pi: ≥ 28 / 30, ≥ 4 net over the deployed head, 0 head-only wins, ≥ 2 net over control | **done: qualified** (Pi 29 / 30 vs. 23 and 21) |
| **Full-panel re-check (E-0029)** | The new head on all 210 fresh tasks, on the Pi | no family worse than −3 / 30; total ≥ 81.9 | **stopped by the pause at 1-3 / 210; first thing to restart** |
| Instruction mapper (E-0017 / E-0018) | Cheap fix without retraining | ≥ 95% exact mapping | **closed: no** (best 79%) |
| Factorized student (C-0019) | Direction from the expert, motor from our head | same rule + skill | **on hold**: E-0012 inconclusive, premise in doubt |
| Hailo replay of the reset decision | Does the name decision survive int8 on the NPU? | same plan gate per layout | next Pi slot after Q-Pi40 |
| Combined LIBERO-10 arm (#6) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed** (detail in the [full record](pi_progress_261113_full.md)): Dec 2 alone closed the TurboVLA head-to-head (competitive), the NPU check of the name decision (transfers), the ceiling test, the target-position loss, crossed-bowl Spatial and the paraphrase mappers (all no / inconclusive).
