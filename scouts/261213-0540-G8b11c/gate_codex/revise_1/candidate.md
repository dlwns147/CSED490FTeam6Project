Old id: K1 (round 1 REJECT moderate, accept_if). LAST REPAIR.
Diff: decision rule rewritten to exclude the proportional-gain rival (teacher-relative departure from proportional cue weighting on the same states) and a feasibility slice for usable attachment interventions and task-cluster precision; see the section.

## K1

**Original field decision.** Should recovery distillation explicitly preserve the teacher’s response to changes in the object’s position within a recovered grasp? The strongest rival is that the student preserves the teacher’s relative weighting of attachment and destination cues while reducing its overall feedback gain. The original decision rule could select grasp-specific training under that rival. This repair keeps the field decision and changes the test.

```gaps
gaps:
- title: "Does the recovery student selectively attenuate feedback about the object it carries?"
  root_question: >-
    After a stable F3 re-grasp, is the student's response to an attachment
    displacement at least 0.25 gain units below its response to an equivalent
    destination displacement and at least 25% below what its overall
    feedback gain would predict from the teacher?
  contribution: >-
    A positive result would establish a selective loss of attachment feedback
    on stable F3 re-lifts and justify testing whether recovery distillation
    should preserve the teacher's response across feasible grasps.
  source_type: "bridge"
  source: >-
    E-0037, stage2/observations.md:30, unaudited, supplies the population:
    48 of 49 analyzed failures re-grasped and the destination was stationary.
    REUSE, arXiv:2612.16579 §5.1 and Table 1, supplies the distinction between
    acquiring an object and being able to use the resulting grasp.
    FastOPD, arXiv:2610.02832 §3, supplies the distillation comparison:
    matching teacher actions at sampled observations leaves open whether
    the local response to a change in the observation transfers.
    Not Where You Think, arXiv:2612.03212 Fig. 3a, supplies the shared-gain
    rival and the need to separate commanded from realized correction.
  first_pass: >-
    Stage 1 entry 1 and stage 2 K1. Replaces the additive teacher-student
    interaction with a within-student gap and a same-state proportional-gain
    test. Adds a command-matched check for a shared nonlinear response.
  thesis: "D2/D3 and Area 2 recovery. Preserve grasp-dependent feedback where ordinary action matching loses it."
  hypothesis: >-
    To first order, placement error is destination position minus wrist
    position minus object-in-wrist offset. A policy that substitutes a typical
    attachment for the observed offset can track the destination yet
    under-correct when the object sits differently in the gripper.
    The claim concerns the deployed student-teacher difference. These
    comparisons do not identify which part of training or architecture caused it.
  rival: >-
    On each state i, the student may multiply both teacher gains by the same
    k_i, which can vary with phase, difficulty and task. A broader rival
    applies the same nonlinear compression to either cue's corrective
    command. Proportional scaling cannot pass the product contrast.
    A common nonlinear compression cannot produce a cue difference when
    the teacher's signed corrective commands and gripper mode are matched.
  estimand: >-
    Estimate signed central-difference gains for the destination (d) and held
    object (h), with the signs chosen so that positive always means correction.
    Let S and T denote student and teacher gains and E the task-balanced mean.
    The absolute student gap is A = E[Sd - Sh]. Define P = E[Sd * Th]
    and B = E[0.75 * Sd * Th - Sh * Td], forming products within each
    state before aggregation. With P positive, B > 0 means that attachment
    response falls more than 25% below the proportional prediction on the
    teacher-target-weighted scale. Use the product form to avoid dividing by
    a weak target gain on individual states. Interpret it only with reliable
    positive teacher responses to both cues and a positive student target
    response on the prespecified target population.
  poc: >-
    Start with ten fresh F3 v10 cells, one per Spatial task. Take the first
    stable post-drop lift before the next placement attempt, independent of
    eventual success. Confirm stable, visible, plausible signed attachment
    shifts in both deployed views. Check sham restores and seeded replay,
    lock the axis and displacement rule, and estimate usable yield,
    task dispersion and elapsed cost before opening confirmation cells.
    On each saved state render +/- versions of each cue. Replay from the
    same physical state with identical timing, proprioception and pending
    commands. Compare the incumbent 12M head and pi0.5 over the same executed
    eight-action window, using paired signs within policy and independent
    policy noise streams for cross-policy products. Log commands separately
    from realized wrist motion. Use a second, smaller displacement to check
    the local response. On independent confirmation draws, interpolate
    within the calibrated range to match the teacher's signed axial
    commands for the two cues and require the same gripper mode. Test the
    student on those renderings from the same physical state. Hold if a
    usable cue match cannot be made or if the gap only appears after
    low-level execution. Use the charter's paired task-cluster bootstrap
    with joint 95% bounds for the decision quantities.
  win_kill: >-
    WIN requires the lower bound of A above 0.25, the lower bound of B above
    zero, a reliably positive scale P, and a positive student command
    difference on the teacher-command-matched check. Prioritize testing
    attachment-response supervision. KILL the claimed selective deficit
    if a valid, adequately precise probe puts the upper bound of A below
    0.25 or the upper bound of B at or below zero. If an initially positive
    result disappears under command matching, the shared nonlinear
    response remains viable and the evidence does not select
    attachment-specific training. HOLD for intervals crossing either
    margin, weak reference response, insufficient task coverage or
    unmatched commands. If a validated E-0035 model already clears the
    deficit with ordinary supervision on fresh states, prefer that recipe
    and retire the proposed specialized training for this setting.
  arithmetic: >-
    The 0.25 absolute gain and 25% proportional shortfall are proposed
    decision margins. At an illustrative 20 mm displacement, 0.25 gain
    corresponds to 5 mm in the first executed prefix. No recovery
    percentage from another setting is used as a power assumption.
    For planning, T=(0.50,0.50) and S=(0.60,0.15) give A=0.45 and B=0.15.
    With ten task clusters, an approximate two-contrast simultaneous
    half-width is 2.69 times the task SD divided by sqrt(10). In that
    illustrative case, resolving both margins would require task SDs
    below about 0.235 for A and 0.176 for B, before allowing for the
    additional validity checks. These are required precisions, not
    measured dispersions. The confirmation cap is 100 eligible cells.
    Four views, two amplitudes, two draws and two policies give
    3,200 calls. Allow up to another 3,200 for shams and command matching.
    At the packet's nominal decision latencies this upper call count
    projects to about nine minutes of serial policy inference. Rendering,
    state collection and measured worker time govern the actual cost.
    Advance only if the pilot projects a decisive confirmation within
    four elapsed hours and 12 GPU-hours. Both visual interventions use
    identical model bytes, inference operations and action cadence within
    each policy. No board energy or exact FLOP measurement was available.
```

