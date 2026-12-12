# Every gate objection so far on K1, quoted
## Round 1
```gate
gate:
- id: K1
  verdict: REJECT
  class: moderate
  pattern: association-as-mechanism
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused logged queries 'same policy simulation vs embedded hardware int8 NPU closed-loop success discrepancy timing jitter quantization 2026', 'post-training quantization calibration set vision-language-action closed-loop success sensitivity NPU deployment 2026', and 'VLA policy evaluation nondeterminism rollout outcome flips numerical precision quantization per-episode disagreement'. Live follow-up searched calibration dataset composition, paired perturbations and Hailo/LIBERO artifact identity, then checked VLAQuantBench's disjoint-set controls and release and sought Kang's primary methods."
  nearest: "VLAQuantBench, arXiv:2609.25376, Appendix C Table 16 and results/libero/libero_spatial/pi05/calib_set*. Hardware analogue: NeurIPS2026-WS-170031, Kang, as recorded in the local literature map. Internal: C-0028 open, Goal C row 1. E-0025 is preregistered to repeat the Robot-init versus Language family ranking. E-0027 is on audited hold for teacher overlap on student failures."
  shown: "Table 16 already measures calibration-draw sensitivity of aggregate VLA success at fixed W4A4 precision. The local Kang record reports 96.6% versus 21.4% on 1,024 paired FetchReach starts at a fixed Hailo-8 execution path. C-0028 records 28/210 disagreements at a −1.0-point aggregate gap. None of those comparisons identifies a calibration contribution to the original BCall flips. G-0002 retired deadline prediction pending held-out AUC above 0.6; its lag-one correlation of −0.01 does not establish independent delays."
  open: "novelty unresolved: read Kang's primary calibration-selection and within-artifact repeat protocol to verify the hardware overlap. The outstanding BCall prediction is that deployed A changes success probabilities on the original Spatial cells relative to floating point at matched timing, beyond within-condition rollout variation."
  reason: "A can match floating point on every cell while B loses eight points on both platforms. Both WIN conditions can then hold with every original A-versus-sim flip due to ordinary variation. Conversely, A and B can share the same error. More emulator precision cannot distinguish these cases. C-0028 and E-0025 have never tested the calibration intervention, so MERGE is unwarranted."
  contribution: "A board-confirmed systematic difference would require artifact-specific qualification for this controller and suite; a sufficiently tight bound at deployment timing would retire that requirement for the tested artifact, cells and tolerance."
  repair: "Make deployed A versus floating point the primary contrast on the original cells, with comparable within-condition discordance on both sides and matched timing. Use B to test which part of that identified difference changes with calibration. Scope a loss to the deployment and tolerance the board data can resolve."
```
## Re-gate 1 (after your repair 1)
```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "association-as-mechanism"
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused the prior gate's searches on embedded int8 board–sim discrepancies, calibration-set sensitivity, and per-episode rollout nondeterminism, including its Table 16 and release inspection. Revision-only search: 'robot policy evaluation cross platform fixed initial states repeated rollouts per scene success probabilities quantized emulator hardware LIBERO squared difference paired rollout variance'."
  nearest: "arXiv:2609.25376, Appendix C Table 16 and results/libero/libero_spatial/pi05/calib_set*. NeurIPS2026-178329 covers within-scene rollout variance. NeurIPS2026-WS-170031 is the Hailo calibration analogue in the local map. C-0028 open, E-0025 preregistered, E-0027 audited hold."
  shown: "Published work measures aggregate calibration-draw sensitivity in W4A4 simulation and within-scene rollout variation. The local Kang record reports 96.6% versus 21.4% on 1,024 paired FetchReach starts. C-0028 records 28/210 board–sim disagreements at a −1.0-point aggregate gap. The revised symmetric discordance contrast identifies each pairwise squared shift under independent conditional draws."
  open: "Does board A change per-cell success probabilities relative to fp on the 210 original cells at deployment timing, and do numerics and board execution reinforce or offset each other? For the secondary calibration mechanism, novelty unresolved: Kang's primary calibration-selection and within-artifact repeat protocol was not verified."
  reason: "With per-cell probabilities fp 0.93, emu-A 0.73, and board-A 0.93, both registered squared shifts are 0.04 while the deployment shift is zero. Both WIN rules can fire and the original discordance can still arise entirely from rollout variation. This is an estimand error that can be settled by derivation, so PARK for emulator throughput would leave the deciding objection intact."
  contribution: "A material direct board–fp shift would require artifact-specific deployment qualification; a sufficiently tight direct upper bound would justify using fp success probabilities for this artifact, these cells, and the stated RMS tolerance."
  repair: "Gate deployment qualification on direct S(board-A,fp) using the planned draws. Report the signed interaction alongside the two component shifts. Base calibration follow-up on the magnitude of the controlled A/B change, keep timing attribution conditional on an isolated timing contrast, and tie any retirement claim to an attainable direct board bound."
```

Board precision fact (areas.md): <7 pp intervals are unreachable in 12 board-h for near-equal contrasts; board Spatial cells ~79-111 s/episode. This is the last repair allowed.
