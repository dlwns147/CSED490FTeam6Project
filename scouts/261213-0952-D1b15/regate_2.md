**K1 — REJECT, strong.** The revision removes the original missing-comparator objection. The revised question remains worth answering. The registered allocation and decision rules still prevent a valid answer at the stated budget.

### What the repair resolves

| Earlier objection | Revised clause | Assessment |
|---|---|---|
| “The strongest eligible action-label recipe is absent.” | “PAD-lite gets the same teacher GPU-seconds spent as action labels with the mixed schedule.” | The relevant comparator is present. Cost parity remains unresolved. |
| “A student-continuation selector could equal V while plain RFT loses.” | “Sc (same 5 as V, scored by the student).” | Resolved for the primary comparison. |
| The other gate's T5 filtering rival could tie V and satisfy WIN. | “V − max(C, PAD-lite, T5, Sc) ≥ +10 pp.” | Resolved. A T5 tie now defeats V adoption. |
| “The proposed feasibility statistic can be large without any value differences.” | “Select the argmax on replicate 1 and score it on replicate 2.” | Resolved against the exchangeable null, provided lift uses an independently evaluated reference. |
| The projected board precision cannot establish simulation precision. | “Applying it to sim Plus-L10 is a projection.” | Correctly qualified. Actual paired precision remains unknown. |

