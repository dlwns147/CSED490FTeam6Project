# Gate objections, round 1 (Codex value gate, quoted)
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

Feasibility fact: see the batch areas.md (board precision; Q-005 default).
