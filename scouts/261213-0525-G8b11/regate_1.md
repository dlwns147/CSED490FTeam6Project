## K1 revision — REJECT, moderate value

The revision resolves the original identification objection. The new question is consequential, and the nearest published comparisons leave it open. **The remaining blocker is that the revised selection rule can retire the better supervision practice.**

### Earlier objections

| Earlier objection | Revision and assessment |
|---|---|
| “A−B divided by A−C compares marginal losses and cannot identify shared failures or their cause.” | **Resolved.** The revised estimand is “Paired F3 v10 success at 60 s: S − D, M − max(S, D), and base-to-each.” Independent static and dynamic failures no longer invalidate the primary comparison. |
| “The release threshold does not require failed moving releases to share the static bias.” | **Resolved for the primary verdict.** The revision says “The read does not enter WIN.” SL/SR can establish sensitivity to the training distribution, although a directional shift alone cannot establish that anchoring caused the original deficit. |
| “Low π0.5 success also cannot establish physical infeasibility, and redrawing inner poses changes the population.” | **Resolved.** The teacher threshold and redraw are removed. The original 100 evaluation cells remain. |
| “The 300 new episodes and projected two GPU-hours do not resolve this identification problem.” | **Resolved for identification.** The method contest addresses the earlier problem directly. Its expanded resource requirement remains unverified. |

### Novelty and value

