# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-01 15:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, distractor objects, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite now scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **Spatial is ~5 points below the 3B teacher, n.s.:** 84.8 vs. 89.5 over 210 paired episodes, −4.8 [−10.5, +1.0].
3. **The method got simpler.** Copying π0.5's own runs under perturbations matched or beat our on-policy (DAgger) collection in all four tests, and needs ~3× fewer teacher calls.
4. **The gain comes from the data; our model's contribution is speed.** TurboVLA (216M) trained on the same data gains as much (+28.6 vs. our +30.5). On the Pi it is no better (81.0 vs. our 86.7) and is 16× slower per decision (1.25 s vs. 79 ms).
5. **Open problems:**
   - **Long tasks:** a 24-point gap to π0.5 on LIBERO-10. Five different fixes each gave ~+5, n.s.
   - **Swapped objects:** 0% for every student; π0.5 itself is weak here.
   - **Instructions:** on the Pi, changing the object name changes the lifted object in only 1 of 20 cases. A scripted teacher that knows the true object poses now labels swaps correctly (200 / 200 named lifts); it is being made to grasp like the student before any training.

---

## 1. The headline, on the Pi

![headline](../../figures/headline.png)

| On the real Pi (105 LIBERO-Plus tasks per suite) | Spatial | Object | LIBERO-10 |
|---|---|---|---|
| **New head, board** | **86.7** | **81.0** | **62.9** |
| New head, simulation (same tasks) | 82.9 | 79.0 | 57.1 |
| π0.5 teacher, simulation | 90.5 | 88.6 | 81.0 |
| Board − teacher | −3.8 [−9.5, +1.9] | −7.6 [−14.3, −1.0] | −18.1 [−27.6, −8.6] |

- **What the new head is:**
  - π0.5 runs the tasks under all seven LIBERO-Plus perturbation families, with the benchmark's exact (often reworded) instructions.
  - Our 12M student is trained once to copy those runs, one head per suite.
  - The evaluation tasks were never used in training (collection vs. evaluation overlap 0 / 420).
- **Board = simulation, every time:**
  - The Pi is within 6 points of simulation in all three suites, and was again on a second start state (82.9 vs. 86.7).
  - Re-checked: the exported heads on the Pi are bit-identical to the trained checkpoints (SHA-256 recorded).
- **Board timing:**
  - encoder 15.8 ms + head 32 ms;
  - round trip 75-79 ms;
  - 65-80% of actions land 1 control step (50 ms) late, the rest 2.
- **Example of what changed:** the 15 Spatial tasks with camera sensor noise. The old head scored 2 / 15; the new head 14 / 15 (14 on the board too); the teacher 15 / 15.
- **Where Spatial still loses to the teacher** (3 start states pooled, simulation):

  | Background | Camera | Language | Light | Layout | Robot start | Noise |
  |---|---|---|---|---|---|---|
  | **80 vs. 100** | **53 vs. 69** | 91 vs. 98 | 100 vs. 100 | 93 vs. 93 | 80 vs. 76 | 98 vs. 93 |

  All of the remaining gap is in **background and camera**.

## 2. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.**
  - We used to let the student drive and ask π0.5 to label its states (DAgger). On every fix it was compared with simply copying π0.5's own runs under the same perturbation, with equal jobs. Copying was never significantly worse, and on noise + background it was better (−10 [−20, −2]). Only object-moved leaned towards DAgger (+11, n.s.).
  - Why: π0.5 is robust enough (69-85% success under the perturbations) that its own runs already cover the states the student reaches.
  - Cost: half the teacher runs reached the full result (91.7 at 50% and at 100%). That is ~32k teacher-labelled frames vs. ~100k for DAgger.
- **Same data, other model:** TurboVLA fine-tuned on our π0.5 runs went from 57.1 to 85.7 (+28.6 [+18, +39]). So the recipe is general, and our claim is **efficiency**: 18× fewer parameters, and it fits the Pi.
- **Latency on a moving target:** on a moving belt (10 cm/s), TurboVLA at its Pi latency vs. at zero latency loses 8.5 points (61.0 vs. 69.5). Ours scores 64.5, a +3.5 edge, n.s. It is **efficiency at equal success**, not a capability win, at this speed.
- **Combined perturbations are predictable:** for camera turned 30° plus a moving belt, success ≈ s(camera) × s(belt) / s(none). On the Pi: 48 observed vs. 44.5 predicted.
- **(b) Long tasks (LIBERO-10) resist every fix.** These all gave ~+5, n.s.:
  - a 3.4× wider or 2× deeper head;
  - another round of DAgger data, or the same amount of teacher data;
  - a memory of which subtask is done;
  - even π0.5's own vision features.

  The student's typical failure is a grasp-retry loop: 11.7 gripper closes per failed episode, vs. 3.2 in π0.5's own failures.
- **Two new diagnostics, both closed:**
  - **Response to the object's position:** moving the object 1 cm changes the student's action ~4-5× less than π0.5's (4-7% of the response power). But this is equally true at grasps that work and at grasps that fail, so it does not explain the retries.
  - **Does it matter?** Moving the task object 4 cm before the episode costs only −5.0 [−11.7, +1.7] (91.7 → 86.7, 60 paired episodes). So there is no training arm for it.

## 3. Swapped objects and instructions: mostly a teacher limit

| Board, official LIBERO-PRO (30 episodes each) | Reworded instruction | New object look | Positions swapped | New task |
|---|---|---|---|---|
| Spatial | 80.0 (old head 46.7) | 90.0 | 0 | 0 |
| Object | 96.7 (old 96.7) | 90.0 | 0 | 0 |
| LIBERO-10 | 83.3 (**old 100**) | 56.7 (old 36.7) | 0 | 0 |
| π0.5 (sim), for reference | 83-100 | 63-97 | 7-47 | 0 |

