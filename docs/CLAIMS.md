# Fast beats big? A real-time robot policy on a $100 board

**Main report: [PI_RESULTS.md](PI_RESULTS.md), results measured on the real Raspberry Pi 5 + Hailo-8L (board-first; simulation-only results are listed separately there).**

*Scope: every success rate is from LIBERO simulation; the Pi and Hailo-8L timings are measured on the real board, and camera blur/noise are simulated.*

*Board: Raspberry Pi 5 + Hailo-8L (Raspberry Pi AI Kit), roughly $130-150 in parts; the title's "$100" is the Pi-class price point, not the exact bill.*

## Update 2026-11-29: method restated after the proper baseline
Every perturbation fix was first compared only with an equal-data *clean* round. The textbook baseline is behaviour cloning on the teacher's own rollouts under the same perturbation. Measured for all three fixes, with the same jobs and seeds:

| Fix | DAgger (student-driven) | BC (π0.5-driven) | DAgger − BC | Board |
|---|---|---|---|---|
| viewpoint (LIBERO-10, 30°) | 61 | 68 | −7 [−19, +5] | BC 66 vs. DAgger 61 (Q-Pi24, Q-Pi21) |
| layout (Object, 8 cm) | 76 | 65 | +11 [−2, +23] | — |
| appearance (Spatial, 60 held-out LIBERO-Plus tasks) | 81.7 | 91.7 | **−10 [−20, −2]** | DAgger 85 (Q-Pi22); BC queued (Q-Pi27) |

**The method is therefore distillation from perturbed teacher data. On-policy DAgger collection is never significantly better.** Where it helps at all, it helps grasp execution (layout; P-PHASE). Claims below that say "perturbation DAgger" should be read this way. Object identity under swaps is bounded by the teacher (six methods; QUEUE 2026-11-29).

## What this project shows (2026-11-22; item 7 added 2026-11-24 after two independent pre-publication reviews; the claims table has the evidence)

1. **A whole robot policy runs at ~45 ms per decision on a Pi 5 + Hailo-8L (≈ $130-150).**
   - It is a 9.5M NPU encoder plus a 12M flow head.
   - The chip's time per frame follows compiled bytes: ≈ 0.6 ms per MB, r = 0.998 over 7 CNNs, predicted before measuring twice. A ViT-B misses the rule by ~30%.
   - On the same board, SmolVLA (450M) needs 30 s per decision as run (FP32 on the CPU, unoptimised), or ~21 s even with its ViT on the NPU.
   - TurboVLA (216M) needs 1.18 s CPU-only, and an estimated ~0.35-0.4 s with its vision on the NPU. Its DINOv3 backbone would not compile for the Hailo.

2. **In this moving-object benchmark, being fast mattered much less than it first appeared.** The simulated belt keeps pushing a bowl after the gripper has closed on it, so a policy that pauses to think can lose the bowl to the belt. On a *release belt*, which lets go once the gripper closes, with no exclusion:
   - **TurboVLA at 1.2 s per decision** (CPU-only, stop-and-think; fresh belt seeds; ours = shipped seed 0): **no significant difference.** 10 cm/s random belt −2.0 [−10.0, +6.0]; 5 cm/s back-and-forth +3.5 [−4.5, +12.0].
   - **TurboVLA at ~0.35 s** (10 cm/s, original seeds, ours pooled over 3 training seeds): **ours trails**, −5.8 [−11.2, −0.3] (pre-registered arm, p = 0.04; per arm −7.4 [−13.3, −1.8]). It is not significant after Holm over an earlier 7-comparison family (p = 0.075), but that family was fixed after this result. 5 cm/s was not run on the release belt.
   - **Our own delay** (async, i.e. keeps moving; 10 cm/s, shipped seed, one cell, no pre-registered rule): raising it from 0.1 s to 0.4 s costs −5.0 [−10.0, −0.5] points (−3.5 per arm). **Stop-and-think** (10 cm/s, same cells): pausing 0.1 / 0.4 / **1.2 s** per decision gives 54.5 / 49.5 / **56.0%** vs. 58.0% async at 0.1 s, i.e. −3.5 [−9.0, +2.0] / −8.5 [−14.0, −3.0] / **−2.0 [−9.0, +5.0]** (g124c). On the standard belt the 1.2 s pause scored 11.9%. **Without the belt artefact, pausing up to 1.2 s costs our policy little or nothing at 10 cm/s, and also at 15 and 20 cm/s** (0.1 s async vs. 1.2 s stop-and-think: +1.5 [−6.5, +9.5] and +2.0 [−2.5, +6.5], g128).
   - The large latency effects reported earlier (our "fast beats big" margins, the latency-law fit) were measured on the standard belt and are contaminated by this artefact. For our own stop-and-think policy at 1.2 s, the artefact explains essentially all of it (11.9% → 56.0%, g124c).
   - The TurboVLA CPU-only contrast (15% on the standard belt → 60% here) also changes seed set and normalisation stats, so it is not a clean measure of the artefact.

   - **π0.5 loses about 6 points with a 0.1 s delay, cause unclear.**
     - −6.0 [−12.0, −0.5] when it acts during inference (g135). That arm also changes execution mode, and the 1.2 s pause costs it about the same 6 points.
     - Not explained by the belt (T1, g130).
     - Not explained by tracking gain, tested on our heads (g142), or by plan consistency (g155).
3. **The one robust baseline win is against SmolVLA, and it is a checkpoint comparison, not a speed one.** SmolVLA (`smolvla_libero` as released; 73% on still Spatial bowls) was given zero latency and every-step replanning.
   - **Release belt** (fresh seeds, no exclusion, shipped seed): ours leads by +20.5 [+13.0, +28.5] at 10 cm/s and +16.5 [+9.5, +23.5] at 5 cm/s. Earlier release-belt runs on the original seeds gave +23 to +28 from 2.5 to 10 cm/s.
   - **Standard belt** (8 seeds, per-arm exclusion): +26.7 at 5 cm/s, +20.1 at 10 cm/s.

4. **MINERVA (0.54M, run at our delay; its Pi time was not measured):** release belt 10 cm/s +3.0 [−1.5, +7.5], 5 cm/s back-and-forth +12.0 [+6.0, +18.5]. The pre-registered win (CI > 0 at both speeds) is **withdrawn**. On the standard belt the margin was mostly our training recipe.

5. **What size and language buy on LIBERO:**
   - Among the 4 policies tested, size does not predict success. MINERVA beats ours on LIBERO-10 by 11 points (−11.3 [−19.0, −4.1]); neither its data weighting nor its execution explains why.
   - Rewording the instruction breaks ours (92 → 37%) and SmolVLA (74 → 9%). TurboVLA holds 86% and relies on the text much less: 73.5% with a blank instruction.
   - A 33M sentence encoder that maps a rewording to the nearest known task gets 34/40 on a fresh blind set. That puts ours at an estimated ~79% (arithmetic, not run closed-loop), below its 85% kill line.
   - **A strong large VLA does buy skill.** π0.5 (3.6B, `lerobot/pi05_libero_finetuned`; 99.0% on still Spatial bowls in our harness), given zero latency and replanning every 5 steps, beats ours on the release belt at 10 cm/s by **15.5 [9.5, 22.0]** (73.5 vs. 58.0%, fresh seeds, no exclusion; g127), and at 5 cm/s by **11.5 [4.5, 19.0]** (79.0 vs. 67.5%). π0.5 cannot run on this board; with latency costing little here (item 2), a board that ran it in ~1 s would likely beat our policy.

