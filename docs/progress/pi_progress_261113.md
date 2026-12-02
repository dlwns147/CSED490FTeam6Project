# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-02 00:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **It is replicating on 210 never-used Spatial variants:** simulation 82.9 [78.1, 87.6]; on the Pi, so far **82.4% on 165 / 210, exactly the simulation score on the same tasks** (trend; the last family is running). Two retrained copies score 81.0 and 82.4 in simulation.
3. **The method is simple:** copy π0.5's own runs under perturbations. It matched or beat on-policy DAgger in 4 / 4 tests with ~3× fewer teacher calls. The gain comes from the data; our model's contribution is speed (16× faster than TurboVLA on the same data, at equal success).
4. **Two speed-ups failed:** a 1-step head (−8.6 [−18.1, +1.0] on the Pi) and training on delay-shifted labels (−4 [−14, +5] in sim). The 4-step head stays.
5. **Instructions: diagnosed, not fixed.** The heads ignore the object name. Three training attempts failed, and the reason is now clear: in every training scene the name never varies, so nothing forces the head to read it (example in §4).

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
- **Board = simulation, every time:** within 6 points in all three suites and on a second start state. The heads on the Pi are bit-identical to the trained checkpoints (SHA-256).
- **Example of what changed:** on the 15 Spatial tasks with camera sensor noise, the old head scored 2 / 15, the new head 14 / 15 (14 on the board too), the teacher 15 / 15.

**Is 86.7 a lucky draw?** (Spatial, 210 new variants, 30 per family, none used anywhere in the project)

![seed_spread](../../figures/seed_spread.png)

- **Fresh tasks, on the Pi (running, 165 / 210):** 136 successes, the same count as the simulation on the same 165 tasks. Per family, board vs. sim: background 83 vs. 80, camera 83 vs. 83, language 73 vs. 70, light 97 vs. 100, layout 87 vs. 90, robot start 60 vs. 60 (15 / 30 so far). Pass rule: family-weighted CI lower end > 79.8 (within 5 points of the old 84.8).
- **Fresh training runs (sim):** two new seeds give 81.0 and 82.4 (paired −1.9, −0.5); formally unresolved (worse seed CI [−6.7, +1.4] crosses −5), but stable overall.
- **The catch:** single families move by up to 27 points between seeds (sensor noise 93 / 87 / 67). **Per-family differences are seed noise**; earlier per-family conclusions are withdrawn.

## 2. Speed: the 4-step head stays

![one_step](../../figures/one_step.png)

- **1-step head, on the Pi (105 LIBERO-10 tasks, paired):** (a) timing worked: round trip 76 → 57 ms, no action ever 2 control steps late. (b) Success fell: 50.5 vs. 59.0 (4-step won 18 discordant tasks, 1-step 9). The advance prediction was 0 to +1. Not adopted.
- **Why the 4-step head is sometimes late:** CPU timing jitter of the head (median 31, p90 39 ms), unpredictable before dispatch; a per-decision depth scheduler had nothing to condition on and was stopped.
- **Delay-shifted labels (sim, moving belt, 100 paired cells): no gain.** Training the head on π0.5's action at the moment it executes (2 steps later) gave −4 [−14, +5] at delay 2.
  - **What the data show instead:** delay costs 9-11 points on the belt in both arms (72 → 63, 70 → 59), but ≥ 96% of episodes lift the bowl; the failures are in **placing on the moving plate**.
  - **Back-of-envelope:** in 2 steps the belt moves 1 cm, against a typical first-grasp error of ~5.7 cm. So "the target moved during the delay" cannot explain the delay cost; stale actions during placement / release are the candidate.

## 3. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.** DAgger (the student drives, π0.5 labels its states) was never significantly better than copying π0.5's own runs with equal jobs; on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs cover the states the student reaches. Half the teacher runs reach the full result (~32k teacher frames vs. ~100k for DAgger).
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went 57.1 → 85.7 (+28.6). The recipe is general; our claim is **efficiency** (18× fewer parameters, fits the Pi).
- **(b) Long tasks (LIBERO-10) resist every single fix:** a wider or deeper head, another DAgger or teacher round, a subtask memory, even π0.5's own vision features each gave ~+5, n.s. Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).

## 4. Instructions: why the robot ignores the object's name

| Board, official LIBERO-PRO (30 episodes each) | Reworded instruction | New object look | Positions swapped | New task |
|---|---|---|---|---|
| Spatial | 80.0 (old head 46.7) | 90.0 | 0 | 0 |
| Object | 96.7 (old 96.7) | 90.0 | 0 | 0 |
| LIBERO-10 | 83.3 (**old 100**) | 56.7 (old 36.7) | 0 | 0 |
| π0.5 (sim), for reference | 83-100 | 63-97 | 7-47 | 0 |

