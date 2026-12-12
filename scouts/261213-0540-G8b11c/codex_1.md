```first_pass
first_pass:
- question: >-
    Does the distilled policy keep aiming for the wrist pose that worked with its
    original grasp after the object shifts in its gripper, such that correcting
    for the new grasp could recover at least 9 additional successes per 100 F3
    episodes and change what we prioritize in recovery distillation?
  source: >-
    REUSE (arXiv:2612.16579, §5.1 and Table 1) shows that the grasp delivered to a
    downstream skill can determine whether it succeeds. It leaves open whether
    the downstream controller can adapt to a different, physically usable grasp.
    The F3 motivation is E-0037 in areas.md: 48 of 49 analyzed student failures
    re-grasped after the drop and still never placed. The measured simulation
    gap was 50/100 for the student versus 68/100 for π0.5.
  rival: >-
    Area 2 frontier, on-policy distillation and teacher recovery (FastOPD and
    TILDE). The competing explanation is that the student lacks coverage of the
    transition from re-grasp to transport and placement. That account predicts
    failures even when the object is held as in a successful first grasp, with
    recovery improving after supervision on the actual post-drop states.
    The grasp-geometry account instead predicts that reversing an imposed
    object-in-gripper offset reverses the student's signed placement error,
    while π0.5 compensates by moving the wrist. FastOPD establishes supervision
    on student denoising trajectories. E-0035 is the direct local comparison
    for supervision on student-visited robot states.
  test: >-
    Branch fresh paired F3 v10 cells at the first stable post-drop lift. Keep
    the settled receptacle, wrist pose, instruction, remaining episode time and
    queue initialization fixed. Compare a sham restore, a task-matched
    successful first-grasp transform, and two stable attachment offsets of
    equal size and opposite sign within the measured re-grasp range. Verify
    that a scripted placement can complete from each geometry without another
    grasp, and report how many natural re-grasps fall outside that feasible set.
    Run the frozen student, π0.5 and the E-0035 student once available. Read
    the signed wrist and object errors at the next attempted placement,
    retaining no-attempt episodes in the success denominator. In a second
    branch from exactly the same native state, apply the simulator-measured
    attachment correction to the student's wrist targets, with an
    equal-magnitude wrong-direction correction as a control. The geometry
    account needs both the predicted sign reversal and selective rescue by
    the correct transform. A gain below 9 points on the original F3
    denominator leaves grasp geometry secondary. Rescue by E-0035 across
    transforms without the signed effect favors transition coverage. Carry
    unchanged episode prefixes into success at 60 s and successes per minute,
    including holds, and report paired task-cluster intervals. Target a frozen
    simulation screen readable within 4 hours and 12 GPU-hours. Any deployable
    follow-up must replace simulator pose with board-available inputs and beat
    the strongest validated Pi recovery student at matched median and p95
    latency and measured energy.
```

