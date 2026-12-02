# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-02 03:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **On 210 never-used Spatial variants the Pi scores 81.9 [76.7, 86.7], −1.0 [−5.7, +3.8] from simulation.** The Pi reliably reproduces simulation; whether the old 84.8 holds is inconclusive (the CI crosses the 79.8 floor).
3. **The method is simple:** copy π0.5's own runs under perturbations (matched or beat DAgger in 4 / 4 tests). The gain comes from the data; our model's contribution is speed. A head-to-head with TurboVLA on the Pi, on these 210 fresh tasks, is running.
4. **Two speed-ups failed** (1-step head −8.6 on the Pi; delay-shifted labels −4 in sim). The 4-step head stays.
5. **Instructions: half solved, in the plan only.** A head trained on data where name and usual spot disagree, with extra weight on the first frames, *plans* a reach toward the named object on ~40-50% of frames (was 0-23%). In closed loop it still ends at the usual spot: later re-plans revert.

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

**Fresh-task replication, completed on the Pi** (210 Spatial variants never used anywhere, 30 per family):

![replication](../../figures/replication.png)

- **(a) The Pi tracks simulation family by family** (within 3 / 30 everywhere; the weakest families, robot start and language, are the same on both). Board-only successes 13, sim-only 15.
- **(b) The pre-set test is inconclusive:** 81.9 [76.7, 86.7] straddles the floor of 79.8 (= 5 points below the old 84.8). Board ≈ sim (−1.0 [−5.7, +3.8]) is the stronger result, but it is descriptive: no equivalence margin was fixed in advance.
- **Retraining is stable overall, not per family:** two new training seeds give 81.0 and 82.4 vs. 82.9, but single families move by up to 27 points ([seed_spread.png](../../figures/seed_spread.png)). Per-family differences are noise at 30 tasks.
- **On the Pi, 40% of Spatial decisions land 2 control steps late** (CPU jitter); the board still loses nothing measurable against simulation run at a fixed 2-step delay.

## 2. Speed: the 4-step head stays

![one_step](../../figures/one_step.png)

- **1-step head, on the Pi (105 LIBERO-10 tasks, paired):** timing worked (round trip 76 → 57 ms, never 2 steps late), success fell (50.5 vs. 59.0, −8.6 [−18.1, +1.0]). Not adopted.
- **Delay-shifted labels (sim, moving belt): no gain** (−4 [−14, +5]). Delay costs 9-11 points on the belt, but ≥ 96% of episodes lift the bowl; the failures are in placing on the moving plate. In 2 steps the belt moves 1 cm vs. ~5.7 cm typical grasp error, so "the target moved" cannot explain the cost.

## 3. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.** DAgger was never significantly better than copying π0.5's own runs with equal jobs; on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs cover the states the student reaches; ~32k teacher frames vs. ~100k for DAgger.
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went 57.1 → 85.7 (+28.6). Our claim is **efficiency** (18× fewer parameters, fits the Pi).
- **(b) Long tasks (LIBERO-10) resist every single fix** (~+5 each, n.s.). Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).

## 4. Instructions: the robot ignores the object's name

![xinst](../../figures/xinst.png)

- **On the Pi:** the head lifts whatever is on the trained target's usual spot (29 / 40) and switches correctly in **1 / 20** pairs. High "reworded instruction" scores (80-97% on LIBERO-PRO) measure robustness to rewording, not instruction following. Positions swapped: 0% for every student.
- **The camera features are not the problem:** they tell two clearly visible objects apart in 94% of pairs (post hoc; [identity.png](../../figures/identity.png)).

![name_dose](../../figures/name_dose.png)

- **(a) What makes the plan follow the name (simulation, 3 seeds):** two things together.
  1. **Data where the slot rule fails** (ρ = 0: the named object is off its usual spot half the time). With ρ = 1 the "go to the spot" rule is always right, and every head stays at 0-10%.
  2. **Weight on the decision frames.** Only the first few frames are ambiguous; after that the arm's own motion reveals the target. Under plain sampling they are ~0.5% of training draws.

  Expert data with both reach 41-56% (expert 98%). **Correction to the last update:** showing the same scene with both names (P-NCON) adds only +3-9 points; the dose of decision frames was the operative cause, not the within-scene contrast.
