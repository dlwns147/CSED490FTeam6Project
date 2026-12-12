**K1 — REJECT, moderate value.** The static displaced-receptacle control is worthwhile, but the proposed WIN cannot establish that remembered placement causes most moving-target failures.

The closest result is substantially nearer than the packet reports. The [LIBERO-MAX paper, Appendix Table 6](https://arxiv.org/html/2609.36518v1) defines receptacle relocation as a persistent geometric intervention. Its [November 14 author response, W2/Q3](https://acceptodds.com/papers/iclr2027-5119) extends the reset control to all eight events. Across 800 Lite cases and three policies, pooled geometry losses were **26.5 pp at reset, 32.7 pp during execution, and 31.7 pp after cancelling pending actions**. Static difficulty already reproduces approximately 81% of the pooled loss. The response is author-reported evidence, separate from the original paper. It leaves the small student's continuous-motion mechanism open.

**The decisive counterexample.** Suppose each task has ten paired cells. A succeeds on all ten, B on six, and C on five. The four B failures and five C failures can be entirely disjoint. The estimated reproduced share is 80%, with zero between-task variation in the A−B contrast, even though **none** of the moving failures recurs under static displacement. Six first releases can also fall within 5 cm of the training pose, and π0.5 can succeed on nine cells. Every mandatory WIN condition passes. A student with limited static spatial generalization and a separate motion-tracking failure remains consistent with that result.

The proposed 300 episodes cover the immediate three new arms. The ±10–12 pp precision is a projection, since paired A/B outcomes are missing in the packet. The rejection does not depend on that projection. Even perfect precision on the registered contrasts leaves the counterexample intact.

```gate
gate:
- id: K1
  verdict: REJECT
  class: moderate
  pattern: association-as-mechanism
  parent: ""
  missing: ""
  searched: "Reused 2026-12-12 'LIBERO-PRO position perturbation policy reaches target but grasp location biased toward training position memorization action head analysis' and 'arXiv:2611.32206 full text: pathway mask definitions, models, PSG cost'. Reused 2026-12-13 'LIBERO-Dynamic moving target success confounded distance from training location memorization vs latency 2026', 'VLA policy places object at memorized training location instead of displaced receptacle position shortcut 2026', and 'arxiv 2611.03103 VLALagBench moving receptacle delay'. Live 2026-12-13 'LIBERO-MAX relocation receptacle static matched endpoint event before rollout control VLA December 2026', 'VLA moving receptacle static same destination counterfactual relocation release bias after:2026-12-12', and 'robot placement VLA release training position bias matched static moving goal displacement endpoint counterfactual LIBERO December 2026'."
  nearest: "arXiv:2609.36518v1 LIBERO-MAX §3 and Appendix Table 6, https://arxiv.org/html/2609.36518v1. OpenReview CHsbZrNf1T, author response to 3Cvd [2/3], W2/Q3, 2026-11-14, https://acceptodds.com/papers/iclr2027-5119. arXiv:2611.32206, instruction-path intervention on PRO Object-Position. E-0034 HOLD inconclusive, E-0037 DONE descriptive unaudited, E-0036 ABANDONED before lock, E-0035 RUNNING. C-0045 and C-0047 hypothesized. No matching killed parent or revive_if found."
  shown: "LIBERO-MAX authors compare identical interventions at reset and during execution on 800 Lite cases with π0.5, X-VLA and HiMem-WAM under matched step limits. Pooled target/receptacle relocation loses 26.5 pp at reset, 32.7 during execution and 31.7 after oracle cancellation. E-0034 reports student F3 50/100 and π0.5 68%, with no audited board result. E-0037 finds 48/49 failed episodes regrasp without successful recovery after motion stops. E-0036 finds repeated releases and RC 47.5% versus E8 50% on 40 development cells. None measures canonical-start static endpoint transfer in this student. E-0035 tests dynamic-state relabeling."
  open: "Does static displaced-pose supervision transfer to this student's continuous-motion F3 failures better than dynamic-state supervision at equal teacher-label and deployment cost? Does the release endpoint track experimentally varied receptacle coordinates or remain anchored to a learned location?"
  reason: "A−B divided by A−C compares marginal losses and cannot identify shared failures or their cause. On each ten-cell task, A=10, B=6, C=5 with disjoint B and C failures gives an 80% reproduced share and a 40 pp paired A−B contrast with zero task variation. Six near-training releases and nine π0.5 B successes satisfy the remaining WIN clauses. Static spatial difficulty and independent motion-tracking failures therefore pass WIN together. The release threshold does not require failed moving releases to share the static bias. Low π0.5 success also cannot establish physical infeasibility, and redrawing inner poses changes the population. The 300 new episodes and projected two GPU-hours do not resolve this identification problem. The field-level reset comparison already exists, while the local answer could still redirect supervision."
  contribution: "Establishing whether static positional coverage transfers to sustained moving-receptacle placement would determine whether small-policy distillation should spend scarce teacher labels on spatial coverage or dynamic recovery states. A valid loss would retire static coverage as a substitute for dynamic supervision on F3 v10."
  repair: "Make the proposed matched-label static-displacement versus E-0035 dynamic-state training contest the decisive question, with the same head, deployment schedule, F3 cells, 60-second success and throughput. Specify the eligible strongest dynamic recipe and charge both training and evaluation arms. Keep static controls and paired release displacement as mechanism evidence. If retaining a causal grounding claim, intervene on the learned place reference independently of test motion and require a corresponding directional shift in failed releases on the same F3 cells. Preserve the original stop-pose population."
  accept_if: "Re-gate when the decisive comparison selects between the two supervision practices under matched cost, or when an independent intervention distinguishes remembered-location anchoring from concurrent static and motion-specific errors."
```

```searches
searches:
- query: "LIBERO-MAX relocation receptacle static matched endpoint event before rollout control VLA December 2026"
  where: "Web, arXiv full text, LIBERO-MAX project page and public mirror of OpenReview author responses"
  found: ["arXiv:2609.36518", "OpenReview:CHsbZrNf1T#5VOrz7DWSI"]
  conclusion: "The November 14 author response extends the reset comparison beyond cameras to all eight event types. Pooled geometry loses 26.5 pp at reset versus 32.7 during execution and 31.7 with cancellation. This updates the existing LIBERO-MAX ledger entry."
  date: "2026-12-13"
- query: "VLA moving receptacle static same destination counterfactual relocation release bias after:2026-12-12; robot placement VLA release training position bias matched static moving goal displacement endpoint counterfactual LIBERO December 2026"
  where: "Web and arXiv"
  found: ["arXiv:2611.03103"]
  conclusion: "No newer result surfaced establishing remembered release coordinates as the cause of continuous moving-receptacle losses in a small distilled student."
  date: "2026-12-13"
refs:
- id: "arXiv:2609.36518"
  title: "LIBERO-MAX: Do Robot Policies Adapt When the World Changes?"
  url: "https://arxiv.org/abs/2609.36518"
  verified: true
  checked_at: "2026-12-13"
- id: "OpenReview:CHsbZrNf1T#5VOrz7DWSI"
  title: "LIBERO-MAX author response to Reviewer 3Cvd [2/3], W2 and Q3"
  url: "https://acceptodds.com/papers/iclr2027-5119"
  verified: true
  checked_at: "2026-12-13"
  note: "Author response read through public mirror. Direct OpenReview page returned a browser verification challenge."
papers:
- id: "arXiv:2609.36518"
  title: "LIBERO-MAX: Do Robot Policies Adapt When the World Changes?"
  date: "2026-09"
  result: "Original paper uses 8,000 paired cases and fourteen policies. November 14 author response adds matched Reset, Dynamic and Dynamic-with-cancel comparisons on 800 Lite cases for three policies. Geometry losses are 26.5, 32.7 and 31.7 pp respectively."
  assumption: "Single persistent intervention. Geometry aggregates target and receptacle relocation. Extended result comes from the author response."
  endpoint: "Success difference versus matched Base in percentage points."
  open: "Continuous moving destinations, task-specific learned release locations, and matched-budget static versus dynamic supervision in small distilled policies."
  added: "2026-12-13"
```