```searches
searches:
- query: "robot manipulation vision language action post grasp object in gripper transform regrasp placement object gripper relative pose visual occlusion recovery distillation 2026"
  where: "Web search and arXiv"
  hits: ["arXiv:2612.16579 REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation"]
  open: "REUSE leaves downstream execution to a specialist teacher and does not test a distilled placement controller across feasible grasps."
- query: "site:arxiv.org visuomotor robot placement causal intervention grasp choice downstream placement success transport object frame 2026 task oriented grasp"
  where: "Web search and arXiv"
  hits: ["arXiv:2609.19946 Execution-Aware Pre-Execution Ranking for Grasp-Conditioned Robotic Placement"]
  open: "Candidate ranking shows that grasp affects execution feasibility. It does not isolate a learned controller's response among feasible grasps."
- query: "policy distillation grasp-conditioned placement object in gripper regrasp held grasp policy compatibility coverage corrective pick and place 2026"
  where: "arXiv literature search"
  hits: ["arXiv:2503.05189 Persistent Object Gaussian Splat (POGS) for Tracking Human and Robot Manipulation of Irregularly Shaped Objects", "arXiv:2611.04226 DiMuRe: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution"]
  open: "Explicit pose tracking and phase-specific recovery are established. Neither result separates grasp-transform compensation from recovery supervision in a distilled student."
- query: "robot manipulation post grasp recovery placement object in gripper grasp conditioned arbitrary attachment transform after:2026-12-13"
  where: "arXiv literature search"
  hits: []
  open: "No directly relevant result newer than the frontier refresh was verified."
refs:
- {id: "arXiv:2612.16579", title: "REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation", url: "https://arxiv.org/html/2612.16579v1", checked: "2026-12-13"}
- {id: "arXiv:2609.19946", title: "Execution-Aware Pre-Execution Ranking for Grasp-Conditioned Robotic Placement", url: "https://arxiv.org/abs/2609.19946", checked: "2026-12-13"}
- {id: "arXiv:2503.05189", title: "Persistent Object Gaussian Splat (POGS) for Tracking Human and Robot Manipulation of Irregularly Shaped Objects", url: "https://arxiv.org/abs/2503.05189", checked: "2026-12-13"}
- {id: "arXiv:2611.04226", title: "DiMuRe: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution", url: "https://arxiv.org/abs/2611.04226", checked: "2026-12-13"}
- {id: "arXiv:2610.02832", title: "FastOPD: On-Policy Distillation for Lightweight VLA Deployment", url: "https://arxiv.org/html/2610.02832v1", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.16579", title: "REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation", date: "2026-12", result: "Pencil-use success was 46.7% with direct use, 89.7% with two-view judgment and teacher regrasp, and 75.9% when the VLA judged and regrasped.", assumption: "A teacher delivers the initial grasp and executes downstream use.", endpoint: "Functional task success on 698 simulated pencil starts in Table 1.", open: "Whether a compact downstream policy adapts to a stable grasp whose geometry differs from its training grasps.", contradicts: []}
- {id: "arXiv:2609.19946", title: "Execution-Aware Pre-Execution Ranking for Grasp-Conditioned Robotic Placement", date: "2026-09", result: "For the designated checkpoint, joint ranking raised top-1 success from 72.84% to 85.78% against full-pool cuMotion.", assumption: "The ranker receives grasp-placement candidates and explicit pose and geometry descriptors.", endpoint: "Top-1 placement success on covered held-out scene groups.", open: "Whether a policy fails even when a grasp admits a feasible placement trajectory.", contradicts: []}
- {id: "arXiv:2503.05189", title: "Persistent Object Gaussian Splat (POGS) for Tracking Human and Robot Manipulation of Irregularly Shaped Objects", date: "2025-03", result: "Recovered from 80% of in-grasp tool perturbations up to 30 degrees.", assumption: "Initial multiview scene capture and subsequent stereo pose tracking.", endpoint: "Physical tool-pose recovery following in-grasp perturbations.", open: "Whether equivalent compensation is learned by a compact RGB policy through recovery distillation.", contradicts: []}
- {id: "arXiv:2611.04226", title: "DiMuRe: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution", date: "2026-11", result: "Local recovery improved success from 58.68% to 77.65% under the same physical-step allowance.", assumption: "The agent can reuse a task program and invoke predefined recovery skills using phase-specific checks.", endpoint: "Complete-task success over 801 scheduled disturbed Encore development cases.", open: "Whether a verified re-grasp leaves a geometry-specific placement deficit in an end-to-end student.", contradicts: []}
```

The 9-point screen represents half of the observed 18-point student–teacher simulation gap. The decisive contrast is whether a signed geometry correction rescues placement from the **same post-drop state**. That would identify a concrete behavior for distillation to reproduce. [REUSE §5.1](https://arxiv.org/html/2612.16579v1) · [FastOPD §3](https://arxiv.org/html/2610.02832v1)