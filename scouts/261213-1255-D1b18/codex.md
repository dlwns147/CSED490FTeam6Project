```gaps
gaps:
- title: "Can a better approach for the teacher make the student less likely to complete its first placement?"
  root_question: >-
    Does choosing between two physically reachable pre-grasp states using
    π0.5's continuation success reduce the compact student's first-placement
    success by at least 5 percentage points compared with choosing uniformly?
  contribution: >-
    A positive result would establish that approach quality can reverse
    between a teacher and its distilled controller even on the same scene.
    Researchers transferring manipulation skills would have reason to
    evaluate approach states with the intended downstream controller before
    using teacher success to select demonstrations or handoffs.
  source_type: "bridge (our observation x a paper's account)"
  source: >-
    observations.md:15-16, E-0032 audited hold and E-0044 p1 unaudited
    census. Teacher recovery segments yield −1.9 pp versus student-state
    labels alone, with task effects from −23 to +29 pp. Of 42 C-head
    failures, 26 have no stable first placement. Removing these observations
    removes the reason to investigate the first handoff on this student.
    arXiv:2612.08215, abstract and §1, uses spatial approach reachability to
    steer a frozen policy toward interaction states. Removing it removes
    the practical approach-selection decision.
    arXiv:2607.16506, abstract, shows that successful terminal states can
    have different downstream values. Removing it removes the strongest
    alternative to interpreting approach error alone as handoff quality.
    arXiv:2612.03777, abstract and literature.md:50-54, evaluates handoff
    selection for three different frozen policies. Removing it removes
    the closest published comparison and the need to establish an
    actual reversal on identical candidate pairs.
    Frontier rows are Goal P-B rank 1 BCall, Goal A/D1 rank 1 BCall,
    and Goal A2 controlled student-visited-state evidence.
  first_pass: >-
    Stage 1 proposed workspace anchoring versus weak relative-error
    correction. Stage 2 exposed the physical-state confound in that
    comparison and introduced the distinction between reaching a grasp
    and reaching a state from which the downstream policy can finish.
    The revised intervention crosses the continuation policy with the
    same two physically realized pre-grasp states. It tests a different
    prediction from the previously rejected teacher-value distillation
    proposal. No value model, training or demonstration filtering is
    required for this causal screen.
  thesis: >-
    New D1 explanation. Is the ordering of interaction states a transferable
    property of the manipulation task or a property of the controller
    that will execute the remaining skill?
  hypothesis: >-
    A compact policy can learn a narrower set of coupled approach,
    orientation and closure trajectories than its teacher. An approach
    state that gives the teacher greater freedom to finish can therefore
    place the student outside its own reliable continuation region.
    Across prespecified candidate pairs, using one independent teacher
    rollout per candidate to select the better state, with uniform
    tie-breaking, reduces student first-placement success by at least
    5 pp relative to uniform selection. This is a prediction about
    policy-specific ordering. The experiment cannot identify which
    internal representation produces that ordering.
  rival: >-
    The strongest simple rival is shared geometric handoff quality with
    different policy competence. Either controller may be less reliable,
    and the size of its advantage can vary arbitrarily across cells.
    Within each candidate pair both controllers weakly prefer the same
    state. Under this rival, the expected product of their signed success
    differences is nonnegative, so teacher selection cannot be worse
    than uniform selection in expectation. Foresight Residual RL already
    allows downstream state quality to matter. The additional prediction
    here is an adverse cross-controller ordering on the same pairs.
  estimand: >-
    Let T_A and T_B be teacher continuation success probabilities from
    the two states of a cell and S_A and S_B the corresponding student
    probabilities. Estimate D = −0.5 E[(T_A−T_B)(S_A−S_B)].
    This is exactly the expected advantage of uniform selection over
    one-rollout-per-state teacher selection for student first-placement
    success. Independent teacher and student continuation draws make
    the product estimator unbiased. Positive D establishes that opposing
    preferences outweigh shared preferences in this decision.
  poc: >-
    Suite v1 simulation screen. Start from the 105 Plus LIBERO-10 cells,
    with the 33 cells of tasks 3, 8 and 9 used for the first feasibility
    read. Freeze t2_l10_dagger3bcall and π0.5. Reproduce the applicable
    native baseline and audit the E-0044 first-goal classification before
    interpreting the result. For each eligible cell, use two prespecified
    approach rollouts, one per policy, stopping at a common object-relative
    pre-contact boundary before the first closure. Require the same intended
    first object, no prior target displacement or contact, collision-free
    arrival, and comparable approach progress. Define the boundary using
    development demonstrations before examining continuation outcomes.
    Preserve the full simulator and controller state and both observation
    frames for each candidate. Restore each state under both continuation
    policies, requery at the boundary with an empty pending queue in every
    arm, and use the same execution cadence for both policies in this
    diagnostic. Use independent random streams between policies, paired
    streams within policy. Score the same first native placement predicate
    held for ten consecutive ticks, with identical remaining control-step
    allowances. Record first target contact, closure alignment, secure lift
    and full episode success as secondary reads. Exclude tasks whose first
    required operation is not a placement from the defined population.
    Report approach failures outside that population separately.
    First run one continuation per policy per state, up to 420
    continuations plus approach prefixes. Estimate the product using
    independent policy draws without selecting pairs by their observed
    continuation successes. The first 33 cells determine physical
    eligibility, throughput and whether sufficient opposing outcomes
    exist to justify the full screen.
  win_kill: >-
    WIN if the lower bound of the paired task-cluster 95% interval for
    D exceeds +5 pp. This would retire teacher-only handoff selection
    for these candidate distributions and motivate student-conditioned
    approach supervision at the existing Pi inference cost.
    KILL if the upper bound is below +5 pp. This retires the proposed
    consequential net reversal for this selection rule and tested
    population. It still permits individual reversals that cancel across
    cells. An interval spanning +5 pp is inconclusive. Missing eligible
    pairs or a failed restoration control is a feasibility outcome.
    Five points is a proposed decision margin, approximately one quarter
    of the observed 18.1-point board-versus-teacher L10 difference,
    whose comparison also includes deployment differences. A subsequent
    method would require its own board contest against the incumbent.
  arithmetic: >-
    The frozen student has 9.5M INT8 encoder weights, approximately
    9.5 MB before packaging, and a 12M-parameter head with four flow
    evaluations. A hypothetical FP32 head occupies 48 MB. Actual head
    storage precision, FLOPs and energy are unverified. No deployment
    computation changes in this experiment. π0.5 is an offline diagnostic
    with the charter's measured 120.7 ms per query on an RTX 3090.
    At an assumed 25 queries per continuation, 210 teacher continuations
    require approximately 634 inference seconds, excluding rendering,
    restoration, student inference and prefixes. The four-hour readout
    and 12 GPU-hour budget require a throughput check on the first slice.
    Each one-draw cell contribution is −0.5, 0 or +0.5. With n eligible
    cells and discordant-product fraction q, an optimistic independent-cell
    95% half-width is approximately 0.98 sqrt(q/n). At n=105 this is
    4.8 pp for q=0.25 and 9.6 pp in the worst case. At n=33 the
    corresponding figures are 8.5 and 17.1 pp. Task clustering can
    widen these intervals substantially. The existing 28–35% board
    discordance concerns different heads and cannot supply q here.
    The proposed screen can resolve a large reversal, while a precise
    exclusion of a 5-point effect remains conditional on the observed
    eligibility and variance.
  counterexample: >-
    Suppose half the cells have teacher advantages of +0.8 and student
    advantages of +0.1 for A, and the other half have advantages of
    −0.1 and −0.8. Comparing aggregate policy preferences suggests
    a reversal even though every pair has shared ordering. The repaired
    product is +0.08 in both groups and D is −4 pp. The WIN threshold
    fails. Unequal policy competence, cross-task heterogeneity and
    different approach difficulty therefore cannot satisfy WIN under
    shared ordering. Independent draws are essential because correlated
    teacher-student noise could bias the product. Random finite-sample
    reversals remain subject to the prespecified interval.
  cheapest_control: >-
    Restore both policies twice from an identical state with an identical
    execution schedule and verify the boundary transition, observations,
    controller state and action queue. Then check whether simple geometric
    screening removes the adverse ordering by eliminating collision,
    unreachable and already-displaced candidates before continuation
    outcomes are seen. A restoration-dependent result is an implementation
    issue. A difference confined to geometrically invalid handoffs is
    existing reachability failure. A reversal among valid handoffs is
    the proposed boundary.
  feasibility: >-
    The missing fact is the number of cells admitting two valid first-object
    approach states with materially different continuation outcomes.
    The cheapest check is the paired prefix census and one continuation
    quartet per eligible cell on tasks 3, 8 and 9. Use the observed
    eligibility, task dispersion and runtime to decide whether the
    105-cell panel can resolve the margin. Park if that check rules
    out a decisive screen within budget.
leads:
- >-
    Stage-1 workspace anchoring. The original hand-only versus object-only
    rescue can favor the object branch under a purely relative controller
    with unequal arm tracking. Joint translation can also induce a return
    command through changed arm configuration. The attempted repair
    translates a shadow-rendered hand and object together while the
    physical plant is fixed. Camera projection, visibility and conflicting
    proprioception can still produce the predicted response under the
    rival. This contrast cannot establish learned workspace anchoring.
- >-
    Independent placement mechanism from literature.md:30-34, 129-133
    and 203-207. A securely lifted object may be held at an attachment
    transform for which the student fails to compensate. Compare
    physically successful alternative grasps and rigid-transform
    retargeting against a sign-reversed correction. Existing work already
    establishes rigid-grasp retargeting, and the current L10 census
    gives no count of teacher-solvable first-placement misses following
    secure lifts with alternative feasible grasps. Retain as a lead
    pending that damage census.
```

