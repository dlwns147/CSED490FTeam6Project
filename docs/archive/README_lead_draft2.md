<!-- DRAFT 2026-11-23 (not published). New lead item 7 + amendments to items 2 and 6. Independent pre-publication review (LOOP 4e) done
     2026-11-23 ~21:50 UTC (20 issues: 2 blockers, 11 major, 7 minor); this version applies all of them. g164 filled 23:38 UTC. Post-review changes: claim A scoped and withdrawn as a rule (g165), speed scope (g166), g164.
     Conventions: every number cites its batch; release belt, no exclusion, 10 cm/s random belt unless stated.
     Exceptions: g140 / g153 probes and the aliasing probe are offline or on still scenes; Q-Pi1 uses 20 of the 40 clusters.
     More than 15 rule tests reuse the same demo-only control arm (g132), with no multiplicity correction. -->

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
     - 20 clusters × 5 episodes per arm (half the clusters of the simulation runs); the board runs dagger2, the simulated interval results are dagger3.
     - Demo head: 52.0 on the board vs. 53.0 in simulation on the same clusters.
     - Decision time: median **47.5 ms** (p99 61 ms) at 4 flow steps. The pre-registered timing rule (within ±5 ms of 35 ms at 2 flow steps) is literally not met; the difference is the 2 extra flow steps.
     - Object (Q-Pi2, g167): demo head 63.0 (sim 60.0), dagger2 **83.0, +20.0 [+9.0, +32.0]** (rule: point ≥ +10 and CI > 0, met), 46.1 ms per decision.
     - Spatial, dagger2, 8 actions per plan: 58.0, +6.0 [−4.0, +16.0]. This passes its point-estimate rule (≥ +5), but n = 100 cannot resolve the effect.
     - dagger2, 5 actions per plan: **65.0, +13.0 [+5.0, +21.0]** over the demo head (Spatial); 5 vs. 8 actions on the board alone: +7.0 [−1.0, +16.0], and the same head in simulation shows +0.0 (g168), so the +13.0 is not attributable to the 5-action interval. This arm had no numeric rule, so it is a measured result; on Object, 5 actions per plan hurt in simulation (g165), so it is Spatial-specific.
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

Amend item 2 (add one bullet):
   - **π0.5 loses about 6 points with a 0.1 s delay, cause unclear.**
     - −6.0 [−12.0, −0.5] when it acts during inference (g135). That arm also changes execution mode, and the 1.2 s pause costs it about the same 6 points.
     - Not explained by the belt (T1, g130).
     - Not explained by tracking gain, tested on our heads (g142), or by plan consistency (g155).

Amend item 6 (self-imitation):
   - SI does **not** make our head latency-robust; the base is already insensitive (DiD +5.5 [−1.0, +11.5], g138).
   - SI does not raise tracking gain (0.092 vs. 0.100, g140).
