# Findings digest (newest first)

## 2026-12-18 17:50 KST
Goal status: no deliverable is met. Wanted: a board-measured gain on a harder benchmark over the policy in use; a board-measured win on moving targets against TurboVLA or pi0.5; one adopted new idea. Best board result so far: the policy in use solves 187 of 210 episodes against 172 for its predecessor. Derived designs tested against a baseline: 0. Missing most: board measurements on moving targets, and the cause of failures there.

- **Does a moving target hurt a slow policy more than our fast one?** Our on-board policy (about 40 ms per decision) was compared with TurboVLA (1.2 s pause per decision) on five simulated tasks whose bowl moves until it is touched. Moving success was 89 of 97 against 80 of 97. The extra loss of TurboVLA was 6.7 points with a 95% interval from -28 to +41.5, so the question stays open, and one task carries the whole gap. Measured on these five tasks only. Audited. [E-0038]
- **Does the speed advantage come from motion?** No evidence for it: our policy completes 3.2 times as many episodes per minute when the target is still and 2.7 times as many when it moves. Audited. [E-0038]
- **Did extra teacher labels on moving scenes help our policy?** 90 against 89 of 97, within noise. Audited as part of the same run. [E-0038]
- **Failed premise:** the simulated board delay may be too kind to our policy. Earlier board logs show a one-step delay in 55-74% of decisions with one client; the simulation used 93%. Found in a design review, not audited; the board run now being built measures it. [E-0040]
