**K1 — REJECT as revised, moderate value.** The revision resolves the dispatch objection. The remaining problem is that a WIN can recommend training on each board’s measured delay distribution even when one reusable checkpoint would perform just as well.

My earlier reason was “C lacks a dispatch-time prefix rule” and “Uniformly trained B using C’s own causal rule plus FIT can tie C while C beats every registered comparator.” The revision answers both with “the request carries observation \(o_t\) and the \(k^*\) actions already committed” and “B-Q (uniform checkpoint, rule \(k^*\)).” Early and late handovers are specified for both checkpoints. B-RM stays eligible regardless of autocorrelation. The task-clustered pilot and its explicit limit on equivalence address the precision objection. “C-Q vs the best rival from simulation” also corrects the earlier board comparison against A alone. The shared trace and identical lifts preserve the method comparison without requiring independent delays or a causal interpretation of belt speed. Neither G-0002’s deadline predictor nor G-0003’s future-observation labels is being revived.

**The new training contrast changes three things at once.** B samples the committed length uniformly and trains on honored prefixes. C specializes to \(k^*\), uses old-chunk continuations on late examples, and weights those examples by board frequency. Suppose \(k^*=2\) and a chunk arrives at step four. C’s training input reveals four actions and the realized prefix length. At deployment C generates its chunk with two actions locked, before it knows whether the switch will occur at step two or four. FIT can correct at arrival, but the chunk has already been generated. C could still win through specialization at \(k^*\) or exposure to old-policy actions. A checkpoint trained with the same specialization and overrun examples at a generic rate could match that win without board-specific frequency weighting. Even at *zero* late arrivals, B and C retain different training distributions over committed lengths, so F1’s “trained almost identically” inference does not follow. [TT-RTC, Algorithm 1](https://arxiv.org/html/2512.05964v1) · [FIT reference implementation](https://github.com/Detachm/fit-async)

There is published evidence for that rival. REMAC samples delay masks uniformly and introduces policy-generated actions during training. At four steps of delay, adding its self-conditioning curriculum to prefix masking raised mean Kinetix success from **63.6% to 71.0%**. Its mismatch test holds execution delay fixed and perturbs the estimate supplied to the policy. That establishes a benefit from changing training exposure without measuring a board-specific rate. It leaves open the value of frequency matching on identical post-pickup forks at matched board cost. [REMAC, §4.1, Table 1 and Appendix F](https://arxiv.org/html/2601.20130v1)

One deployment issue remains. KILL can declare C-Q and B-Q equivalent and select among B-UB, B-RM and B-Q even when training-free A beats them all. The same result can therefore trigger LOSS in favor of A and KILL in favor of a trained checkpoint. A board comparison can confirm the overall winning recipe, but retiring board-specific training requires confirming the training contrast that supports that decision.

```gate
gate:
  - id: K1
    verdict: REJECT
    class: moderate
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused the prior searches on variable action-chunk delay, FIT realized-delay correction, Being-H0.5 upper-bound commitment and MotuBrain recent-max commitment. Revision-only search: 'robot action chunk prefix conditioning unknown delay overrun training perturbed executed prefix recovery corrective suffix supervision action prefix mismatch training delayed arrival RTC masked action chunking'."
    nearest: "arXiv:2601.20130 §4.1 Eqs. 2–4, Table 1 and Appendix F Table 7. arXiv:2512.05964 Algorithm 1 defines the conditioning and loss masks. arXiv:2612.10255 Appendix A.3 supplies the FIT jitter comparison. G-0002 and G-0003 are retired internal interventions. E-0029 supplies board timing as cited by the candidate."
    shown: "Uniform delay masking plus exposure to model-generated actions improves delayed execution on Kinetix. FIT improved GR00T N1.5 whole-episode LIBERO-10 success from 61.0% to 77.3% under shared jitter. Neither study compared generic versus board-frequency weighting of otherwise identical overrun training on matched lifts at matched board latency and energy."
    open: "With the same dispatch-visible prefix, old-policy continuations, training budget and FIT handover, does weighting late examples by their measured board frequency improve post-pickup placement over a reusable overrun-trained checkpoint?"
    reason: "A generic overrun-trained checkpoint can tie C while C beats every registered rival. C-Q minus B-Q bundles board-frequency weighting, fixed-prefix specialization and exposure to old-policy actions. Late training examples also reveal the realized prefix length that dispatch cannot supply. The decision error follows from the registered recipes and persists at arbitrarily high precision."
    contribution: "A matched win would justify training a checkpoint for this board's delay profile, while a precise tie would support reusing a generic overrun-trained checkpoint on these tasks."
    repair: "For both training recipes, condition generation on the same k* actions available at dispatch. Use realized delay to determine which generated actions reach execution and which suffix receives supervision. Match the old-policy continuations, targets, optimizer and compute, varying only generic versus board-frequency weighting. Confirm that contrast on hardware when making a training claim. Keep A eligible for deployment after equivalence and give KILL and LOSS a consistent decision order."
```

```searches
searches:
  - date: "2026-12-12"
    query: "robot action chunk prefix conditioning unknown delay overrun training perturbed executed prefix recovery corrective suffix supervision action prefix mismatch training delayed arrival RTC masked action chunking"
    where: "Web search and primary paper, REMAC §4.1, Table 1 and Appendix F"
    found: ["arXiv:2601.20130"]
    conclusion: "Uniform delay masking and self-conditioning supply a concrete rival to board-frequency weighting. The published mismatch evaluation leaves the matched-board training decision open."
refs:
  - {id: "arXiv:2601.20130", title: "Real-Time Robot Execution with Masked Action Chunking", url: "https://arxiv.org/abs/2601.20130", verified: true, checked_at: "2026-12-12"}
papers:
  - id: "arXiv:2601.20130"
    result: "On 12 Kinetix tasks at d=4, mean success was 63.6% with prefix masking, 71.0% after adding self-conditioning, and 77.9% with the full method."
    assumption: "Training samples delay masks across a specified range. Appendix F perturbs the delay estimate while holding true simulation delay fixed."
    endpoint: "Whole-task success under delayed execution."
    open: "Incremental placement benefit of empirical board-frequency weighting over generic overrun exposure, with identical dispatch information, matched training cost and live board confirmation."
```