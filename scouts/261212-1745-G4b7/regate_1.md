**K1 — REJECT as registered, class strong.** The revision resolves the causal objection and corrects the statistical adoption rule. The remaining defect is that its board trigger can skip the very result that would justify deployment: a precise tie between projection and the promoted head.

| Earlier objection | What the revision resolves |
|---|---|
| “A learned destination selector satisfies the entire causal WIN rule.” | “Cause is secondary and not part of WIN” resolves this. A destination correction is a legitimate success for the method. Scoring “the full pursued task” also addresses the shared-bottle example. The first-lift limitations in LIBERO-Goal no longer affect the primary endpoint. [LIBERO-Para, Table 9](https://arxiv.org/html/2603.28301v1) |
| “The practical selection rule also allows replacement on a point estimate within 3 pp.” | Requiring “the lower 95% confidence bound of (A2 − A5) [to be] at least −3 pp” resolves this. At an observed tie, the lower bound must reach −3 pp. The proposed 400 episodes across ten task clusters do not establish that precision. It depends on paired disagreements and how they vary across tasks. |
| “E-0017’s 20 pp board gap on Spatial does not establish a gap of that size on Goal.” | Measuring damage “on eligible Para/Plus Language units” resolves the extrapolation. The proposed Goal fallback remains eligible only for commands covered by both heads’ training records. The 15 pp damage cutoff also cannot decide the method contest: even with a smaller canonical-to-raw gap, the projected head could beat or lose to E-0029 by more than 3 pp. |
| “Count fresh-instruction encoding and projection in Pi latency and energy.” | The revision repeats this requirement but describes the input as a “cached off-board embedding.” That path can measure Pi lookup and projection. A deployment claim for **fresh wording** requires an executable path from fresh text on the Pi and a cost measurement from that entry point for both heads. |

Two cases change the recipe selected. First, suppose the projected head ties E-0029 in simulation with a lower bound of −2 pp. That passes the adoption rule, yet the “sim effect is ≥15 pp” trigger, if applied to the primary contrast, skips board success confirmation. The distinction matters here: E-0029’s audit reports p95 latency of **88 ms for the promoted head and 123 ms for BCall**. A cheap projection does not itself establish equal operating cost.

Second, raw frozen BCall is already arm A1. Suppose canonical success is 95%, while raw BCall, projected BCall, and E-0029 each achieve 75% on held-out wording with sufficiently narrow paired intervals. The damage screen passes and the rule adopts projection. Raw BCall would save the same paraphrase collection and retraining while also dispensing with projection. The existing arms can distinguish these decisions.

```gate
gate:
- id: K1
  verdict: REJECT
  class: strong
  pattern: ""
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused ‘language-conditioned policy instruction embedding projection onto training span out-of-distribution paraphrase failure execution vs wrong object 2026’ and the prior internal search for projection, paraphrases, E-0017 and E-0029. Searched the revised deployment comparison with ‘LIBERO robot held-out paraphrases Raspberry Pi projection frozen policy paraphrase augmentation matched inference latency energy before:2026-12-13’. No matching Pi head-to-head surfaced."
  nearest: "arXiv:2608.02497, method and Appendix B.1: ParaVLA uses frozen T5-large token states, a learned projection and an action policy trained on canonical LIBERO-Goal tasks. E-0029/C-0053, audit passed and promoted: paraphrase-trained head versus raw BCall on 210 Spatial board cells."
  shown: "ParaVLA establishes a canonical-training-only route with a different text path and training cost. E-0029 establishes a board gain of 187/210 versus 172/210, +7.14 pp [2.86, 11.90], with p95 latency 88 versus 123 ms. Its failure-phase counts pool seven families. Neither result tests frozen training-span projection against the promoted head on shared commands with held-out wording."
  open: "Does projection let frozen BCall meet the promoted head's board success within 3 pp on held-out wording at matched fresh-instruction latency and energy, and does raw frozen BCall already meet the same criterion?"
  reason: "The proposed rule permits adoption after a precise sim tie while reserving board success confirmation for a ≥15 pp sim effect. It also selects projection when the already-included raw frozen head meets the same success and cost criteria. Both defects change the deployment decision even with ample eligible units and perfect precision."
  contribution: "A board-confirmed result could establish when the promoted head's paraphrase collection and retraining can be omitted for familiar commands. A resolved loss would retire frozen training-span projection as its substitute on those commands and held-out wordings."
  repair: "Send any training-free recipe that clears the sim noninferiority screen to a paired board success comparison, including a tie. Apply the −3 pp bound and a specified latency and energy budget from fresh text on the Pi. Prefer raw BCall when it qualifies. Select projection when it earns the replacement over raw BCall, and retain E-0029 when both alternatives lose. Use the shared training-command and held-out-wording intersection to assess attainable paired precision. Keep canonical-to-raw damage secondary."
```

```searches
searches:
- date: "2026-12-12"
  query: "LIBERO robot held-out paraphrases Raspberry Pi projection frozen policy paraphrase augmentation matched inference latency energy before:2026-12-13"
  where: "Live web search"
  found: []
  conclusion: "No additional paper surfaced that settles the revised matched-cost Pi comparison."
refs: []
papers: []
```