6. **Training results.** Moving-belt self-imitation **survives the release belt**: si3v vs. the no-SI base, fresh seeds, no exclusion, shipped seed, **+7.0 [+2.0, +12.0] at 10 cm/s and +8.5 [+2.5, +15.0] at 5 cm/s** (g125). The rest was measured on the standard belt only:
   - Moving-belt self-imitation helps ours: +11.0 [+0.1, +21.8] at 10 cm/s vs. no self-imitation (g91). On the unseen axis at 5 cm/s it gives +8.4 [+3.7, +13.5], while the trained-axis random cell in the same test gives only +2.7 (n.s.).
   - One round on TurboVLA: +4 / +5 over a demo-only fine-tune of equal budget, n.s.
   - Training at the board delay did not matter.
   - Beyond self-imitation, each further 10 cm/s fix gave < +5 points (S2 mode 2's interval reaches +10.9): co-motion, a privileged close gate, a forced close, a missed-grasp retry, more self-imitation rounds and data weighting.

   - SI does **not** make our head latency-robust; the base is already insensitive (DiD +5.5 [−1.0, +11.5], g138).
   - SI does not raise tracking gain (0.092 vs. 0.100, g140).

7. **What a 12M on-device head can take from a 3.6B VLA** (π0.5 → our head, LIBERO, simulation; the policy computed on the Pi + Hailo where stated).
   Our policy is a 9.5M NPU encoder plus a 12M flow head. We swapped one ingredient at a time into the same head and recipe.
   The belt in these tests is our **release belt**: it stops pushing the bowl once the gripper closes on it. This was our fix for an artefact of our own first belt.
   [VLALagBench](https://arxiv.org/abs/2611.03103) uses a more physical alternative, a moving support that carries the bowl by friction. We did not validate the release belt against it.

   - **π0.5's visual features, fed through our 7 × 7 × 64 interface, do not help.**
     - Our head on π0.5's image features (pooled to 7 × 7, PCA to 64 channels, 88.9% of variance kept) vs. on our own: −2.5 [−8.5, +3.5] at 10 cm/s, and worse on still bowls, −8.5 [−14.0, −4.0] (g132).
     - That points to a lossy interface, not to "perception does not matter". [All-For-One](https://arxiv.org/abs/2611.04485) shows distilled teacher perception can transfer to small CNN policies.
   - **π0.5's action labels help on still bowls.**
     - The demo-only head drives and π0.5 labels every visited state (DAgger, round 1). Still bowls: 92.0 → **99.0%**, the level of π0.5's own 99.0 (gate run g126).
     - Labelling the *same* frames with our own actions gives 91.0, so the gain comes from the teacher's labels, not the extra states: **+8.0 [+3.0, +14.0]** (g136, g137).
     - At 10 cm/s the same split is inconclusive (labels vs. own labels +4.0 [−3.5, +11.0]). Round 1 alone did not pass its own rule there: +5.5 [−1.0, +12.0].
   - **On moving bowls, two or more rounds help; no further gain was detected after round 2.**
     - 10 cm/s, demo-only 54.0 → 59.5 → 63.5 → 61.0 after rounds 1-3 (g136, g141, g144).
     - Pre-registered test: round 3 (dagger3) beats demo-only by **+7.0 [+1.5, +12.0]** (g144).
     - Two rounds (dagger2) across three training seeds: **+8.5 [+5.2, +11.8]**, 3 / 3 seeds positive (g145).
     - Seed 0 of g145, and the control arm of g144, reuse the g132 / g141 data that first suggested the effect.
     - Single-round increments are underpowered: round 2 +4.0 [−2.0, +10.0], round 3 −2.5 [−8.5, +3.0]. We stopped iterating by the rule.
     - π0.5 still leads by 12.5 [7.0, 18.5] at 10 cm/s (g127).
   - **The gain holds across belt speeds, including one never collected** (dagger2 vs. demo-only, Spatial; pre-registered rule met, g166):
     - 5 cm/s: +15.5 [+9.5, +21.0];
     - 10 cm/s: +9.5 [+3.5, +15.5] (g132 / g141, the development data);
     - 15 cm/s, unseen in DAgger collection: **+14.5 [+7.0, +22.0]**.
   - **What did not explain the stop after two rounds** (descriptive probes, no pre-registered rules except g152):
     - π0.5's labels change smoothly with the student's inputs and are no more self-contradictory than human demos at equal input distance. This does not grow over rounds, which is the signature [CritiQ](https://arxiv.org/abs/2505.09546) predicts for privileged teachers. The probe's floor (0.057) mixes teacher sampling noise with aliasing.
     - Fit error to π0.5 is equal before and after the grasp.
     - Giving DAgger data 77% of each batch instead of 50%: +1.0 [−4.0, +6.0] (g152, rule not met).
   - **Tracking gain rises to π0.5's level but is not the remaining bottleneck** (descriptive; still scenes).
     - Gain = how far the planned path follows a bowl shifted 1-3 cm in a frozen scene (1 = fully).
     - Values: π0.5 0.34; our deployed heads 0.09-0.10; demo-only head 0.16; after one DAgger round 0.32 (g140, 30 steps in).
     - A head trained to follow even harder (0.33, and high late in the episode too) scores no better (g153).
   - **No detectable delay cost from the extra tracking.**
     - With 1.2 s stop-and-think pauses the DAgger head loses 2.0 points and the demo head 3.0. The difference, −1.0 [−9.0, +7.0], is within a CI that allows up to ~9 points (g142).
   - **Where the remaining gap is.**
     - Normal episodes vs. belt-collision episodes (same runs as g144 / g127): about 2 / 3 of the gap is in normal episodes (79 vs. 90% success), 1 / 3 in collision episodes (18 vs. 32%).
     - Traces (g147, g148): DAgger reduces "closed but never lifted" (6 → 2%) but not drops after lifting (9.5% both), and "never closed within 6 cm" only a little (30 → 26.5%).
     - π0.5's edge is reaching the moving bowl (never closed 21%) and not dropping well-centred grasps (1 vs. 8%). It does not grasp more centrally (the centring idea was falsified).
   - **It replicates on a second suite, across training seeds and across collection seeds.**
     - LIBERO-Object, two rounds: **+23.5 [+17.0, +30.0]** over demo-only (85.0 vs. 61.5; g162). Three training seeds: **+19.0 [+13.7, +24.5]** (g163). A second, independent DAgger collection (new belt seeds, both rounds): **+24.5 [+19.0, +30.5]** (g164); on Spatial, collection is single-seed.
     - Against π0.5 on Object (post-hoc, no rule): 85.0 vs. 80.0, +5.0 [−0.5, +10.5], not significantly different.
     - Caveats on that comparison:
       - different execution: π0.5 stop-and-think every 5 actions at zero latency; ours asynchronous every 8 at a 0.1 s delay;
       - π0.5's server noise is unseeded (a Spatial replay moved 4.5 points, g148);
       - Object has almost no belt-collision episodes, where π0.5 was strongest on Spatial.
   - **Executing the distilled head on its teacher's interval (5 actions per plan) is not robust.** It helped one head (dagger3 on Spatial, +7.5) but not the same-recipe dagger2 head on Spatial (+0.0 [−5.5, +5.5], g168), and it hurt on Object. The two suites used different heads (dagger3 on Spatial, dagger2 on Object), so round count is not separated from suite; the only same-head Spatial evidence, dagger2 on the board, is +7.0 [−1.0, +16.0], not significant. (One teacher, one student; on Object, dagger2 executed 5 actions per plan instead of 8 scores **−5.5 [−10.0, −0.5]**, g165.) Spatial details (dagger3):
     - Executing 5 actions per plan (π0.5's replanning interval) instead of 8: **+7.5 [+3.0, +12.5]** at 10 cm/s (g154).
     - Still bowls unchanged: 98.5 vs. 99.0 (g157).
     - The demo head's own change is +0.5 [−5.0, +6.0], so the interaction is DiD +7.0 [+0.5, +13.0] (g157). Self-imitation: −2.0 [−6.5, +2.0] (g159).
     - 3 actions per plan does as well as 5; 6 does not, −6.5 [−11.5, −2.0] vs. 5 (g160).
     - A causal test failed: rebuilding labels from only π0.5's first 5 actions removed that step but did not recover the gain at 8 (+2.5 [−2.0, +7.0], g161). The mechanism is open.
     - **Prior work:**
       - Matching the student's executed steps to the teacher's is already standard by design ([multi-teacher OPD](https://arxiv.org/abs/2610.21522), [VLA-MOPD](https://arxiv.org/abs/2611.12286)).
       - [SnapFlow](https://arxiv.org/abs/2604.05656) sweeps the interval.
       - We do not claim a rule: the effect is distilled-student-specific on Spatial (no demo-head E5 run on Object) and stops at the teacher's horizon on Spatial, but reverses on Object.
   - **Hardware-in-the-loop on the Pi 5 + Hailo-8L.** The policy runs on the board with its int8 encoder and real timing; the environment is still simulated (no robot, no camera).
     - All board runs used clean rendered frames. For camera degradation (simulation only), see the camera bullet below.
     - 20 clusters × 5 episodes per arm (half the clusters of the simulation runs); the board runs dagger2, the simulated interval results are dagger3.
     - Demo head: 52.0 on the board vs. 53.0 in simulation on the same clusters.
     - Decision time: median **47.5 ms** (p99 61 ms) at 4 flow steps. The pre-registered timing rule (within ±5 ms of 35 ms at 2 flow steps) is literally not met; the difference is the 2 extra flow steps.
     - Object (Q-Pi2, g167): demo head 63.0 (sim 60.0), dagger2 **83.0, +20.0 [+9.0, +32.0]** (rule: point ≥ +10 and CI > 0, met), 46.1 ms per decision.
     - Spatial, dagger2, 8 actions per plan: 58.0, +6.0 [−4.0, +16.0]. This passes its point-estimate rule (≥ +5), but n = 100 cannot resolve the effect.
     - dagger2, 5 actions per plan: **65.0, +13.0 [+5.0, +21.0]** over the demo head (Spatial); 5 vs. 8 actions on the board alone: +7.0 [−1.0, +16.0], and the same head in simulation shows +0.0 (g168), so the +13.0 is not attributable to the 5-action interval. This arm had no numeric rule, so it is a measured result; on Object, 5 actions per plan hurt in simulation (g165), so it is Spatial-specific.
   - **Camera degradation (simulation only, not on the board; Spatial, 10 cm/s, 40 clusters per arm, one training seed).**
     - **Physically rendered motion blur does not hurt** (g179). The camera integrates over an exposure computed from interpolated simulator states, so arm, wrist-camera and object motion all blur.
       - 10 / 20 / 40 ms exposures: 61.5 / 59.0 / 61.5 vs. 63.5 clean, all intervals include 0, no dose-response.
       - Training on degraded inputs does not help here (+0.0, +0.0, −2.5).
       - So the collapse below comes from a much stronger Gaussian stress test, not from realistic motion blur. Lighting, colour and real sensors are not modelled.
     - **Uncalibrated stress test** (1.5 px Gaussian blur + 2% pixel noise): every policy here collapses. Demo head 54 → 12, DAgger head 63.5 → 26, shipped self-imitation policy 58 → 29 (g173, g174).
       - Earlier camera results in item 5 and the Pi recipe were measured on still bowls or 5 cm/s, not at 10 cm/s.
       - A rough, *unchecked* physical estimate of motion blur at 10 cm/s is ~0.6 px along the motion. It assumes a 10 ms exposure and a 224 px image spanning ~40 cm, so the stress test is likely stronger than a real camera.
     - **Training the student on degraded inputs restores success under the training degradation.**
       - Setup: the DAgger head drove one extra collection with the degraded camera (belt seeds 51000-54000); π0.5 labelled the clean frames, as in every DAgger round. The new head was trained on demos + clean rounds 1-2 + this round.
       - Under the stress test: **62.0 vs. 26.0, +36.0 [+26.5, +45.5]**. Clean: 61.0 vs. 63.5, −2.5 [−7.5, +2.5] (g175, g176).
       - The extra data alone does not do it: a clean third round scores 13.5 under the stress test, +48.5 [+39.0, +58.0] (g177).
       - Privileged labels add a measurable part (g181). With the same collection but π0.5 *also* seeing the degraded frames, the head scores 53.5.
         - The teacher's clean view therefore adds **+8.5 [+2.5, +15.0]**.
         - Degraded-input training on fresh on-policy states gives the larger part (+27.5 [+16.0, +39.0] over the plain head).
         - (Cf. [2610.07745](https://arxiv.org/abs/2610.07745), where plain relabelling gave nearly the same benefit; here the privileged view adds a significant extra.)
       - **But plain corruption augmentation matches it (g203).** A head trained with the same degradation applied to the demo frames' features (p = 0.5; no extra collection, no teacher queries) scores **60.0** under the stress test, vs. 62.0 for the privileged arm: +2.0 [−4.0, +8.0]. Clean 62.0 (−1.5 [−8.0, +5.0] vs. plain). So the benefit comes from seeing degraded inputs in training; the extra privileged round is not needed on this evidence.
     - **Held-out degradations** (g178):
       - Milder blur with darkening (1.0 px, brightness ×0.7): +10.0 [+3.5, +17.0].
       - 0.75 px blur + 4% noise did not hurt the plain head (61.0 vs. 63.5 clean, no interval), so there was nothing to restore (+1.0 [−4.5, +7.0]).
       - In these two settings harm tracked blur; noise and blur were not separated.
     - **Prior work:** privileged-information distillation (Lopez-Paz et al. 2016); Learning by Cheating (Chen et al. 2019, effectively DAgger with a privileged expert); privileged noise distillation for vision-force assembly ([2610.07745](https://arxiv.org/abs/2610.07745)); privileged-teacher self-distillation for VLA robustness ([ROAD-VLA, 2606.25800](https://arxiv.org/abs/2606.25800)); caution that robust teachers do not always give robust students ([2605.21999](https://arxiv.org/abs/2605.21999)). What is ours, as far as we found, is an application to camera degradation for an edge student on moving objects, not a new method.
   - **With a 1.2 s stop-and-think pause** (about the speed of a VLA-class model on a CPU, not our head's 47.5 ms), π0.5 with the same pause still leads dagger3 by 7.0 [3.0, 11.5] (g144 vs. g129; the "gap closed" rule was not met). The pause costs our head 0.5 points and π0.5 6.0. π0.5 itself cannot run on this board.
   - **Prior work and what is new, as far as we found.**
     - Distillation from VLAs into smaller students is published: [TILDE](https://arxiv.org/abs/2610.25376) (π0.5 → π0.5-size and SmolVLA students, static objects, workstation GPU); [FastOPD](https://arxiv.org/abs/2610.02832) (π0.5 → 451M, GPU); [DreamVLA](https://arxiv.org/abs/2611.10872) (DAgger from GR00T).
     - [Shallow-π](https://arxiv.org/abs/2601.20262) includes a moving-hole insertion task.
     - [VLA-ULAP](https://arxiv.org/abs/2609.18663) runs a 7.4M local predictor on a Jetson but needs cloud VLA calls; it reports dynamic-obstacle tasks.
     - [SIDO](https://arxiv.org/abs/2607.27890) handles moving objects with analytic displacement augmentation.
     - New here, as far as we found:
       - a fully on-board policy (9.5M NPU encoder + 12M head) on a Pi 5 + Hailo-8L (about \$130-150, item 1), with no cloud calls;
       - a controlled decomposition of what transfers from a 3.6B VLA to such a policy on moving-object grasping;
       - a hardware-in-the-loop measurement on Spatial: the board reproduces simulation for the demo head, and the combined head is significantly better; the board's DAgger-only gain (+6.0) is not resolved at n = 100. On Object the board confirms the DAgger gain itself: **+20.0 [+9.0, +32.0]** (83.0 vs. 63.0, Q-Pi2 / g167; sim +23.5).

**Lesson for the benchmark.** We found this late.
- The release belt was built on 2026-11-18, and the SmolVLA comparison was checked on it then (still ahead).
- The TurboVLA, MINERVA and latency comparisons were only re-run on it from 2026-11-21 (g117p) and 2026-11-22 (g121, g124).
- Latency studies on conveyor tasks should report results both with and without release at the grasp. Whether a real belt drags a closed but unlifted object depends on grip and friction, which this simulation does not validate.

The original question and hypotheses follow. The answers above replace the "fast beats big" framing, and **where an older finding below conflicts with this section or the claims table, these two are current.**

**Question:** a Raspberry Pi 5 with a Hailo-8L NPU must control a robot arm whose target keeps moving. How should the policy trade **model size** against **reaction time**, and does the best trade change with how fast the world moves?

**Two hypotheses, either of which could fail:**

1. **The faster the object, the smaller the best encoder.** A big model wins on still objects. A small, fast one wins on moving ones.
2. **Training each policy at its own board delay and chip quantization** recovers part of the 20-30 points that motion costs.

## Claims at a glance (status as of 2026-11-24 08:31 UTC; updated with every verdict, LOOP §4d.4)

| Claim | Status | Evidence |
|---|---|---|
| Our 45 ms Pi policy beats SmolVLA (450M) on moving objects, even when SmolVLA gets zero latency | **supported, both belts** | release belt (fresh seeds, no exclusion): +20.5 [+13.0, +28.5] / +16.5 [+9.5, +23.5] at 10 / 5 cm/s (g123); standard belt +26.7 / +20.1 (g67, g96). A checkpoint comparison, not a speed one |
| It beats MINERVA (0.54M) on moving objects | **withdrawn** | release belt: 10 cm/s +3.0 [−1.5, +7.5], 5 cm/s +12.0 [+6.0, +18.5] (g121); rule needs CI > 0 at both speeds. Standard-belt margin was mostly our training |
| It beats TurboVLA run CPU-only on the Pi (1.18 s per decision) | **withdrawn** | release belt, fresh seeds, no exclusion: 10 cm/s −2.0 [−10.0, +6.0], 5 cm/s +3.5 [−4.5, +12.0] (g121); the standard-belt +39.9 was the belt artefact |
| …measured fully on the real Pi (TurboVLA's official checkpoint on the Pi CPU, hardware-in-the-loop, Object 10 cm/s, release belt) | **supported** | our board policy 83.0 vs. board TurboVLA 53.0, +30.0 [+20.0, +41.0], 100 episodes each (Q-Pi9a); TurboVLA's board delays median 24 steps (1.2 s), median 501 steps to success. With its vision on the Hailo (DINOv3 compiled, 117.7 ms per view) TurboVLA would decide in ~0.34 s, but int8 currently breaks its vision accuracy (Q-Pi9b) |
| It beats TurboVLA (216M) deployed fairly on the Pi (~0.35 s, official settings) | **not supported** | standard belt, 10 cm/s: +11.7 [+2.9, +20.3]; but with the belt artefact removed (release belt) TurboVLA is better: **−7.4 [−13.3, −1.8]**, no exclusion −5.8 [−11.2, −0.3] (g117p). The standard-belt win came from the belt pulling bowls out of TurboVLA's gripper during its pauses; at 5 cm/s no significant difference on any belt |
| Speed alone beats TurboVLA (without our moving-belt self-imitation) | **not supported** | −2.2 / +4.1, n.s. (`analysis/c1_review.py`) |
| At equal latency our policy is as good as TurboVLA | **supported at matched chunk length** | stop-and-think delay 8, 10 cm/s, both executing 12 actions per pause: ours 37.3 vs. TurboVLA 37.5 (−0.2 [−12.5, +12.9]); with our default 8-action chunk ours drops to 26.5 (g111, C31) |
| Self-imitation's gain is a moving-object skill, not fitting the test belt | **supported** | unseen belt axis (toward / away from the robot) at 5 cm/s: +8.4 [+3.7, +13.5] (g110, C30); on the trained axis's random 5 cm/s cell only +2.7 [−1.9, +7.5] |
| Self-imitation also lifts another policy (TurboVLA) | **not shown** (one round) | vs. demo-only fine-tune, same budget, 8 belt seeds: +4.0 [−1.6, +10.1] (5 cm/s), +5.1 [−2.9, +13.0] (10 cm/s); the demo-only fine-tune itself changes nothing (+1.4 / +0.9) (g120, g113) |
| Success decays with object travel during one decision (displacement law) | **rejected for ours** (p = 0.004); post-hoc v²·L form, pre-registered 2.5 cm/s test running (g119); TurboVLA pending | `analysis/latency_law.py`, QUEUE 2026-11-21 23:25 |
| Large VLAs show a language advantage on LIBERO | **not observed** | rewording: ours 92 → 37, SmolVLA 74 → 9, TurboVLA 86 but 73.5 with a blank instruction (g97) |
| Model size predicts LIBERO success (Spatial, Goal, LIBERO-10) | **not supported** | MINERVA ≈ ours ≥ TurboVLA > SmolVLA (g99) |
| 10 cm/s can be fixed within this policy class (aim, close timing, retry, more self-generated data) | **not supported (open problem)** | every policy plateaus at ~55-60% (ours 55, TurboVLA at zero latency 59); co-motion, a privileged close gate, a forced on-time close, a missed-grasp retry and 3 self-imitation rounds all gave < +5 (Q6, S2, S6). Mechanism: closes land ~3 cm past the rim |
| Hailo-8L time per frame follows compiled bytes | **supported for CNNs** | r = 0.998 over 7 CNNs; a ViT-B misses by ~30% |
| The whole policy runs at ~45 ms per decision on the Pi, stably under sustained load | **supported** | measured on the board, 4 flow steps; 30-min sustained test: 41.9 → 41.7 ms at the 400 ms control cadence and 51.5 → 50.5 ms back-to-back (11.4 decisions/s), SoC ≤ 63.7 °C with the fan, no throttling (Q-Pi6). Under continuous load the CPU head slows 26 → 35 ms; the Hailo encoder stays at 15.7 ms |
| π0.5's action labels (DAgger) improve our 12M head on moving objects | **supported, 3 suites** | Spatial 10 cm/s round 3 +7.0 [+1.5, +12.0] (pre-registered, g144); 3 training seeds +8.5 [+5.2, +11.8] (g145); 5 / 15 cm/s +15.5 / +14.5 (g166). Object +23.5 [+17.0, +30.0] (g162), 3 training seeds +19.0 (g163), 2nd collection +24.5 (g164); Goal +14.4 [+5.0, +24.4] (65.0 vs. 50.6, g205), reaching π0.5 at 10 cm/s (−1.2 [−8.1, +6.9]) |
| …and the gain survives the real board (hardware-in-the-loop) | **supported on all four suites** | Spatial +9.5 [+3.5, +16.0] (200 episodes per arm, Q-Pi1 + Q-Pi1b); Object +20.0 [+9.0, +32.0] (Q-Pi2); Goal +20.8 [+11.7, +31.7] (Q-Pi3); LIBERO-10 (long-horizon) +17.0 [+3.0, +30.0] (Q-Pi4; gain on the two-object tasks). Board within 8 points of simulation for every head (0-8); 46-47 ms per decision (1.2 simulated steps on average) |
| π0.5's visual features help, through our 7 × 7 × 64 interface | **not supported** | −2.5 [−8.5, +3.5] at 10 cm/s, −8.5 still (g132) |
| The DAgger head matches π0.5 | **Object: n.s. difference (post-hoc, different execution); Spatial: no** | Object 85.0 vs. 80.0, +5.0 [−0.5, +10.5]; Spatial π0.5 leads 12.5 [7.0, 18.5] |
| Executing the distilled head on π0.5's interval (5 actions) helps | **not robust** | dagger3 Spatial +7.5 [+3.0, +12.5] (g154); dagger2 Spatial +0.0 [−5.5, +5.5] (g168); dagger2 Object −5.5 [−10.0, −0.5] (g165) |
| Response-matching distillation beats DAgger at equal teacher budget | **not supported** | −1.5 [−7.5, +4.5]; −6.0 on still bowls (g151) |
| Our DAgger head is the best Pi-deployable policy on **Object** (10 cm/s, fresh seeds) | **supported** | 85.0 vs. TurboVLA CPU-only 56.5 (+28.5 [+20.5, +37.0]), TurboVLA with estimated NPU vision 70.5 (+14.5 [+7.5, +22.0]), TurboVLA at *zero* latency 73.0 (+12.0 [+5.5, +18.5]), SmolVLA at zero latency 58.5 (+26.5 [+18.5, +34.5]) (g182, g183); MINERVA has no Object checkpoint |
| …and on **LIBERO-10** (long-horizon, 10 cm/s) | **not supported: ahead but unresolved** | 68.5 vs. TurboVLA CPU 52.0 (**+16.5 [+7.0, +26.0]**), NPU estimate 64.5 (+4.0 [−4.5, +12.5]), zero latency 62.0 (+6.5 [−2.0, +14.5]); SmolVLA 26.0 (+42.5). DAgger itself replicates on LIBERO-10: +14.0 [+5.0, +23.0] over the demo head (g214, g216, g220) |
| …and on **Goal** (10 cm/s, 8 free-object tasks) | **not supported: ahead but unresolved** | 65.0 vs. TurboVLA CPU 57.5 (+7.5 [−0.6, +15.0]), NPU estimate 56.9 (+8.1 [−0.6, +18.1]), zero latency 55.6 (+9.4 [+1.3, +16.9]); beats SmolVLA +25.0 [+15.0, +36.2] (g205, g206). The rule needs every CI > 0 |
| …and on **Spatial** | **not supported: tie with TurboVLA at every deployment** | 63.5 vs. TurboVLA CPU 60.0 (+3.5), NPU 64.5 (−1.0), zero latency 65.0 (−1.5 [−7.5, +4.0]); beats MINERVA +8.5 [+4.0, +13.0] and SmolVLA +26.0 [+18.5, +34.0] (g121, g123, g182, g183) |
| Our DAgger head beats OpenVLA-OFT (7.5B, static-LIBERO state of the art) on moving objects | **supported (Spatial 10 cm/s)** | 63.5 vs. 57.0 with OFT at *zero* latency, +6.5 [+1.0, +12.0]; OFT 97.0% on still bowls (reproduction gate) (g190). OFT cannot run on the Pi |
| A second teacher (OpenVLA-OFT labels for one DAgger round) beats a third π0.5 round | **not supported** | 64.0 vs. 61.0, +3.0 [−2.0, +8.0]; vs. TurboVLA zero latency −1.0 (g192). Both teachers saturate the student at ~62-64 on Spatial |
| A higher-resolution student input (14 × 14 rn50l3 instead of 7 × 7) raises the DAgger result | **not supported** | one round 63.0 vs. 59.5 (+3.5 [−3.0, +10.5], g195), although its gain from a much lower start is larger (29.5 → 63.0; post-hoc DiD +28.0). Every student, teacher and recipe tested converges on ~61-65 on Spatial, as does TurboVLA (65.0) |
| Doubling the student's spatial resolution with the *same* encoder weights (rn50x4 at 448 px, 14 × 14) helps | **not supported** | demo heads at 10 cm/s 38.5 vs. 36.0, +2.5 [−5.0, +10.0] (g196); so stage 2 was not run. Side result: the Pi's distilled, noise-trained encoder beats its rn50x4 teacher in closed loop with the same head (54.0 vs. 36.0) |
| The on-board student inherits π0.5's robustness to camera viewpoint | **not supported** | third-person camera orbited 10 / 20 / 30°, still bowls: student 92 / 83 / 60 vs. π0.5 99 / 99 / 96 (−36 [−50, −22] at 30°, g228); failures are drops (1 → 25%) from mis-estimated height and close timing |
| One viewpoint-randomised DAgger round (θ ~ U[−30°, 30°]) fixes it | **supported (sim and board)** | 30°: 92.0 vs. 60.0 for a clean extra round, +32.0 [+19.0, +46.0]; 0°: 98 (no cost); drops 33 → 4% (g229). Labels from π0.5's canonical view add nothing over same-view labels (−1.0 [−9.0, +6.0]) Board (Q-Pi10): 94.0 vs. 79.0 for dagger2, +15.0 [+2.0, +27.0]; board pv within 2 of sim (92). Board dagger2 is 19 above its sim (cause under test). |
| One layout-randomised DAgger round fixes layout memorisation (Object) | **supported (sim and board)** | 8 cm target shift at reset: 76.0 vs. 46.0 for an equal-data clean round, +30.0 [+15.0, +43.0]; level with π0.5 (78.0, −2.0 [−14, +11]); first grasp at the old position 64% → 23%; no harm at 10 cm/s (+1.0 [−2.5, +4.5]). **Board (Q-Pi16): 78.0 vs. 45.0 for dagger2, +33.0 [+22, +44]; within 2 of sim.** LIBERO-10: +14.0 [+4, +24] (sim). No effect on Spatial (+2.0 [−7, +11]). A teacher-robustness rule for predicting where it works failed prospectively (LIBERO-10 predicted 'no') |
| A smaller head (w 512, 4× fewer head parameters) keeps success on the real board | **supported** | sim knee of the capacity frontier: w 512 −2.0 [−6.5, +2.5], w 256 −4.0 (g225); board: 61.5 vs. 61.5, +0.0 [−5.5, +5.5] (200 episodes, Q-Pi7); board decision 32.4 vs. 47.0 ms median, p99 42.6 vs. 61.1, 0% vs. 26% two-step decisions; SoC energy 0.42 vs. 0.56 J per decision (−24%, Q-Pi8) |
| Moving the action head onto the Hailo-8L (int8) speeds up the policy | **not supported** | int8 itself is harmless (fake-int8 w 512 +1.0, g227), but the compiled head runs 13.9 ms on the NPU (the bytes law predicted ~14 ms) plus ~11 ms of CPU pre-processing, vs. 16.6 ms all-CPU (P-Q2) |
| A larger head (w 2048, 6 blocks, ~6× head FLOPs) lifts the distilled policy | **not supported** | −0.5 [−4.0, +3.0] (g169); the small head is sufficient for the Pi |
| One head can serve both suites (Spatial + Object DAgger data) | **supported (non-inferiority, point ≥ −3)** | Spatial −3.0 [−7.5, +1.0], Object −0.5 [−5.0, +4.5] vs. per-suite heads (g170) |
| Self-imitation adds to DAgger | **not supported** | dagger2 + own successful rollouts − dagger2: −1.0 [−5.0, +2.5] (g172) |
| The on-board head (46.6 ms on the Pi) beats the 3.6B server VLA once a realistic round trip is paid | **Object at 200 ms: supported; Object 100 ms and Goal: ties (not equivalence); Spatial 100 ms: the server is better** | π0.5 sync E5 at 100 / 200 ms vs. ours: Object 82.0 / 79.0 vs. 85.0 (+3.0 n.s. / **+6.0 [+1.0, +11.0]**); Goal 65.0 / 64.4 vs. 65.0 (ties); Spatial 70.0 / 69.0 vs. 63.5 (server ahead **+6.5 [+1.0, +12.0]** at 100 ms) (g211, g130). Round trips include no network, so they are lower bounds |
| Calling π0.5 from the Pi when the head is uncertain (16-sample flow spread) beats VLA-ULAP's fixed schedule at the same call budget | **not supported** | Spatial 10 cm/s, 150 ms round trip, 32% of decisions: 61.5 vs. fixed 62.0 (−0.5 [−6.5, +5.5]) and random 62.0; on-board head alone 63.5 (g207, g208). The spread does flag teacher disagreement offline (AUROC 0.922, P-H0); sample-dispersion triggers are also used by VLA Handover (2611.08987) |
| A server VLA adds to the on-board policy once its round trip is paid | **not supported** | calling π0.5 at *every* decision with a 150 ms round trip: 67.0 (hold, then its own plan) / 62.5 (time-aligned) vs. 63.5 alone, +3.5 [−3.0, +10.5] (g207, g209); server-only π0.5 still leads the on-board head at 100 ms (70.0, +6.5 [+1.0, +12.0], g130) and at 200 ms (69.0, +5.5 [−1.5, +12.0]); 73.5 at zero latency (g127). Its chunks also lose ~7 points at 8 instead of 5 executed actions (66.0, g209) |
| TILDE-style teacher takeover (arXiv 2610.25376) beats an extra DAgger round | **not supported** | +2.5 [−1.0, +6.5] vs. dagger3; vs. TurboVLA zero latency −1.5 [−8.0, +5.0] (g185). π0.5 recovered only 19.7% of the stalled student episodes it took over (g184), so the teacher cannot rescue most of the states where the student gets stuck |
| Ensembling 3 training-seed heads (mean of chunks, shared noise) helps | **not supported** | Spatial −3.0 [−8.0, +2.0], Object −3.5 [−7.5, +0.5] (g186) |
| Keeping π0.5's labels only from successful student episodes (outcome filtering, after arXiv 2610.20989) helps | **not supported: it hurts** | Spatial −5.0 [−9.5, −0.5], Object −7.5 [−12.5, −2.5] (g187). The labels on *failed* student episodes carry much of DAgger's benefit |
| Up-weighting failed-episode frames to equal weight (class-balanced DAgger) helps | **not supported** | Spatial +0.0 [−3.5, +4.0], Object +1.0 [−3.0, +5.0] (g188) |
| The policies survive an uncalibrated camera stress test (1.5 px blur + 2% noise) at 10 cm/s | **not supported (open; the test level is not calibrated to a real camera)** | demo 12.0, DAgger 26.0, si3v 29.0 vs. 54 / 63.5 / 58 clean (g173, g174) |
| Physically rendered motion blur (10-40 ms exposure) hurts the policy at 10 cm/s | **not supported** | dagger2 61.5 / 59.0 / 61.5 vs. 63.5 clean, all CIs include 0 (g179) |
| Training on degraded inputs (π0.5 labels clean frames) restores success under the camera stress test | **supported in simulation (Spatial, 1 seed, training degradation); partly on held-out settings** | 62.0 vs. 26.0, +36.0 [+26.5, +45.5]; clean −2.5 [−7.5, +2.5]; not the extra data (+48.5); held-out milder blur + darkening +10.0 [+3.5, +17.0] (g176-g178); **plain corruption augmentation matches it** (60.0 vs. 62.0, +2.0 [−4.0, +8.0], g203), so the privileged round is not a contribution |
| …and under that same degradation it beats the strongest Pi-deployable baseline, TurboVLA at *zero* latency (augmentation alone also does: 60.0 vs. 45.5, +14.5 [+8.5, +21.0], g203) | **supported on the training degradation (Spatial, 2 training seeds, uncalibrated stress test); not on a held-out one** | 62.0 vs. 45.5, +16.5 [+10.0, +23.0]; seed 1: 59.0, +13.5 [+6.5, +20.5] (g202); without the method our head loses (26.0, −19.5); TurboVLA drops 65.0 → 45.5 (g197). Held-out blur 1.0 + brightness ×0.7: 60.0 vs. 58.5, +1.5 [−4.0, +7.0], a tie (g201); the augmentation head also ties there (61.5, +3.0 [−3.0, +9.0], g204) |

## Results at a glance (updated 2026-11-20; open critiques in [CRITIQUE.md](CRITIQUE.md))

| # | Finding | Evidence |
|---|---|---|
| 1 | **At real Pi speed our policy beats SmolVLA by about 70 points** at 5 cm/s (75% vs. 2-4%; SmolVLA needs 30 s per decision as run, FP32 on the Pi CPU without optimisation, C8; that curve used its 50-step chunks, C17). **It still wins when SmolVLA gets zero latency** and replans every step: +18 (still, original seeds), and pooled over 8 belt seeds (40 task × placement clusters) **+26.7 [+20.9, +32.4] at 5 cm/s, +20.1 [+13.1, +27.2] at 10 cm/s**; without the collision exclusion +24.0 / +15.7 (g67, g96, `analysis/c1_review.py`). (our harness gives SmolVLA 74% on still bowls; LeRobot's own LIBERO-Spatial eval of the same checkpoint gives 73.0%, so this is not a harness handicap) | below; [cost_study](../cost_study/REPORT.md); QUEUE Q12 |
| 2 | **Hailo-8L time per frame ≈ 0.60 ms per MB of compiled model** (r = 0.998 over 7 CNN encoders), not compute; predicted ahead of measuring twice. Holds for CNNs: a ViT-B/16 (144 MB, 18 contexts) runs at 111 ms, ~30% slower than the rule predicts (C14) | [figures/chip_bytes.png](../figures/chip_bytes.png) |
| 3 | **Delay hurts through the arm's own motion, not the object's**: fine up to ~200 ms, then a cliff; holding still while thinking rescues 600 ms **[Note (2026-11-22): in stop-and-think the cost also grows with object speed (lead, item 4).]** | [figures/delay.png](../figures/delay.png) |
| 4 | **At the board's 100 ms delay, the inference-time latency fixes from related work add nothing** (ACT ensembling, bidirectional decoding, prefix pinning; training-time RTC helps only at delays 6-8); the moving-object gains come from training data (self-imitation, finding 10), not from execution. Single-seed cells on an older base (C16) | [figures/baselines.png](../figures/baselines.png), [RELATED.md](RELATED.md) |
| 5 | **Byte-budget distillation + noise training**: a student at 9.6 ms/frame matches the 57 ms teacher on clean frames (3 seeds) and beats it under camera noise and blur (still bowls / 5 cm/s; at 10 cm/s every policy collapses under this stress test, see item 7: blur 1.5 px: 68 / 56 vs. 37 / 33, for the `si2` head; the shipped `si3v` head gets 63 / 52). The robustness comes from noise training, which the teacher never had (C15). A mild-blur variant reaches 88 / 69 under blur but costs ~4 points on fast clean objects; the real camera decides (Q1) | [figures/final.png](../figures/final.png) |
| 6 | **The whole policy runs on the Pi at ~45 ms per decision with 4 flow steps** (the setting all simulation results use; 2 steps run in ~35 ms but cost 6.5 points at 10 cm/s, g93). Pi-in-the-loop success matched simulation within 2-3 points on clean frames (n ≈ 45 per cell, so only large differences are ruled out) | [figures/pi_loop.png](../figures/pi_loop.png) |
| 7 | **The speed trade-off only bites for slow models:** SmolVLA at its real 30 s falls from 44% to 14% by 2.5 cm/s and 2% at 5 cm/s; our current recipe holds 83% at 2.5 cm/s and 75% at 10 cm/s on the release belt (55% on the standard belt). The SmolVLA side of this curve used its 50-step chunks (C17) | [figures/speed.png](../figures/speed.png) |
| 8 | **Energy:** the final student needs 0.31 J of Pi SoC energy per decision vs. 0.49 J for the deployed encoder and 0.74 J for the teacher (Hailo card not included) | [PART2_LEARNING.md](PART2_LEARNING.md#2f-energy-per-decision-on-the-pi-2026-11-15) |
| 9 | **At 10 cm/s the policy fails from missing skill, not latency:** with zero delay and replanning every step it scores 53-54% vs. 56% on the board (−2 to −3, ~410 episodes per arm), while motion costs 40 points even at zero delay. Oracle co-motion and grip checks don't close the gap. The lever is moving-object demonstrations **[Updated (2026-11-22): moving-object self-imitation did not close 10 cm/s either; see the lead, item 5.]** | [PART2_LEARNING.md](PART2_LEARNING.md) 2a, probes 3-9 |
| 10 | **A third self-imitation round, without the 10 cm/s episodes, adds +5 at 5 cm/s** (75.4 vs. 70.4 [+1.9, +8.2], 3 seeds, ~500 episodes per arm) with no loss elsewhere. Including the 10 cm/s successes instead costs 6 points at 10 cm/s: imitating episodes that only succeed 41% of the time teaches drop-prone grips | [PART2_LEARNING.md](PART2_LEARNING.md) 2a, probes 11-12; LIBERO-Object unchanged (Q16) |
| 11 | **Moving-object numbers are a lower bound.** The simulated belt keeps pushing the bowl after the gripper has closed on it (8.5 cm of travel before the 3 cm lift at 10 cm/s); releasing it at the close lifts 10 cm/s from 56% to 74% (+17.9 [+13.1, +22.7]) and 5 cm/s from 70% to 77%. Policy comparisons are unaffected: under the release belt ours beats zero-latency SmolVLA by +23 to +28 at every speed from 2.5 to 10 cm/s ([figures/belt_curve.png](../figures/belt_curve.png)) **[Superseded in part (2026-11-22): the TurboVLA comparison does change sign on the release belt (g117p); see the lead, item 3.]** | [PART2_LEARNING.md](PART2_LEARNING.md) 2a, probe 13 |
| 12 | **Recent compact baselines, run in our harness (same scenes and belt):** MINERVA (0.54M) ties us on still bowls but loses by 13-22 points on moving objects, even at zero latency. TurboVLA (216M; ~106M per decision) **ties us at equal latency** (100 ms), but **beats our policy without self-imitation** by 13-16 points on moving objects. Our edge over it is speed plus moving-belt training, not architecture. **At its fairly deployed Pi latency** (~0.4 s with vision on the Hailo, stop-and-think, its better mode) **TurboVLA loses by +4.5 / +15.2 / +17.7** (still / 5 cm/s / 10 cm/s, all intervals above 0, g92); our side is at ~45 ms. With the gentler latency estimate (delay 7, ~0.35 s) the margins are +2.5 / +7.9 / **+15.1**, and only 10 cm/s keeps its interval above 0 (g95). **On 4 fresh belt seeds the TurboVLA comparison does not replicate** (pre-registered C11 rule): 5 cm/s +2.4 [−5.8, +10.7], 10 cm/s +10.4 [−0.2, +21.0]. TurboVLA does ~12 points better at 5 cm/s there while ours is unchanged; re-runs reproduce exactly, so this is not a run artefact, but the mechanism is unexplained (C24). Post hoc, pooled over both seed sets (40 task × placement clusters, seeds nested): +8.9 [+1.0, +17.0] at 5 cm/s, +14.0 [+6.1, +21.5] at 10 cm/s; without the collision exclusion +9.0 / +9.2 (`analysis/c1_review.py`). **Speed alone does not win:** our policy *without* self-imitation vs. TurboVLA at delay 7 is −2.2 [−12.2, +8.2] / +4.1 [−10.3, +17.8]. What beats a fairly deployed compact VLA is speed **plus** moving-belt self-imitation, which TurboVLA never received (C23). **At the gentler latency estimate (delay 7, ~0.35 s) the comparison also fails to replicate on fresh seeds** (10 cm/s +15.1 → +2.7 [−5.0, +10.6]); pooled over 8 seeds ours is ahead by +7.5 [−0.5, +15.5] / +8.7 [+1.2, +15.5]. **So against a fairly deployed compact VLA our edge is a few points and not reliably above zero; the clear wins are against SmolVLA (+20-27), MINERVA (+11-19) and TurboVLA run CPU-only (+40 at 10 cm/s)**, and much of the MINERVA margin is our moving-belt training (without it ours ties MINERVA at 10 cm/s, C2 / C35) (g102). **Caveat (C28):** these TurboVLA runs used non-official normalisation stats; with the official ones TurboVLA gains +2 (still) and +4.5 to +6 (moving), so all margins above are upper bounds for ours until the re-run (g107) **[Superseded (2026-11-22): see the lead, items 2-3. The margins here used TurboVLA's non-official stats and the standard belt.]** | QUEUE Q30, CRITIQUE C1-C2 |
| 13 | **Scope: a fixed task set. LIBERO cannot show what large VLAs add, and the ones we tested don't show it either.** All five policies (ours included) were trained on the same 40 LIBERO tasks. Size does not predict success (MINERVA 0.54M ≈ ours ≈ TurboVLA > SmolVLA 450M on still bowls). Language test on still Spatial bowls (g97): reworded instructions drop **ours 92 → 37%** and **SmolVLA 74 → 9%**; TurboVLA holds 86% but also scores 73.5% with a *blank* instruction, i.e. it mostly reads the task from the scene. Mechanism for ours: the CLIP-RN50 text margins between tasks are tiny. **Fix for a closed task list:** a 33M sentence encoder (bge-small), run once per task, maps 40/40 rewordings (30 written blind) to the right task among the 10 deployed ones (38/40 against all 40 LIBERO instructions), which should return ours to its 90-92% at no control-loop cost (inferred from the identity control, since a correct snap feeds the policy the original text; not run closed-loop, and the encoder was picked on the same rewording set, C35). It cannot add new skills or reject unknown requests without a threshold. **Harder LIBERO suites (g99, 200 episodes each)** do not reward size either: LIBERO-Goal ours 96 = MINERVA 96 > TurboVLA 87.5 > SmolVLA 77; LIBERO-10 MINERVA 89 > ours 78.5 ≈ TurboVLA 76.5 > SmolVLA 44.5. MINERVA's LIBERO-10 lead (−11.3 [−19.0, −4.1] for us) is being checked for an execution confound (it replans every step at zero latency; g100) **[Updated (2026-11-22): snapping reaches 34/40 on a harder blind set (~79%, below its kill line); the MINERVA LIBERO-10 checks (S1, S1b) are done and both negative. See the lead, item 5.]** | QUEUE C21 entries; CRITIQUE C21 |

Hypothesis 1 holds only across the two ends: success falls with speed far faster for a 30 s model than for ours (finding 7), but among NPU encoders it was falsified: every one is fast enough, so the encoder should be chosen for robustness and bytes, not latency. Hypothesis 2 held in part: self-imitation helps (+15 at 5 cm/s on Spatial, +10 on Object), but training at the board's delay specifically did not matter.

![final recipe](../figures/final.png)

## Why speed matters: 30 s vs. 45 ms

![time per decision](../figures/time_per_decision.png)

An example. SmolVLA, a 450M-parameter policy, needs **30 s** to decide on the Pi. Our policy splits the work: the NPU encodes the camera images, then the CPU computes the actions. It needs **~45 ms**. In those 30 s, an object on a 5 cm/s belt has crossed its whole ±5 cm track several times, so SmolVLA acts on a stale picture.

## Example episode

![example episode](../figures/example_episode.png)

Same scene, same random belt. Our policy has lifted the bowl after 4.7 s. SmolVLA hasn't moved yet; its first action, 30 s in, is based on where the bowl was at t = 0.

## The test

LIBERO (simulated robot arm, 10 "pick up the bowl and place it…" tasks), with three changes:

| Change | What it does |
|---|---|
| **Time doesn't stop** | While the policy thinks, the world keeps running at 20 Hz. A delay of *d* steps equals *d* × 50 ms |
| **Moving belt** | The target object slides sideways at *v* cm/s within ±5 cm |
| **Strict lift** | The belt stops only once the object is lifted 3 cm, so a bump doesn't count |

The belt has two versions. `tri` goes back and forth on a 4-second cycle. `rand` reverses at random times, so a long delay can't luckily land back in phase.

## Early results (2026-11-08, superseded; kept for history; current numbers are in the claims table at the top)

![success vs latency](../cost_study/figures/7_latency_v5.png)

| 5 cm/s, strict lift | Ours, real Hailo-8L | SmolVLA |
|---|---:|---:|
| At its real Pi latency (60-74 ms vs. 30 s) | **49%** (n=100) | **4%** (n=50); 2% on the random belt |
| If inference were instant | 46% (PyTorch) | 40% (n=100) |
| Still object | **80-84%** | 70% |

- **On a moving object, our policy at real speed beats SmolVLA with instant inference.**
- **Compiling to 8 bits for the chip cost nothing measurable.**
- **Motion alone costs 20-30 points** for every policy, even with zero delay. Hypothesis 2 targets this.
- **First test of hypothesis 2 is positive at 5 cm/s.** One round of self-imitation (1 minute of fine-tuning) raises random-belt success from 52% to 67%; fine-tuning on all episodes reaches only 57%. 10 cm/s doesn't improve; weighting rare successes looked like it helped (48%), but a second training seed did not reproduce it. Details in [PART2_LEARNING.md](PART2_LEARNING.md).

Numbers are from `rt_gate/rt_eval.py` and use one or two scene seeds. 50 episodes is about ±13 points.

## Finding: on this chip, speed follows bytes, not compute

![chip latency vs size](../figures/chip_bytes.png)

The Hailo-8L can't hold a ResNet-50's weights, so it reloads them for every frame. As a result, time per frame tracks model size (r = 0.97), not compute (r = 0.65).

- **Halving the compute:** a 160-px input saves nothing (19.9 vs. 20.5 ms).
- **Dropping the last stage:** this halves the weights and cuts time 57% (8.9 ms).

**For hypothesis 1, "smaller" has to mean fewer weights, not lower resolution.**

**One-line rule from all 7 encoders we compiled and timed (batch 1):** time per frame ≈ **0.60 ms per MB of compiled model** − 1 ms (r = 0.998, from 4.8 to 57 ms). That is an effective weight-streaming rate of about 1.7 GB/s.

**Prediction checked:** before measuring, we predicted 55-60 ms per frame for `rn50x4` (2.8× the weights). It measured **57.2 ms**.

**Then which encoder wins?** Delays up to 200 ms barely matter, because the 8-step action plan covers them. All four encoders are fast enough. What differs is robustness to motion: the bigger model and the coarse 5×5 grid gain 10-13 points on moving objects. See [PART2_LEARNING.md](PART2_LEARNING.md#2b-encoder-sweep-hypothesis-1).

## Method: shrink the encoder by bytes, not by compute

![pareto](../figures/pareto.png)

Because the chip's speed follows bytes, we distilled the big `rn50x4` encoder (95 MB, 57 ms per frame) into a small student (21 MB, **9.9 ms**, predicted about 10 ms before measuring). The student outputs the big encoder's features, so the same policy runs unchanged. Result: 70% on moving objects (big encoder 72%, deployed encoder 64%) at **44.6 ms per decision, measured on the Pi**. That fits inside one 50 ms control step. Details in [PART2_LEARNING.md](PART2_LEARNING.md#2c-byte-budget-distillation-new-2026-11-13).

## Finding: delay hurts through the arm's own motion

![delay handling](../figures/delay.png)

Success holds up to a delay of about 200 ms, then falls off a cliff at every object speed. The cause is that the arm keeps moving while the next plan is computed, so the plan starts from a state it never saw. Holding still while thinking rescues a 600 ms delay: 76% still and 44% at 5 cm/s, against 6% and 2%. Every NPU encoder sits well before the cliff.

## How the work splits

![pipeline](../figures/pipeline.png)

| Part | Who | Compute | Guide |
|---|---|---|---|
| 1. Hardware: compile, measure, live loop | teammate | 3090 for one week + the Pi | [PART1_HARDWARE.md](PART1_HARDWARE.md) |
| 2. Learning: train at the board delay, simulate | me | GS11 (4 GPUs) | [PART2_LEARNING.md](PART2_LEARNING.md) |

Each encoder needs both parts before it becomes a point on the figure.

## Status (2026-11-16, partly historical; the claims table at the top is current)

| Item | State |
|---|---|
| Cost of LLMs, VLMs and policies on the Pi | done: [cost_study/REPORT.md](../cost_study/REPORT.md) |
| Hailo-8L latency follows bytes | done: r = 0.998 over the 7 CNN encoders compiled at batch 1 (r = 0.97 over all 12 timed encoders, including variants; a ViT-B misses by ~30%, C14); predicted ahead of measuring twice (57 ms, 10 ms) |
| Delay mechanism | done: the cliff comes from the arm's own motion; stopping to think rescues 600 ms ([figures/delay.png](../figures/delay.png)) |
| Baselines from related work | done: ACT ensembling, bidirectional decoding, training-time RTC, sync/async, SmolVLA, MobileNetV2, ResNet-18 ([RELATED.md](RELATED.md), [figures/baselines.png](../figures/baselines.png)) |
| Self-imitation | Spatial +15 at 5 cm/s (3 seeds); Object +10 (2 seeds, fixed belt); inference-time execution fixes add nothing at the board's delay (finding 4); its gain may be specific to the trained belt motion (C30: closed, transfers to an unseen axis) |
| **Recipe for the Pi** | **denoising distilled student (trained with camera noise up to 3%, 9.6 ms/frame, chip cosine 0.998) + three self-imitation rounds (`si3v`), 4 flow steps (~45 ms per decision on the Pi; 2 steps cost 6.5 points at 10 cm/s, C12). Matches `rn50x4` on clean frames, beats it under camera noise** |
| Test fix | the belt now also lets go once the closing gripper is within 2 cm (`--grel 0.02`); only Object results were affected |
| Whole policy on the Pi inside the simulation loop | done: 8,221 decisions, median 35.5 ms, success matches simulation ([figures/pi_loop.png](../figures/pi_loop.png)) |
| Camera blur fallback | tested twice, not adopted (g56, g57): a student trained with mild blur gains +13 to +20 under 1.5 px blur (intervals clear of zero) but costs about −4 on fast clean objects (rule: ≥ −3). The choice now depends on measuring the real camera (Part 1) ([PART2 2h](PART2_LEARNING.md)) |
| Live loop with a real camera | out of scope: the user chose simulation only (2026-11-21); the Pi timings are real, the camera is simulated |

## Files

| Path | Contents |
|---|---|
| [PI_ACCESS.md](PI_ACCESS.md) | Logging in to the Pi, its Python setups, using the NPU from GS11 |
| `rt_gate/` | Real-time simulator test, compile and Pi scripts, self-imitation |
| `enc_sweep/` | Encoder variants: feature extraction, ONNX export, head training |
| `vla_gate/` | Original policy training and closed-loop evaluation |
| [CANDIDATES.md](CANDIDATES.md) | How this topic was chosen, plus the other candidates |
