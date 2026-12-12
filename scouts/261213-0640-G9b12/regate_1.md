**K2 — PARK, moderate. The value objection is cleared.** The cited results leave a substantive deployment question open. I revise my earlier strong rating because the proposed measurement establishes whether hardware-specific failure qualification is warranted, while its benefit for selecting corrective training data remains untested.

### Assessment of the other gate’s objections

| Objection | Judgment |
|---|---|
| NeurIPS 170031 already prescribes paired artifact audits | **Cleared.** Its reported FetchReach comparison changes calibration states on Hailo-8 and measures terminal success over 1,024 paired starts. It does not establish the variance of independently repeated HEF-versus-float effects on manipulation scenes at aggregate parity. The primary method remains inaccessible, so this assessment is limited to the cited abstract and packet record. |
| The Hailo CNN already predicts negligible effects | **Cleared.** [Seeing to Drive, §III](https://arxiv.org/html/2611.32718v1) reports median Pearson correlation of 0.99995 on 500 depth frames. That result supplies a credible null prediction without settling the closed-loop placement outcome. |
| The observed 13.3% discordance needs no explanation beyond noise | **Cleared.** Compatibility with a noise model establishes a live rival. It does not establish that the rival is true. Both pure noise and persistent opposing effects can generate the observed discordance. |
| K1 already provides a more useful directional comparison | **Cleared.** Family means can remain unchanged while individual scenes exhibit persistent, opposing backend effects. K1 could correctly reject its calibration recipe while K2 correctly establishes redistribution. |
| Neither outcome changes the deployed method | **Partly sustained.** The deployment checkpoint remains unchanged. The decision about whether a float reference adequately qualifies deployment failures remains open. T-3 explicitly makes this distinction an understanding goal. The result cannot establish the superiority of hardware-mined corrective training. |
| Representative calibration might remove the effect | **Cleared.** That outcome would favor correcting calibration before attributing persistent differences to the deployed architecture. [Quantizing in the Loop, calibration ablation](https://arxiv.org/html/2611.30178v1) makes this a credible alternative without settling this deployment. |
| Float execution and clustered precision are unverified | **Still open.** This remains the independent blocker. The packet contains no author revision or development measurement resolving it. |

### Why the question retains value

The other gate writes that “the WIN changes no method.” The candidate explicitly says that WIN “changes which states are used to select corrective demonstrations and which backend qualifies failure examples for training.”

Those statements concern different decisions. The measurement can establish a limitation of the reference used for failure qualification. It cannot establish the resulting training policy’s superiority. The latter would require the proposed method contest, which would answer a different question.

The distinction also has a direct statistical basis. Consider two populations with zero mean backend difference and 13.3% paired discordance.

- Under independent homogeneous rollout noise, the population repeat covariance is zero.
- With 13.3% of scenes deterministically switching outcomes, equally divided between directions, and all remaining scenes concordant, the population repeat covariance is approximately 0.133.

The same aggregate observations therefore accommodate RMS effects ranging from zero to approximately 36.5 percentage points in these examples. The existing evidence cannot decide which account explains the deployment.

**Present earlier, first raised now — limitation on value.** The candidate already states that it “does not establish that any particular adaptation improves success.” A large backend-effect variance can coexist with identical scene difficulty rankings on both backends. Consequently, WIN alone cannot establish that a fixed-budget corrective-example selector should switch backends. This reverses the stronger training-allocation inference, while preserving the T-3 contribution. It is why I rate the question moderate.

**Still open — single blocking objection.** My earlier reason was that “the remaining feasibility question is whether the controlled reference and confirmation can deliver decision-grade precision within the board budget.” The unchanged candidate says “Float diagnostic latency, energy, actual calibration coverage and the effective independent task count remain unverified.” No new evidence resolves this condition.

No new component, comparator, operation or setting was introduced. I therefore reused the prior searches and opened literature as instructed.

```gate
gate:
- id: "K2"
  verdict: PARK
  class: moderate
  pattern: ""
  parent: ""
  missing: "Still open: whether the controlled-reference experiment can resolve the variance decision within the existing board cap. Use the proposed 30-cell development slice, incorporating the ten-pair timing check, verified independent repeats, reference equivalence and calibration-path timing. Project the task-clustered interval and total cost. Proceed if the interval can distinguish the 0.04 boundary under the specified null or meaningful alternative within 12 board-hours. Otherwise retire this board-only comparison at the present budget. The shared-reference confirmation projects 1,380 executions at <=31.3 seconds each before overhead, or 1,800 at <=24 seconds with separate full confirmation. E-0031 measured 10.9 seconds for deployed episodes only. Controlled float throughput and clustered repeat-product variance remain missing in packet."
  searched: "Reused 2026-12-12 'VLA policy evaluation nondeterminism rollout outcome flips numerical precision quantization per-episode disagreement' and 'same policy simulation vs embedded hardware int8 NPU closed-loop success discrepancy timing jitter quantization 2026'. Reused 2026-12-13 'Same Policy, Different Artifacts Hailo calibration policy success', 'Hailo-8L compiler emulator versus chip replay, reference-gated VLA closed-loop parity, LoopQ paired robustness', 'robot policies quantization perturbation per-instance paired seed variance repeatability LIBERO noise flip VLA success reproduction', and prior live search 'LoopQ LIBERO paired wins losses task seed quantization scene disagreement variance 2026 github'. No author revision or new search component."
  nearest: "NeurIPS2026-WS-170031 cited abstract and packet record, primary method inaccessible; arXiv:2611.32718 §III On the chip; arXiv:2611.05093 §§3.2, 6 and Fig. 4; arXiv:2611.30178 Fig. 2 and calibration Hessian ablation. T-3 proposed, C-0028 open, E-0025 audited HOLD, E-0027 audited HOLD, E-0029 audited PROMOTE, E-0031 done. K1 proposes a distinct calibration intervention."
  shown: "170031 reports calibration-dependent FetchReach terminal success on Hailo-8 over 1,024 paired starts and recommends artifact audits. The Hailo-8L CNN depth study reports 0.99995 median correlation on 500 frames. LoopQ measures paired category-level perturbation losses. E-0025 establishes same-board repeat instability on two families. None of the cited comparisons establishes independently repeated scene-level HEF-minus-float placement probability variance on the current Pi manipulation policy. C-0028's discordance is compatible with both zero and substantial persistent heterogeneity."
  open: "Whether the controlled encoder replacement produces V above 0.04 on fresh incumbent Spatial cells despite aggregate parity, and whether representative calibration removes the effect. The failure-qualification decision remains open. Corrective-training superiority is outside the estimand."
  reason: "The value objection is cleared. The cited audit recommendation concerns a different population, intervention and endpoint. Aggregate discordance compatible with pure noise does not identify the repeat covariance. K1's directional family means cannot detect cancelling within-family effects. Present earlier, first raised now: the candidate concedes that it 'does not establish that any particular adaptation improves success'. A large V can preserve scene rankings, so WIN cannot establish improved corrective-example selection at fixed budget. This limits the contribution to the explicit T-3 understanding and reference-qualification decision, rated moderate. Still open: the earlier controlled-reference feasibility and clustered-precision objection remains independently blocking. No author revision addresses it."
  contribution: "Independent repeat contrasts would establish whether aggregate deployment parity licenses treating the float reference as scene-wise equivalent for failure qualification on this checkpoint. A valid upper bound below 0.04 retires large persistent redistribution as the justification for hardware-specific qualification at this scope."
  repair: "Resolve the existing controlled-reference feasibility measurement and charge calibration confirmation to the budget. Restrict the decision claim to scene-level reference qualification. A claim of superior corrective training requires a separate matched-budget method comparison."
  accept_if: ""
```

```searches
searches: []
refs: []
papers: []
```