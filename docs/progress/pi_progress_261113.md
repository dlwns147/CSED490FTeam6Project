# Progress: a robot policy that is fast enough on a $130 Pi

**Problem.** Robot "vision-language-action" models (VLAs) are too slow for a Raspberry Pi 5 + Hailo-8L accelerator: π0.5 (3.6B parameters) does not fit, SmolVLA takes 30 s per decision, TurboVLA 1.2 s. **Our answer:** a ~12M policy, split across the Pi's NPU (vision) and CPU (action head), trained to imitate π0.5. It decides in ~75 ms.

*Updated 2026-12-01 18:50 UTC, for readers outside the day-to-day work.*
- *"On the Pi" / "board" = hardware-in-the-loop: the Pi runs the policy on frames streamed from the LIBERO simulator, and its actions drive the simulated robot.*
- *Numbers are task success in %, nothing excluded, with [95% bootstrap CI over tasks]. Every rule was fixed before the data came in. "n.s." = the CI includes 0.*
- *Benchmarks: LIBERO (4 suites: Spatial, Object, Goal, LIBERO-10 = long multi-step tasks). LIBERO-Plus and LIBERO-PRO are harder public variants: 7 perturbation families (camera, lighting, background, sensor noise, object layout, robot start pose, reworded instructions), swapped object positions and new tasks.*
- *Lab notebook: `docs/QUEUE.md`. Older detail: [full record](pi_progress_261113_full.md), [appendix](pi_progress_261113_appendix.md).*

## In five lines

1. **On the Pi, on the hardest public benchmark, one small head per suite scores 86.7 / 81.0 / 62.9** (Spatial / Object / LIBERO-10, 105 LIBERO-Plus tasks each). Our previous head scored 52.4 / 63.8 / 32.4, TurboVLA 57.1 / 60.0 / 44.8.
2. **It holds up on fresh tasks and fresh training runs (simulation so far):** 82.9 [78.1, 87.6] on 210 never-used Spatial variants; two retrained copies score 81.0 and 82.4. The same 210 tasks on the Pi are queued.
3. **The method is simple:** copy π0.5's own runs under perturbations. It matched or beat on-policy DAgger in 4 / 4 tests with ~3× fewer teacher calls. The gain comes from the data; our model's contribution is speed (16× faster than TurboVLA trained on the same data, at equal success).
4. **Open: instructions.** On the Pi, changing the object name changes the lifted object in 1 / 20 cases. New today: the camera features *do* tell clearly visible objects apart; the action head does not seem to use it. A board test of exactly that is queued.
5. **Open: long tasks** (24 points behind π0.5 on LIBERO-10) and **the 1-step speed-up**, whose success trend on the Pi is −9.7 points so far (62 / 105 tasks).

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
- **Board timing:** encoder 15.8 ms + head 32 ms; round trip 75-79 ms; 65-80% of actions land 1 control step (50 ms) late, the rest 2.
- **Example of what changed:** on the 15 Spatial tasks with camera sensor noise, the old head scored 2 / 15, the new head 14 / 15 (14 on the board too), the teacher 15 / 15.

**Is 86.7 a lucky draw? Two checks today** (Spatial, simulation, 210 new variants, 30 per family, none used anywhere in the project):

![seed_spread](../../figures/seed_spread.png)

