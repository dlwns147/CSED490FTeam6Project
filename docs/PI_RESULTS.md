# Results on the Raspberry Pi 5 + Hailo-8L (main report)

*Updated 2026-11-27. Every number in sections 1-4 was measured with the policy running on the real board (hardware-in-the-loop: LIBERO simulation on the server sends camera frames, the Pi computes the action, the measured compute time sets the delay). Section 5 lists what is still simulation-only. Evidence: QUEUE.md (pre-registered rules and verdicts), README claims table.*

**Board:** Raspberry Pi 5 (8 GB) + Hailo-8L NPU (~$130-150). **Policy:** 9.5M CNN encoder on the Hailo-8L + flow-matching action head on the Pi CPU (12M at width 1024; 2.2M head matmuls at width 512), distilled from π0.5 (3.6B) with DAgger. **Task:** LIBERO manipulation with the target object moving on a belt (10 cm/s, random direction flips).

## 1. The whole policy runs on the board, fast and stable

| What | Measured on the Pi |
|---|---|
| Decision time, width-1024 head | 46.1-47.5 ms median across the board runs (encode ~15.8 ms on the Hailo + head on the CPU); 18-26% of decisions take two 50 ms control steps |
| Decision time, width-512 head | **32.4 ms** median, p99 42.6 ms; every decision lands within one 50 ms control step (0% vs. 26% two-step for width 1024) |
| 30-min sustained load (Q-Pi6) | 41.9 → 41.7 ms at the real control rate, 51.5 → 50.5 ms back-to-back; SoC ≤ 63.7 °C with the fan; no throttling |
| SoC energy per decision (Q-Pi8, stress client; Hailo card power not included) | **0.42 J** (width 512) vs. 0.56 J (width 1024). An earlier head in the plain control loop measured 0.31 J (PART2) |
| Hailo-8L time vs. compiled size | ≈ 0.60 ms per MB for CNNs (r = 0.998, 7 encoders) and for our flow head (23.6 MB → 13.9 ms, predicted 14 ms); a ViT runs slower than the rule (DINOv3: 137.5 MB → 117.7 ms per view, predicted 82 ms) |
| Head width vs. CPU time (NumPy head, 4 flow steps) | 3.3 / 5.4 / 13.5 / 67.0 ms for width 256 / 512 / 1024 / 2048 × 6 blocks |
| Head on the Hailo instead of the CPU (P-Q2) | compiled, 13.9 ms on the NPU, but the ~11 ms of CPU pre-processing remains: ~25 ms vs. 16.6 ms all-CPU, so rejected |

## 2. Distillation from π0.5 survives the real board, on all four LIBERO suites

| Suite (10 cm/s) | DAgger head on the Pi | Demo-only head on the Pi | Gain [95% CI] | Episodes per arm |
|---|---|---|---|---|
| Spatial | 61.5 | 52.0 | **+9.5 [+3.5, +16.0]** | 200 |
| Object | 83.0 | 63.0 | **+20.0 [+9.0, +32.0]** | 100 |
| Goal | 65.0 | 44.2 | **+20.8 [+11.7, +31.7]** | 120 |
| LIBERO-10 (long horizon) | 69.0 | 52.0 | **+17.0 [+3.0, +30.0]** | 100 |

