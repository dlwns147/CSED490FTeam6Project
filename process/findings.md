# Findings digest (newest first)

## 2026-12-19 18:42 KST
Goal status: no deliverable is met. (1) On a benchmark harder than clean LIBERO, our policy above the strongest other policy on the same Raspberry Pi: not confirmed; best evidence 187 against 166 of 210 episodes, on episodes used before. (2) The same on a target that keeps moving, with pi0.5 beside it: not run. Derived designs tested against a baseline: 0. Missing: a confirmed scoring rule and the final board run for (1); a repaired measuring chain, then simulation and board runs for (2).

**Our measured advantage is time, not better decisions.** In the recorded board runs our policy finishes a successful episode in 5.4 s at the median, the further-trained TurboVLA in 16.7 s; both use about the same number of actions. Within about 14 s of robot time, waiting included, ours had solved 187 of 210 and the rival 14. Without any delay for the rival, in simulation, an older version of ours was not ahead: 82.9% against 85.7% on 105 tasks, a difference inside the noise. (Re-scoring of used episodes; the 14 s limit was looked at after the fact, so it counts only on new episodes.)

**The final comparison for the first goal is being rewritten around that.** Success within 14 s first, success within 280 actions second, 210 new perturbed scenes, about 23 board hours. The user approved the hours; the 14 s rule is waiting for their answer. A 70-scene version was dropped: it would show a true 10-point lead only 40% of the time. (Calculation from recorded runs, E-0059 p6.)

**"New scenes" means new perturbations, mostly on known layouts.** None of the 210 scenes was used to train either policy, but only 21 have an object layout no earlier run has touched. (E-0059 p7.)

**Leaving out pictures nobody reads is not a free speed-up.** It cut board time by more than half, but also changed when our decisions arrive and one rival outcome. The final run draws every picture. (E-0059 p5.)

**Official pi0.5 does not repeat itself.** Five fresh starts on one graphics card gave different actions for all 20 identical inputs, up to 0.004. One attempt to pin it is running. (E-0058 p5.)

**Our scorer for moving targets had a fault.** It accepted a bowl hanging from another object while touching the plate. Earlier scores on that task (53, 51, 45 and 59 of 60) may contain such cases and are being re-scored; do not rely on them until then. (E-0058 p5.)

**Correction.** The last digest did not say that our policy's random numbers on the Pi depended on how many requests came before. Each episode now has its own fixed numbers; earlier single-episode outcomes cannot be repeated exactly.

## 2026-12-19 12:42 KST
Goal status: no deliverable is met. (1) On a benchmark harder than clean LIBERO, our policy above the strongest other policy that runs on the same Raspberry Pi: not confirmed; best evidence 187 against 166 of 210 episodes, on episodes used before. (2) The same on a target that keeps moving, with pi0.5 beside it: not run. Derived designs tested against a baseline: 0. Missing: the confirming board run for both; the first one's design is drafted.

**The strongest rival is the real one.** The stored TurboVLA further trained on pi0.5-labelled episodes matches its recorded fingerprint and gives all 24 stored outputs exactly. It learned from the same episode collection as our policy, so the comparison is between systems, not between amounts of data. (Check, not audited, E-0059 p3.)

**Why the released TurboVLA looked weak in our simulator.** In the software it was released with it solves 197 of 200 clean episodes (its paper: 99.2%), in our newer simulator 176. The gap is one task: a bowl standing on a small dish settles 3.5 cm off. Moving only that bowl back took it from 0 to 9 of 10 successes; putting it off its place in the original software cut 10 to 4 of 10. The position explains most of the loss, not all. (Small samples, E-0058 p2, p3.)

**That flaw does not create our lead over the further-trained rival.** With the bowl put right on the 18 such episodes, both policies gained four; the lead on the 210 used episodes is +19 wins with or without the repair (21 in the original board record). The same test showed how noisy single episodes are: rewriting an unchanged position altered 6 of 36 outcomes. (Simulation on used episodes, E-0059 p4.)

**No single simulator version satisfies both needs of the moving-target comparison.** The older versions seat the bowl right but fail scripted checks of a moving plate (93 and 88 of 100 pass); the newer passes all. The comparison stays on the newer one and leaves out the misplaced scenes. (E-0058 p3.)

