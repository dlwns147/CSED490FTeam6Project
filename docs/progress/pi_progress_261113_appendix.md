# Appendix to pi_progress_261113.md — settled engineering detail

*Moved out of the main report on 2026-11-22 to keep it short. Content unchanged from the main report as of Nov 22, 06:40 UTC. Note: belt-related statements below refer to the release belt with a 6 cm closing radius (`--grel 0.06`).*

# A. Encoder, robustness and generalisation (former §5-7)

## 5. Distillation: ResNet-50x4 quality at half the deployed encoder's time

Because the chip's speed follows bytes, we trained a small **student** to output ResNet-50x4's features directly. It is ResNet-50 up to layer 3 plus a small head, 9.5 M parameters, 3.4× fewer than ResNet-50x4. The ResNet-50x4 self-imitation head then runs on the student's features **unchanged**:

```
camera ──► student (9.5 M params, NPU) ──► "ResNet-50x4-like" 7×7×64 features ──► ResNet-50x4's head, no retraining
```

![speed vs success](../../figures/pareto.png)

| 3 seeds × 100 episodes, + self-imitation | ms / frame on chip | still | 5 cm/s b&f | 5 cm/s random | 10 cm/s | moving avg. |
|---|---:|---:|---:|---:|---:|---:|
| ResNet-50 (deployed) | 20.5 | 92 | 61 | 68 | 37 | 55 |
| ResNet-50x4 | 57.2 | 94 | 68 | 72 | 40 | 60 |
| **distilled student** | **9.9** | 93 | 66 | 66 | 42 | **58** |
| **distilled student, real Hailo-8L in the loop** (seed 0) | 9.9 | **95** | – | **67** | **41** | – |
| MobileNetV2 student, same head (seed 0) | **5.4** | 86 | 67 | 64 | 36 | 56 |

- **Measured on the Pi: 9.9 ms per frame.** That is 2× faster than the deployed encoder and 5.8× faster than ResNet-50x4. The chip output matches PyTorch at cosine 0.996. The byte rule predicted 11-12 ms.
- **Running the student on the real chip in the loop costs nothing.** We streamed frames from the simulator to the Pi's NPU over an SSH tunnel: 95 / 67 / 41, vs. 93 / 68 / 44 in PyTorch for the same head.
- **An even smaller student (MobileNetV2 trunk, 7.3 MB HEF) matches the deployed ResNet-50** (56 vs. 55 on moving objects) at about a quarter of the chip time. Plain ImageNet MobileNetV2 gets only 43 (table below), so again the distillation does the work.
- Success sits between the two (58 vs. 55 and 60; neither gap is significant at n=900). **The student is faster than the deployed encoder and at least as good**, so it becomes the Pi encoder.
- A two-camera decision now needs about 20 ms on the NPU plus about 19 ms on the CPU, **about 40 ms**, well inside one 50 ms control step.

**The whole policy on the Raspberry Pi (g39).** The simulator sends frames to the Pi. The Pi runs the student on the Hailo-8L and the NumPy head on its CPU, and each plan is applied after the compute time measured on the Pi.

| Measured on the Pi, 8,069 decisions | median | p95 |
|---|---:|---:|
| NPU, student encoder | 16.7 ms | 16.9 ms |
| CPU, flow head (4 steps) | 18.7 ms | 26.1 ms |
| **Pi compute per decision** | **≈ 35 ms** | ≈ 43 ms |
| resulting delay | 1 step (50 ms) in 8,066 / 8,069 | |

| Same head, success % (n=100) | still | 5 cm/s b&f | 5 cm/s random | 10 cm/s |
|---|---:|---:|---:|---:|
| simulated timing, PyTorch | 93 | 68 | 68 | 44 |
| **on the Pi, real timing** | **98** | **65** | **70** | **46** |

**On the real board the policy decides within one 50 ms control step and loses nothing** against the simulated version. The round trip over the SSH tunnel (median 63 ms) is a test-setup cost: on a robot the camera is attached to the Pi.

**Is distillation needed, or would any small encoder do? (one seed, no self-imitation, same head recipe, n=100 per cell)**

