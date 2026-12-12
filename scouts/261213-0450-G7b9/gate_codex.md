**K1 — REJECT, moderate value.** The proposed intervention already appears explicitly in VREgo. The remaining research question is whether moving-target placement creates a distinct trade-off between tracking and release commitment. The proposed WIN cannot establish that distinction.

### What the closest evidence settles

[VREgo, §§5.3–5.4, Table 6](https://arxiv.org/pdf/2611.07272) reports the precise intervention K1 proposes.

> When the gripper is closed and a chunk plans the release, the chunk is executed through the release rather than for 8 steps.

On the same retrained policy, across 100 static development layouts and four noise seeds, commitment alone raised two-move completion from 18.0% to 24.8% and eliminated persistent holding. The subsequent placement rules used privileged information. The commitment rule itself is already demonstrated separately.

The stronger continuity rival also has direct evidence. [What Makes a VLA Reactive?, Fig. 2b and RQ4](https://arxiv.org/abs/2611.15491) reports 71% conveyor success at execution horizon five for a checkpoint reaching 64–69% with adaptation. Its results give no reason to expect the best uniform horizon to be sixteen.

A further competitor, [IGAC, §3 and Fig. 5](https://arxiv.org/pdf/2612.16123), explicitly uses gripper transitions and interaction evidence to adapt execution length. It sometimes shortens execution near interaction. Its multiple candidate predictions make Pi cost eligibility an open question.

### Why WIN fails

Consider a policy whose arm corrections repeatedly disrupt the final descent. Its predicted chunks contain an opening after step eight because each predicts a completed descent. Replanning interrupts that descent, and the next chunk predicts another eventual opening.

Executing through the opening preserves the arm trajectory. Uniform E16 also preserves some descents but sacrifices tracking during approach. This produces a perfectly possible result:

| Proposed measurement | Continuity rival |
|---|---:|
| Qualifying place failures | 70% |
| Release commitment gain | +16 pp |
| Uniform E16 gain | +5 pp |
| Oracle velocity gain | +20 pp |

Given a sufficiently precise commitment estimate, every WIN condition passes. The oracle can even outperform commitment because WIN places no restriction on its result. The mechanism remains unresolved.

### Feasibility

The proposed main comparison has 200 paired cells. At assumed 30% discordance and a 12-point gain, the paired standard error is approximately 3.78 pp, giving an independent-cell 95% half-width of 7.4 pp. The task-cluster interval requires the ten task-level differences, which are missing in the packet. The uniform-horizon discrimination also requires the covariance between paired contrasts.

The 1,100 episodes plus a possible 34-episode logging rerun project to 6.5–9.5 GPU-hours, within the charter cap. These are proposal estimates. The rejection rests on causal identification, independently of precision or cost.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival, association-as-mechanism"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-13 searches 'action chunking frequent replanning never commits gripper release postponed receding horizon indecision moving target placement policy', 'VLA dynamic manipulation moving target placement velocity history anticipation action chunking moving receptacle benchmark', 'visuomotor policy moving target tracking lag error velocity unobservable single frame observation history frame stacking VLA dynamic manipulation 2026'. Extended 2026-12-13 with gripper state transition adaptive chunking, execute through event, gripper action lock, replan suppression, VREgo stacking commitment code, moving receptacle deferred release after:2026-12-12. Read VREgo §§5.3–5.4/Table 6, 2611.15491 Fig. 2b/RQ4, DVAC execution rule and IGAC §3/Fig. 5."
  nearest: "arXiv:2611.07272 §§5.3–5.4 and Table 6, especially the Commitment rule. arXiv:2611.15491 Fig. 2b/RQ4. arXiv:2612.16123 §3/Fig. 5. Internal E-0034 HOLD/inconclusive, E-0033 HOLD, E-0035 running. C-0045 transport stall and C-0047 premature release hypothesized. No matching killed parent or revive_if located."
  shown: "VREgo already executes through predicted release instead of eight steps. On its retrained 40-take static stacking policy, 100 layouts averaged over four noise seeds, this changes completion 18.0 to 24.8 and never-opening failures 5.5 to zero, without another policy inference. The privileged placement rule comes later. The reactive-VLA study reaches 71% conveyor success with horizon five on the same checkpoint reaching 64–69% with steering. IGAC already conditions adaptive horizons on gripper events and interaction feedback. E-0034 establishes a sim deficit against pi0.5 and 34/54 place-phase failures, without identifying their cause. Its reported 50% on 100 cells and 54 failures need denominator reconciliation. E-0035 tests teacher-label coverage, with no completed outcome in the packet."
  open: "Whether protecting a scheduled gripper opening while retaining fresh arm corrections improves moving-receptacle placement beyond preserving the arm trajectory alone, velocity compensation and cost-eligible adaptive execution on the same F3 cells."
  reason: "The operation is an existing published rule. The potentially valuable dynamic explanation fails identification. A continuity-limited arm repeatedly replans before completing its descent, predicts opening after the prefix, and benefits from uninterrupted descent. Uniform E16 loses approach reactivity. Thus 70% qualifying stalls, +16 pp commitment and +5 pp E16 satisfy WIN even if oracle feedforward gains +20 pp. WIN never constrains the oracle result. The 200-cell paired SE is 3.78 pp at assumed discordance 0.30 and effect 0.12. Task-cluster precision and contrast covariance are missing in packet. The projected 6.5–9.5 GPU-h including optional logging fits the cap. Neither issue determines rejection."
  contribution: "Establishing whether a discrete release commitment can preserve placement reliability while the arm continues tracking would determine whether dynamic controllers should schedule gripper events independently of arm replanning. A valid loss would retire that separation for the deployed F3 head."
  repair: "Replace the published whole-chunk rule as the research contribution with a causal comparison that separates gripper commitment from arm continuity. From identical eligible states cross scheduled opening versus replanned opening with committed versus freshly corrected arm motion, preserving the event time and execution clock. Require evidence that protecting the opening adds value beyond uninterrupted arm motion and that the velocity remedy cannot explain the selected deployment advantage. Compare the resulting deployable method against the strongest cost-eligible adaptive-horizon alternative, including DVAC or IGAC if feasible, and use E-0035's incumbent if it closes the deficit. A straightforward VREgo transfer belongs on the project track."
  accept_if: "Re-gate when the proposed contrasts distinguish release commitment from selective arm continuity and tracking compensation, with a decision rule that can select or retire the independent gripper intervention on F3."
```

```searches
searches:
- query: "robot manipulation gripper adaptive chunking gripper state transition execute through event lock gripper action chunk replan suppression"
  where: "Web and arXiv full text"
  found: ["arXiv:2612.16123 How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies"]
  conclusion: "IGAC already uses gripper-switch evidence, wrist feedback and action disagreement to choose execution horizons. It does not establish independent release commitment on a moving receptacle."
  date: "2026-12-13"
- query: "VREgo stacking commitment release rule; moving receptacle replanning gripper deferred release VLA after:2026-12-12"
  where: "Web, arXiv full text §§5.3–5.4 and Table 6"
  found: ["arXiv:2611.07272 VREgo"]
  conclusion: "The exact execute-through-release operation is separately ablated. The published static-task gain from commitment alone is 6.8 percentage points on the rewritten-record policy. No newer result settling the F3 comparison surfaced."
  date: "2026-12-13"
refs:
- id: "arXiv:2612.16123"
  title: "How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies"
  url: "https://arxiv.org/pdf/2612.16123"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2612.16123"
  title: "How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies"
  date: "2026-12"
  result: "IGAC selects unchanged action prefixes using event-weighted disagreement and interaction evidence. LIBERO-Spatial averages 21.3 calls per episode versus 28.8 at fixed horizon four and 9.7 at twelve. Figure 5 illustrates successful interaction-sensitive shortening."
  assumption: "Parallel action candidates, gripper feedback, wrist-image features and a fitted interaction-state model are available."
  endpoint: "Manipulation success and inference calls per episode."
  open: "Matched Pi latency, moving-receptacle placement and independent protection of predicted releases."
  contradicts: "Gripper-event-aware execution scheduling alone constitutes a new mechanism."
- id: "arXiv:2611.07272"
  title: "VREgo: Consumer VR Headsets for Learning Robot Manipulation from Egocentric Demonstrations"
  date: "2026-11"
  result: "Full-text correction to the existing map entry. Section 5.4 and Table 6 isolate commitment through predicted opening, raising two-move completion from 18.0 to 24.8 and eliminating persistent holding before privileged placement corrections."
  assumption: "Static staging benchmark, 40-take policy retrained on rewritten demonstrations, 100 shared development layouts and four noise seeds."
  endpoint: "Both placements completed and classified failure counts."
  open: "Moving receptacles, unchanged distilled policy and separation of gripper timing from arm continuity."
  contradicts: "The commitment intervention itself requires simulator object positions or was evaluated only in the final combined recipe."
```