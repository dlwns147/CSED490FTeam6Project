# Question
When the third-person camera is moved (LIBERO-Plus Camera family), does a small distilled two-camera policy with a frozen convolutional encoder fail because it reads the target's pixel with the nominal camera's geometry (a signed, computable localization bias), or because its features are destabilized without a consistent direction?

# Decision it serves
D1: which remedy for viewpoint change is worth designing for a 9.5M int8 encoder + 12M flow head on Pi 5 + Hailo-8L: a calibration-aware correction, or a training-side remedy (paired-view agreement, augmentation, camera dropout). Also whether the planned measurement is needed at all.

# Facts (files)
- experiments/E-0042/report.md and audit.md (audited): 15 Camera cells, success 30% with the moved view, 87% when the clean view is swapped in, all else equal. Descriptive. Only the third-person view moves; first closes hold an object in 12/30 against 24/30 episodes.
- experiments/E-0042/results/probes/p1.md (not audited): with the plain instruction the gap stays +50.0 points [23.3, 73.3].
- process/readings/E-0042-p1/reading.md: the proposed next step, comparing the paired change of the first committed approach command with the displacement geometry predicts, on stored traces, no new episodes.
- scouts/frontier-261218/pi_class.md "Goal P3": the methods already found.
- pi0.5 solved 8/15 of the same Camera cells, the head 5-6/15.
