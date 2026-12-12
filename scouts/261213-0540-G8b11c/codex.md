```gaps
gaps:
- title: "Does a distilled placement policy control the wrist or the object it carries?"
  root_question: >-
    When a recovered grasp changes the object's position relative to the wrist,
    does the student respond at least 25 percentage points less to that change
    than to an equivalent displacement of the destination, making object-relative
    control a priority for recovery distillation?
  contribution: >-
    A compact policy can retain feedback about the destination while losing
    feedback about the carried object's position within the grasp. A positive
    result would give recovery-distillation researchers a specific control
    capability to preserve and a counterfactual test for its transfer.
  source_type: "bridge"
  source: >-
    Area 2 frontier, FastOPD (arXiv:2610.02832, §3, Eq. 6): on-policy matching
    supervises the action distribution at a conditioning observation. Removing
    this source loses the question of which observation-dependent feedback
    transfers through distillation.
    REUSE (arXiv:2612.16579, §5.1, Table 1): the grasp delivered to a downstream
    skill changes its success, and the downstream teacher sometimes corrects
    the grasp itself. Removing this source loses the distinction between
    acquiring an object and having a controller that can use the resulting grasp.
    E-0037 (stage2/observations.md:30, unaudited): 48/49 analyzed student
    failures re-grasp with a subsequently static destination. Removing it loses
    the specific recovery population and the opportunity to remove target motion
    as a competing explanation.
    E-0036 (line 29, development probe): release errors have task-dependent
    signs and repeated release attempts persist. Removing it loses the reason
    to cancel task-specific wrist biases with symmetric interventions.
    Not Where You Think (arXiv:2612.03212, abstract): measured correction can
    be slow after hand perturbations. Removing it loses the strongest simple
    rival to selective feedback loss and the need to match correction time.
  first_pass: >-
    Stage 1 entry 1, grasp geometry after re-grasp. The original signed landing
    error and corrective wrist intervention were insufficient. A controller
    following a fixed wrist trajectory would generate both effects mechanically.
    Stage 2 replaces that test with an intervention on what the policy sees,
    holding the physically executed state fixed. The primary claim is selective
    feedback sensitivity. The earlier nine-point success recovery remains a
    downstream deployment target.
  thesis: >-
    New, serving D2 and D3 and Area 2 recovery. Does recovering a student's
    action distribution also recover the teacher's responses to physically
    equivalent placement errors?
  hypothesis: >-
    Let w be wrist position, a the world-frame object offset from the wrist,
    and g the plate position. Object-relative control responds to g-w-a.
    A controller using the typical training attachment a0 instead responds
    to g-w-a0. At matched error magnitude and time, the latter responds to
    moving g while underresponding to moving a in the opposite direction.
    Predict a student excess sensitivity to destination displacement over
    attachment displacement at least 0.25 greater than the teacher's excess
    sensitivity, measured as a fraction of imposed displacement corrected
    during the executed prefix.
  rival: >-
    A generally weak feedback controller, including one that often remains
    in the wrong task phase, applies a small gain to the true relative error.
    It predicts comparably weak responses to both ways of creating the same
    error. Generic visual difficulty shared with the teacher also predicts
    little student-specific difference. A concrete rival outcome is student
    destination/attachment gains 0.15/0.12 and teacher gains 0.55/0.50.
    The student is much weaker overall, yet the primary contrast is -0.02.
  estimand: >-
    For each eligible state and policy p, measure Gp,target as the signed
    difference in wrist displacement between rendered plate positions +d
    and -d, divided by 2d. Measure Gp,held analogously with the rendered
    carried object displaced -d and +d, so the required correction has the
    same sign. Project the actual wrist displacement onto the intervention
    axis. Estimate D = mean[(Gstudent,target - Gstudent,held) -
    (Gteacher,target - Gteacher,held)], averaging within task and then across
    tasks. This is the causal effect of changing which visual component
    supplies an equivalent placement error on executed feedback.
  poc: >-
    Suite v1 simulation screen. Start with one fresh F3 v10 initialization per
    Spatial task, then expand toward 100 paired episode cells if feasible.
    Save the first stable post-drop re-lift before the next placement attempt,
    without conditioning on ultimate success. The historical count of 48
    re-grasping failures establishes potential supply. The number of eligible
    fresh states is unknown.
    First check whether natural stable re-grasps exhibit sufficient attachment
    variation to render two physically plausible positions with distinguishable
    changes in the student's actual camera inputs. Use the observed range of
    stable grasps and a deterministic, predeclared axis and displacement rule.
    Check visibility, contact plausibility, and collision-free held positions
    before querying either policy. Record exclusions and task coverage.
    From each state render four synchronized counterfactual observations,
    changing only the plate or the held object in both views. Preserve robot
    proprioception, instruction, timing, random draws and physical simulator
    state. Execute the resulting eight-action prefixes from identical physical
    clones at 50 ms per tick, using a common observation-to-action delay and
    identical pending commands. Include openings and early drops. Verify a
    sham re-render and the policy's preprocessing before interpreting a null.
    Run the incumbent t2_ours_para_t and π0.5 on the same states, with the
    teacher seed actually delivered to the server. Repeat the contrast for
    E-0035 if it becomes the validated incumbent. Read the four component
    gains, wrist trajectories, release commands, and signed object errors.
    Use the charter's paired task-cluster bootstrap, 20,000 draws,
    seed 20261201, two-sided 95% intervals.
  win_kill: >-
    WIN when the lower confidence bound for D exceeds 0.25, the student's
    destination response is positive, and the teacher exhibits positive
    attachment compensation. These directional checks exclude a contrast
    driven solely by a teacher moving away from the destination or a student
    generally moving in the wrong direction. Prioritize paired supervision
    on distinct feasible grasps that require different wrist actions for
    the same object destination. KILL when the upper bound for D is below
    0.25 with valid visual interventions and a responsive teacher. Retire
    a large student-specific attachment feedback deficit as the explanation
    on these states and retain ordinary recovery-state supervision as the
    practical comparator. Otherwise HOLD.
    Counterexample test: a fixed wrist program gives zero student gains,
    and a teacher with equal 0.50 gains gives D=0. Both the numerical WIN
    and positive student destination condition fail. The weak-feedback
    example above fails the numerical WIN. A shared visibility asymmetry
    of 0.40 in both policies also gives D=0. A student-specific inability
    to resolve the held object's displacement could satisfy WIN. That is
    a genuine loss of visual feedback under the stated claim, and it leaves
    the location of the loss within the encoder or head unresolved.
    A positive test alone does not establish a recovery success improvement.
    A subsequent board contest would compare grasp-conditioned supervision
    against the strongest validated E-0035 or incumbent recovery recipe,
    using native observations, matched training and selection budgets,
    matched board cost, and the original 60-second endpoint.
  arithmetic: >-
    The 0.25 margin is a proposed decision threshold, equivalent to 5 mm
    of differential correction for an illustrative 20 mm displacement.
    Actual admissible displacement must come from the feasibility check.
    The stage-1 nine-point target was half of the reported 18-point F3
    simulation gap, not an effect size borrowed for this sensitivity test.
    With 100 eligible states, four interventions and two policies require
    800 policy calls and at most 6,400 executed prefix ticks, plus sham
    checks and state collection. At the charter's 120.7 ms π0.5 and
    approximately 50 ms student decision times, the 400 calls per arm
    represent approximately 68 seconds of nominal combined inference.
    Simulation, rendering and state acquisition dominate the uncertain cost.
    Reserve at most 12 GPU-hours across at most four GPUs, staging the first
    ten cells within the four-hour cycle. Both student interventions use
    the same 9.5M int8 encoder, approximately 9.5 MB of raw weights, and
    the same 12M four-step head. Intervention inference and parameter costs
    are identical within policy. Teacher inference is a diagnostic reference.
    Head storage precision, exact FLOPs and board energy were not verified.
    With ten task clusters, an approximate 95% half-width is
    2.262 times the standard deviation of task contrasts divided by sqrt(10).
    A task SD of 0.20 gives approximately 0.143, while 0.35 gives 0.250.
    These are planning scenarios. Estimate dispersion in the feasibility
    slice and report HOLD if the available task population cannot resolve
    the margin. Repeated attempts within an episode do not increase the
    independent task count.
```

