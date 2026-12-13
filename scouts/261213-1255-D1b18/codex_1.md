```first_pass
first_pass:
- question: >-
    Does the Pi head keep aiming at a learned workspace location when the
    first object is displaced, by enough to account for at least 15 percentage
    points of first-subgoal failures on LIBERO-Plus LIBERO-10 and make
    object-relative supervision the priority over faster grasp correction?
  source: >-
    observations.md lines 3 and 16, E-0044 p1. The board head scores 62.9%
    versus π0.5's 81.0% in simulation on the same cells. In the unaudited
    C-head census, 26 of 42 failures had no stable first placement, and task 3
    was 0/7. The census does not resolve how many of those episodes missed the
    first grasp. Frontier rows are Goal P-B rank 1, BCall on Pi 5 + Hailo-8L,
    and Goal A/D1 rank 1, BCall at matched on-board cost. The eligible LIBERO-10
    incumbent is t2_l10_dagger3bcall.
  rival: >-
    Yang et al., arXiv:2612.03212, §5 and Appendix S5.9, explain approach
    failures through weak lateral correction and closure before alignment.
    Their model predicts failure from the offset left at closure. They
    measured responses to physical hand pushes and separately probed moved
    objects at query time. Extending their account to executed rollouts
    predicts similar rescue when either the hand or the object moves to
    remove the same relative error at the same approach phase. Workspace
    anchoring predicts preferential rescue when the object moves into the
    student’s existing path, plus a command back toward the original
    workspace location when the hand and object move together.
  test: >-
    Audit the 105-cell panel for first closure, secure lift and first stable
    goal predicate. On held-out task × init × seed cells, fork the last
    collision-free pre-grasp state before a fresh query. Compare a sham,
    moving only the object into the pending grasp path, moving only the hand
    to produce the same hand–object pose, and translating both together
    while preserving their relative pose. Balance lateral directions and
    match clearance, gripper height, camera configuration and controller
    state. Refresh both observation frames and hold each checkpoint’s
    schedule and noise fixed across its branches. Run the frozen Pi-cost
    incumbent as the primary arm, replay C to connect the census to the
    mechanism, and use π0.5 on the same saved states to verify that the
    branches afford a successful grasp. Read the commanded correction at
    the first fresh query and executed stable first-subgoal completion,
    with secure lift as the intermediate read and native failures as the
    denominator for projecting recoverable damage to the full panel.
    Preferential object-side rescue plus a return command after joint
    translation supports workspace anchoring if the projected effect
    reaches 15 points. Similar rescue on both sides with little response
    to joint translation supports the relative-error account. If secure
    lifts already precede most misses, or rescue stops at the lift, shift
    the explanation to transport and placement. Start with short simulator
    forks and continue only informative branches through the native task
    endpoint, with a four-hour readout and a 12 GPU-hour cap.
```

