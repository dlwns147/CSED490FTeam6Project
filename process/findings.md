# Findings digest (newest first)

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