**Counterexample check.** The gate’s proportional example has teacher gains `(0.20, 0.60)` and student gains `(0.05, 0.15)`. It gives `A = −0.10`, `P = 0.03` and `B = −0.0075`. Both primary WIN clauses fail. Any state-dependent common multiplier gives `Sh × Td = Sd × Th` on that state, so task averaging cannot create a positive proportional-shortfall result. Equal student gains fail the absolute clause. The gate’s missed-deficit example, teacher `(0.60, 0.30)` and student `(0.55, 0.05)`, gives `A = 0.50` and `B = 0.09375`. It passes both point-estimate margins and still needs to pass the confidence and command-matching checks. For example, a shared dead zone could strongly suppress the smaller teacher command while preserving the larger one. With the teacher commands matched, that rival predicts equal student corrections and fails the command-matching clause.

**Method if the diagnostic wins.** On the same feasible post-drop renders and teacher labels, train one head with ordinary pointwise action supervision and one with the same supervision plus a finite-difference target for the teacher’s signed wrist correction across the two attachment renders. Keep architecture, exported weights budget, action cadence and inference inputs identical. Match the teacher-query, training and selection budgets, charging paired rendering and extra training operations to the recipe that uses them. The paired operation preserves the change in teacher action across a feasible grasp perturbation. Matching derivatives in distillation is established. The open question is whether matching this particular physical response improves F3 recovery after giving ordinary labeling the same data. [Sobolev Training §4.3](https://arxiv.org/abs/1706.04859)

The other intervention is to estimate the held-object pose and pass it to a retained controller. It is weaker as the first test because it changes perception and control together. The published result is available now as evidence for that rival, so reading it costs no training or board time. Reusing its recipe on F3 would require a compatible state-based placement controller and pose estimator. The published five-task comparison supplies neither an F3 row nor a measured Pi cost. Include a qualified pose-controller implementation if one is available at the deployment budget. The packet does not establish one. [Estimate, Don’t Imitate §§III–V](https://arxiv.org/html/2609.34018v1)

For any later method contest, freeze the deployed incumbent, validated E-0035, the same-render pointwise control and any other qualified cheaper or shared recipe before evaluating. Count success at 60 seconds on fresh paired F3 cells and report successes per minute with holds included. Using the stage 1 nine-point deployment target, select the paired method only if its lower paired bound clears nine points against every eligible comparator at matched board latency and energy. If the incumbent or a third recipe wins, select it. If a cheaper qualified recipe is practically tied, select the cheaper recipe. If the interval rules out nine points against any eligible comparator, retire the paired method as a deployment improvement under this budget. If the interval crosses the decision margin, retain the current deployment and record the contest as inconclusive. The feedback result plays no part in that method WIN.

```repair
repair:
- id: "K1"
  answers:
  - "Proportional scaling passed the additive WIN -> require both a 0.25 within-student gain gap and a positive same-state product contrast at a 25% relative margin."
  - "The old KILL missed large selective deficits -> use the same absolute and proportional margins for WIN and KILL, with joint bounds."
  - "A shared nonlinear gain could still mimic selectivity -> require a student command difference on independent teacher-command-matched probes."
  - "Weak teacher responses and unknown eligible coverage -> validate teacher responses and rendering before confirmation, and measure yield, dispersion and elapsed cost in ten fresh cells."
  - "Mechanism screen cannot establish deployment value -> compare against ordinary labeling on the identical renders, validated E-0035 and all other qualified recipes under matched costs."
  changed: "Same field decision. A proportional-gain test and command-matched check replace the additive contrast. A paired finite-difference training recipe follows only if the diagnostic wins."
  dropped: ""
```

```searches
searches:
- query: "visuomotor robot policy distillation directional derivative matching paired perturbations Jacobian matching feedback imitation learning robot policy DART controller"
  where: "Web search and arXiv"
  hits: ["arXiv:2609.34018 Estimate, Don’t Imitate: Reusing Differentiable State-Based Policies for Visuomotor Control"]
  open: "Retained control is a credible alternative. The reported experiment supplies no F3 or matched Pi result."
- query: "robot imitation distillation action Jacobian matching local feedback gain Sobolev training paired state perturbations after:2026-12-12"
  where: "Web search"
  hits: []
  open: "No newer indexed result found that settles the repaired comparison."
- query: "Sobolev Training for Neural Networks Czarnecki derivative target supervised 2017 finite differences imitation action difference robot distillation counterfactual pairs"
  where: "NeurIPS proceedings and arXiv"
  hits: ["arXiv:1706.04859 Sobolev Training for Neural Networks"]
  open: "Derivative supervision in policy distillation is established. Transfer to physically feasible grasp changes and F3 success remains open."
refs:
- {id: "arXiv:1706.04859", title: "Sobolev Training for Neural Networks", url: "https://arxiv.org/abs/1706.04859", checked: "2026-12-13"}
- {id: "arXiv:2609.34018", title: "Estimate, Don’t Imitate: Reusing Differentiable State-Based Policies for Visuomotor Control", url: "https://arxiv.org/html/2609.34018v1", checked: "2026-12-13"}
papers:
- {id: "arXiv:1706.04859", title: "Sobolev Training for Neural Networks", date: "2017-06", result: "Section 4.3 evaluates derivative supervision for policy distillation using held-out action prediction and distributional divergence.", assumption: "Teacher derivatives or finite-difference approximations are available during training.", endpoint: "Supervised imitation fidelity.", open: "Whether preserving a particular visual feedback response improves executed post-drop recovery.", contradicts: []}
- {id: "arXiv:2609.34018", title: "Estimate, Don’t Imitate: Reusing Differentiable State-Based Policies for Visuomotor Control", date: "2026-09", result: "Retained state-based control outperformed direct imitation across five goal-conditioned tasks and achieved 76% success in the paper's Panda transfer experiment.", assumption: "A compatible frozen differentiable state-based expert is available.", endpoint: "Goal-conditioned manipulation success in simulation and physical transfer.", open: "Eligibility and relative performance against the F3 student at measured Pi cost.", contradicts: []}
```

**Unverified.** The scout packet establishes neither usable attachment variation nor attainable precision on the repaired contrast. The ten-cell feasibility slice remains unrun. E-0035 qualification, native F3 scorer behavior and matched board energy also remain unverified. The repaired decision rule is specified, while the gate’s empirical acceptance condition remains open.
