# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-01 21:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **It holds up on fresh tasks and fresh training runs in simulation:** 82.9 [78.1, 87.6] on 210 never-used Spatial variants; two retrained copies score 81.0 and 82.4. The same 210 tasks are now running on the Pi (28 / 210 done).
3. **The method is simple:** copy π0.5's own runs under perturbations. It matched or beat on-policy DAgger in 4 / 4 tests with ~3× fewer teacher calls. The gain comes from the data; our model's contribution is speed (16× faster than TurboVLA on the same data, at equal success).
4. **A faster head is not free:** a 1-step action head always meets the 50 ms control tick on the Pi (2-step-late decisions 24.5% → 0%) but succeeds less on long tasks, 50.5 vs. 59.0 (−8.6 [−18.1, +1.0], inconclusive by rule). We keep the 4-step head.
5. **Open: instructions.** On the Pi the object name changes the lifted object in 1 / 20 cases. The camera features tell visible objects apart; the head does not seem to use them. **First training arm on this started** (P-CONF, below).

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

**Is 86.7 a lucky draw?** (Spatial, simulation, 210 new variants, 30 per family, none used anywhere in the project)

![seed_spread](../../figures/seed_spread.png)

- **Fresh tasks:** the frozen head scores 82.9 [78.1, 87.6], the same as on the original panel. **The board run is in progress (28 / 210)**; it passes if the CI's lower end > 79.8 (within 5 points of the old 84.8).
- **Fresh training runs:** two new seeds give 81.0 and 82.4 (paired −1.9 and −0.5). Formally *unresolved* (the worse seed's CI [−6.7, +1.4] crosses the −5 margin), but the overall rate is stable.
- **The catch:** single families move by up to 27 points between seeds (sensor noise 93 / 87 / 67). **Per-family differences are seed noise**; the earlier "the Spatial gap is background and camera" is withdrawn.

## 2. Speed: the 4-step head stays

![one_step](../../figures/one_step.png)

- **What was tested:** the action head generates a chunk by integrating a learned flow in 4 steps (32 ms on the Pi CPU). A 1-step version takes 12 ms. On the Pi, paired on 105 LIBERO-10 tasks (the head and accelerator file hash-verified on both machines).
- **(a) Timing worked as designed:** round trip 76 → 57 ms; no action is ever 2 control steps late (24.5% → 0%).
- **(b) Success went the other way:** 50.5 vs. 59.0; the 4-step head won 18 discordant tasks, the 1-step head 9. The team had predicted 0 to +1 from a delay model *before* looking; the point estimate crossed that model's falsification line (−5), though the CI still reaches +1.
- **Why the 4-step head is sometimes late:** not the solver depth itself but CPU timing jitter (head time median 31 ms, p90 39 ms) that is unpredictable before dispatch (lag-1 autocorrelation −0.01). So a "choose the solver depth per decision" scheduler had nothing to condition on and was stopped before any training (P-DEADLINE).
- **Next speed idea, running in simulation (P-DCAD):** train the head on π0.5's action *at the moment the action will actually execute* (2 steps later), instead of at the frame it sees. Example: on a 10 cm/s belt, a 2-step delay means the object has moved 1 cm by execution; the shifted label teaches the head to aim there. Goes to the board only if it gains ≥ 8 points at delay 2 in simulation.

## 3. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.** DAgger (the student drives, π0.5 labels its states) was never significantly better than copying π0.5's own runs with equal jobs; on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs cover the states the student reaches. Half the teacher runs reach the full result (~32k teacher frames vs. ~100k for DAgger).
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went 57.1 → 85.7 (+28.6). The recipe is general; our claim is **efficiency** (18× fewer parameters, fits the Pi). On a moving belt, ours 64.5 vs. TurboVLA 61.0, n.s.
- **(b) Long tasks (LIBERO-10) resist every single fix:** a wider or deeper head, another DAgger or teacher round, a subtask memory, even π0.5's own vision features each gave ~+5, n.s. Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5).

## 4. Instructions and swapped objects

| Board, official LIBERO-PRO (30 episodes each) | Reworded instruction | New object look | Positions swapped | New task |
|---|---|---|---|---|
| Spatial | 80.0 (old head 46.7) | 90.0 | 0 | 0 |
| Object | 96.7 (old 96.7) | 90.0 | 0 | 0 |
| LIBERO-10 | 83.3 (**old 100**) | 56.7 (old 36.7) | 0 | 0 |
| π0.5 (sim), for reference | 83-100 | 63-97 | 7-47 | 0 |

![xinst](../../figures/xinst.png)

- **On the Pi, the name does not choose the object.** With objects A (trained target) and B and an instruction naming one, the head lifts whatever is on A's usual spot in 29 / 40 episodes and switches correctly in **1 / 20** pairs (old head the same). High "reworded instruction" scores measure robustness to rewording, **not instruction following**.

![identity](../../figures/identity.png)

- **(a) The camera features carry identity for visible objects** (94% of pairs when both are clearly visible, 57% when one is barely visible; found after the fact, so descriptive). A finer 14×14 grid did not help.
- **(b) The head does not seem to use it:** swapping the two objects' feature cells moves the first reach, but not toward the named object (simulation, 22 qualifying frames). The same test on the real Hailo features is queued on the Pi (P-USE).
- **New training arm, P-CONF: is the head "fooled" by the training data?** In every training episode so far, the named object is also the one on the usual spot, so "go to the spot" and "go to the named object" are perfectly confounded. P-CONF trains three Object heads that add 160 episodes from a scripted expert (true object poses; it lifted the named object first in **400 / 400** episodes), with the confound dialled down:

  | dose | named object on its usual spot | named object elsewhere | what a "go to the spot" head scores |
  |---|---|---|---|
  | ρ = 1 (as now) | 160 | 0 | 100% |
  | ρ = 0.5 | 120 | 40 | 75% |
  | ρ = 0 (decorrelated) | 80 | 80 | 50% (chance) |

  **Goes to the Pi only if** the correct-switch rate rises with the dose by ≥ 15 points (CI > 0), reaches ≥ 60% at ρ = 0, and normal placing drops no more than 5 points. Training is running.
- **Closed today:** a scripted teacher tuned to grasp like the student (failed its re-audit, 41 and 43 / 50 vs. a bar of 45); a "steer toward the moved plate" correction for Spatial swaps (the carry points the right way, cosine 0.98, but its speed does not depend on distance).

## 5. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| …and it is not a lucky panel or a lucky training run | **Sim yes** (82.9 fresh panel; seeds 81.0 / 82.4); board replication running |
| …close to its 3B teacher on Spatial | **No detected difference**, −4.8 [−10.5, +1.0]; not shown equal |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| The +30 comes from our architecture | **No**: from the data; ours is 16× faster at equal success |
| A 1-step head is a free speed-up | **No**: −8.6 [−18.1, +1.0] on LIBERO-10 on the Pi; not adopted |
| Per-family gaps (e.g. background, camera) are real | **No**: within seed-to-seed variation (up to 27 points) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| The encoder cannot tell objects apart | **No** for clearly visible objects (post hoc); head non-use is the working hypothesis, P-CONF tests it |
| Long-horizon gap explained | **No**: 5 single fixes, each ~+5 n.s. |

## 6. Constructive criticism

1. **Good: the identity work finally has a training arm, and a principled one.** P-CONF tests a clear causal story (confounded training data) with a dose-response, which is far stronger than one more readout probe. Two risks: (a) 160 expert episodes are mixed into a large copied-teacher dataset (199k frames for the Spatial head; Object is of that order), so a null may mean "too diluted", not "not confounding"; report the expert share of training frames and consider one up-weighted arm. (b) The expert grasps vertically while the student's data grasps at an angle; a head may learn the expert's style only on expert-like scenes.
2. **A pipeline bug trained three heads without the expert data.** It was caught before evaluation, which is good. Add a hard check (count the expert frames in the loaded dataset and abort if zero) so the next silent failure cannot reach a result.
3. **Report the 1-step result as a net trade-off only.** "The solver costs more on long tasks" and "the delay hardly matters on static tasks" are hypotheses: separating them needs a 1-step arm with the 4-step timing. Also, the speed story still stands without it: 76 ms vs. 1.25 s for TurboVLA.
4. **P-DCAD tests on a moving belt, not on the benchmark.** Fine as a mechanism test, but its board gain would not move the headline numbers. Also, by design neither arm sees the queued actions, so a null cannot separate "shifted labels don't help" from "the head cannot see what is queued".
5. **LIBERO-10 has had no training arm for ~2 days.** It is the largest gap (−18 on the board). One combined arm (wider head + teacher round + subtask memory) would show whether the five ~+5s add up.
6. **Update the write-up:** the proposal still says DAgger; PI_RESULTS should say copying, "data not architecture", rewording robustness ≠ instruction following, the 1-step result, and drop per-family claims.

## 7. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **Fresh-panel replication, Pi** | Is the Spatial headline robust? | CI lower > 79.8 on 210 new variants | **running on the Pi, 28 / 210** (sim: 82.9) |
| **P-USE, Pi Hailo features** | Does the head use object identity? | reach moves toward the named object, CI > 0, both layouts | queued after replication |
| **P-CONF** (sim → Pi) | Does decorrelating slot and name teach names? | switch rate rises with dose; ≥ 60% at ρ = 0 | training + sim evaluation running |
| **P-DCAD** (sim → Pi) | Do execution-time labels cut the delay cost? | +8 at delay 2 in sim, CI > 0 | data collection running |
| Combined LIBERO-10 arm (#5) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites.
- Closed today: 1-step head (not adopted), per-decision depth scheduler, scripted teacher re-audit, destination correction, conditioned object selector, identity-loss location, 14×14 grid, seed replication (stable, formally unresolved).
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