- Every rule was fixed before its board data, except that the pooled Spatial rule was registered after the first 100-episode half (+6.0, not significant) had been seen (a sequential extension; the new half alone gives +13.0 [+5.0, +21.0]). Board results stay within 8 points of simulation for every head (0-8).
- **Camera viewpoint on the board (Q-Pi10, 30° orbit, still bowls, 100 episodes per arm):** the viewpoint-randomised DAgger head scores **94.0** vs. 79.0 for the fixed-camera head, **+15.0 [+2.0, +27.0]**, and matches its simulation (92.0, +2.0 [−3, +8]). It removes the rotation failure kind (drops after a lift 21% → 3%). In simulation, π0.5 (on a server) loses only 3 points at 30°, while the fixed-camera student loses 38. *Open:* the board's fixed-camera head scores 19 points above its own simulation (79 vs. 60). Six probes (delay, int8 emulated and on the real chip, flow-noise seed, delay jitter, the board's software path run on GS11) each explain at most half of it; the board's software path removes most misses. So simulation is conservative for the on-board policy under camera rotation.
- **Camera viewpoint on LIBERO-10, the hardest suite (Q-Pi21, 30° orbit, 100 episodes per arm):** the viewpoint-randomised head scores **61.0** vs. **6.0** for the dagger2 head on the board, **+55.0 [+39, +71]**, exactly its simulation (61.0, +0.0 [−11, +11]). The fix removes most never-closing (58 → 13) and failed lifts (24 → 8). Board timing: median 15.8 ms encode, 30.3 ms head, 73.5 ms round trip; 81% of decisions arrive within one 50 ms step.
- **Harder dynamics on the board (Q-Pi11, belt 20 cm/s, direction flips every 0.25 s on average, Spatial, 100 episodes):** board **62.0** vs. simulation 58.0 on the same episodes (+4.0 [−2, +10], within the pre-registered 10). It is also no worse than the board at 10 cm/s (58.0 on the same cells, +4.0 [−5, +13]), even with 38% two-step decisions under heavy server load. Object: board **76.0** vs. simulation 71.0 (+5.0 [−4, +15], within 10); vs. the board at 10 cm/s 83.0, −7.0 [−18, +4].
- **Sudden target displacement on the board (Q-Pi15, 6 cm jump mid-approach, Spatial, 100 episodes per arm):** the jump costs 44 points on the board vs. 43 in simulation on the same episodes (DiD −1.0 [−9, +6]). The information arrives a median 6 steps after the jump, as the measured 1-2 step delays predict.
- **Layout-randomised DAgger on the board (Q-Pi16, Object, target shifted 8 cm at reset, 100 episodes per arm):** the layout-randomised head scores **78.0** vs. 45.0 for dagger2 (+33.0 [+22, +44]), matching its simulation (76.0); its first grasp goes to the old position in 18% of episodes vs. 58% for dagger2.
- **Layout-randomised DAgger on the board, LIBERO-10 (Q-Pi18, target shifted 8 cm, 100 episodes per arm):** **66.0** vs. 48.0 for dagger2 (+18.0 [+8, +29]), within 7 of its simulation (59.0); misses 8 vs. 16%, failed lifts 15 vs. 23%.
- **Official LIBERO-Plus on the board (Q-Pi19, 120 tasks over 4 suites × 6 perturbation categories, one episode each):** board **48.3** vs. simulation 44.2 on the same tasks (+4.2 [−4.2, +12.5]); same failure phases. Board vs. simulation per category: background 55 / 45, camera 30 / 30, light 70 / 70, layout 40 / 30, robot initial state 80 / 65, sensor noise 15 / 25.
- **Appearance fix on the board (Q-Pi22, 60 held-out LIBERO-Plus Spatial tasks, sensor noise + background):** the appearance-DAgger head scores **85.0** vs. **45.0** for its equal-data control on the Pi, **+40.0 [+28, +52]**, within 3 points of its simulation (81.7). Sensor noise 80 vs. 37, background 90 vs. 53. It removes failures before and after the lift (no-lift 15 → 3, after-lift 18 → 6). The int8 NPU encoder keeps the gain.
- **Official LIBERO-PRO on the board (Q-Pi20, object-appearance and language suites, 80 episodes):** board **73.8** vs. simulation 73.8 on the same episodes (+0.0 [−8.8, +8.8]). On all 60 LIBERO-Plus sensor-noise tasks the board equals simulation as well (21.7 vs. 21.7), so the int8 Hailo encoder does not lower noise tolerance.
- **Disturbance DAgger on the board (Q-Pi17, Object, 6 cm jump mid-approach, 100 episodes per arm):** the disturbance-DAgger head scores **86.0** under the jump (99.0 without), a jump cost of −13 vs. −9 in simulation on the same episodes (DiD −4.0 [−9, 0]). The simulated equal-data clean round scores 71.0 under the same jump.
- **A 4× smaller head is enough (Q-Pi7):** width 512 scores 61.5 on the board, the same as width 1024 (+0.0 [−5.5, +5.5], 200 episodes), at 31% less decision time and 24% less energy.

## 3. Baselines on the board

| Baseline, deployed on the Pi | Board measurement | vs. our board policy |
|---|---|---|
| **TurboVLA** (216M, official checkpoint), fully on the Pi CPU (Q-Pi9a) | 1.18-1.21 s per decision; Object 10 cm/s **53.0%** (simulated with the same delay: 60.0, −7.0 [−15.0, +1.0]), median 501 steps to success | ours **83.0%**, **+30.0 [+20.0, +41.0]** (100 episodes each; Object only, our strongest suite) |
| **TurboVLA** with its vision on the Hailo NPU + rest on the CPU (Q-Pi9b) | DINOv3 compiled for the Hailo: 117.7 ms per view measured → **~0.34 s per decision** (computed: 2 views + the 108 ms CPU part measured on 2026-11-20) | not run on the board: 8-bit quantisation destroys its vision output (cos 0.21 vs. float, 2 attempts). Its simulated success at this measured speed is an upper bound (section 5) |
| **SmolVLA** (450M) on the Pi CPU | 30 s per decision as run (FP32, unoptimised; ~21 s with its ViT on the NPU) | not run on the board (one episode would take hours) |
| **π0.5** (3.6B) | does not fit the board; on a GPU server reached from the Pi the real round trip is **71 ms median, 84 ms p90, 276 ms p99** (an earlier measurement on a shared GPU gave 97 / 188 / 235 ms) | server-only comparison in section 5 |