| Encoder (head trained on demos only) | weights | still | 5 cm/s b&f | 5 cm/s random | 10 cm/s | moving avg. |
|---|---:|---:|---:|---:|---:|---:|
| MobileNetV2 (ImageNet) | 3.5 M | 75 | 54 | 51 | 24 | 43 |
| ResNet-18 (ImageNet) | 11.7 M | 73 | 48 | 50 | 28 | 42 |
| ResNet-50 (CLIP, deployed) | 23.5 M | 77 | 50 | 52 | 32 | 45 |
| **distilled student** | 9.5 M | **85** | **60** | **58** | **32** | **50** |

Standard small encoders are no better than the deployed ResNet-50. The student, at a similar size, is 5-8 points better. **What it learned from ResNet-50x4 matters, not just its size.**

**Fair check with self-imitation on both.** MobileNetV2 with its own self-imitation, **3 seeds**: 83 / 58 / 61 / 35 (moving avg. **51**, seed spread ±1). Distilled students with the ResNet-50x4 head: MobileNetV2 student 56 (1 seed), ResNet-50 student **58** (3 seeds). **Distillation adds 5-7 points on moving objects beyond what self-imitation gives a small encoder.**

**Fewer flow steps on the CPU (one seed, n=100 per cell).** Each flow step costs about 3.5 ms on the Pi's CPU (60 ms at 4 steps vs. 74 ms at 8).

| Student policy, flow steps | still | 5 cm/s b&f | 5 cm/s random | 10 cm/s | moving avg. |
|---|---:|---:|---:|---:|---:|
| 4 (default) | 93 | 68 | 68 | 44 | 60 |
| **2** | 94 | 66 | 68 | 49 | **61** |
| 1 | 96 | 61 | 64 | 39 | 55 |

Two steps lose nothing and save about 7 ms of CPU time per decision. One step starts to cost on moving objects.

## 6. Robust student and the full system on the Pi

**Weakness: the student is fragile to camera noise (g41).** Gaussian pixel noise added to every frame, self-imitation heads, n=100 per cell:

| Success %, still / 5 cm/s random | clean | 2% noise | 5% noise |
|---|---:|---:|---:|
| ResNet-50 (deployed) | 92 / 68 | 79 / 60 | 52 / 41 |
| ResNet-50x4 (teacher) | 94 / 72 | 84 / 61 | 63 / 45 |
| **distilled student** | 93 / 66 | **61 / 46** | **12 / 9** |
| denoising student, training noise up to 5% (g42) | 86 / 63 | 88 / 68 | 86 / 69 |
| **denoising student, up to 3% (g43)** | **89 / 69** | **86 / 68** | **88 / 67** |

On clean frames the student matches its teacher. **With 5% noise it collapses**, while the teacher keeps two thirds of its success. The student copied the teacher's features only on clean simulator frames, so a real camera could break it. **Fix: denoising distillation (g42).** The student sees noisy frames and must output the teacher's features for the clean frame. It becomes **immune to 5% noise** (86 / 69), more robust than the teacher itself. The price is 5-11 points on clean frames (10 cm/s: 33 vs. 44). **Milder training noise (up to 3%, g43) keeps the robustness and recovers most of the clean accuracy:** clean 89 / 59 / 69 / 40 across still / 5 cm/s b&f / 5 cm/s random / 10 cm/s, vs. 93 / 68 / 68 / 44 for the plain student. **This becomes the Pi encoder.**

**Self-imitation on the denoising student itself (g44 + g46, 3 seeds).** Episodes are collected with the student, then its head is fine-tuned.

