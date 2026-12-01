## Round 9 audit

### P-INFO Stage A

**Observation.** A 4 cm initial task-object displacement changed success from 91.7% to 86.7%: −5.0 points [−11.7, +1.7]. Failures rose from 5 to 8; successful trajectories were essentially unchanged in length, 240 versus 241 steps.

**Research Gap.** This endpoint assay does not measure grasp tolerance or action invariance. It also differs from P-TANGENT-R: the latter probes instantaneous responses to 0.5–1 cm interventions, whereas P-INFO allows an entire closed-loop episode to compensate for a 4 cm initial shift.

**Hypothesis audit.** “A dead-band inside grasp tolerance” is plausible but not established. The CI still includes an approximately 12-point loss, and no gripper/object geometry defines a tolerance band.

**Falsification.** The preregistered ≥10-point degradation gate failed. Therefore the defensible conclusion is:

> Under this 60-cell assay, a 4 cm initial displacement produced no statistically resolved success loss and did not authorize Stage B. Low local response was not shown to be an actionable bottleneck.

It does not show why the loss was small.

**Minimal PoC.** None: stop as preregistered. If the paper needs the dead-band mechanism specifically, it would require a fresh 0/2/4/8 cm dose-response with first-close hand–object offset and certified grasp width—not a reinterpretation of g333.

### P-XINST BCall arm

**Observation.**

- \(H_{\text{original}}=11/20=0.55\).
- \(H_{\text{swapped}}=6/20=0.30\).
- \(C=1/20=0.05\).
- The object occupying the trained target slot was lifted in 29/40 episodes overall.
- Under the A instruction specifically, the trained-slot occupant was lifted in 18/20 episodes.

**Research Gap.** H/C test causal instruction dependence, but “pure position anchoring” additionally claims that position alone explains every decision.

**Hypothesis audit.** The deployed BCall head plainly fails the grounding criterion and shows strong slot/position anchoring. However, “pure” is too strong:

- 5/40 lifts involved another object and 4/40 had no lift.
- Under B instructions, the trained-slot object was lifted in only 11/20 cases.
- The intervention identifies a trained spatial/scene slot, not necessarily an internally represented Cartesian coordinate.
- It diagnoses behavior, not the complete absence of object-name information internally.

Use:

> The BCall Object head shows no causal object-name grounding under P-XINST and is dominated by the trained target slot; changing the name produced the required A↔B switch in only 1/20 pairs.

The dagger2 result is needed only for the comparative claim about dagger2; it cannot change the BCall verdict.

The stronger teacher-bounded statement should also remain scoped: π0.5’s 30% named-object hit rate and 5/30 target lifts provide no reliable action-distillation target on these LIBERO interventions. They do not prove that every π0.5 representation or a differently trained π0.5 dataset contains zero semantic information.

## Proposed method: Privileged Causal Referent RL

### Observation

Both policies exploit the correlation “task/layout → familiar slot.” Adding more π0.5 labels preserves that correlation because π0.5 itself weakly follows the changed object name.

### Research Gap

The missing information is not more action coverage; it is an identifiable supervision signal saying which visible entity the name denotes and rewarding manipulation of that entity independently of its position.

