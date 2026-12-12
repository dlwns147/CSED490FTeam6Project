# Every gate objection so far on K1 (Codex gate round 1, then re-gate 1), quoted

## Round 1
  - id: K1
    verdict: REJECT
    class: moderate
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'latency variance versus mean delay robot policy success asynchronous action chunk timing jitter same mean delay' and 'action chunking variable stochastic inference delay jitter real-time chunking training-time delay distribution 2026'. Live extension covered prefix-delay training, empirical latency distributions, queue underrun and jitter correction."
    nearest: "arXiv:2612.10255 Appendix A.3 Table S5 and reference implementation fit/correction.py. arXiv:2512.05964 Algorithm 1 samples training prefixes. Internally, G-0003 retired future-observation teacher labels after Δ₂ = −4 pp [−14,+5] at about 13% dose. G-0002 retired pre-dispatch depth selection."
    shown: "FIT gains 16.3 pp [9.7,23.3] over asynchronous execution on GR00T N1.5, 300 LIBERO-10 episodes per arm, execution length eight, shared per-request delays drawn uniformly from four through eight. Correction uses issued commands at handover without another policy call. The fixed-six row in Table S4 uses execution length ten, so subtracting those tables would confound variance with execution length. G-0003 tested a label change. G-0002's lag-one correlation of −0.01 establishes neither independence nor the proposed one/three-step distribution."
    open: "From identical lifts at fixed execution length, does board-distribution training improve placement beyond realized-delay correction and ordinary range-trained RTC at matched board latency and energy?"
    reason: "K1 identifies the effect of changing the delay process on the chosen controller. A nonlinear loss from stale state or prefix mismatch can satisfy both WIN thresholds. A stationary belt still leaves a moving arm and payload. The stated ±6 pp precision also exceeds the ±5 pp equivalence interval required for KILL. Neither internal graveyard condition has been met: predicting deadline crossings requires held-out AUC above 0.6, and reviving delayed labels requires an undiluted task where displacement dominates error. Neither intervention is needed for this comparison."
    contribution: "A residual advantage over corrected execution would justify board-specific delay training, while a precise tie would retire that extra training for the tested post-pickup delay range."
    repair: "Keep the identical-lift forks. Compare board-distribution training with realized-delay prefix correction and range-trained RTC under the same trace, execution length and board budget. Make incremental placement benefit the decision, and use the paired discordance to establish whether a practically equivalent result is attainable."

  - id: K2

## Re-gate 1 (after your repair 1)
```gate
gate:
  - id: K1
    verdict: REJECT
    class: moderate
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'action chunking variable stochastic inference delay jitter real-time chunking training-time delay distribution 2026' and the prior search on empirical latency distributions and FIT prefix correction. Revision-only search covered Being-H0.5 upper-bound delay, safety margin and prefix execution, and MotuBrain's delay queue."
    nearest: "Being-H0.5, arXiv:2601.12993 §6.2 Eqs. 22–24. MotuBrain, arXiv:2604.27792, delay-queue rule. TT-RTC, arXiv:2512.05964 Algorithm 1. FIT, arXiv:2612.10255 Appendix A.3 Table S5 and fit/correction.py. Internally, G-0002 and G-0003 are retired. E-0029 supplies timing evidence as cited in the revision."
    shown: "Being-H0.5 locks a predeclared prefix and writes the new suffix after it. MotuBrain declares the maximum of recent delays. FIT corrects at arrival and raised whole-episode LIBERO-10 success from 61.0% to 77.3% on GR00T N1.5 under shared four-to-eight-step jitter. None tested empirical versus uniform prefix training on identical post-pickup forks at matched board cost."
    open: "At the same deployable dispatch rule, execution length, FIT correction and board budget, does empirical delay training improve placement over uniform range training enough to justify a board-specific checkpoint?"
    reason: "C lacks a dispatch-time prefix rule. Uniformly trained B using C's own causal rule plus FIT can tie C while C beats every registered comparator. The board comparison against A alone can also select C when another eligible recipe wins on hardware. Both failures change the deployment decision regardless of pilot size."
    contribution: "A matched-rule win would justify board-specific training for post-pickup placement on this platform, while a precise tie would support reusing the range-trained checkpoint over the tested delay range."
    repair: "Specify what C knows and commits at dispatch and how it handles early and late arrivals. Run the existing uniform checkpoint under that same rule plus FIT. Keep recent-max eligible independently of autocorrelation if claiming to retire it. Use the pilot to assess the task-clustered best-rival contrast, then confirm the deciding pair at matched board cost. Limit the conclusion to the training or dispatch choice that pair distinguishes."
```

This is the last repair allowed for K1.