- **Examples:**
  - **Spatial swap:** the student lifts the right bowl (83% of episodes, π0.5 87%) but sets it down 23.7 cm from the moved plate; π0.5 gets within 4.5 cm.
  - **Object swap:** no student ever lifts the target (0 / 30); π0.5 lifts it in 17%.
  - **Same scene, new object named:** told to pick a different object in an unchanged scene, π0.5 still goes to the scene's usual target 40% of the time and to the named object only 30%; the student 45% / 20%.
- **Reading:** the teacher itself is largely anchored to the scene layout, so imitating it cannot teach a student which object a sentence means.
  - Three probes of the "destination" failure (moving the plate at pickup, mid-carry, and late) found no deficit specific to the student that π0.5 could teach.

![xinst](../../figures/xinst.png)

- **The instruction test on the Pi:**
  - Two objects A (the trained target) and B, in the original or swapped layout, with an instruction naming A or B.
  - The new head lifts whatever sits on A's usual spot in 29 of 40 episodes. It switches correctly between A and B in **1 of 20** pairs.
  - The old head behaves the same (also 1 / 20).
  - So the high scores on reworded instructions (section 3 table) measure robustness to rewording, **not instruction following**.
- **Next try for identity: a teacher that cannot be fooled.**
  - A scripted expert reads the true object poses from the simulator. It is used for training labels only; the deployed policy still sees only the camera, the instruction and its own joints.
  - **Correctness passed:** on a held-out audit it lifted the named object first in 200 / 200 episodes and placed it in 197 / 200.
  - **Grasp-style match failed:** it descends vertically and grasps 1.3 cm lower, while the student comes in at 25° and regrasps in 16% of episodes.
  - The approach angle and grasp height were then tuned to match the student on a development block. A single re-audit on fresh start states is running. No student is trained unless it passes.

## 4. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| …close to its 3B teacher on Spatial | **No detected difference**, −4.8 [−10.5, +1.0]; not shown equal |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests (once significantly better) |
| The +30 comes from our architecture | **No**: it comes from the data; ours is 16× faster at equal success |
| Long-horizon gap explained | **No**: 5 single fixes, each ~+5 n.s. |
| Swap / identity fixable by imitating π0.5 | **No**: teacher-limited |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| Student's weak response to object position causes the LIBERO-10 failures | **No**: equally weak at good and failed grasps; a 4 cm shift costs −5, n.s. |
| Withdrawn after audit (Codex review) | "level with the teacher", "mixed heads are int8-sensitive", "capacity is not the limit" |

## 5. Constructive criticism

1. **The 1-step head may cost success on long tasks; do not advertise the latency gain yet.**
   - The trend on the Pi is 46.4 vs. 60.7, −14.3 [−32, +4], on 28 / 105 LIBERO-10 tasks.
   - The simulation result that motivated it ("1 step ≈ 4 steps") came from Spatial on a moving belt, with a different task family.
   - Also, the round trip only drops from 78 to 62 ms. The 0% two-step figure is about the delay the harness assigns, not wall time.
   - If the final result is negative, the board numbers stay at 4 steps and the speed story is unchanged.
2. **The scripted teacher's style gate trades reliability for similarity; watch fidelity.**
   - Matching the student's higher, angled grasp already cost the expert reliability on the development block: 46 / 50 lifts vs. 50 / 50.
   - The fidelity bar is 45 / 50 per cell, so the re-audit may fail on correctness instead of style.
   - If it does, the fair fallback is to keep the clean expert and give the comparison arms the same clean grasps, rather than tuning the expert again.
3. **The LIBERO-10 gap has had diagnostics, not training, for a day.**
   - Since the perception oracle, four diagnostics have closed, with no training arm.
   - Five earlier fixes each gave +5 to +7 with CIs ±9 wide: underpowered, not negative.
   - One combined arm (wider head + teacher round + stage memory) would test whether the gains add up, and is cheap.
4. **The remaining Spatial gap points at the encoder, the one part never retrained.** Background (80 vs. 100) and camera (53 vs. 69) are where a frozen 9.5M int8 encoder distilled on clean frames should fail. Distilling it on perturbed frames is the untried arm.
5. **"No detected difference" is not "as good as".** The Spatial CI reaches −10.5, and the teacher number is from simulation. For a parity claim, fix an equivalence margin and add start states.
6. **Update the write-up now.**
   - The proposal still says "trained on demos + π0.5 corrections" (DAgger).
   - PI_RESULTS should state that the method is copying the perturbed teacher, that the gain comes from the data while our model is ~16× faster, and that language scores measure rewording robustness.

## 6. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **1-step action head on the Pi** | Cut decision time | 1-step − 4-step success, CI lower > −5 | running, trend −14.3 (28 / 105 tasks) |
| **Scripted privileged teacher** | Can a small student learn which object a sentence names? | audit: ≥ 45 / 50 per cell + grasp-style match; then a simulation gate, then the Pi | re-audit running |
| Combined LIBERO-10 arm (#3) | Do the +5s add up? | combined − base CI > 0 | proposal |
| Encoder distillation on perturbed frames (#4) | Close background / camera | gain CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance fix on two suites, language fix, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites.
- Closed with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels and rollouts for identity, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, local position-response matching, the 4 cm shift test.
- Answered on the Pi: neither the old nor the new head follows object names.