![xinst](../../figures/xinst.png)

- **On the Pi, the name does not choose the object:** the head lifts whatever is on the trained target's usual spot (29 / 40) and switches correctly in **1 / 20** pairs. High "reworded instruction" scores measure robustness to rewording, not instruction following.
- **The camera features are not the problem:** they tell two clearly visible objects apart in 94% of pairs (post hoc; [identity.png](../../figures/identity.png)).

![name_plan](../../figures/name_plan.png)

- **Three training attempts, all with a scripted expert that reads true object poses (it lifts the named object 400 / 400):**
  1. **Add 160 expert episodes where name and usual spot disagree (P-CONF):** no change at any dose; the switch rate stayed 5%. The expert episodes were only ~6% of training batches, so this tested dilution.
  2. **Fine-tune on expert episodes only (P-CONF-2):** the heads forgot how to grasp (normal-task success 1.00 → 0.16-0.32; they close the gripper ~6 cm from any object). Inconclusive.
  3. **Look only at the planned reach (P-REACH):** the expert's plan follows the name in 96-100% of frames; every student plans **the same reach whichever object is named** (b). Decorrelation lowered slot-following (~95% → ~75%) but put no name-following in its place.
- **The diagnosis (simplified example):** in the training data, scene 1 always says "pick up the soup" and scene 2 always says "pick up the sauce". From the image alone the right answer is already known, so the instruction carries zero extra information and the loss never needs it. The fix is to show **the same scene with different names**, each paired with the matching action (P-NCON, proposed).

## 5. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| …and it is not a lucky panel or a lucky training run | **Sim yes**; Pi trend = sim on 165 / 210 fresh tasks |
| …close to its 3B teacher on Spatial | **No detected difference**, −4.8 [−10.5, +1.0]; not shown equal |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| The +30 comes from our architecture | **No**: from the data; ours is 16× faster at equal success |
| A 1-step head or delay-shifted labels buy speed for free | **No** (−8.6 on the Pi; −4 in sim) |
| Per-family gaps (e.g. background, camera) are real | **No**: within seed variation (up to 27 points) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| Decorrelating name and spot in training teaches names | **Not tested properly**: the name never varied within a scene in any arm |
| Long-horizon gap explained | **No**: 5 single fixes, each ~+5 n.s. |

## 6. Constructive criticism

1. **The same design flaw hit three experiments in a row.** P-CONF and P-DCAD changed only ~6% and ~13% of training draws; P-CONF / CONF-2 never varied the name within a scene. All three were caught only after the result. Add two lines to every training card before launch: *"share of training draws that differ between arms"* and *"does the loss require the variable we want learned?"* Both are minutes of arithmetic.
2. **The next identity arm must protect motor skill from the start.** Expert-only fine-tuning destroyed grasping. P-NCON should keep BCall's data mixed in and put the same-scene name contrasts at a fixed, stated share (e.g. ≥ 30% of batches). Check reach direction in sim (the P-REACH probe, ~minutes) before any rollout.
3. **Do not spend Pi time on P-USE as designed.** The team's own estimate says the board decoder would need ≳ 95% accuracy to qualify, against 80-86% in development; it will almost surely be non-informative. Redesign it or drop it.
4. **The delay cost on the belt is now well-posed; test it cheaply.** Inject the 2-step delay only during approach vs. only during placement (sim only) to find where the 9-11 points go before another training arm.
5. **LIBERO-10 has had no training arm for ~2 days.** It is the largest gap (−18 on the board). One combined arm (wider head + teacher round + subtask memory) would show whether the five ~+5s add up.
6. **Update the write-up:** the proposal still says DAgger; PI_RESULTS should say copying, "data not architecture", rewording robustness ≠ instruction following, the failed speed-ups, and drop per-family claims.

## 7. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Fresh-panel replication, Pi** | Is the Spatial headline robust? | CI lower > 79.8 on 210 new variants | **running, 165 / 210; board = sim so far** |
| P-USE, Pi Hailo features | Does the head use identity? | reach toward named object, CI > 0 | queued; predicted non-informative (#3) |
| **P-NCON** (sim → Pi) | Same scene, different names | plan follows the name ≥ 60%, motor skill kept | proposal, under review |
| Placement-delay diagnostic (#4) | Where does the delay cost go? | per-phase delay − none | proposal |
| Combined LIBERO-10 arm (#5) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites.
- Closed Dec 1-2: 1-step head, depth scheduler, delay-shifted labels, scripted teacher re-audit, destination correction, object selector, identity-loss location, 14×14 grid, seed replication (stable), P-CONF (dilution), P-CONF-2 (motor collapse), P-REACH (name-blind plans).
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
