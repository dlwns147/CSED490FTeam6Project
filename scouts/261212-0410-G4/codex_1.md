```first_pass
first_pass:
  - question: "When synchronous execution wins on fast moving targets, is the decisive error how far the target moved during inference, or how far the robot moved while executing its previous action chunk? Frontier Goal C, row 3 (VLALagBench), with row 2 as the execution-method comparison."
    source: "arXiv:2611.03103, Appendix D and Figure 13. At 0.2 m/s and 250 ms delay, π0.5 set-down success was 19.0% synchronous, 7.0% lazy asynchronous and 6.5% continuous asynchronous. Grasping showed the same ordering at 0.2 m/s across 100–250 ms. The authors identify this reversal as a systematic miss of their speed-scaling model."
    rival: "VLALagBench predicts episode success from target speed, average observation age and robot idle time. Its precision account predicts that refreshing the target position should preferentially rescue fast-target failures. The competing account predicts that queued arm motion invalidates the next reach command: refreshing the robot pose alone should preferentially rescue asynchronous execution, where the arm moved during inference. PACT-VLA shows that a later full observation helps, but refreshes both sources of information together."
    test: "Screen the published π0.5 set-down condition first. From each paired task, start and target phase, fork the episode at the last chunk request before contact. Cross capture-time versus commit-time robot pose with capture-time versus commit-time target pose in the observation used for that chunk. Render both camera views and proprioception consistently; keep the actual simulator state, queued actions, policy noise and command-commit time identical across the four forks. Repeat under synchronous and asynchronous execution. The primary endpoint is paired episode completion; signed gripper-to-target error at release checks the predicted mechanism. A robot-only refresh that closes the asynchronous deficit, with little effect during synchronous holds, implicates motion from the old chunk. A target-only rescue favors target-motion compensation. Rescue only when both are fresh points to their relative geometry. If neither helps despite a reproduced reversal, test chunk continuity before pursuing state prediction. Confirm the discriminating contrast with the frozen BCall student on Pi 5 + Hailo-8L at its measured timing, reporting paired success intervals, latency and energy per decision. The refreshed observations are simulator interventions for diagnosis. A reversal confined to injected 250 ms delay would leave the native-board claim unsupported."
```

```searches
searches:
  - query: '"VLALagBench" fastest target synchronous asynchronous motion idle why reversal latency mode'
    where: "Web search, checked against the authors’ paper on arXiv"
    hits: ["arXiv:2611.03103 VLALagBench: Understanding When and Why VLA Inference Latency Matters"]
    open: "The paper quantifies the reversal and measures contact accuracy. Its execution modes change both the age of target information and the motion the robot executes before a new command arrives."
  - query: "VLA asynchronous moving target grasp stale proprioception gripper closes action chunk premature closure contact latency replay state robot moving object benchmark December 2026 gripper timing"
    where: "Web search, checked against arXiv abstracts"
    hits: ["arXiv:2611.15491 What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation", "arXiv:2610.28019 PACT-VLA: Speculative Action-Chunk Verification with Pre-Commit Observations"]
    open: "Trajectory continuity and a fresh pre-commit observation are both credible explanations for improved success. Neither reported comparison isolates robot-pose freshness from target-pose freshness at the same chunk boundary."
  - query: "robot action chunking latency failure moving target stale observation queued actuation intervention asynchronous synchronization phase moving manipulation after:2026-10-01"
    where: "Web search"
    hits: ["arXiv:2611.03103 VLALagBench: Understanding When and Why VLA Inference Latency Matters"]
    open: "No direct intervention separating the two pose updates surfaced."
  - query: "VLA action chunk stale observation moving target reversal synchronization after:2026-12-12"
    where: "Web search, frontier refresh-date check"
    hits: []
    open: "No post-refresh result surfaced. The frontier refresh and this check share the same date."

refs:
  - {id: "arXiv:2611.03103", title: "VLALagBench: Understanding When and Why VLA Inference Latency Matters", url: "https://arxiv.org/html/2611.03103v1", checked: "2026-12-12"}
  - {id: "arXiv:2611.15491", title: "What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation", url: "https://arxiv.org/abs/2611.15491", checked: "2026-12-12"}
  - {id: "arXiv:2610.28019", title: "PACT-VLA: Speculative Action-Chunk Verification with Pre-Commit Observations", url: "https://arxiv.org/abs/2610.28019", checked: "2026-12-12"}

papers:
  - id: "arXiv:2611.15491"
    title: "What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation"
    date: "2026-11"
    result: "Across two dynamic simulation benchmarks and three real-robot tasks with π0.5, the best prediction horizon was about one second. The preferred execution horizon varied by checkpoint, and methods preserving trajectory continuity outperformed methods focused only on reducing latency."
    assumption: "The reported execution-strategy ranking is conditional on the checkpoint and task."
    endpoint: "Dynamic manipulation task success under changes to chunk prediction, execution horizon and handoff strategy."
    open: "Does continuity explain the fast-target synchronous advantage when command timing is held fixed and robot and target information can be refreshed independently?"
    contradicts: ""
  - id: "arXiv:2610.28019"
    title: "PACT-VLA: Speculative Action-Chunk Verification with Pre-Commit Observations"
    date: "2026-10"
    result: "At four steps of delay, pre-commit candidate selection gained 15.0 percentage points over RTC on Kinetix and 5.2 points over single-candidate asynchronous GR00T N1.7 on LIBERO. Across three real-robot tasks, frozen π0.5 improved from 60% to 82% average success over naive asynchronous execution."
    assumption: "The evaluated hardware can overlap candidate generation and scoring without adding a control step."
    endpoint: "Episode success under delayed action-chunk commitment, averaged within each evaluation."
    open: "The later observation updates robot and scene information together. The reported gain does not identify which update changes the selected action or whether that distinction explains the fast-target reversal."
    contradicts: ""
```