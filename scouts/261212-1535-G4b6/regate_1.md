**K1 — REJECT as written, class moderate.** The revision fixes the original objection. Its primary test can now distinguish a systematic effect of emulated int8 numerics from rollout variation. A different problem remains: both proposed WIN conditions can hold even when the deployed board and floating-point simulator have identical success probabilities on every cell.

My earlier reason was “A can match floating point on every cell while B loses eight points on both platforms.” The revision answers it directly: “B enters only the secondary read.” It also answers “A and B can share the same error” by comparing A directly with floating point. With independent draws conditional on the same initial cell, subtracting the average of the two within-condition discordances does estimate the mean squared probability shift \(S\). Dropping the independently resampled delay arm resolves the G-0002 objection, and the revised KILL is scoped to the original 210 cells.

**The remaining counterexample changes the deployment decision.** Suppose each cell has success probability 0.93 under floating point, 0.73 under emulated A, and 0.93 under board A. Encoder outputs can match bit for bit while board execution offsets the numerical shift later in the rollout. Both registered effects equal \(0.20^2=0.04\), above the 0.03 WIN threshold. Yet the deployed board–fp shift is exactly zero. Independent board and fp runs would disagree on 13.02% of cells, or about 27 of 210, consistent with the observed 28. The two squared effects omit the signed cross term that distinguishes cancellation from reinforcement. The planned draws already support a direct estimate of \(S(\mathrm{board\ A},\mathrm{fp})\).

Two secondary decisions also need correction. A calibration change can double the magnitude of the shift on every affected cell and leave the normalized shift correlation at one. That would send the team toward weight or interface precision despite a material calibration effect. And if the independence diagnostic estimates \(\hat p\) from the same four binary draws, average all-pairs discordance is **identically** \(\tfrac43\,2\hat p(1-\hat p)\). That comparison cannot validate independence. The proposed board SE of 0.015 also implies an approximate 95% half-width of 0.029, too wide for the planned upper bound of 0.01 at a point estimate near zero.

The question retains moderate value. VLAQuantBench tested three disjoint calibration sets at fixed W4A4 on 200 simulated LIBERO-Spatial episodes per set. Table 16 reports 97.0% for all three action-head runs and 88.0–90.5% end to end. That result leaves open whether floating-point evaluation qualifies a deployed int8 encoder on the original Plus cells at Pi timing. C-0028 records the discrepancies, E-0025 asks whether a family ranking repeats, and E-0027’s audited hold concerns teacher overlap. None settles that qualification decision. [VLAQuantBench, Appendix C, Table 16](https://arxiv.org/html/2609.25376#A3)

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

```searches
searches:
- date: "2026-12-12"
  query: "robot policy evaluation cross platform fixed initial states repeated rollouts per scene success probabilities quantized emulator hardware LIBERO squared difference paired rollout variance"
  where: "Web and NeurIPS workshop index"
  found: ["NeurIPS2026-178329 (already mapped)"]
  conclusion: "The search recovered the within-scene variance comparator. It yielded no verified result for direct board–fp mean squared per-cell shift in this deployment."
refs: []
papers: []
```