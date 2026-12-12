**K1 — REJECT as submitted. Class: moderate.** The field decision is whether a simulator can qualify a particular compiled controller on LIBERO-Plus Spatial, or whether qualification requires testing that artifact on the Pi. K1’s calibration swap can detect a difference between two artifacts while giving the wrong explanation for the original 28 board–sim disagreements.

A concrete rival satisfies the full WIN rule. Suppose the deployed artifact A has the same success probability as the floating-point simulator on every cell, and rollout variation produces all 28 original flips. Now suppose calibration draw B lowers aggregate success by eight points, with the same loss in the emulator and on the board. The aggregate arm wins, and board A/B disagreement can exceed board-A/emulator-A disagreement. That result establishes sensitivity to draw B even though calibration explains **none** of the original flips. A loss has the converse problem. A and B can agree closely while both introduce the same systematic error relative to floating point.

The published comparison is closer than the proposal reports. VLAQuantBench already varied calibration-state identity at fixed precision and measured closed-loop Spatial success. Across three disjoint calibration sets and 200 evaluation episodes per set, π₀.₅ scored 97.0% with action-head quantization for every set, and 90.5%, 88.0%, and 90.5% with end-to-end quantization. Those aggregate results leave room for reproducible cell swaps. The experiment used W4A4 simulation, while K1 concerns an int8 image encoder running on Hailo-8L. [VLAQuantBench, Appendix C, Table 16](https://arxiv.org/html/2609.25376#A3) · [Released per-episode records and calibration protocol](https://github.com/jiuyixu25/VLAQuantBench)

The decisive repair is to estimate the **deployed-A versus floating-point difference on the original cells**, with timing held fixed and rollout randomness coupled identically across comparisons. With independent draws conditional on each cell, cross-condition discordance minus the *average* of both within-condition discordances estimates the mean squared difference in cell success probabilities. K1 subtracts only A’s rerun rate, so differences in within-condition variability also enter its estimate. The 210 board cells are eligible for the original question. At the proposal’s own estimated board precision of about ±5 points, a board sign check cannot establish its ±3-point retirement criterion. The reported 1/6 teacher smoke result supplies no measured rerun floor for the deployed student.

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

```searches
searches:
- date: "2026-12-12"
  query: "VLA calibration dataset composition rollout success paired perturbations Hailo LIBERO artifact quantization December 2026"
  where: "Web, arXiv Appendix C, authors' GitHub release"
  found: ["arXiv:2609.25376", "github:jiuyixu25/VLAQuantBench"]
  conclusion: "Table 16 directly varies calibration-set identity. The release identifies the per-episode records for the three disjoint sets."
refs:
- {id: "arXiv:2609.25376", title: "VLAQuantBench: Closed-Loop Evaluation of Post-Training Quantization for Vision-Language-Action Models", url: "https://arxiv.org/html/2609.25376", verified: true, checked_at: "2026-12-12"}
- {id: "github:jiuyixu25/VLAQuantBench", title: "VLAQuantBench evaluation and results release", url: "https://github.com/jiuyixu25/VLAQuantBench", verified: true, checked_at: "2026-12-12"}
papers:
- id: "arXiv:2609.25376"
  result: "Appendix C Table 16. Three disjoint two-episode calibration sets yield 97.0% each for π₀.₅ action-head W4A4 and 90.5%, 88.0%, 90.5% end-to-end."
  assumption: "Fixed quantization scope and recipe within each row; 200 LIBERO-Spatial evaluation episodes per calibration set."
  endpoint: "Closed-loop simulated task success."
  open: "Excess per-cell disagreement over within-artifact repeats on perturbed Spatial tasks with a board-executed int8 encoder."
```