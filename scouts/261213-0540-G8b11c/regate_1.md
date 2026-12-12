**K1 — REJECT, moderate value.** The revision fixes the original proportional-gain counterexample. The new command-matching test still permits a shared nonlinear controller to satisfy WIN. That objection independently blocks adoption.

### Round-one objections

| Objection | Assessment |
|---|---|
| “The proposed WIN admits a controller with no attachment-specific loss.” | **Resolved for proportional scaling.** The revision requires “A = E[Sd - Sh]” and “B = E[0.75 * Sd * Th - Sh * Td]”. Under the proposed state-dependent multiplier, \(B=-0.25P<0\) whenever the reference scale is positive. |
| The old KILL could retire a genuine selective deficit. | **Resolved.** The revised symmetric margins give the earlier missed-deficit example \(A=0.50\) and \(B=0.09375\). Both point estimates clear their respective margins. |
| “Eligible yield and paired task dispersion are missing in packet.” | **Still open.** The revision specifies a ten-cell pilot but explicitly reports that it remains unrun. Its planning calculations establish required precision only. |
| The diagnostic did not establish deployment improvement. | **Resolved as a claim boundary.** The revision separates its diagnostic conclusion from the subsequent matched-cost board contest and gives ordinary supervision the same rendered data. |

### Decisive new objection

**Created by this revision.** The new clause requires the experiment to “match the teacher's signed axial commands for the two cues and require the same gripper mode.”

Matching one projection leaves the rest of the corrective command free to differ. A common vector-valued motor dead zone can therefore satisfy every numerical WIN requirement.

Consider a deterministic example with identical gripper modes, normalized displacement of one and symmetric signed interventions. Let the student's response to either teacher command vector \(v\) be

\[
f(v)=\max(0,1-0.25/\|v\|)\,v.
\]

This controller subtracts the same fixed magnitude from every movement, regardless of which visual cue produced it. Assume faithful linear execution over the prefix.

| Probe | Teacher command | Student axial correction |
|---|---:|---:|
| Destination | (0.60, 0.80) | 0.45 |
| Attachment | (0.30, 0) | 0.05 |
| Destination, half displacement | (0.30, 0.40) | 0.15 |
| Attachment, original displacement | (0.30, 0) | 0.05 |

The original-amplitude probes yield \(A=0.40\), \(P=0.135\), and \(B=0.07125\). The command-matched probes have identical teacher axial corrections of 0.30 and a positive student difference of 0.10. Identical task means would clear the confidence requirements.

The mechanism contains no cue-specific attenuation. The proposed rule nevertheless prioritizes attachment-specific supervision. The shared motor transformation should remain the live explanation in this example. This reverses the training-allocation decision.

An adequate correction must match the teacher's complete corrective command trajectories or bound the response difference attributable to their residual mismatch under a specified class of common transformations. Matching mean commands also requires care with stochastic policies because nonlinear transformations need not commute with averaging.

### Novelty and feasibility