- **Fresh tasks:** the frozen head scores 82.9 [78.1, 87.6], the same as on the original panel (82.9). The board run on these 210 tasks decides the replication (pass if the CI's lower end > 79.8, i.e. within 5 points of 84.8).
- **Fresh training runs:** retraining the head with two new seeds gives 81.0 and 82.4 (paired −1.9 and −0.5). By the pre-set rule this is formally *unresolved* (the worse seed's CI [−6.7, +1.4] crosses the −5 margin), but the overall rate is stable.
- **The catch:** single families move by up to 27 points between seeds (sensor noise 93 / 87 / 67). With 15-30 tasks per family, **per-family differences are seed noise.** Our earlier statement "the remaining Spatial gap is all background and camera" is withdrawn.

## 2. What we learned about the method

![bc_vs_dagger](../../figures/bc_vs_dagger.png)

- **(a) Copying the perturbed teacher is enough.** DAgger (the student drives, π0.5 labels its states) was never significantly better than copying π0.5's own runs with equal jobs; on noise + background copying was better (−10 [−20, −2]). π0.5 is robust enough (69-85% under perturbations) that its own runs cover the states the student reaches. Half the teacher runs reach the full result (~32k teacher frames vs. ~100k for DAgger).
- **Same data, other model:** TurboVLA (216M) fine-tuned on our π0.5 runs went 57.1 → 85.7 (+28.6). The recipe is general; our claim is **efficiency** (18× fewer parameters, fits the Pi).
- **Latency on a moving target:** on a 10 cm/s belt, ours 64.5 vs. TurboVLA 61.0, n.s.: efficiency at equal success, not a capability win.
- **Combined perturbations are predictable:** camera turned 30° + moving belt ≈ s(camera) × s(belt) / s(none); on the Pi 48 observed vs. 44.5 predicted.
- **(b) Long tasks (LIBERO-10) resist every single fix:** a wider or deeper head, another DAgger or teacher round, a subtask memory, even π0.5's own vision features each gave ~+5, n.s. Typical failure: a grasp-retry loop (11.7 gripper closes per failed episode vs. 3.2 for π0.5). Two diagnostics of the student's position sensitivity closed with no training arm (it reacts ~4-5× less than π0.5, but equally at good and failed grasps; a 4 cm object shift costs only −5, n.s.).

## 3. Instructions and swapped objects

| Board, official LIBERO-PRO (30 episodes each) | Reworded instruction | New object look | Positions swapped | New task |
|---|---|---|---|---|
| Spatial | 80.0 (old head 46.7) | 90.0 | 0 | 0 |
| Object | 96.7 (old 96.7) | 90.0 | 0 | 0 |
| LIBERO-10 | 83.3 (**old 100**) | 56.7 (old 36.7) | 0 | 0 |
| π0.5 (sim), for reference | 83-100 | 63-97 | 7-47 | 0 |

![xinst](../../figures/xinst.png)

- **On the Pi, the name does not choose the object.** With objects A (trained target) and B and an instruction naming one, the head lifts whatever is on A's usual spot in 29 / 40 episodes and switches correctly in **1 / 20** pairs (old head the same). High "reworded instruction" scores measure robustness to rewording, **not instruction following**.
- **Spatial swap, carrying:** the student lifts the right bowl (83%) but sets it down 23.7 cm from the moved plate (π0.5: 4.5 cm). Today's check: its carry points the right way (median cosine 0.98 to the plate), but its speed does not depend on the remaining distance (a distance model predicts held-out tasks worse than a constant, R² −0.34). So a simple "steer toward the new plate" correction has nothing to scale, and was not run on the board.
- **The scripted teacher is closed.** It reads true object poses in simulation and lifted the named object 200 / 200 times when grasping vertically. Tuned to grasp like the student, it failed its re-audit on correctness: 41 / 50 and 43 / 50 in the two "name B" cells (bar 45). All 16 misses were the alphabet-soup can, whose copied grasp height came from the one scene where it is the target. No student was trained.

**Where does the name get lost?** Four quick probes today, simulation features, summarised:

![identity](../../figures/identity.png)

- **Not in the camera, for visible objects (a):** a linear reader on the deployed 7×7×64 feature map tells A from B in 94% of pairs when both are clearly visible (n = 49), but 57% when one is barely visible (n = 136). A finer 14×14 grid did not help (92% vs. 92%). This split was found after the fact, so it is descriptive.
- **Probably in the head (b):** swapping the two objects' feature cells moves the first planned reach (≈ 2× a background swap) but **not toward the named object** (all four CIs include or sit below 0). Only 22 of 300 frames qualified, because object B is usually hidden at the start.
- **Next:** the same swap on the real Hailo features, on the Pi (P-USE), queued after the two board runs below.

## 4. Claims as of now

| Claim | Verdict |
|---|---|
| A 12M policy on a Pi 5 + Hailo-8L runs LIBERO-Plus at 86.7 / 81.0 / 62.9 | **Yes, board-measured**, = simulation within 6 |
| …and it is not a lucky panel or a lucky training run | **Sim yes** (82.9 fresh panel; seeds 81.0 / 82.4); board replication queued |
| …close to its 3B teacher on Spatial | **No detected difference**, −4.8 [−10.5, +1.0]; not shown equal |
| Method = copying the perturbed teacher; DAgger adds nothing | **Yes** in 4 / 4 tests |
| The +30 comes from our architecture | **No**: from the data; ours is 16× faster at equal success |
| Per-family gaps (e.g. background, camera) are real | **No**: within seed-to-seed variation (up to 27 points) |
| Language scores = instruction following | **No** (Pi): the name changes the lifted object in 1 / 20 pairs |
| The encoder cannot tell the objects apart | **No** for clearly visible objects (94%, post hoc); the head not using it is the working hypothesis |
| Long-horizon gap explained | **No**: 5 single fixes, each ~+5 n.s. |

## 5. Constructive criticism

1. **The 1-step head is trending against its own prediction; keep the headline at 4 steps.** Before looking, the team predicted 1-step − 4-step ≈ 0 to +1 from a delay model (a good habit). The board trend is 54.8 vs. 64.5, −9.7 [−22.6, +3.2] at 62 / 105 tasks; below −5 the model is falsified. The likely flaw: its "1 step costs ~1 point" came from Spatial on a belt, while long tasks may need the extra solver steps. Its wall-clock gain is also modest (78 → 62 ms).
2. **The identity question has had six assays in three hours, no training.** P-REF, P-DEST-FF, P-SEL, P-ID, P-GRID and P-USE each closed or narrowed honestly. But each one fixed a measurement problem of the one before (P-ID's ~60% plausibly came in part from scoring mostly hidden objects). If the head ignores visible identity, the decisive test is a *training* arm: fine-tune the Object head on name-swapped episodes from the vertical-grasp scripted teacher (200 / 200 correct), then measure the 1 / 20 switch rate on the Pi.
3. **P-USE on the board may be non-informative as designed.** Only ~7% of reset frames qualify, so it needs ~600 board frames for ~40 pairs. Agree the later pre-grasp frame with the reviewer *before* the board slot, not after.
4. **Retract per-family conclusions everywhere, including the plan.** The "distil the encoder on perturbed frames" proposal was motivated by the background / camera gap, which is now seed noise. Any per-family claim needs ≥ 2 seeds or ≥ 60 tasks per family.
5. **LIBERO-10 has had no training arm for ~1.5 days.** It is the largest gap (−18 on the board). One combined arm (wider head + teacher round + subtask memory) would show whether the five ~+5s add up.
6. **Update the write-up:** the proposal still says DAgger; PI_RESULTS should say copying, "data not architecture", rewording robustness ≠ instruction following, and drop per-family claims.

## 6. Running and next

| Direction | Purpose | Criterion | State |
|---|---|---|---|
| **1-step action head, Pi** | Faster decisions | 1-step − 4-step CI lower > −5 | running, 62 / 105 pairs, trend −9.7 |
| **Fresh-panel replication, Pi** | Is 86.7 / 84.8 robust? | CI lower > 79.8 on 210 new variants | queued after 1-step (sim: 82.9) |
| **P-USE, Pi Hailo features** | Does the head use object identity? | reach moves toward named object, CI > 0, both layouts | queued after replication |
| Identity training arm (#2) | Can the head learn to follow names? | Pi switch rate vs. 1 / 20 | proposal |
| Combined LIBERO-10 arm (#5) | Do the +5s add up? | combined − base CI > 0 | proposal |

**Closed since Nov 29:**
- Board-confirmed: appearance and language fixes, a combined perturbation, all three LIBERO-Plus suites, LIBERO-PRO on all suites.
- Closed today: scripted teacher (failed re-audit), destination correction (no distance law), conditioned object selector, identity-loss location (no representation usable), finer 14×14 grid (no gain), seed replication (overall stable, formally unresolved).
- Closed earlier with no effect: DAgger vs. copying (4 tests), counterfactual teacher labels, int8-aware training, adaptive flow steps, camera-frame actions, three destination probes, position-response matching, the 4 cm shift.