The closest representation-level work is [RoboGround](https://arxiv.org/abs/2504.21530), which uses grounding masks as intermediate policy guidance. [InstructMove](https://arxiv.org/abs/2608.22990) makes language text-indispensable by ensuring multiple actions are visually feasible. [Informed Asymmetric Actor-Critic](https://arxiv.org/abs/2509.26000) supplies the theoretical privileged-critic mechanism. The closest counterfactual alternative is [task-context-aware imitation learning](https://arxiv.org/abs/2609.17714), which penalizes wrong object-language associations, while [MMPF/CF-Object](https://arxiv.org/abs/2608.07895) diagnoses and cleans instruction–trajectory mismatches.

POT and FOCI are relevant but less direct: [POT](https://arxiv.org/abs/2607.18016) supplies explicit role-indexed 3D object records at execution, while [FOCI](https://arxiv.org/abs/2609.08743) assumes task-relevant objects to learn relative interaction motion. Neither establishes a compact RGB policy’s name-to-object binding.

### Hypothesis

A ≤12M actor trained under independent interventions on object name and position, with simulator instance identity available only through a privileged critic and auxiliary referent loss, will learn to select the named object rather than the familiar slot.

Concrete design:

- Create the full factorial \(do(\text{name}\in\{A,B\}) \times do(\text{layout}\in\{\text{original},\text{swapped}\})\), plus continuous position randomization.
- The deployed actor sees only the existing RGB, full instruction and proprioception.
- A single instruction-conditioned query attends over the existing 7×7 visual map, producing a soft internal referent token. Simulator instance masks supervise this token during training only.
- An asymmetric critic receives object identities, poses and contacts. The actor is optimized by RL with:
  - +1 for the first certified lift of the named object;
  - −1 and termination for lifting a non-named object;
  - potential-based hand-to-named-object shaping, which preserves the terminal objective;
  - nominal BCall replay regularization to retain the manipulation primitive.
- No π0.5 action is queried on counterfactual grounding episodes.
- At deployment the critic, masks, poses and identities disappear. The learned referent attention remains inside the same Pi actor; there is no external detector or mask-to-grasp rule.

Thus the motor prior may start from BCall, but the new grounding gradient is not bounded by π0.5.

### Falsification

First impose a fixed cap of 0.5M short simulator steps. Export only if a 200-episode held-out sim P-XINST gate passes.

On the board, use the exact existing 40-cell P-XINST protocol. Grounding is shown only if all original rules pass:

1. \(H_{\text{original}}\ge75\%\), with task-bootstrap 95% CI lower bound \(>50\%\);
2. \(H_{\text{swapped}}\ge75\%\), with CI lower bound \(>50\%\);
3. \(C\ge60\%\), with CI lower bound \(>25\%\).

No-harm: run 50 fresh nominal LIBERO-Object cells per head, paired between the new actor and BCall. Require the task-cluster-bootstrap lower bound of

\[
S_{\text{new}}-S_{\text{BCall}}
\]

to be at least −5 points. Passing P-XINST while failing this margin produces a grounded but non-deployable result.

### Minimal PoC

One capped simulator fine-tune, followed—only after the sim gate—by:

- 40 new-head P-XINST board episodes;
- 50 new-head plus 50 BCall nominal paired episodes.

Total: 140 board episodes and no new π0.5 calls.

### Why not heuristic or incremental

This is not a heuristic detector pipeline: no simulator identity, mask, coordinate, object table or hand-written slot rule exists at inference.

It is also not merely “more BC.” Swapped-layout BC with π0.5 actions remains bounded by π0.5’s weak named-object choices. Counterfactual wrong-instruction losses can force the output to change with text, but cannot determine which changed action is semantically correct. The factorial semantic reward and privileged referent target supply that missing direction.

Proper baselines are:

1. Current BCall.
2. Equal-frame BC on the same swapped layouts with π0.5 action labels.
3. Equal-update counterfactual instruction augmentation/hinge loss on unchanged demonstrations.
4. Equal-environment-step asymmetric RL without the referent bottleneck/mask supervision.

Baseline 4 distinguishes the value of causal data from the privileged grounding representation itself.

## Decision table

| Item | Verdict | First experiment | Cost |
|---|---|---|---|
| P-INFO “dead-band inside grasp tolerance” | Unsupported mechanism; preregistered gate failed | None; close. Only run a displacement dose-response if the mechanism is needed | 0 |
| P-XINST BCall “pure position anchoring” | Grounding fails; strong trained-slot anchoring, but not pure | Finish dagger2 only for the comparative dagger2 claim | Already-running 40-episode arm |
| π0.5 action distillation for name grounding | Teacher-bounded under these interventions | Use only as equal-data negative baseline | No priority teacher collection |
| Privileged Causal Referent RL | Recommended non-teacher-bounded direction | Capped sim gate, then exact board P-XINST plus nominal non-inferiority | ≤0.5M short sim steps; 140 board episodes |
| Baseline pack | Required before a method claim | π0.5 swapped-layout BC, counterfactual instruction augmentation, asymmetric RL without referent supervision | Sim-screen first; board only after the proposed arm passes |