The closest additional precedent is [TaSIL, Appendix C, Figure 3](https://arxiv.org/pdf/2205.14812). It already evaluates finite-difference derivative matching against behavior cloning and explicit Jacobian matching. One random difference direction matches explicit Jacobian performance on Walker2d and HalfCheetah. Its experiments vary the number of difference vectors and evaluate normalized MuJoCo reward.

[Sobolev Training §4.3](https://arxiv.org/pdf/1706.04859) establishes derivative supervision in Atari policy distillation. [Estimate, Don't Imitate §§III–V](https://arxiv.org/html/2609.34018v1) establishes a retained-controller alternative across five manipulation tasks. Neither result decides whether a specific recovered-grasp response deserves preservation in this compact policy under the F3 deployment budget. TaSIL makes the generic training operation established, leaving the selective-feedback diagnosis as the substantive contribution.

The revision's arithmetic is reasonable. Its 6,400-call allowance projects to 546.24 seconds of inference at the supplied latencies. The illustrative simultaneous precision requirements are approximately 0.235 task SD for \(A\) and 0.176 for \(B\). These exclude additional validity conditions. The actual eligible yield, joint dispersion, command-match coverage and elapsed worker cost remain unknown.

The last-repair `accept_if` is empty because a wording or estimator correction alone cannot establish the outstanding empirical feasibility condition.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused the round-one 2026-12-13 searches on post-grasp placement, grasp-offset compensation, counterfactual visual feedback, action Jacobians and FastOPD, and the previously inspected HISTORY, experiment index, claims, graveyard, outcomes and literature records. Reused the revision's 2026-12-13 searches on Sobolev training, directional derivative matching and retained state-based control. Additional live search 2026-12-13: 'robot imitation feedback Jacobian matching derivative policy distillation Taylor imitation learning TaSIL finite differences teacher student manipulation' and 'visuomotor policy feedback cue gain matching nonlinear command distribution target visual perturbation grasp student distillation after:2026-12-12'."
  nearest: "arXiv:2205.14812 TaSIL, MuJoCo experiments and Appendix C Fig. 3; arXiv:1706.04859 Sobolev Training §4.3; arXiv:2609.34018 Estimate, Don't Imitate §§III–V; arXiv:2612.03212 Fig. 3a and commanded/realized correction definitions; arXiv:2612.16579 §5.1 Table 1; FastOPD arXiv:2610.02832 §3 and Tables 2–5. Internal E-0037 done unaudited, E-0036 abandoned, E-0035 running, E-0034 HOLD, C-0054/E-0032 audited HOLD."
  shown: "TaSIL establishes finite-difference matching of expert policy derivatives and evaluates 1, 5, 10 and 50 directions against ordinary BC and explicit Jacobian supervision on MuJoCo reward. Sobolev Training establishes policy derivative supervision on Atari. Estimate, Don't Imitate establishes retained differentiable control as an alternative on five manipulation tasks. None evaluates grasp-specific feedback transfer on stable F3 re-lifts at matched Pi cost. E-0037 establishes repeated re-grasp among selected failures, with no eligible-intervention count. E-0035 has no validated result in the packet. No parent already owns the revised contrast."
  open: "Whether the deployed student's attachment response departs from a shared motor transformation of teacher feedback on feasible post-drop observations, and whether preserving that response subsequently beats identical-render pointwise supervision and qualified deployment alternatives."
  reason: "The original proportional-scaling objection is resolved by B = −0.25P under state-dependent common scaling, and the revised KILL uses the same margins as WIN. Created by this revision: 'match the teacher's signed axial commands for the two cues and require the same gripper mode' leaves orthogonal commands unmatched. A shared radial dead zone f(v)=max(0,1−0.25/||v||)v applied to teacher destination (0.60,0.80) and attachment (0.30,0) gives student axial gains 0.45 and 0.05 under linear realization. A=0.40, P=0.135 and B=0.07125. Halving the destination probe matches the teacher's axial attachment command at 0.30, yet the student gives 0.15 versus 0.05. Identical task means pass all numerical bounds under a cue-independent transformation. This independently reverses the decision to prioritize attachment supervision. Still open: usable yield, joint precision and matching feasibility were specified but remain unmeasured. Planning SD limits 0.235 and 0.176 and projected 546.24 seconds of policy inference do not establish feasibility. The subsequent board contest appropriately separates deployment selection from the diagnostic result. The question retains moderate value because a valid diagnosis changes recovery-supervision priorities."
  contribution: "Establishing that attachment feedback is selectively lost beyond a common motor transformation would justify testing grasp-dependent derivative supervision, while a valid negative result would retire that specific recovery priority on stable F3 re-lifts."
  repair: "Exclude shared nonlinear motor transformations by matching complete teacher corrective command trajectories, including nonaxial components, with comparable stochastic command distributions, or derive a conservative bound on the possible student difference from residual mismatch under an explicit common-response model. Require the matched student difference to exceed that bound. Establish eligible matching coverage, joint task-cluster dispersion and elapsed cost in the proposed feasibility slice before confirmation. Preserve the separate same-render and qualified-incumbent deployment contest."
  accept_if: ""
```

```searches
searches:
- query: "robot imitation feedback Jacobian matching derivative policy distillation Taylor imitation learning TaSIL finite differences teacher student manipulation"
  where: "Web and arXiv, MuJoCo experiments and finite-difference appendix"
  date: "2026-12-13"
  found: ["arXiv:2205.14812 TaSIL: Taylor Series Imitation Learning"]
  conclusion: "Finite-difference matching of expert policy derivatives is established, including closed-loop benchmark comparisons. A physically selected grasp perturbation and matched-cost recovery comparison remain open."
- query: "visuomotor policy feedback cue gain matching nonlinear command distribution target visual perturbation grasp student distillation after:2026-12-12"
  where: "Web and arXiv"
  date: "2026-12-13"
  found: []
  conclusion: "No newer verified result settled the revised feedback comparison."
refs:
- id: "arXiv:2205.14812"
  title: "TaSIL: Taylor Series Imitation Learning"
  url: "https://arxiv.org/pdf/2205.14812"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2205.14812"
  title: "TaSIL: Taylor Series Imitation Learning"
  date: "2022-05"
  result: "First-order derivative supervision improves sample efficiency on challenging MuJoCo environments. Appendix C Fig. 3 finds a single random finite-difference direction sufficient to match explicit Jacobian supervision on Walker2d and HalfCheetah."
  assumption: "Expert derivatives or action evaluations at nearby perturbed states are available for training."
  endpoint: "Expert-normalized closed-loop reward across trajectory budgets and finite-difference direction counts."
  open: "Whether a physically targeted attachment-response derivative improves F3 recovery over identical-render pointwise supervision at matched teacher, training and Pi deployment costs."
```