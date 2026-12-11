```gaps
gaps: []

dropped:
  - first_pass: "Does stale robot pose explain why synchronous execution wins on the fastest moving targets? Frontier Goal C, rows 2–3."
    counterexample: "Suppose success depends entirely on whether the gripper and destination line up at release. During asynchronous inference the arm moves. Refreshing its pose in both camera views and proprioception can move the commanded release point inside the destination even while the destination estimate stays stale. During synchronous inference the arm holds still, so the same refresh changes little. The proposed WIN rule fires in exactly this case, although ordinary relative-position error explains the result."
    stage2_change: "The moving-belt observation locates a loss after pickup under two-step delay. It does not say whether the destination moves, whether the object slips, or whether delayed and undelayed episodes enter transport with equivalent grasps. A delay can produce a marginal pickup that fails later even if every transport command is timely. The reported observation therefore cannot identify the source of the post-pickup loss."
    frontier_check: "VLASH already advances robot state using queued actions. DreamActVLA reports that updating robot motion while independent object drift remains poorly predicted can recover substantial success. A robot-only rescue is therefore compatible with an existing account. Neither work resolves the specific VLALagBench reversal, but the proposed test would not decide why it occurs."

leads:
  - "Fork the same simulator checkpoint immediately after a verified pickup and assign two-step delay only to transport. A loss from that common grasp would establish a post-pickup causal effect and justify testing where it arises."

unverified:
  - "The moving-belt record gives no eligible episode count, paired outcomes, delay onset, destination trajectory or execution schedule. Its effect size, precision and reproduction at native Pi timing remain unverified."
```

```searches
searches:
  - query: "VLA inference delay post-grasp conveyor placement, carried-object dynamics, stale proprioception, VLALagBench set-down and release"
    where: "Web search; VLALagBench authors’ paper and appendix"
    hits: ["arXiv:2611.03103 VLALagBench: Understanding When and Why VLA Inference Latency Matters"]
    open: "The appendix scores successive stages among episodes reaching each stage. That denominator can change when delay affects pickup. The reported stage rates do not estimate the effect of introducing delay after an identical pickup."
  - query: "VLASH asynchronous inference future state robot roll forward moving target; DreamActVLA dynamic LIBERO oracle future state image ablation success rate"
    where: "arXiv and authors’ project pages"
    hits: ["arXiv:2512.01031 VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference", "project:DreamActVLA DreamActVLA: Temporally Aligned Asynchronous Inference for Vision-Language-Action Models"]
    open: "Both studies bear on self-motion compensation. Neither reports whether it explains the synchronous advantage on VLALagBench’s fastest set-down targets."

refs:
  - {id: "arXiv:2611.03103", title: "VLALagBench: Understanding When and Why VLA Inference Latency Matters", url: "https://mast.stanford.edu/pubs/vlalagbench/paper.pdf#page=31", checked: "2026-12-12"}
  - {id: "arXiv:2512.01031", title: "VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference", url: "https://hanlab.mit.edu/projects/vlash", checked: "2026-12-12"}
  - {id: "project:DreamActVLA", title: "DreamActVLA: Temporally Aligned Asynchronous Inference for Vision-Language-Action Models", url: "https://dream-act-vla.github.io/", checked: "2026-12-12"}

papers:
  - id: "arXiv:2512.01031"
    title: "VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference"
    date: "2025-12"
    result: "Conditions the next chunk on robot state advanced through queued actions. Combined with action quantization, the authors report 1.5–2.0× faster task completion with minimal accuracy loss."
    assumption: "Queued actions contain enough information to estimate the robot state at handoff."
    endpoint: "Robot task completion time and success under asynchronous execution."
    open: "Does self-motion compensation account for the execution-mode reversal at high target speed?"
    contradicts: ""
  - id: "project:DreamActVLA"
    title: "DreamActVLA: Temporally Aligned Asynchronous Inference for Vision-Language-Action Models"
    date: "2026-06"
    result: "On drifting LIBERO-Object at 0.4 mm per control step, success was 40% with naive asynchronous execution, 69% with predicted observations and 71% with zero delay. At 1.0 mm per step the corresponding rates were 14%, 22% and 46%."
    assumption: "The predictor receives one stale frame and the queued robot actions. These convey self-motion but provide no direct measurement of independent object velocity."
    endpoint: "Task completion over 100 simulated episodes per drift condition."
    open: "The naive baseline starts each arriving chunk at its first action. Its deficit combines visual staleness and action timing. The authors also report 50 ms of extra prediction time on their hardware; matched Pi latency and energy remain unverified."
    contradicts: ""
```