```searches
searches:
- query: "AIMS-VLA early approach spatial reachability interaction states, demonstration noise tickets and full-task success"
  where: "arXiv primary abstract and HTML"
  hits: ["arXiv:2612.08215 From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies"]
  open: "The approach selector serves the same frozen policy that supplied its reachability measurements. Cross-controller ordering remains unresolved."
- query: "Robot manipulation policy-specific handoff states, ranking reversal, skill chaining, downstream success, grasp and teacher-student compatibility"
  where: "Web search and arXiv"
  hits: ["arXiv:2607.16506 Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models", "arXiv:2612.03777 Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection"]
  open: "The verified results establish downstream dependence and policy-specific handoff evaluation. I could not verify an identical-candidate test for an adverse ordering transferred between controllers."
- query: "VLA LIBERO proprioception absolute pose shortcut, joint robot-object translation, counterfactual intervention and equivariance"
  where: "Web search and arXiv"
  hits: ["arXiv:2611.29068 ViewPACT: Multi-View Geometric Augmentation and Pose-Action Co-Training for Viewpoint-Robust Manipulation", "arXiv:2608.03052 How Should Vision-Language-Action Models Use Proprioceptive State?", "arXiv:2610.04616 PerturBot: Breaking Shortcut Priors in Vision-Language-Action Models with Perturbative Training"]
  open: "Proprioceptive shortcuts and viewpoint changes complicate attribution of a response to jointly translated observations."
- query: "Grasp compatibility with downstream use, self-supervised rigid trajectory adaptation, task-conditioned regrasping"
  where: "arXiv primary abstracts"
  hits: ["arXiv:2612.16579 REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation", "arXiv:2408.00178 Adapting Skills to Novel Grasps: A Self-Supervised Approach"]
  open: "The existing remedies leave the incidence of incompatible yet stable first grasps in the Pi student unresolved."
- query: "site:arxiv.org policy compatibility ranking reversals downstream robot manipulation grasps handoff terminal states after:2026-12-13"
  where: "Web search, arXiv"
  hits: []
  open: "No newer directly resolving indexed result identified at the date of the frontier refresh."
refs:
- {id: "arXiv:2612.08215", title: "From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies", url: "https://arxiv.org/html/2612.08215v1", checked: "2026-12-13"}
- {id: "arXiv:2607.16506", title: "Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models", url: "https://arxiv.org/abs/2607.16506", checked: "2026-12-13"}
- {id: "arXiv:2611.29068", title: "ViewPACT: Multi-View Geometric Augmentation and Pose-Action Co-Training for Viewpoint-Robust Manipulation", url: "https://arxiv.org/abs/2611.29068", checked: "2026-12-13"}
- {id: "arXiv:2608.03052", title: "How Should Vision-Language-Action Models Use Proprioceptive State?", url: "https://arxiv.org/abs/2608.03052", checked: "2026-12-13"}
- {id: "arXiv:2610.04616", title: "PerturBot: Breaking Shortcut Priors in Vision-Language-Action Models with Perturbative Training", url: "https://arxiv.org/abs/2610.04616", checked: "2026-12-13"}
- {id: "arXiv:2612.16579", title: "REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation", url: "https://arxiv.org/abs/2612.16579", checked: "2026-12-13"}
- {id: "arXiv:2408.00178", title: "Adapting Skills to Novel Grasps: A Self-Supervised Approach", url: "https://arxiv.org/abs/2408.00178", checked: "2026-12-13"}
- {id: "arXiv:2510.03827", title: "LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization", url: "https://arxiv.org/abs/2510.03827", checked: "2026-12-13"}
- {id: "arXiv:2608.21740", title: "CounterAlign: Counterfactual Supervision for Vision-Language-Action Models", url: "https://arxiv.org/abs/2608.21740", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.08215", title: "From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies", date: "2026-12", result: "AIMS-VLA improves π0.5 full-task success by 56.00 pp in simulation and 52.22 pp on hardware with fewer than six new demonstrations per task on average.", assumption: "A spatial reachability map can select an early approach intervention for the frozen downstream policy.", endpoint: "Full-task success on LIBERO placement grids and physical disassembly tasks.", open: "Whether high-quality approaches retain their ordering after the downstream controller is distilled.", contradicts: ""}
- {id: "arXiv:2607.16506", title: "Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models", date: "2026-07", result: "Foresight-conditioned residual RL reaches 85.6% complete assembly success against 54.5% for standard subtask residual RL.", assumption: "Continuation rollouts from terminal states supply useful downstream values for the policy used to generate them.", endpoint: "Three-phase wrench-based nut-tightening in Isaac Gym.", open: "Whether the same handoff-state ordering transfers across independently executed teacher and student continuations.", contradicts: ""}
- {id: "arXiv:2611.29068", title: "ViewPACT: Multi-View Geometric Augmentation and Pose-Action Co-Training for Viewpoint-Robust Manipulation", date: "2026-11", result: "Joint geometric supervision raises mean unseen-view success from 37.4% to 78.4% in simulation and reaches 68.1% on four physical tasks.", assumption: "Training-time camera-frame pose supervision can support image-only deployment.", endpoint: "Unseen camera viewpoints and physical manipulation.", open: "A response to translated observations may arise from projection or state dependence even when the intended grasp is object-relative.", contradicts: ""}
- {id: "arXiv:2612.16579", title: "REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation", date: "2026-12", result: "Teacher-delivered pencil starts yield 46.7% direct-use success, 89.7% with judgment and teacher regrasp, and 75.9% with autonomous VLA execution.", assumption: "Grasp suitability is conditioned on the downstream use and current attachment.", endpoint: "Simulated dexterous tool use on three tools.", open: "Whether a parallel-gripper compact policy compensates across feasible first grasps.", contradicts: ""}
- {id: "arXiv:2408.00178", title: "Adapting Skills to Novel Grasps: A Self-Supervised Approach", date: "2024-07", result: "The authors report 28.5% higher average success than the best-performing baseline over a study comprising 1,360 physical evaluations.", assumption: "Rigidly held objects allow learned trajectories to be retargeted through an estimated grasp transform.", endpoint: "Physical learned skills under novel grasp poses.", open: "Whether this established remedy addresses measurable first-placement damage in a compact RGB student.", contradicts: ""}
```

**Unverified evidence.** The census gives no eligible pre-grasp pair count, paired teacher first-goal outcomes, or handoff restoration timings. The proposed mechanism therefore remains a feasibility-dependent research candidate. The literature establishes the relevant approach-selection and downstream-value results, while the adverse cross-controller ordering remains an untested prediction. No experiments were run.