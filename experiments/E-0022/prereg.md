# Preregistration — Does student steering weaken away from expert examples?

**In plain words.** A simulator expert can know how to act in a state the student has never seen. Query both policies on learner-visited and held-out expert approaches. The student comparison tests sensitivity to training coverage, while the expert comparison checks whether usable labels exist on learner states. [INFER]

- Type: discriminative
- Target claims: C-0014 (student steering weakens outside expert coverage), C-0023 (learner-state relabeling requires usable expert headings).
- Depends on: none
- Question: At matched approach geometry and history, does student prompt reversal weaken with distance from expert training examples, and can ExpertP supply valid headings there?

## Machine-readable predictions

```predictions
- claim: C-0014
  metric: matched_expert_minus_learner_switch_fraction
  group: decorrelated_student
  direction: above
  threshold: 0
  why: "Stronger student switching on matched held-out expert approaches would be consistent with a training-coverage deficit."
- claim: C-0014
  metric: near_minus_far_switch_fraction
  group: decorrelated_student
  direction: above
  threshold: 0
  why: "A positive matched difference would indicate weaker student steering farther from expert training examples."
```

## Hypotheses under test & predictions

| Explanation | If true | Observation against it |
|---|---|---|
| Student steering depends on expert coverage. | Student reversal is stronger on held-out expert approaches and on expert-near learner states with matched geometry. | Qualified comparisons show similarly weak steering on held-out expert approaches or precisely exclude a meaningful coverage gradient. |
| Weak steering is shared across approach states. | Student reversal remains weak across sources at comparable phase, bearings and incoming motion. | The student shows a reproducible source contrast and a matching distance gradient. |
| ExpertP can label learner approaches. | Its paired headings select both named objects on restored learner states. | ExpertP fails that check despite passing the same-horizon control on expert states. |

## Design

Use the existing single-seed decorrelated student, learner episodes on pinned resets 60–64 with rollout seed 9500, and the reset-pinned expert bank. Split expert episodes by reset before nearest-neighbor lookup or matching. Reserve held-out expert approaches as queries and exclude each query episode from its reference set. A bank self-match checks implementation only. [OBS:experiment/prereg.md] [OBS:context/selection_line_queue.md] [INFER]

Select one first eligible moving pre-close decision per episode before inspecting either policy’s counterfactual output. Verify restoration and factual student replay on learner states. Verify original expert actions on held-out expert states. Query the frozen student and ExpertP under both object names on both sources. Hold views, robot history and sampled student noise fixed for each name pair. Use the net newly executable pre-close chunk at the same horizon across sources. Verify controller scaling, object poses and at least 15° bearing separation. [INFER]

Measure nearest-neighbor distance on the same prespecified 64-dimensional agent-view object-cell feature for learner and held-out expert queries. Use the held-out expert median distance within task and layout as the prospective near/far boundary. Match sources on task, layout, chunk index, bearing separation and incoming direction. Report matching tolerances, overlap and discarded states before reading prompt outcomes. Treat feature distance as a proxy and retain a separate expert-versus-learner comparison. [INFER]

**Known-answer tests.** An identical reference feature must have zero distance. Synthetic opposed target-directed chunks must switch, and duplicated chunks must fail. Qualify the chunk horizon on held-out expert approaches using a paired switch rate of at least 0.60 and at least eight contributing tasks per layout. Report ExpertP’s learner-state rate under the identical rule. Its prior 400/400 own-bank lifts establish episode-level fidelity only. [OBS:context/selection_line_queue.md] [INFER]

## Metrics

Use the directed paired switch criterion of forward motion, positive angular preference and at least 2 mm net displacement under both prompts. Report student switch fractions by source, layout and near/far subset, continuous heading margins and estimated distance gradients. Report ExpertP fidelity separately. Use 20,000 task-cluster bootstrap draws with seed 20261201. The one historical student training seed limits checkpoint generalization. [INFER]

## Decision rule

| Outcome | Interpretation and ledger action | Next stage |
|---|---|---|
| Both student contrasts have positive lower bounds with adequate matched overlap. | Record a coverage-associated steering difference under C-0014 after audit. An observational gradient leaves causal attribution open. | S8, then S3. |
| Both upper bounds fall below a prospectively defined 10-percentage-point material difference. | Record that the matched panel excludes a gradient of that size for the chosen proxy. Smaller effects and other coverage measures remain open. | S8. |
| ExpertP provides valid learner-state headings. | Record feasibility of the labeling prerequisite under C-0023. The benefit of training on those labels remains unmeasured. | S8. |
| ExpertP fails on learner states, matching lacks overlap, intervals are wide, or restoration fails. | Record the specific limitation. Poor learner labels undermine relabeling feasibility. Failed matching or restoration leaves student coverage unresolved. | S1 for redesign. |

## Budget

- Max GPU-hours: 1, including short prospective capture if needed. Expected saved-state cost is 0.3–0.5 GPU-hours.
- Max wall-clock: 4 hours. Board time is zero. [SPEC]

## Pseudocode

```
split expert reference and query episodes by reset
restore learner and held-out expert states and verify factual actions
compute reference distances and match source panels before reading responses
query student and privileged expert separately under both names
report student contrasts, expert label validity, overlap and uncertainty
```