The closest training comparison is [LIBERO-Dynamic §4.1 and Appendix A.11–A.13](https://arxiv.org/html/2610.24579v1). Mixed π0.5 reaches 69.3% against 57.8% pretrained, but dynamic-only and mixed π0.5 receive 1,500 and 3,000 updates respectively. Neither arm tests displaced static destination supervision against equal-label dynamic-state DAgger in this student.

[Physical-Action Distillation §3.4 and Figure 4](https://arxiv.org/html/2612.14407v1) is especially relevant. It already varies which policy visits teacher-labelled states. [TILDE](https://arxiv.org/html/2610.25376v1) combines demonstration, student-state and executed recovery supervision. [FastOPD](https://arxiv.org/html/2610.02832v1) instead distils along the student's diffusion trajectory. None settles the proposed environmental coverage comparison.

The earlier LIBERO-MAX geometry numbers come from the [November 14 author response, W2/Q3](https://acceptodds.com/papers/iclr2027-5119), separately from the camera control in the original arXiv paper. They motivate the test without answering the training question.

This is a **moderate-value method question**. Static spatial coverage could replace dynamic-state collection under a constrained teacher budget. A valid loss would retire that substitution for this student and F3 distribution. The internal E-0035 experiment owns the dynamic recipe and remains running. It has no registered static-coverage comparison in the available records.

### Decisive objections

**1. Created by this revision — the selection rule contradicts its own KILL. This alone blocks adoption.**

> “If M is within ±10 of the better single arm: ship the cheaper of S and the better single arm.”

Consider sufficiently precise outcomes of S = 50%, D = 70%, M = 65%. D beats S by 20 pp, satisfying KILL-static. M is within 5 pp of D, so the quoted clause selects S if S is cheaper.

The experiment can therefore both retire and ship static supervision. This reverses the central allocation decision even with perfect measurement.

The tie rule also assumes that S is cheaper without measuring teacher collection and training costs. Equal frame counts establish the label budget, not that cost ordering.

**2. Created by this revision — the comparator can change after inspection.**

> “If it is above 30%, D already contains static coverage and the contest is confounded, so build D_moving by filtering D to moving-receptacle frames.”

The original E-0035 recipe deliberately includes post-drop recovery. Its static frames are part of the alternative whose practical value is being tested. Removing them could eliminate the very supervision that makes dynamic collection worthwhile. For example, S = 65%, full D = 80%, filtered D = 48% would reverse the decision from dynamic to static.

Keep full D regardless of its frame composition. Record that composition descriptively.

**3. Created by this revision — the expansion is not yet priced.**

> “This is projected to fit under the 12 GPU-h cap but is not measured.”

The candidate's projected 5 GPU-h for evaluation leaves **7 GPU-h** for collection and fitting. S, M, SL and SR collectively require 2.5N training-frame slots before accounting for reuse. The available HISTORY entry reports 7.90 GPU-h for E-0035 while still running. That is neither a completed recreation cost nor evidence that the remaining arms fit.

At projected discordance 0.30, the unclustered paired standard error near zero is \(\sqrt{0.30/100}=5.48\) pp, giving a normal 95% half-width of 10.7 pp before task clustering. The revised between-checkpoint paired task differences are missing in the packet. The quoted ±10–12 pp is consequently unverified. This is no basis for a precision rejection, but the 10 pp mixture decision cannot be presumed resolvable.

The cheapest feasibility check is a cost ledger using completed E-0035 collection and fitting timings, existing checkpoint availability, and reusable static-label counts. A projected total within 12 GPU-h permits the corrected contest. An excess blocks the six-arm version.

The last-repair instruction requires an empty `accept_if` when a same-budget textual correction cannot meet every objection. The decision rules are repairable without additional runs, but the resource condition remains empirical.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "cannot-fail"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-13 'LIBERO-Dynamic moving target success confounded distance from training location memorization vs latency 2026', 'arXiv 2612 on-policy distillation VLA small policy LIBERO-Plus LIBERO-PRO', 'Direct frontier checks 2611.03103, 2609.22587, 2610.25376, 2610.21522, 2611.15491, 2610.24579', and the earlier LIBERO-MAX reset comparison. Live 2026-12-13 'VLA static dynamic demonstrations equal budget moving targets static spatial augmentation on-policy distillation DAgger moving receptacle LIBERO 2026', 'VLA static position coverage vs on policy distillation matched teacher labels dynamic manipulation after:2026-12-12', and 'VLA manipulation training positions left right bias intervention shifted release endpoint static placement generalization 2026'. Opened TILDE, FastOPD and Physical-Action Distillation rollout methods."
  nearest: "arXiv:2610.24579 §4.1 and Apps. A.11–A.13, https://arxiv.org/html/2610.24579v1; arXiv:2612.14407 §3.4 and Fig. 4, https://arxiv.org/html/2612.14407v1; arXiv:2610.25376 AutoDAgger, https://arxiv.org/html/2610.25376v1; LIBERO-MAX OpenReview CHsbZrNf1T response 3Cvd W2/Q3, https://acceptodds.com/papers/iclr2027-5119. E-0035 RUNNING, E-0034 HOLD inconclusive, E-0037 DONE descriptive unaudited, E-0036 ABANDONED."
  shown: "LIBERO-Dynamic mixed π0.5 achieves 69.3% over 1,800 conditions versus 57.8% pretrained, with unequal updates for dynamic-only and mixed π0.5. PAD varies the rollout policy that supplies teacher-labelled states. TILDE includes executed teacher recovery trajectories. LIBERO-MAX author response reports pooled geometry losses of 26.5 pp at reset versus 32.7 during execution and 31.7 with cancellation. E-0035 supplies the actual F2/F3 DAgger alternative, including recovery. No cited result settles equal-label displaced-static versus full dynamic-state supervision for this 12M head at F3 v10."
  open: "Can displaced static supervision replace full E-0035 supervision or does mixed supervision improve on both at equal teacher-label budget, identical deployed head and schedule, paired F3 success at 60 seconds and throughput?"
  reason: "Earlier ratio, release-threshold and population-redraw objections are resolved by making treatment assignment the intervention and grounding secondary. Created by this revision, the decisive blocker is 'If M is within ±10 of the better single arm: ship the cheaper of S and the better single arm.' At S=50%, D=70%, M=65% with precise contrasts, KILL retires S and the mixture fallback ships S if cheaper. Created by this revision, filtering D above 30% static frames can remove effective post-drop supervision and reverse the practical ranking. Created by this revision, projected evaluation consumes 5 of 12 GPU-h, leaving 7 for collection and fitting, with no measured total. HISTORY records E-0035 at 7.90 GPU-h while running. Projected discordance 0.30 gives 10.7 pp unclustered 95% half-width near zero; paired between-checkpoint task variance is missing. No rejection on precision. The selection contradiction alone blocks even if all resource and precision conditions are met."
  contribution: "Determine whether spatially varied static teacher supervision can replace dynamic-state collection for sustained moving-destination placement under a fixed small-policy distillation budget. A win redirects teacher acquisition, while a valid loss retires static coverage as a substitute on F3 v10."
  repair: "Keep full E-0035 as D regardless of frame composition. Make winner selection mutually exclusive: a demonstrated M advantage over both singles selects M; otherwise select the demonstrated superior single, permitting lower measured collection cost to break only an established practical tie between eligible recipes. Never reinstate a defeated single through the mixture fallback. Require the selected recipe to justify replacement of the available base on paired success and throughput. Price the complete six-arm collection, fitting and evaluation against the 12 GPU-h cap using actual E-0035 timings and reusable labels. Treat SL/SR as training-distribution sensitivity evidence only."
  accept_if: ""
```

```searches
searches:
- query: "VLA static dynamic demonstrations equal budget moving targets static spatial augmentation on-policy distillation DAgger moving receptacle LIBERO 2026"
  where: "Web and arXiv full text"
  found: ["arXiv:2610.24579", "arXiv:2612.14407"]
  conclusion: "LIBERO-Dynamic compares training composition without matched π0.5 updates. PAD varies the policy generating labelled states. Neither establishes the proposed static destination coverage substitution."
  date: "2026-12-13"
- query: "VLA static position coverage vs on policy distillation matched teacher labels dynamic manipulation after:2026-12-12; VLA manipulation training positions left right bias intervention shifted release endpoint static placement generalization 2026"
  where: "Web and arXiv"
  found: ["arXiv:2610.25376", "arXiv:2610.02832", "arXiv:2612.14407"]
  conclusion: "No newer direct comparison surfaced. TILDE includes executed recovery supervision, while FastOPD's on-policy trajectory is a diffusion trajectory."
  date: "2026-12-13"
refs:
- id: "arXiv:2612.14407"
  title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers"
  url: "https://arxiv.org/html/2612.14407v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2612.14407"
  title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers"
  date: "2026-12"
  result: "Section 3.4 and Figure 4 compare teacher-only, student and mixed rollout schedules while querying the teacher on visited states. Teacher-only PAD already exceeds velocity OPD on the reported L10 and LIBERO-Plus comparisons."
  assumption: "Black-box teacher action chunks can supervise the student independently of which policy executes the action."
  endpoint: "LIBERO task success under alternative rollout schedules."
  open: "Static displaced-destination coverage versus dynamic-state relabeling at equal teacher-label count on continuous moving-receptacle placement."
  added: "2026-12-13"
```