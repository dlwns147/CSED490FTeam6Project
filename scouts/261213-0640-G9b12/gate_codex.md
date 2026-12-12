**K1 — REJECT.** Recalibration could improve deployment, but the proposed comparison cannot establish that photometric clipping caused the loss or that family-diverse calibration is the remedy worth adopting.

**K2 — PARK.** Independent repeat covariance addresses a genuine gap in T-3. The remaining feasibility question is whether the controlled reference and confirmation can deliver decision-grade precision within the board budget.

### K1 — Calibration-dependent robustness

The strongest competing result is [Quantizing in the Loop, Fig. 2 and calibration ablation](https://arxiv.org/html/2611.30178v1). Without fine-tuning, representative on-policy calibration improved GR00T LIBERO-Plus success from 55.9% to 57.5%. Single-pose calibration instead produced 55.3%. The paper also finds that policy visitation contributes more distribution shift than visual perturbations. This establishes a concrete competing recipe, albeit on a different architecture and precision.

The proposed WIN can therefore occur when ordinary representative calibration fixes a general visitation mismatch. Photometric families can show larger initial errors simply because their states are harder. The combined intervention subsequently improves their success without establishing any benefit from photometric diversity or clipping correction specifically.

The proposed feasibility ceiling is also invalid. Even with a faithful float reference, board-minus-float measures the net effect of the existing artifact. It does not bound the gain of a different artifact unless float success is an established upper bound. For example, 85% current, 86% float and 91% recalibrated success would trigger the proposed early KILL despite a six-point improvement.

The actual family-level incumbent results and calibration manifest are missing in packet. E-0029 leaves 23 total failures, including nine Robot-init and one Language failure. The remaining 13 failures across five families allow at most 13/90 = 14.4 points of empirical improvement on the proposed three-family subset. Whether even five points are available there remains unknown.

The proposed 180 pairs yield approximately ±5.6 points under the stated independent-pair projection. That projection cannot establish task-clustered precision. E-0031's measured 10.9 seconds per episode projects 1.82 hours for 600 episodes, plus replay, so the board cap alone is insufficient grounds for rejection.

### K2 — Persistent scene-specific deployment effects

The strongest case against novelty is [LoopQ, §§3.2 and 6, Fig. 4](https://arxiv.org/html/2611.05093v1). Its paired LIBERO-Plus evaluation already demonstrates that aggregate clean performance can conceal perturbation-specific quantization losses. Its generic eight-bit results also weaken the prior for a large effect. [Seeing to Drive, §III](https://arxiv.org/html/2611.32718v1) provides stronger device-specific evidence of numerical fidelity through 500-frame chip replay.

Neither result estimates persistent variation in closed-loop success probabilities across scenes after subtracting repeat variation. C-0028 remains open. E-0025 measured within-board reversals on two families, while E-0027 tested teacher overlap. Neither isolated the encoder backend.

The independent-repeat estimator is appropriate. If \(\delta_i=p_{\mathrm{HEF},i}-p_{\mathrm{ref},i}\), conditional independence gives

\[
\operatorname{Cov}(D_{i1},D_{i2})=\operatorname{Var}(\delta_i).
\]

Thus arbitrary scene difficulty and a constant backend effect give zero population covariance. A positive result would establish a reason to qualify failure examples against the deployed encoder, although it would not prove that corrective training improves performance.

The budget needs correction. With 120 development executions, 840 primary executions and 420 additional calibrated-backend executions sharing the original reference draws, the minimum is **1,380 executions**, or **31.3 seconds each** before replay and compilation overhead. A separately rerun full confirmation requires 1,800 executions, or 24 seconds each. E-0031 establishes fast-chain throughput for the deployed backend only.

The candidate's projected independent-cell half-width of 0.018 under the homogeneous null is reasonable. The existing records cannot establish the task-clustered variance of the repeat product. The cheapest informative measurement is the proposed 30-cell development slice, incorporating the initial timing check and representative calibration path. It must establish both usable controlled-reference throughput and attainable clustered precision. No separate timing-only screen can settle feasibility.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-12 'same policy simulation vs embedded hardware int8 NPU closed-loop success discrepancy timing jitter quantization 2026' and 2026-12-13 'Same Policy, Different Artifacts Hailo calibration policy success', 'int8 post-training quantization calibration data distribution shift corruption robustness lighting activation clipping 2026', 'quantization calibration states closed-loop policy compounding error on-policy calibration data robot int8 2026'. Live 2026-12-13 'Paired Task Audits Hailo FetchReach calibration artifact github OpenReview prefix 64 policy', 'FetchReach Hailo-8 calibration 1024 neural control quant-control-bench github happynood', 'Hailo closed loop calibration state selection control policy distribution shift after:2026-12-11'. Checked internal calibration, INT8, HEF, board-sim and repeat records."
  nearest: "arXiv:2611.30178 Fig. 2, §§3–4 calibration Hessian ablation; arXiv:2508.19600v2 Tables I–II; arXiv:2611.32718v1 §III On the chip; NeurIPS2026-WS-170031 packet record, primary method inaccessible. C-0028 open, C-0044 hypothesized, E-0025 audited HOLD, E-0029 audited PROMOTE, E-0031 done. G-0007 failed Jacobian intervention and G-0004 failed feature-exchange qualification concern different contrasts."
  shown: "Representative on-policy Hessian calibration without fine-tuning changes ultra-low-bit GR00T Plus success from 55.9 to 57.5, versus 55.3 with a single start pose. Mixed degradation calibration is unreliable for INT8 YOLO. Hailo-8L CNN depth replay has median Pearson 0.99995 on 500 frames. Internally the incumbent has 187/210 successes, while C-0028 concerns the earlier BCall comparison. No eligible family-level incumbent rows or current calibration manifest are in the packet."
  open: "novelty unresolved: read NeurIPS2026-WS-170031 methods and compiler calibration-state selection details. Whether family-diverse calibration beats ordinary representative policy-visited calibration on the same Hailo-8L CNN at matched cost remains open."
  reason: "Ordinary visitation mismatch can satisfy both localized replay error and a >=5 pp recalibration gain. The combined intervention cannot distinguish that account from photometric clipping. The proposed float-gap ceiling additionally assumes without evidence that float upper-bounds recalibrated success. A current/float/recalibrated triple of 85/86/91 percent defeats that KILL rule. The 600-episode contest projects 1.82 board-hours at E-0031 throughput. The projected 5.6 pp independent half-width does not establish clustered precision. Rejection rests on the rival and invalid attribution, not precision."
  contribution: "A demonstrated advantage over representative on-policy calibration would justify explicitly covering photometric shifts during compilation of Pi visuomotor encoders. A valid loss would retire that extra coverage requirement for this checkpoint and panel."
  repair: "Establish the incumbent artifact's actual calibration provenance and family headroom. Compare family-diverse student-visited calibration directly with representative student-visited calibration at equal effective rows, compiler settings and measured deployment cost. Remove the float-gap ceiling, and restrict a negative conclusion to the tested recipe unless direct clipping evidence distinguishes the proposed mechanism."
  accept_if: ""

- id: "K2"
  verdict: PARK
  class: strong
  pattern: ""
  parent: ""
  missing: "Can the existing controlled-clock Pi reference support a decision-grade independent-repeat covariance comparison within 12 board-hours? Use the proposed 30-cell development slice, incorporating the ten-pair timing check, verified independent noise, reference equivalence and calibration-path timing. Measure paired repeat products by task and project the clustered interval for 210 confirmation cells. Require a projected interval capable of excluding 0.04 under the null or clearing it under a specified meaningful alternative, with all arms charged. Proceed if feasible; otherwise retire this board-only comparison at the present cap. At least 1,380 executions sharing reference draws require <=31.3 s/execution before additional overhead, or <=24 s for 1,800 executions with a separate full confirmation. E-0031 measured 10.9 s for deployed episodes only. Float throughput and clustered product variance are missing in packet."
  searched: "Reused 2026-12-12 'VLA policy evaluation nondeterminism rollout outcome flips numerical precision quantization per-episode disagreement' and 2026-12-13 'Hailo-8L compiler emulator versus chip replay, reference-gated VLA closed-loop parity, LoopQ paired robustness', 'robot policies quantization perturbation per-instance paired seed variance repeatability LIBERO noise flip VLA success reproduction', 'robot policy quantization control calibration closed loop temporal error systematic perturbation persistent bias versus iid VLA LIBERO action quantization December 2026'. Live 2026-12-13 'LoopQ LIBERO paired wins losses task seed quantization scene disagreement variance 2026 github', 'LIBERO quantization success flips rollout seed repeat disagreement instance-level backend VLA paired after:2026-11-01'. Checked internal repeat, discordance, HEF, encoder replay and board-sim records."
  nearest: "arXiv:2611.05093v1 §§3.2, 6, Fig. 4 and Tables 11, 13; arXiv:2611.32718v1 §III On the chip; arXiv:2611.30178v1 Fig. 2 and calibration ablation. T-3 proposed, C-0028 open, E-0013 matched-frame reset response, E-0025 audited HOLD, E-0027 audited HOLD, E-0029 audited PROMOTE, E-0031 done."
  shown: "LoopQ finds generic eight-bit weights robust across four VLAs under paired perturbations and larger losses for several lower-bit methods. Its paired outcome comparison does not estimate persistent scene-level backend effects. Actual Hailo-8L depth CNN replay is numerically faithful despite emulator disagreement. E-0025 establishes within-board reversal rates of 3–10% and 10–17% on two families. C-0028's 28/210 disagreements and approximately minus-one-point aggregate concern BCall. No internal result estimates repeat covariance under isolated backend replacement on t2_ours_para_t."
  open: "Does the variance of controlled HEF-minus-float scene success probabilities exceed 0.04 on fresh incumbent Spatial cells, and does it persist after representative calibration?"
  reason: "Independent within-scene repeats identify Var(delta_i) through centered cross-products. Arbitrary scene difficulty and a constant backend effect cannot satisfy the population WIN under conditional independence. This adds a causal contrast and estimand absent from C-0028 and E-0025. A projected independent-cell null half-width of 0.018 could exclude 0.04, while the 0.08 alternative projects approximately 0.037. Neither establishes precision across ten task clusters. The original 51.4-second allowance omits development and calibration confirmation."
  contribution: "Persistent deployment-induced redistribution despite aggregate parity would change which backend qualifies scenes for corrective data collection. An upper bound below 0.04 would retire large persistent encoder-specific redistribution as the rationale for hardware-specific failure mining on this checkpoint and panel."
  repair: "Resolve the controlled-reference feasibility measurement and include the calibrated confirmation in the budget. Preserve the independent-repeat estimand and limit the training conclusion to qualification of failure examples."
  accept_if: ""
```

```searches
searches:
- query: "Paired Task Audits Hailo FetchReach calibration artifact github OpenReview prefix 64 policy; Same Policy Different Artifacts Hailo PDF"
  where: "NeurIPS, OpenReview, GitHub, web"
  found: []
  conclusion: "The packet's NeurIPS2026-WS-170031 primary method was inaccessible during this review. Its compiler-prefix and calibration-state details remain independently unverified."
  date: "2026-12-13"
- query: "FetchReach Hailo-8 calibration 1024 neural control quant-control-bench github happynood"
  where: "Web, Hugging Face"
  found: ["hf:happynood/quant-control-bench-policies"]
  conclusion: "The accessible release tests Go1 locomotion weight precision. It does not establish Hailo calibration-state effects on manipulation."
  date: "2026-12-13"
- query: "LoopQ LIBERO paired wins losses task seed quantization scene disagreement variance 2026 github; LIBERO quantization success flips rollout seed repeat disagreement instance-level backend VLA paired after:2026-11-01"
  where: "Web, arXiv"
  found: ["arXiv:2611.05093", "arXiv:2611.30178"]
  conclusion: "Paired perturbation losses and representative calibration benefits are established in other VLA settings. No retrieved result estimates independent-repeat covariance for an isolated Hailo encoder."
  date: "2026-12-13"
refs:
- id: "hf:happynood/quant-control-bench-policies"
  title: "Go1 locomotion policies at nine precisions"
  url: "https://huggingface.co/happynood/quant-control-bench-policies"
  verified: true
  checked_at: "2026-12-13"
papers: []
```