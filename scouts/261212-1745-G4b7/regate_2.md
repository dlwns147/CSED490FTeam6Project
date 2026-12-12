**K1 — REJECT as registered. Class: strong.** The revision fixes the earlier false-adoption rule: a precise simulation tie now earns a board comparison. It introduces a false-retirement rule in the other direction. Suppose raw BCall and projected BCall each tie E-0029 in simulation, with paired intervals of [−8, +8] percentage points. Neither clears the −3 pp lower-bound screen. The revision therefore retires both recipes without a board observation, even though those results are compatible with both recipes matching E-0029. Keeping the promoted head in service is justified. Retiring the alternatives on board is a stronger conclusion than the evidence supports.

| Earlier objection | Second-revision judgment |
|---|---|
| “A learned destination selector satisfies the entire causal WIN rule.” | “The decision rule below does not depend on the cause” resolves the objection for recipe selection. The contribution still says that if projection is needed, “the head’s paraphrase loss is an input-geometry problem.” A learned selector could still correct the destination after the same bottle lift. There is also a material change in the intervention: positive ridge regularization shrinks in-span directions as well as removing the off-span component. An exact orthogonal projector preserves those directions. A ridge win alone cannot attribute recovery to removing the residual. [LIBERO-Para, §6.3 and Table 9](https://arxiv.org/html/2603.28301v1) |
| “The practical selection rule also allows replacement on a point estimate within 3 pp” and “permits adoption after a precise sim tie.” | “Any recipe that passes the screen goes to a paired board comparison” and “the lower 95% bound … is at least −3 pp” resolve both adoption objections. The loss rule needs the corresponding **upper** bound. Even a narrow board interval of [−4, +2] pp leaves qualification unresolved. Width alone cannot establish a loss. |
| “It also selects projection when the already-included raw frozen head meets the same success and cost criteria.” | “If raw BCall qualifies, it is chosen” answers this. The later clause “or projection beats raw BCall” can reverse that choice even when raw qualifies. For the stated goal of choosing the cheapest qualifying recipe, the raw-first decision should be terminal. |
| “E-0017’s 20 pp board gap on Spatial does not establish a gap of that size on Goal.” | “Count the eligible … units in the intersection” is the right restriction. Added Goal units must meet it too. The clause “under 15 pp … not a recipe verdict” still makes canonical damage decisive. With a 10 pp canonical-to-raw gap, projection could still recover 8 pp and match E-0029. That is an actionable result under K1’s own margin. |
| “Count fresh-instruction encoding and projection in Pi latency and energy.” | The 93 ms and +5% limits are explicit. But “the text encoder stays off-board for every arm” gives a cached-embedding comparison. Common encoding work can cancel in a paired cost **difference** while still determining whether a fresh instruction can run on the Pi. Also, the recorded BCall p95 of 123 ms already exceeds the proposed 93 ms ceiling by 30 ms. The relevant measurement is the whole recipe at the claimed entry point. |

The board-hour estimate describes the difficulty of qualifying a **tie**, not an absolute limit on qualification. At a 9 pp lower-bound distance, an observed advantage of 6 pp reaches the −3 pp margin. Conversely, a large pooled episode count does not establish attainable precision for the separately mandatory object-synonym stratum. Its eligible commands and paired disagreements matter. These are feasibility questions. The erroneous retirement rule can already be decided without further data.

The value judgment remains **strong**. E-0029 established a board improvement from paraphrase training on its Spatial panel. ParaVLA trained a projection and action policy from canonical commands using frozen T5-large token states. Its primary method section resolves the revision author’s uncertainty about what was trained. Neither result decides whether raw or projected frozen BCall can replace E-0029 on shared commands with genuinely held-out wording at the specified board cost. [ParaVLA, method and Appendix B.1](https://arxiv.org/html/2608.02497v1)

```gate
gate:
- id: K1
  verdict: REJECT
  class: strong
  pattern: ""
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused the prior training-span/off-span projection search, the matched Pi cost search, and the E-0017/E-0018/E-0029 records. Searched the newly specified operation with ‘robot policy paraphrase ridge projection canonical instruction embedding training subspace LIBERO nearest prototype held-out object synonyms’. No matching board contest surfaced."
  nearest: "arXiv:2608.02497, method and Appendix B.1, learned projection and action policy with frozen T5-large. arXiv:2603.28301, §6.3 and Table 9, trajectory divergence and shared-object tasks. arXiv:2611.24076, §3, landmark choice and completion. E-0029/C-0053, audited and promoted, is the deployment comparator."
  shown: "E-0029 improved board success from 172/210 to 187/210 on its Spatial panel, with p95 latency 123 ms for BCall and 88 ms for the promoted head. Its pooled failure phases do not identify the cause of Language failures. E-0017 established a Spatial wording gap. E-0018's command-mapping accuracy uses a different endpoint from board completion. None tested the proposed frozen transform against E-0029 on the registered held-out population."
  open: "Which of raw BCall, projected BCall and E-0029 is the cheapest recipe that qualifies on shared familiar commands with held-out wording, including object synonyms, at a common measured deployment boundary?"
  reason: "Two simulation ties with intervals [−8,+8] pp trigger retirement of both frozen recipes without board evidence. A board interval [−4,+2] pp also fails the lower-bound test while leaving both sides of the −3 pp margin plausible. Independently, an off-board text cache cannot establish fresh-text Pi feasibility, and the recorded raw-head p95 exceeds the proposed total latency budget."
  contribution: "A qualifying frozen recipe would remove paraphrase collection and retraining for the tested commands. Board evidence that both frozen recipes miss the success margin or exceed the operating budget would justify retaining E-0029 on that scope."
  repair: "Use sim failure only to stop spending, leaving board performance unresolved. On board, qualify with the lower bound and measured cost, establish inferiority with the upper bound below −3 pp, and call a crossing interval inconclusive. Make raw qualification terminal for cheapest-qualified selection. Remove the canonical-damage veto. Specify an executable fresh-text Pi path or limit the claim to cached embeddings. Specify exact versus ridge projection and limit the mechanism claim accordingly."
```

```searches
searches:
- date: "2026-12-12"
  query: "robot policy paraphrase ridge projection canonical instruction embedding training subspace LIBERO nearest prototype held-out object synonyms"
  where: "Live web search"
  found: []
  conclusion: "No additional primary paper surfaced that settles the revised ridge-projection versus paraphrase-training comparison at Pi deployment cost."
refs: []
papers: []
```