**No sign yet of a lead in success on moving targets.** On ten used episodes ours solved 7, the released TurboVLA 7, the further-trained one 8, pi0.5 9 and 10 in two starts. Ten episodes rank nobody. Official pi0.5 gives slightly different actions each time its server starts, enough to change one outcome. (E-0058 p4.)

**The chip is faithful.** On 20 stored observations the Raspberry Pi's accelerator changes our policy's actions by at most 0.014 where actions are about 1.2 in size. (Check still being written up, E-0059 p5.)

**Correction.** This morning's digest gave the simulator's bowl as about 4 cm off; measured over all starts it is 3.5 cm.

## 2026-12-19 07:42 KST
Goal status: no deliverable is met. The user restated the goals today: both comparisons are to be made where our policy can do better than the other baselines; the search for a novel idea was dropped. (1) On a benchmark harder than clean LIBERO, our policy above the strongest other policy that runs on the same Raspberry Pi: not confirmed. (2) The same on a target that keeps moving, with pi0.5 beside it: not run. Derived designs tested against a baseline: 0. Missing: a confirming board run on units not used before, for both goals; a rival that is run faithfully.

**On old records our policy is ahead of the strongest rival on the same board.** Two separate board runs used the same 210 perturbed LIBERO-Spatial episodes (changed camera, light, background, noise, objects, wording, starting arm pose). Ours solved 187, a TurboVLA further trained on pi0.5's demonstrations 166: +10.0 points, uncertainty +3.8 to +15.3 when tasks are resampled and +0.9 to +20.2 when kinds of perturbation are. The lead sits in changed cameras and sensor noise; with changed backgrounds the rival is slightly ahead (26 to 24 of 30). Our policy was developed on these episodes, so this picks the setting and proves nothing yet. If the true lead is as large, 210 new episodes would show it 76 times in 100, 140 episodes 63 times. (Unaudited reading of two earlier runs, E-0059 p2.)

**A better version of our own policy cannot be shown on that benchmark.** With 210 episodes a gain must reach about 8 points to be visible, and only 11 are left to gain. This closed the plan to retrain our policy there. (Simulated sensitivity, depends on its model, E-0059 p1.)

**Our simulator treated the released TurboVLA unfairly on one task.** In our simulator the released model solved 176 of 200 clean episodes and only 2 of 20 on the task where the bowl stands on a small dish; the bowl starts about 4 cm off there. In the software versions it was released with, the run still going has solved 122 of the first 124 and all 14 of that task. Earlier comparisons that include this task count against TurboVLA for a reason outside the policy; the moving-target comparison now leaves it out. That the bowl's position is the cause is likely, not proven. (Run unfinished, E-0058 p1, p2.)

**The moving-target lead over the strongest rival is thin.** On the four tasks kept, earlier simulation gave ours 53 of 60, the released TurboVLA 45, the further-trained one 51, pi0.5 59. The tasks were chosen because ours did well there, so the lead may shrink. (Selection from audited older data, E-0043.)

**Correction.** Two checks said the rival's checkpoint and our training data were lost. Both are on an older server, and the checkpoint matches its recorded fingerprint.

## 2026-12-19 02:45 KST
Goal status: no deliverable is met. Wanted: a board-measured gain on a harder benchmark over the policy in use (best 66 of 105; pi0.5 85 of 105 in simulation); a board-measured win on moving targets against TurboVLA or pi0.5; one adopted new idea. Derived designs tested against a baseline: 0. Missing most: whether the new camera-trained policy head helps over the whole benchmark, and why our policy loses the object after releasing it on a moving target.

**A target that never stops: no advantage over TurboVLA shown.** In simulation, with decision times measured on the Raspberry Pi, our policy and the released TurboVLA had to put a bowl on a plate that keeps moving back and forth. Ours solved 113 of 150 episodes, TurboVLA 112. Ours finished 1.37 times as many per minute, with an uncertainty of 0.81 to 2.47, so neither is shown to be better. With the plate at rest both solved all 50 and ours was 2.4 times as fast (1.9 to 3.1). pi0.5 on a GPU solved 132 of 150, clearly more than ours. By the rule fixed in advance there is no board run. Registered, audited, one run. In our setup TurboVLA is weaker than in its paper (88 against 99.2% on the standard task). [E-0043]

**Our failures come after the release.** Our policy lifted the bowl in all 150 moving episodes; 36 of its 37 failures were bowls put on the plate that did not stay three seconds. Descriptive; the cause is being analysed from the logged episodes. [E-0043]