The revised contribution survives the novelty check. [AggreVaTe, Algorithm 1](https://arxiv.org/pdf/1406.5979) establishes expert continuation supervision. [LOLS, Algorithm 1](https://arxiv.org/pdf/1502.02206) establishes learner and reference rollout alternatives. [Selectable Headroom, appendix p. 15](https://arxiv.org/pdf/2610.37196#page=15) establishes independent scoring of selected candidates. [PAD, §§3.3–4.4](https://arxiv.org/html/2612.14407v1) establishes the strong action-label alternative. Their results leave the proposed edge-student training allocation decision open.

### Decisive objections

**1. Still open — the experiment exceeds its cap.**

The revised clause “About 0.7 GPU-h” for Stage A conflicts with its own requirement of 1,000 teacher continuations.

| Projected cost | 10 s/continuation | 15 s/continuation |
|---|---:|---:|
| Stage A, 1,000 continuations | 2.78 h | 4.17 h |
| Stage B shared pool | 3.00 h | 3.00 h |
| PAD-lite | 3.00 h | 3.00 h |
| Training | 1.60 h | 1.60 h |
| Evaluation | 5.00 h | 5.00 h |
| **Total** | **15.38 h** | **16.77 h** |

These projections exclude the initial timing calls and unpriced student continuations. At 15 seconds, Stage B additionally fails its minimum branch count. Even with **zero Stage A cost**, the remaining allocation totals **12.6 GPU-hours**. Faster teacher continuations alone cannot repair the registered fixed allocations.

The proposed fallback of dropping Sc removes a decisive rival. It would again permit V adoption when student-continuation selection is equally successful and cheaper.

**2. Created by this revision — the shared pool does not establish equal recipe cost.**

The relevant clauses are “Shared pool of 9 candidates per state” and “PAD-lite gets the same teacher GPU-seconds spent as action labels.”

V and T5 each use five teacher continuations per state, sharing one. The experiment pays for nine, while independently deploying either training recipe requires five. At the proposed three-hour pool allocation, each ranking recipe consumes approximately **1.67 teacher GPU-hours** in continuations, excluding candidate generation. PAD-lite receives three hours.

Consider PAD-lite reaching 74% at three hours but 60% at 1.67 hours, while V reaches 71% at 1.67 hours and the remaining rivals score at most 60%. The registered comparison rejects V. The equal-cost comparison selects V. The accounting can therefore reverse the primary field decision.

**3. Created by this revision — the KILL rule retires successful alternatives.**

The conflicting clauses are “If PAD-lite or T5 is best by that margin, ship it” and “This retires continuation-ranked targets.”

Suppose T5 achieves 76%, V 63%, Sc 61%, PAD-lite 60% and C 59%, with resolved intervals. T5 wins and the V-specific KILL fires. The result supports continuation ranking over action labels, yet the registered KILL retires continuation ranking.

The same issue affects the Sc preference when T5 is superior. These rules need separate decisions for V, the ranking family, and the selected recipe. The V–T5 contrast can support a practical preference without uniquely demonstrating representability, since candidate quality and diversity also change.

**Single independently blocking objection:** the registered resource allocation exceeds 12 GPU-hours before Stage A. The last-repair exception cannot resolve this through a decision-rule correction alone. No verified timing or existing reusable measurements establish a complete five-arm allocation within the authorized cap.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: strong
  pattern: "cannot-fail"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-13 'When Does Online Imitation Learning Help realizability Zhang Risteski', 'value-based on-policy distillation robot policy teacher rollouts cost-to-go AggreVaTe VLA flow policy 2026', the earlier PAD §§3.3–4.4 and AggreVaTe Algorithm 1 review, and 2026-12-12 'imitation learning choose expert candidate actions by learner rollouts student continuation cost to go coaching learner rollouts LOLS robot policy distillation expert labels manipulation'. New 2026-12-13 searches 'robot VLA best-of-N independent continuation scoring teacher samples ranking distillation LIBERO 2610.37196 selectable headroom' and 'robot imitation learning best of teacher samples expert rollout rerank student rollouts LOLS distillation LIBERO after:2026-12-09'. Opened Selectable Headroom appendix p. 15 and LOLS Algorithm 1."
  nearest: "AggreVaTe arXiv:1406.5979 Algorithm 1, LOLS arXiv:1502.02206 Algorithm 1, Selectable Headroom arXiv:2610.37196 appendix p. 15, PAD arXiv:2612.14407 §§3.3–4.4 Figure 4, OVI arXiv:2607.29617 §3. Internal C-0054 hypothesized, E-0032 audited HOLD, G4b5 historical board precision screen."
  shown: "Expert continuation supervision, learned-policy rollout alternatives and independent candidate scoring already exist. PAD reports 91.9% versus teacher-only 87.8% on clean L10 and a 12.6-point schedule gain on its Plus comparison at roughly 60k queries and 32 H100-hours. E-0032 measured base 58.1%, C 60.0%, R 58.1% on 105 Plus-L10 cells. No cited result settles this fixed-student matched-teacher-cost ranking contest."
  open: "Whether continuation-ranked supervision over mixed teacher/student candidates improves Plus-L10 success by at least ten points over the strongest mixed action-label recipe, teacher-only candidate ranking and student-continuation ranking at genuinely matched recipe cost."
  reason: "The prior absent-PAD, absent-Sc, teacher-filtering and exchangeable-null objections are answered. Still open and independently blocking: the proposed three-hour pool, three-hour PAD allocation, 1.6-hour training and five-hour evaluation total 12.6 GPU-hours before Stage A against a 12-hour cap. The 1,000 Stage A continuations cost 2.78 or 4.17 hours at the candidate's 10 or 15 seconds, giving 15.38 or 16.77 hours before additional overhead. These are projections. Created by this revision: 'Shared pool of 9 candidates per state' charges PAD for nine continuations although V independently consumes five. PAD at 74% with three hours but 60% with 1.67 hours versus V at 71% with 1.67 hours reverses recipe selection. Created by this revision: 'This retires continuation-ranked targets' conflicts with shipping T5 when T5 wins. T5=76%, V=63%, Sc=61%, PAD=60%, C=59% can simultaneously support continuation ranking and trigger its retirement. Dropping Sc restores the original cheaper-selector objection. The projected board-derived ±9 pp is acknowledged as unverified and is not an independent precision rejection."
  contribution: "A valid win would redirect scarce teacher computation from mixed physical-action labeling to continuation-based candidate selection for constrained flow students. A valid family-level loss would retire the tested ranking alternatives for this encoder, population and resource allowance. The result would guide training allocation without claiming a proof of value realizability."
  repair: "Establish an executable five-arm allocation within 12 GPU-hours using measured throughput, distinguish shared experimental expenditure from each recipe's standalone teacher cost, and match PAD to the independently reproducible ranking budget. Separate V-specific rejection from family-level rejection and make all recipe-selection outcomes mutually exclusive. Preserve T5 and Sc. Revival requires a costed allocation satisfying the existing cap or separately authorized additional resources."
  accept_if: ""
```

```searches
searches:
- {date: "2026-12-13", query: "robot VLA best-of-N independent continuation scoring teacher samples ranking distillation LIBERO 2610.37196 selectable headroom", where: "Web and primary arXiv PDF", found: ["arXiv:2610.37196"], conclusion: "Independent continuation scoring and candidate selection are established. The appendix reports a two-stage LIBERO-Plus candidate evaluation. No matched small-student training comparison located."}
- {date: "2026-12-13", query: "robot imitation learning best of teacher samples expert rollout rerank student rollouts LOLS distillation LIBERO after:2026-12-09", where: "Web and primary arXiv PDF", found: ["arXiv:1502.02206"], conclusion: "LOLS establishes learned and reference rollout policies as competing supervision sources. No newer qualifying matched-cost Plus-L10 training contest located."}
refs:
- {id: "arXiv:1502.02206", title: "Learning to Search Better than Your Teacher", url: "https://arxiv.org/pdf/1502.02206", verified: true, checked_at: "2026-12-13"}
papers:
- {id: "arXiv:1502.02206", title: "Learning to Search Better than Your Teacher", date: "2015-02", result: "Algorithm 1 uses learned-policy roll-in and reference or learned-policy rollouts to construct cost-sensitive examples for sequential prediction.", assumption: "The continuation policy affects which candidate actions are useful supervision for the learner.", endpoint: "Structured prediction loss and local optimality.", open: "Whether teacher or student continuation ranking yields better constrained robot-policy distillation at matched training resources.", added: "2026-12-13"}
```