```first_pass
first_pass:
  - question: "On LIBERO-10, can a small policy close a substantial part of its gap to π0.5 by imitating first-subtask actions selected for the student's ability to finish the episode? This tests frontier A rank 1, the deployed BCall student, and A2 rank 3, teacher-rollout behavioral cloning."
    source: "Foresight Residual RL (arXiv:2607.16506, insertion and full-task results) shows why successful demonstrations can supply poor supervision for a later action. Isolated insertion rose from 45.7% to 92.2%, yet full-task success was 54.5% against 54.9% for end-to-end π0. VLAs Execute, Code Recovers (arXiv:2611.32245, 64 ordered LIBERO-Goal skill pairs) shows that the physical state left by one skill affects the next. The open question is whether the teacher and its distilled student favor different successful handoffs on native LIBERO-10 episodes."
    rival: "The frontier's strongest rival is inadequate coverage of states visited by the student. Teacher corrections on those states should suffice if handoffs that π0.5 can finish are also good choices for the student. The proposed mechanism predicts a decision-relevant disagreement: from the same start, two teacher prefixes achieve the same first subgoal, yet choosing between them by student continuation success improves final student success over choosing by teacher continuation success."
    test: |
      First run π0.5 and the deployed t2_ours_para_t head on paired initial states across all ten tasks at the deployment action cadence. Proceed only if the student trails by at least 15 percentage points and enough of the loss occurs after a completed first subgoal to recover a substantial share. The supplied record gives no paired teacher deficit on these units.
      Before training, branch teacher prefixes from identical starts. For prefixes satisfying the same first subgoal, save the full simulator state and run both policies to the original episode deadline. Use independent continuation draws to select and evaluate prefixes. Keep the original instruction, remaining time and chunk-boundary rule identical within each pair. If student-selected prefixes confer no reproducible advantage over teacher-selected prefixes, stop before fitting a head.
      If the screen passes, distill the selected prefixes into the original head. Compare against the strongest of deployed t2_ours_para_t, equal-budget teacher corrections on student-visited states, and distillation from the same candidate pool selected by teacher continuation success. Match training transitions, teacher calls and total rollout compute. At inference each recipe uses the same encoder, head, bytes, observations and action cadence.
      Select the new recipe only if it gains at least 15 percentage points in executed full-episode success over the strongest comparator on held-out starts, with a positive lower bound on the paired task-cluster bootstrap interval, and the board confirms the gain at matched measured latency and energy per decision. Otherwise retain the best eligible baseline. Count every initial state in this endpoint, including failures before the first subgoal. Cap the simulation screen at 12 GPU-hours and board confirmation at 12 hours. An unresolved interval leaves the contest undecided.
```

```searches
searches:
  - query: "LIBERO Long robot manipulation policy failed handovers between subtasks training boundary state distribution reset chaining skill initiation set robot manipulation handoff imitation learning policy sequencing transition state distributions"
    where: "Web search of primary papers and proceedings"
    hits: ["arXiv:2611.32245 VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation", "PMLR 164 Adversarial Skill Chaining for Long-Horizon Robot Manipulation via Terminal State Regularization"]
    open: "Skill chaining already addresses mismatched terminal and initial states. The unresolved comparison is whose continuation success should select the demonstration when teacher and student share a task but differ in capability."
  - query: "LIBERO Long manipulation training subtask transition distribution chaining demonstrations skill handover recovery trajectories 2026 robot imitation learning December"
    where: "Web search of primary papers"
    hits: ["arXiv:2607.16506 Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models"]
    open: "Downstream-policy success already supplies a training signal in assembly. The paper does not compare teacher-selected and student-selected prefixes for distillation."
  - query: "robot imitation learning distill teacher choose actions downstream student continuation success teacher student feasible actions imitation expert learner capability manipulation teacher coaching weak student policy"
    where: "Web search of arXiv and OpenReview"
    hits: ["OpenReview:iBqKEehlUp Student-Informed Teacher Training", "arXiv:2505.09546 Distilling Realizable Students from Unrealizable Teachers"]
    open: "Prior work already adapts supervision to the learner under privileged information. The proposed test asks whether physically different handoffs satisfying the same predicate reverse the preferred demonstration under teacher and student continuations."
  - query: "after:2026-12-12 \"LIBERO\" \"handoff\" distillation skill terminal state successor policy"
    where: "Web search, checked on the frontier refresh date"
    hits: []
    open: "No post-refresh primary result surfaced for the proposed comparison."

refs:
  - {id: "arXiv:2611.32245", title: "VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation", url: "https://arxiv.org/abs/2611.32245", checked: "2026-12-12"}
  - {id: "arXiv:2607.16506", title: "Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models", url: "https://arxiv.org/abs/2607.16506", checked: "2026-12-12"}

papers:
  - id: "arXiv:2611.32245"
    title: "VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation"
    date: "2026-11"
    result: "Across 640 handoffs, mean success was 98.0% in isolation, 14.2% under direct chaining, 82.8% after re-homing, and 92.8% when residual objects were also physically restored."
    assumption: "The ordered LIBERO-Goal skills involve disjoint objects or parts, making physical restoration an interpretable intervention."
    endpoint: "Executed successor-skill success for frozen π0.5 across 64 ordered pairs, with ten handoffs per pair."
    open: "Native long-horizon tasks can require preserving the first skill's effect. Which successful handoff a small student can finish remains unmeasured."
    contradicts: ""
  - id: "arXiv:2607.16506"
    title: "Foresight Residual RL for Long-Horizon Robot Manipulation with Vision-Language-Action Models"
    date: "2026-07"
    result: "Constant-reward residual RL raised isolated insertion from 45.7% to 92.2%. Full-task success reached 54.5% versus 54.9% for end-to-end π0, and the reported downstream score at the grasp terminal fell from 0.64 to 0.32."
    assumption: "Repeated continuations from a saved successful terminal state estimate handoff quality for the downstream policy used to label it."
    endpoint: "Isolated skill success and executed completion of a multi-stage assembly task."
    open: "Whether a teacher's and student's continuation values select different demonstrations, and whether that choice survives distillation into a single fixed-cost head."
    contradicts: ""
```