| 3 seeds × 100 episodes | ms / frame | still | 5 cm/s b&f | 5 cm/s random | 10 cm/s | moving avg. | 2% noise (still / 5 cm/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| ResNet-50 + self-imitation (deployed) | 20.5 | 92 | 61 | 68 | 37 | 55 | 79 / 60 |
| ResNet-50x4 + self-imitation | 57.2 | 94 | 68 | 72 | 40 | 60 | 84 / 61 |
| **denoising student + own self-imitation** | **9.9** | 92 | 65 | 69 | **47** | **60** | **89 / 67** |

**Final encoder:** ResNet-50x4 quality on moving objects (60 vs. 60), the best 10 cm/s result (47, seeds 50 / 48 / 44), robust to camera noise, at 1/6 of ResNet-50x4's chip time. (Noise columns for the first two rows are one seed each.)

**Self-imitation round 3, slow episodes only (g69, 3 seeds, adopted for LIBERO-Spatial).** A third round on the student's own successes, using only episodes at ≤ 7.5 cm/s:

| vs. round 2 | still | 5 cm/s back-and-forth | 10 cm/s random |
|---|---:|---:|---:|
| round 3, all speeds (g68) | −0.7 | +6.3 | **−6.2** |
| **round 3, ≤ 7.5 cm/s only (g69)** | +0.3 | **+5.0 [+1.9, +8.2]** | −0.8 [−6.8, +5.2] |

Leaving out the fast episodes keeps the 5 cm/s gain without the 10 cm/s loss. The new head has the same size, so Pi timing is unchanged. **On LIBERO-Object (g71, ≈300 episodes each) it holds up:** still −1.7, 5 cm/s +3.0, 10 cm/s −0.6 vs. round 2, every cell within −3. So it is now the head recommended for the Pi, **except with a blurry camera** (g76, below). **Checked on the real Pi (g79):** 35 ms median per decision (the old head: 34 ms), success within 2-3 points of the old head on still and 5 cm/s (n = 50 per cell, clean camera). **A fourth round (g72) and a grip-filtered round (g75) did not help, so self-imitation stops at round 3** (§8).

![self-imitation rounds](../../figures/si_rounds.png)

**Camera check of the round-3 head (g76, 3 seeds, vs. round 2, success %, still / 5 cm/s random):**

| | 2% noise | blur 1.5 px |
|---|---:|---:|
| round 2 head (`x4dn3_pi_full.pt`) | 89.3 / 73.2 | 69.2 / 54.9 |
| round 3 head (`x4dn3si3v_pi_full.pt`) | 90.3 / 75.9 | 63.4 / 52.0 |
| change | +1.0 / +2.7 | **−5.8 [−11.7, 0.0]** / −3.0 [−8.4, +2.6] |

Blur on a still object is past the pre-set −3 limit, so **the round-3 head is recommended for a clean or noisy camera; for a blurry camera keep the round-2 head** until the real camera is measured. The loss is almost all one fine-tuning seed (seed 0: still 57 vs. 71); seeds 1 and 2 are within ±3. The Pi file happens to be built from seed 0. Switching to seed 1 would mean picking a seed on this same test, so it is noted, not done.

**Final recipe on the real Pi (g45):** denoising student on the Hailo-8L plus its own self-imitation head on the CPU (2 flow steps). Each plan is applied after its measured Pi compute time. n=50 per cell.

| On the Pi, real timing | still | 5 cm/s random |
|---|---:|---:|
| clean camera | **96** | **72** |
| 2% camera noise | **92** | **74** |

Pi compute per decision: **34 ms median, 42 ms p95**. Only 1 of 3,438 decisions exceeded one 50 ms control step. **The full system runs in real time on a $100 board and tolerates camera noise.**

**Deploy with 4 flow steps, not 2 (g93, 3 seeds, same jobs, 2 vs. 4 steps):** still +2.0, 5 cm/s −2.5, **10 cm/s −6.5 [−11.4, −1.6]**. Four steps take 44.6 ms per decision on the Pi, still within the 100 ms delay every result assumes. The step count is a run-time setting, so the Pi file is unchanged.

**Other camera effects (g48), still / 5 cm/s random, n=100 per cell:**

| | clean | blur 1.5 px | darker ×0.7 | brighter ×1.3 |
|---|---:|---:|---:|---:|
| ResNet-50 (deployed) + self-imitation | 92 / 68 | 29 / 22 | 84 / 54 | 77 / 56 |
| ResNet-50x4 + self-imitation | 94 / 72 | 37 / 28 | 91 / 66 | 96 / 69 |
| **final recipe** | 92 / 69 | **71 / 54** | 92 / 64 | 87 / 65 |
| **noise + blur student + own self-imitation** (3 seeds) | 89 / 67 | **88 / 67** | – | – |

Brightness changes cost 0-14 points (clean column from the 3-seed runs above). **Blur breaks the big CLIP encoders (−50 to −65 points), but the noise-trained student keeps most of its success.** Training on noisy frames also bought blur robustness.

**Adding blur to the distillation training (g49, ResNet-50x4 head, one run):** blur 74 / 52 → **85 / 65** and noise 2% 85 / 63, while clean drops slightly (89 / 69 → 84 / 65; 10 cm/s 40 → 40). A student trained on both noise and blur is nearly unaffected by either. With its own round of self-imitation (g50 + g51, 3 seeds): clean 89 / 65 / 67 / 41 (moving avg. 58), blur 88 / 67, 2% noise 91 / 69. **Compared with the noise-only recipe** (clean moving avg. 60, 10 cm/s 47, blur 71 / 54), it trades 2 points on clean moving objects (6 at 10 cm/s) for +13 to +17 under blur. **Which to deploy depends on the real camera: sharp image → noise-only; any blur → noise + blur.** **But the 1.5 px blur student fails on a second task family (§7). Milder blur (≤ 1 px) keeps both, but by the pre-set rule it did not replace the noise-only recipe (§7), so it is the fallback for a blurry camera.**

**Energy on the Pi (from PART2_LEARNING.md §2f).** SoC power from the PMIC while the full loop runs. The Hailo card is not on these rails, so this is CPU/SoC energy only. Idle is 1.93 W.

| Encoder on the chip | ms per decision | SoC energy per decision |
|---|---:|---:|
| ResNet-50x4 (teacher) | 137.9 | 0.74 J |
| ResNet-50 (deployed) | 73.3 | 0.49 J |
| **final student** | **42.3** | **0.31 J** |

The final student uses 37% less SoC energy per decision than the deployed encoder and 58% less than its teacher.

## 7. Does it generalize? A second task family

**Does it carry over to other objects? LIBERO-Object (10 new tasks: grocery items into a basket), random belt, n=50 per cell (±14).** Self-imitation data came from LIBERO-Spatial only.

| Policy | still | 5 cm/s |
|---|---:|---:|
| ResNet-50, demos only | 82 | 48 |
| ResNet-50 + self-imitation (Spatial) | 88 | 42 |
| ResNet-50x4 + self-imitation (Spatial) | 82 | 52 |
| **distilled student + ResNet-50x4 head** | **94** | **58** |

- **Self-imitation on one suite doesn't transfer** to new objects (−6 to +6, within noise). It has to be collected per task family.
- The distilled student is best here too, confirmed below.

**LIBERO-Object with the releasing belt (see caveat below), demo-trained heads, n=100 per cell:**

| Encoder | ms / frame | still | 5 cm/s | 10 cm/s |
|---|---:|---:|---:|---:|
| ResNet-50 (deployed) | 20.5 | 81 | 65 | 56 |
| ResNet-50x4 | 57.2 | 82 | 67 | 44 |
| MobileNetV2 (ImageNet) | 4.8 | 88 | 68 | 63 |
| **distilled student** | **9.9** | **97** | **75** | **66** |

On a second task family the student beats every other encoder by 7-16 points at 5 cm/s. Its distillation frames come from the same 40-task LIBERO training set, so Object scenes were seen during distillation, but no Object-specific tuning was done.

**Self-imitation collected on LIBERO-Object itself (n=100 per cell):** 81 → 87 still, 44 → 47 at 5 cm/s, 12 → 15 at 10 cm/s. That is +3 to +6, much weaker than on Spatial (+11 to +16).

**Caveat: part of the motion cost is our belt, not the policy.** The simulated belt keeps pushing the object until it is lifted 3 cm, even while the gripper is closing on it, which no real conveyor would do. Rerun with a belt that **releases once the gripper is closing within 6 cm** (`--grel 0.06`):

**Same check on the bowl tasks with the final recipe (g70, 3 seeds):** with the releasing belt, 10 cm/s rises from 56.0 to **73.9 (+17.9 [+13.1, +22.7]; +12.3 counting every episode)** and 5 cm/s from 70.4 to 77.0. So **12-18 of the ~37-point 10 cm/s gap come from the simulated belt pushing a bowl that is already gripped.** All moving-object numbers in this report are therefore a lower bound. **The ranking against SmolVLA doesn't depend on the belt (g73, same scenes):** ours − SmolVLA is +25.4 [+16.1, +35.4] at 10 cm/s and +27.7 [+17.5, +37.4] at 5 cm/s with the releasing belt, vs. +23.6 / +31.0 with the normal belt. Releasing helps both policies about equally at 10 cm/s (+19.5 ours, +17.7 SmolVLA). **The full speed curve with the releasing belt (g83, Q27):** ours leads by +23.3 / +27.9 / +23.7 / +25.4 at 2.5 / 5 / 7.5 / 10 cm/s, every 95% interval above 0. With that belt our policy loses only 10-20 points from still to moving, and the curve is flat beyond 5 cm/s.

![speed curve under both belt rules](../../figures/belt_curve.png)

Comparisons between policies stay fair, since every policy faces the same belt. Whether to switch the benchmark to the releasing belt is an open decision.

| 5 cm/s, success % | normal belt | releasing belt |
|---|---:|---:|
| Spatial, before / after self-imitation | 52 / 67 | 55 / 66 |
| Object, before / after self-imitation | 44 / 47 | **65 / 75** |
| Object at 10 cm/s, before / after | 12 / 15 | **56 / 62** |

- On Spatial (bowls), the belt barely matters, so the earlier results stand.
- On Object (small grocery items), **most of the 10 cm/s loss was the belt pulling items out of a closing gripper.** With the releasing belt, self-imitation helps here too: +10 at 5 cm/s and +6 at 10 cm/s. A second fine-tuning seed gave the same 75 / 62.

**Warning: the noise + blur student does not carry over to LIBERO-Object (g52, g53).** Releasing belt, n=100 per cell, still / 5 cm/s / 10 cm/s:

| Policy on LIBERO-Object | still | 5 cm/s | 10 cm/s |
|---|---:|---:|---:|
| plain distilled student, demo head (from the table above) | 97 | 75 | 66 |
| ResNet-50x4 teacher + its Spatial self-imitation head | 82 | 59 | 61 |
| **noise-only student, demo head** (g54) | **93** | **78** | **68** |
| **noise + mild blur (≤ 1 px) student, demo head** (g55) | **90** | **80** | **65** |
| **noise + blur student, demo head** | **30** | **18** | **12** |
| noise + blur student, Spatial self-imitation head | 31 | 17 | 18 |
| same, after a self-imitation round on Object | 49 | 32 | 27 |

The plain student was the best encoder on Object. The noise + blur student collapses there: success falls 60-70 points, and one round of Object self-imitation recovers only part of it. **Robustness training made the student specialize to what it was tested on.** **The noise-only student is fine on Object** (93 / 78 / 68, as good as the plain student). **So blur training is the culprit.** Blurring the training frames apparently erased the fine detail the student needs to tell the grocery items apart. **Milder blur (up to 1 px) fixes it (g55):** on Object 90 / 80 / 65, and on Spatial (ResNet-50x4 head) clean 92 / 66 and blur 91 / 63, i.e. blur-robust *and* general. One run each.

**3-seed check of the mild-blur student with its own self-imitation (g56), same belt as §6, success %:**

| | clean still / 5 b&f / 5 random / 10 | blur 1.5 px (still / 5 random) | 2% noise (still / 5 random) |
|---|---|---|---|
| noise-only recipe | 92 / 65 / 69 / **47** | 71 / 54 (one seed) | 89 / 67 |
| mild-blur student | 93 / 64 / 69 / 42 | **88 / 63** | 91 / 68 |

**Decision (rule fixed before the batch, see PART2_LEARNING.md §2e):** a switch needed ≤ 3 points loss in every clean cell and ≥ 10 points gain under blur. It fails narrowly on 10 cm/s (−5) and on blur at 5 cm/s (+9), so **the noise-only recipe stays.** The mild-blur student is the tested fallback if the real camera turns out blurry. **Follow-up with more episodes (g57, 3 seeds, scene seeds 1000-4000):** blur gains are real (+13 at 5 cm/s, +20 still, now against a 3-seed reference), but 10 cm/s clean is still −3.9, just outside the −3 limit. **Verdict unchanged: noise-only stays.** The choice now depends on how blurry the real camera is, which the teammate will measure on the Pi.


# B. Why moving grasps fail (10 cm/s failure anatomy, former §8 text)

**Why moving grasps still fail (g59, per-step traces of the recipe), % of episodes:**

| | drop after lift | never lifted |
|---|---:|---:|
| still | 6 | 2 |
| 5 cm/s back-and-forth | 14 | 9 |
| 10 cm/s random | 15 | 26 |

At 10 cm/s, never-lifted grasps close 7.4 cm from the bowl's centre, about 3 cm (≈ 300 ms) late. Drops pass closer to the centre before closing (0.8-1.1 vs. 1.9-2.7 cm). Neither failure type dominates at both speeds, so by the pre-set rule no single fix follows. The split is reported as the remaining limit. **Why drops happen (follow-up):** 80% of the 83 drops are the bowl sliding out of the fingers, not being released. The best predictor is where the fingers hold the bowl at the lift: 67% of slide-outs vs. 20% of successes grip it outside 3.6-5.0 cm from its centre (AUC 0.78). Grasp height and timing do not differ. **Can the robot feel a bad grip? No (g61):** finger opening at the lift separates slide-outs from successes only at AUC 0.54 (0.59 on held-out data; 0.75 needed), at any time point. Both grips close the fingers to the same ~5 mm because the rim is thin wherever it is held. After a slide-out the policy reopens the gripper in 63 of 66 episodes with about 10 s left, but re-lifts the bowl in only 6. **Can it see a bad grip? Not reliably (g62):** a linear probe on the encoder features scored AUC 0.81 at first, but the folds shared scenes, and the still cell (0.99) was recognising the scene. Within the moving cells it reaches only 0.61-0.72. The planned re-grasp trigger is not built.

**Is the 10 cm/s loss caused by the delay at all? No (g63).** The same recipe with **zero** delay: 10 cm/s 52.8% vs. 56.0% at the board's 100 ms delay (difference −3.1 [−8.3, +2.1]). Never-lifted grasps are the same at both delays (23%). Still vs. 10 cm/s at zero delay: 92.6 vs. 52.8, so **motion itself costs about 40 points, with or without delay.** The remaining gap is a learning problem (the policy has never seen fast objects in its demonstrations), not a latency problem. Replanning at **every** step with zero delay (g64) does no better either: 53.5 vs. 56.0 (−2.4 [−8.6, +3.7]). **Even with perfect feedback the policy fails fast grasps: it has never been taught them.** Next: a scripted expert on the moving belt, to produce demonstrations of fast grasps.

**A simple model of the speed limit (Q22), tested twice and rejected.** The fingers take 0.4 s (8 steps) to close at every speed, and while closing the hand barely follows the bowl (it follows 2-17% of the bowl's motion). Treat the grasp as open-loop for T seconds: the hand-bowl offset at the close = a still-belt offset (294 measured episodes) + belt speed × T. The measured lift rates (91% at 5 cm/s, 77% at 10 cm/s) correspond to T ≈ 0.26-0.38 s, the same order as the finger-closing time and independent of inference delay (matching g63). Example: at 10 cm/s the bowl moves 2.5-4 cm during that window, about the width of the rim the fingers must catch. One T doesn't fit both speeds, so the model is incomplete. **What it predicted (now rejected, see below):** a fix must shorten the open-loop part (faster or contact-triggered closing) or make the policy track while closing. Self-imitation can't teach tracking it never sees, which fits every self-imitation result above. **First test (Q24, g78): the prediction fails with the policy unchanged.** A 4× faster gripper gives 48.9 vs. 55.2 at 10 cm/s (−6.3), a 2× gripper −4.7, and still objects are unchanged. The policy seems to time its close command around the slow 0.4 s close, so a faster gripper shuts before the fingers reach the rim. The "open-loop time" is partly learned timing, not only physics. **Second test (Q26, g82): rejected.** A policy retrained with the 4× gripper is still worse: 10 cm/s −6.3 [−11.6, −0.9], 5 cm/s back-and-forth −4.1 [−7.5, −0.6], still +1.2 vs. today's recipe; retraining added 0.0 at 10 cm/s. **The 10 cm/s limit is not the closing time.** If anything, a fast close strikes or pushes the moving rim, while a slow close lets the fingers settle.

**Lesson:** the fine-tuning seed alone moves a cell by 8-14 points, and partial runs over the early, easier tasks inflated results twice. We now report 3 seeds and compare partial runs only on the same tasks.