```searches
searches:
- {query: "LIBERO Long approach pre-contact grasp intervention; hand versus object perturbations; Not Where You Think follow-up", where: "Web search and arXiv full text", hits: ["arXiv:2612.03212 Not Where You Think: Which Steps Matter to Robot Policies", "arXiv:2612.09961 Between Policy and Controller: Post-Training Position Correction for a Frozen VLA", "arXiv:2612.03777 Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection"], open: "The approach study probes shifted objects at query time and executes hand pushes in closed loop. It leaves open the paired physical intervention with identical relative geometry and a stable first-subgoal endpoint."}
- {query: "LIBERO Plus Long first grasp placement geometry; held object pose and transport trajectory", where: "Web search and arXiv full text", hits: ["arXiv:2611.34914 Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs", "arXiv:2612.06802 GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models", "arXiv:2612.12633 Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation"], open: "The strongest transport result starts from a held object. The contact and hybrid studies leave open whether the compact incumbent reaches that state reliably on the cells it loses."}
- {query: "site:arxiv.org/abs robot vision language action manipulation grasp placement LIBERO after:2026-12-12 before:2026-12-15", where: "Web search filtered to arXiv, checked 2026-12-13", hits: [], open: "No indexed result surfaced after the frontier refresh that displaced the Pi-cost incumbent or answered the paired intervention."}
refs:
- {id: "arXiv:2612.03212", title: "Not Where You Think: Which Steps Matter to Robot Policies", url: "https://arxiv.org/html/2612.03212v1", checked: "2026-12-13"}
- {id: "arXiv:2612.09961", title: "Between Policy and Controller: Post-Training Position Correction for a Frozen VLA", url: "https://arxiv.org/abs/2612.09961", checked: "2026-12-13"}
- {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection", url: "https://arxiv.org/abs/2612.03777", checked: "2026-12-13"}
- {id: "arXiv:2611.34914", title: "Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs", url: "https://arxiv.org/html/2611.34914v1", checked: "2026-12-13"}
- {id: "arXiv:2612.06802", title: "GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models", url: "https://arxiv.org/html/2612.06802v1", checked: "2026-12-13"}
- {id: "arXiv:2612.12633", title: "Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation", url: "https://arxiv.org/html/2612.12633v1", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.03212", title: "Not Where You Think: Which Steps Matter to Robot Policies", date: "2026-12", result: "Approach pushes cost 7.4–34.1 pp versus 4.4–13.6 pp at grasp across eight suites. Realized offset recovery is at most 3.9% per control step.", assumption: "The model forecasts push failures from residual misalignment at closure.", endpoint: "Paired simulated episode success, closure and hold after phase-specific pushes.", open: "Whether offset source changes executed first-subgoal success at the same relative geometry, especially in a compact distilled head.", contradicts: ""}
- {id: "arXiv:2612.09961", title: "Between Policy and Controller: Post-Training Position Correction for a Frozen VLA", date: "2026-12", result: "Frozen SmolVLA plus position correction scores 215/300 versus 195/300, +6.67 pp [4.33, 9.33].", assumption: "A calibrated one-step model can correct tracking error at the action-controller interface.", endpoint: "Matched simulated episode success on three LIBERO-Spatial bowl-placement tasks with a low-gain controller.", open: "Whether the Pi head sends the wrong correction or the controller fails to realize it.", contradicts: ""}
- {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection", date: "2026-12", result: "Capability-guided handoff scores 86.2%, 55.0% and 37.0% full-task success with π0.5, OpenVLA-OFT and GR00T N1.7 respectively. Grasp gains over the best fixed points translate to small full-task differences.", assumption: "Grasp outcomes from verified arrivals supervise the choice of handoff pose.", endpoint: "Grasp and full-task success on ten fixed LIBERO-Object swap scenes.", open: "Which change in approach geometry drives rescue and whether it survives the first placement on Plus LIBERO-10.", contradicts: ""}
- {id: "arXiv:2611.34914", title: "Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs", date: "2026-11", result: "Frozen π0.5 rises from 24.5% to 95.1% across 1,941 held-out LIBERO-Shift scenes with object-space transport guidance.", assumption: "The grasp transform maps candidate hand actions into held-object motion and makes route guidance actionable.", endpoint: "Episode success on held-out object and obstacle layouts.", open: "How much of the Pi head’s first-subgoal loss occurs before a secure lift.", contradicts: ""}
- {id: "arXiv:2612.06802", title: "GRACE-VLA: Geometry-Guided Rapid and Adaptive Contact-Aware Execution for Flow-Matching Vision-Language-Action Models", date: "2026-12", result: "ToolHang SmolVLA at NFE 2 scores 28.25% with geometry-based routing versus 14.75% with fixed horizon, while using 36.1% fewer calls.", assumption: "Predicted gripper geometry can identify when a fresh observation helps near contact.", endpoint: "Simulated precision-task success over four seeds and inference calls.", open: "Whether a camera-conditioned Pi head is correcting toward the right location in the first place.", contradicts: ""}
- {id: "arXiv:2612.12633", title: "Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation", date: "2026-12", result: "The Monitor hybrid scores 1,284/1,500 with adapted task skills and 992/1,500 without task notes.", assumption: "A planner can coordinate geometric preparation and local VLA control using RGB observations and proprioception.", endpoint: "Full-episode success on 50 RoboCasa tasks with 30 retained episodes per task.", open: "The package comparison leaves the contribution of approach geometry unresolved and has no matched Pi-cost comparison.", contradicts: ""}
```