## 4. What the board results say

- A VLA-class policy runs entirely on a $150 Pi + NPU at ~32-47 ms per decision, stably, at 0.42-0.56 J of SoC energy per decision (Hailo card not included). Comparable published systems use a Jetson (VLA-ULAP, LiteVLA-Edge, Shallow-π), call a cloud model, or take ~11 s per query on a Pi 4 CPU (Lite VLA).
- Learning from π0.5 by DAgger is what makes the small policy good, and that gain is real on the hardware for every suite.
- The strongest compact baseline, deployed on the same board, loses by 30 points on Object. About 12 of those points are skill (TurboVLA still trails by +12.0 [+5.5, +18.5] at zero latency, g183); the rest is its 1.2 s stop-and-think. On Spatial, TurboVLA ties ours at every deployment (simulated). Moving its vision onto the NPU would bring it to 0.34 s, but it cannot keep its accuracy in the NPU's 8-bit arithmetic with the current compiler.

## 5. Not yet on the board (simulation, with board-measured timing where stated)

| Result | Where it stands |
|---|---|
| Best Pi-deployable policy | Object: yes (ours 85.0 vs. TurboVLA at its board-measured NPU + CPU speed 70.5, +14.5 [+7.5, +22.0]). Goal and LIBERO-10: ahead but unresolved. Spatial: tie |
| On-board policy vs. π0.5 on a server at real round trips | at the measured round trip (71-84 ms) the server ties on Object and Goal and leads on Spatial (+6.5 [+1.0, +12.0] at 100 ms); the on-board policy wins only at 200 ms on Object (+6.0 [+1.0, +11.0]), beyond the measured p90 |
| Harder dynamics (20 cm/s) | ours and TurboVLA (board-measured NPU timing) degrade about equally; at 20 cm/s with flips every ~1 s ours keeps its Object lead (73.0 vs. 58.5, +14.5 [+5.5, +23.5]); all four degradation differences n.s. (board Spatial: section 2) Against π0.5 the student trails only on Spatial (−10.5 [−16, −6] with flips every 0.25 s), by dropping grasped bowls twice as often. |
| Sudden target displacement (6 cm jump mid-approach) | π0.5 (zero delay) recovers far better than either compact policy (Object jump cost −13 vs. ours −37). Spatial: the jump costs both policies about half their success when it happens (recovery ours 49.7% vs. TurboVLA 51.4%). Ours gets the new information ~9 steps sooner, as its schedule predicts, but that does not turn into recovery (DiD −12.5 [−25.5, −1.5], rule not supported). Object, with equal exposure: the jump costs both exactly 37 points (DiD +0.0 [−9.5, +9.0]) |
| Object positions moved 8 cm at reset (LIBERO-PRO-style) | both policies are halved (DiD vs. TurboVLA −14 / −10, n.s.). On Object our policy's first grasp goes to the object's *old* position in 64% of episodes vs. TurboVLA's 35% (+29 [+17, +41]): layout memorisation. It memorises more than its teacher π0.5 on both suites (Spatial DiD −16.0 [−28, −6]; Object −34.0 [−46, −21]). π0.5's first grasp goes to the old position in only 6% of Object episodes |
| **Fix: layout-randomised DAgger** (one round, target shifted U[0, 8] cm, π0.5 labels; Object; also LIBERO-10 +14.0 [+4, +24] vs. its equal-data round; Goal +7.0 [−4, +19] and Spatial +2.0 [−7, +11] not significant; across the four suites +13.2 [+7.5, +19.0]; a rule fitted to predict where it works, from π0.5's own robustness, failed its prospective test on LIBERO-10) | at the 8 cm shift **76.0 vs. 46.0** for an equal-data clean round (+30.0 [+15, +43]), level with π0.5 (78.0); first grasp at the old position 64% → 23%; no harm at 10 cm/s (+1.0) or unshifted (100 vs. 100). On the board: section 2 |
| **Disturbance DAgger** (one round with 6 cm jumps, π0.5 labels; Object) | jump cost −10.5 vs. −29.5 for an equal-data clean round (DiD +19.0 [+11, +27.5]); under the jump 89.5, above π0.5's 84.0 (+5.5 [+0.5, +10]); but −4.0 [−7.5, −0.5] on the nominal 10 cm/s belt. A 50% jump mix halves both (jump DiD +8.0 [+1.5, +14], belt −2.0 [−5.5, +1.5]): a trade-off line, not a free lunch |
| **Official LIBERO-Plus (sim, seeded 420-task sample)** | ours 47.1, TurboVLA 46.0, **π0.5 84.5** (ours vs. TurboVLA +1.2 [−4.6, +7.0] on 412 paired tasks; ours at its deployment delay). Ours vs. π0.5 is largest on sensor noise (−68) and background (−53), smallest on robot initial state (−12, n.s.). Published π0 (all tasks): 53.6. On the board: 48.3 vs. 44.2 in simulation (section 2) |
| LIBERO-Plus instruction tags (diagnostic) | LIBERO-Plus appends perturbation tags to the instruction ("… table 11", "… view … initstate 0"). With the plain training instruction our policy scores 56.7 vs. 43.6 on the same 360 tasks (+13.1 [+8, +18]): about a third of its deficit there is the tags, mostly turning successes into failed lifts / drops |
| **Official LIBERO-PRO (sim, 160 task cells × 3 init states)** | **ours 38.3, TurboVLA 37.5, π0.5 52.3** (ours vs. TurboVLA +0.8 [−3.3, +4.8]). Per perturbation (ours / TurboVLA / π0.5): language 80 / 78 / 95, object appearance 68 / 63 / 88, **position swap 0.8 / 5 / 22.5**, unseen task 5 / 4 / 4. Swapped positions collapse every LIBERO-trained policy; ours grasps whatever now sits at the target's old place |
| **Fix: appearance-perturbation DAgger** (one round on even-id LIBERO-Plus noise / background tasks, π0.5 labels) | on held-out odd-id tasks: Spatial **81.7 vs. 45.0** (+36.7 [+25, +48]; sensor noise 77 vs. 27), Object 86.7 vs. 73.3 (+13.3 [+2, +25]); it removes failed lifts. Same perturbation generator, disjoint instances. No harm on the 10 cm/s belt (Spatial +2.0 [−1.5, +5.5], Object −0.7 [−3.5, +2.5], 400 episodes per arm). No transfer to LIBERO-PRO's object-appearance suites (−2 / −2, both near ceiling). Board check queued (Q-Pi22) |
| Fixes on official categories | the viewpoint fix transfers to LIBERO-Plus camera on LIBERO-10 (+18.3 [+5, +32]); partly on Spatial (+11.7, n.s.); the layout fix does **not** transfer to LIBERO-Plus layout (added distractors): Object −10.0 [−23, +3], LIBERO-10 −5.0 [−17, +7], with more failed lifts in clutter |
| **Mixed-perturbation DAgger** (one LIBERO-10 round split into a quarter each of camera rotation, 8 cm shift, jump and clean; equal total data) | beats the clean round at 30° (49 vs. 15, +34 [+20, +48]) and at 8 cm (58 vs. 45, +13 [+4, +22]), and on the 10 cm/s belt (73.5 vs. 62.5, +11 [+4.5, +18], fewer failed lifts). It matches the layout-only round at 8 cm (58 vs. 59) but trails the camera-only round at 30° (49 vs. 61, −12 [−25, 0]); the whole gap there is in reaching (no close 28 vs. 11), not grasping |
| Object identity (position swap): two fixes tried, neither works | swap-permutation DAgger (π0.5 labels): official swap 0 vs. 2 (Object), 0 vs. 0 (LIBERO-10). Text-conditioned spatial attention on the same data: 0 / 100 first grasps on the target. The attention ignores the words and looks at the background (mass on the target 0.08, below uniform 0.18). π0.5's own labels pick the right object first in only 49% of swaps. Next: a privileged grounding loss (P-GND, running) |

## 6. Limits

- No real camera or robot: the board computes the policy for a simulated scene; camera effects are simulated.
- On Spatial the small policy still trails π0.5 by ~8 points; four probes found no student-specific mechanism (same failure kind, about twice as often).
- Tested methods that did not help are listed in the claims table (hybrid Pi ↔ server calls, best-of-K selection, velocity-level distillation, noise injection, privileged camera labels).