**Training on two views of the same scene helps when the camera has moved.** With the encoder unchanged, the policy head trained on paired views solved 39 of 60 episodes from a moved camera, against 20 for the head in use (+27 points, uncertainty +8 to +47). An extra term that asks for equal outputs in both views added nothing that can be told from noise. The three tasks without training data did not improve, and solved 8 instead of 12 of 16 from the normal camera. A known method; one training run, development scenes, not audited. [E-0042 p4]

**That gain is not lost on the real chip.** With features computed by the Hailo-8L in 8-bit precision, the new head's advantage in command error is the same as in floating point (ratio 1.00, uncertainty 0.97 to 1.06). Success on the board was not measured. [E-0042 p5]

**Literature.** Two independent searches found no policy running on a Pi-class board with a success rate under visual perturbations, and no comparison with pi0.5 and TurboVLA on a target that keeps moving at timing measured on the device. [G-9]

## 2026-12-18 22:45 KST
Goal status: no deliverable is met. Wanted: a board-measured gain on a harder benchmark over the policy in use; a board-measured win on moving targets against TurboVLA or pi0.5; one adopted new idea. Derived designs tested against a baseline: 0. Missing most: the comparison with TurboVLA on a target that never stops (its simulation stage is in review), and the cause of failures when the camera moves.

- **Is the stop-and-think pause what makes policies miss a moving object?** No. Removing the 1.2 s pause did not restore first grasps: our policy -13.3 points [-24.0, -2.7], TurboVLA -6.0 [-16.0, +3.3]. Simulation, five tasks whose target moves until it is touched. Audited. [E-0039]
- **Can simulation stand in for the board for our policy?** For success, yes within 10 points: board minus simulation -1.0 [-5.2, +3.1] on the same five tasks. Episodes per minute stayed unresolved. Audited. [E-0040]
- **Why does the policy lose on changed scenes of the ten-task benchmark?** Swapping in the clean picture did not explain failures from background or sensor changes. When the camera moves, success went from 30 to 87% with the clean picture; this is descriptive, on 15 scenes. Audited. [E-0042]
- **Does the benchmark's odd instruction text cost success?** Not shown: plain text minus tagged text -5.6 points [-18.9, +6.7], so harm from the plain text is not excluded either. The camera loss stays at +50.0 points [+23.3, +73.3]. Not audited, scenes seen before. [E-0042 probe]
- **Do runs repeat across machines?** The cluster gave the same length as the server in 6 of 6 comparable episodes of one experiment. In another, outcomes agreed in 6 of 6, but our policy's motion differed slightly. pi0.5 is less repeatable: 4 of 8 episodes identical, one outcome changed. Checks, not audited. [E-0042, E-0043]
- **Was the earlier training on moving scenes useful?** Unresolved: +7.0 points [-2, +16] on 200 episodes whose target stops after release. Audited. [E-0035]

## 2026-12-18 17:50 KST
Goal status: no deliverable is met. Wanted: a board-measured gain on a harder benchmark over the policy in use; a board-measured win on moving targets against TurboVLA or pi0.5; one adopted new idea. Best board result so far: the policy in use solves 187 of 210 episodes against 172 for its predecessor. Derived designs tested against a baseline: 0. Missing most: board measurements on moving targets, and the cause of failures there.

- **Does a moving target hurt a slow policy more than our fast one?** Our on-board policy (about 40 ms per decision) was compared with TurboVLA (1.2 s pause per decision) on five simulated tasks whose bowl moves until it is touched. Moving success was 89 of 97 against 80 of 97. The extra loss of TurboVLA was 6.7 points with a 95% interval from -28 to +41.5, so the question stays open, and one task carries the whole gap. Measured on these five tasks only. Audited. [E-0038]
- **Does the speed advantage come from motion?** No evidence for it: our policy completes 3.2 times as many episodes per minute when the target is still and 2.7 times as many when it moves. Audited. [E-0038]
- **Did extra teacher labels on moving scenes help our policy?** 90 against 89 of 97, within noise. Audited as part of the same run. [E-0038]
- **Failed premise:** the simulated board delay may be too kind to our policy. Earlier board logs show a one-step delay in 55-74% of decisions with one client; the simulation used 93%. Found in a design review, not audited; the board run now being built measures it. [E-0040]