```searches
searches:
- query: "2026 robot imitation learning policies post grasp placement offset gripper object frame compensate grasp variation equivariance placement learned policy local frame arxiv"
  where: "Web search and arXiv"
  hits: ["arXiv:2612.03212 Not Where You Think: Which Steps Matter to Robot Policies"]
  open: "Hand perturbations establish slow correction. They leave the relative contribution of carried-object and destination feedback unresolved."
- query: "2026 LIBERO Spatial placement bowl plate success on predicate repeated fails after grasp inside on top robosuite contact stable placement"
  where: "Web search and upstream LIBERO issue tracker"
  hits: ["LIBERO issue 157 Success predicates: site-region In() skips contact, orientation unchecked, no dwell (audit of 130 tasks)"]
  open: "The upstream issue raises a scoring concern. Its applicability to the project's modified F3 environment is unverified."
- query: "2026 VLA policy repeated failures stochastic retries noise correlation repeated same mistake reset robot policy history recovery diffusion manipulation"
  where: "Web search and arXiv"
  hits: ["arXiv:2607.01111 FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement", "arXiv:2612.16143 Visual State-Attention Stagnation for Detecting and Escaping VLA Failures"]
  open: "Both supply existing remedies for repeated failures. Whether either applies when an agent repeatedly completes substantial re-grasp motions is unresolved."
- query: "object goal perturbations VLA causal sensitivity target vs gripper position translation equivariance LIBERO manipulation counterfactual closed loop 2026"
  where: "Web search and OpenReview"
  hits: []
  open: "No verified comparison of opposite attachment and destination displacements at the same post-drop lift."
- query: "object in hand placement 2026 robot visuomotor policy grasp variation grasp-aware end effector object-centric control transport error policy compensation object pose goal"
  where: "Web search"
  hits: []
  open: "No verified study resolving teacher-to-student transfer of attachment feedback on these units."
refs:
- {id: "arXiv:2612.03212", title: "Not Where You Think: Which Steps Matter to Robot Policies", url: "https://arxiv.org/abs/2612.03212", checked: "2026-12-13"}
- {id: "arXiv:2607.01111", title: "FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement", url: "https://arxiv.org/abs/2607.01111", checked: "2026-12-13"}
- {id: "arXiv:2612.16143", title: "Visual State-Attention Stagnation for Detecting and Escaping VLA Failures", url: "https://arxiv.org/abs/2612.16143", checked: "2026-12-13"}
- {id: "LIBERO:issue157", title: "Success predicates: site-region In() skips contact, orientation unchecked, no dwell (audit of 130 tasks)", url: "https://github.com/Lifelong-Robot-Learning/LIBERO/issues/157", checked: "2026-12-13"}
papers:
- {id: "arXiv:2607.01111", title: "FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement", date: "2026-07", result: "Reports average gains of 17.6% in simulation and 11.7% on real robots over the standard diffusion policy.", assumption: "Previous failed behavior supplies preference data and local action exploration can discover successful alternatives.", endpoint: "Manipulation success during test-time recovery in simulation and hardware.", open: "Whether repeated placement errors persist because the policy lacks information about the carried object's geometry.", contradicts: []}
- {id: "arXiv:2612.16143", title: "Visual State-Attention Stagnation for Detecting and Escaping VLA Failures", date: "2026-12", result: "Evaluates failure detection with four VLA policies and introduces training-free amplification of visual state changes. Numerical recovery gains were not verified.", assumption: "Ineffective loops exhibit small changes in visual state and action-related attention across decisions.", endpoint: "Failure detection and escape from stagnating VLA actions.", open: "Whether the detector covers repeated full-motion re-grasp cycles with substantial intervening visual changes.", contradicts: []}
```