- **(b) In closed loop it does not hold.** Mixed with the normal data (P-MIX), the head keeps its skill (100% normal success) but switches only 7% (deployed 5%). **Example from the rollouts:** of 32 episodes where the decorrelated head *started* toward the named object, only 7 lifted it; 20 ended on the usual spot or another object, 5 lifted nothing. Of 162 that started toward the usual spot, none recovered (all arms).
- **Partial fix, new cost:** training the approach only on the expert stream and the rest on normal data (P-PHASE) lifts the plan in the hard swapped layout from 10% to 46%. But in closed loop (my readout of the finished run, not yet in the notebook) it switches 4% vs. 2% for its control, and normal-task success falls to 38%: the expert-style approach (~40 cm per 8 steps vs. 18 cm) breaks grasping.

## 5. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| The Pi reproduces simulation on fresh tasks | **Yes, descriptively**: −1.0 [−5.7, +3.8] on 210 new variants |
| …and 84.8 holds on fresh tasks | **Inconclusive**: 81.9 [76.7, 86.7] vs. floor 79.8 |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| The +30 comes from our architecture | **No**: from the data; ours is 16× faster (Pi head-to-head on the fresh panel running) |
| A 1-step head or delay-shifted labels buy speed for free | **No** (−8.6 on the Pi; −4 in sim) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| Decorrelated data + decision-frame weight make the *plan* follow the name | **Yes in sim** (3 seeds, ~40-55% vs. 0-10%) |
| …and the robot then lifts the named object | **No** so far: closed-loop switches ≤ 7%; re-plans revert |

## 6. Constructive criticism

1. **I over-stated the last diagnosis.** The previous update said "the name never varies within a scene, so the loss never needs it" as *the* reason. The team's own declared secondary arm refuted that within an hour (dose, not pairing). Good process on their side; for readers: mechanism stories in this report are hypotheses until an arm isolates them.
2. **Train the whole approach, not the first frame.** Every gain so far is at the reset frame, and the rollouts show the choice is lost at later re-plans. P-MIX (skill kept, no switch) and P-PHASE (switch planned, skill lost) bracket the trade-off. The registered fallback fits it: a direction-only loss on *all* pre-grasp re-plans plus an anchor to the deployed head's own actions, so the arm keeps its approach style.
3. **The harness had a reset-index bug** (episodes after a success started from a shifted start state). Single-episode jobs, which include every Pi headline number here, are unaffected; per-start pairings in earlier multi-episode jobs were only approximate. Finish and post the audit list so readers know which older discordance counts to discount.
4. **Fix equivalence margins before the next replication.** The 210-task panel cannot resolve a ±5-point floor (CI half-width ≈ 5). The board ≈ sim result would pass a ±6 tolerance, but only a margin fixed in advance counts.
5. **Label the π0.5 reference correctly.** In the running head-to-head π0.5 runs in simulation with zero delay; it is a ceiling, not a deployable competitor.
6. **LIBERO-10 has had no training arm for ~2 days** (−18 on the board, the largest gap). The write-up still says DAgger and needs the failed speed-ups and the instruction findings.

## 7. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **TurboVLA vs. ours, on the Pi** (Q-Pi40) | Proper baseline on the hard fresh panel | ours − TurboVLA CI lower > −5 (competitive), > 0 (superior) | **running on the Pi, 23 / 210** (~10-12 h); π0.5 sim reference 136 / 210 |
| P-PHASE closed loop (sim) | Does the plan gain survive rollouts? | switch +15 with skill kept | finished; my readout: no (4% vs. 2%, skill 38%) |
| Direction loss + skill anchor (#2) | Keep the name choice through re-plans | same closed-loop rule | registered fallback |
| Combined LIBERO-10 arm (#6) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites, fresh-panel board ≈ sim.
- Closed Dec 1-2: 1-step head, depth scheduler, delay-shifted labels, scripted-teacher re-audit, destination correction, object selector, identity-loss location, 14×14 grid, P-USE (non-informative, as predicted), P-CONF / CONF-2 / REACH / NCON (pairing adds +3-9 only), P-DOSE (two-factor, confirmed), P-MIX (skill kept, no switch).
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
