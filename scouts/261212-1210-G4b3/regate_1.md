**K1 — REJECT as revised. The question has moderate value and remains open.** The revision resolves the original objection that “a nonlinear loss from stale state or prefix mismatch can satisfy both WIN thresholds.” Its new estimand is “arm C minus the best of arms A, B and B+FIT.” A placement advantage over those recipes would matter regardless of which physical mechanism produced it. The remaining objection is about which recipe that comparison can select.

**The decisive omission is C’s prefix at dispatch.** Training-time RTC takes a prefix length when inference starts. FIT uses the realized delay when the chunk arrives. Suppose the logged delay for a request is three steps. Giving C that value at dispatch leaks future information in replay. If C instead declares one step, the uniformly trained checkpoint in B can declare that same one step and apply the same FIT correction. That recipe requires no additional fine-tune. It could tie C while both beat B+FIT, which is required to declare the upper bound. The registered WIN would then recommend board-specific training even though changing the dispatch rule accounts for the entire gain. If C declares the same upper bound as B+FIT, their comparison does isolate training, but a win would support keeping that bound. [Training-time RTC, Algorithm 1](https://arxiv.org/html/2512.05964v1) · [FIT reference implementation](https://github.com/Detachm/fit-async)

**The other objections have narrower resolutions.**

- **Trace and estimator.** “The replayed board delay trace is the same in all arms” resolves the objection to the synthetic `{1,3}` distribution. Independence is unnecessary for paired replay. F1’s stopping inference is false, however. A trace with 90% one-step and 10% three-step delays fails F1 even though its mode is one and its observed upper bound is three. MotuBrain’s recent maximum also remains a genuine conservative policy under independent jitter when underestimating delay costs more than overestimating it. F2 cannot exclude it on autocorrelation grounds. Being-H0.5’s safety claim concerns continuity of issued commands. Its paper makes no corresponding guarantee about placement. [MotuBrain, delay-queue rule](https://arxiv.org/html/2604.27792v1) · [Being-H0.5, §6.2, Eqs. 22–24](https://arxiv.org/html/2601.12993v1#S6.SS2)
- **Precision.** “Run a 50-fork pilot to measure discordance” addresses the earlier ±6-point objection for one paired contrast. At 20% discordance, 400 independent forks give the quoted half-width of about 4.4 points near a tie. The decision uses a task-clustered interval against the best of several recipes. Its precision depends on which tasks and which rivals produce the discordant forks. The pilot must estimate that interval to establish that the ±5-point equivalence decision is attainable.
- **Board confirmation.** “The winner vs arm A” confirms the stated board estimand only when A is the strongest alternative. If B+FIT is the closest competitor in replay, C can beat A on the board while B+FIT delivers better placement at the allowed latency and energy. That outcome would reverse the deployment choice. Similarly, equivalence between C and the best rival does not establish that A is among the tied recipes.
- **Internal scope.** G-0002’s revival condition applies to using a pre-dispatch signal to predict deadline crossings. G-0003’s applies to future-observation teacher labels. The revised comparison requires neither intervention. The K2 objections concern crossed-layout teacher distillation and have no counterpart in the revised K1.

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

```searches
searches:
  - date: "2026-12-12"
    query: "Being H0.5 asynchronous inference upper bound delay safety margin prefix execute earlier wait schedule TT RTC board adaptive prefix delay prediction after:2026-12-10"
    where: "Web search and primary method text in Being-H0.5 §6.2 and MotuBrain's delay-queue passage"
    found: ["arXiv:2601.12993", "arXiv:2604.27792"]
    conclusion: "Being-H0.5 commits a platform-specific upper bound before denoising. MotuBrain uses the recent maximum. Both rules are available at dispatch. Neither result decides which training distribution improves placement at a common dispatch rule."
refs:
  - {id: "arXiv:2601.12993", title: "Being-H0.5: Scaling Human-Centric Robot Learning for Cross-Embodiment Generalization", url: "https://arxiv.org/abs/2601.12993", verified: true, checked_at: "2026-12-12"}
papers:
  - id: "arXiv:2601.12993"
    result: "Section 6.2 commits a prefix before inference, locks its actions during denoising, and writes only the suffix back to the execution buffer."
    assumption: "The declared prefix covers the elapsed control steps through arrival, including a platform-specific timing margin."
    endpoint: "Command continuity under asynchronous execution. Whole-task robot evaluations compare policies across embodiments."
    open: "Post-pickup placement cost of a conservative commitment versus a shorter causal commitment, holding training, correction and board cost fixed."
```