**Leads**

- **Retry dependence.** E-0036 and E-0037 motivate testing whether successive placement attempts reproduce a persistent spatial error. FAR already adapts behavior from failed attempts, and VSAS already detects stagnant loops. A fresh-noise versus replayed-noise comparison would still confound exploration with physical state changes across attempts. I found no decisive independent contrast that establishes a new mechanism. [FAR](https://arxiv.org/abs/2607.01111) · [VSAS](https://arxiv.org/abs/2612.16143)
- **Recovery-data coverage.** E-0032 reports an audited −1.9-point difference with a [−10.7, +7.1] interval for teacher recovery segments on LIBERO-10. Its population differs from F3. E-0035 remains the relevant local test of ordinary post-drop supervision.

**Unverified evidence**

The decisive feasibility fact is whether natural F3 re-grasps provide enough visible, mechanically plausible attachment variation for the paired intervention. The cheapest check is to inspect the first stable re-lift in ten fresh cells and render both signed alternatives through the deployed preprocessing. If that variation is absent, park the proposal. If present, proceed with the paired feedback test.

The upstream LIBERO scorer concern also needs checking against the actual F3 predicate before interpreting placement failures. The reported 48/49 count establishes repeated grasp acquisition, while the stability and geometry of those grasps remain unverified. [LIBERO issue 157](https://github.com/Lifelong-Robot-Learning/LIBERO/issues/157)