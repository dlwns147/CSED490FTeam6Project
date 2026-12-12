```gaps
gaps: []
```

**The first-pass timing question fails the counterexample test.** I treated matched service-time distributions and query counts as sufficient to give the VLALagBench rival the same prediction in both schedule arms. Its model uses observation staleness and robot idle time. Consecutive slow calls can drain the asynchronous action queue, increasing both quantities even when the latency histogram stays fixed. The published account could therefore predict the proposed reversal. A reversal alone would not establish that delay order adds information beyond the model. [VLALagBench, deployment model and execution modes](https://mast.stanford.edu/pubs/vlalagbench/paper.pdf)

The board evidence also leaves eligibility unresolved. G-0002 reports a lag-one correlation of **−0.01 for CPU-head time**. That statistic neither establishes nor excludes runs of end-to-end deadline misses long enough to empty the queue. C-0028’s 28 disagreements in 210 board–sim cells have no timing attribution. The moving-belt observation concerns loss **after pickup** under a two-step delay, whereas the first-pass mechanism predicted a missed grasp. The packet supplies no queue trace or paired post-pickup count that connects those findings. [Stage-two observations](./stage2/observations.md)

```yaml
leads:
  - "Timing, frontier C3. Reopen if natural board traces yield a held-out deployment on which the calibrated staleness-and-idle model and an order-sensitive model select different feasible execution modes. The deciding endpoint would be paired completed placements on that deployment."
  - "Grounding, frontier B3. E-0021 establishes a 17-point teacher advantage in named first lifts from reset. E-0020’s expert also fails to switch targets on the moving states. The missing evidence is a moving-state pair from which a reference can execute either named lift. Without it, the observed decay cannot distinguish lost language control from a grasp that is already physically committed."
```

```searches
searches:
  - query: "arXiv VLALagBench post grasp moving conveyor placement task delay idle time throughput model asynchronous inference jitter distribution consecutive queue depleted measured hardware"
    where: "Web search and author-hosted paper, execution-mode and deployment-model passages"
    hits: ["arXiv:2611.03103 VLALagBench: Understanding When and Why VLA Inference Latency Matters"]
    open: "The model accounts for staleness and idle time, and the benchmark includes moving-surface placement. Its predictions on the project's natural Pi traces could not be verified."
  - query: "robot language policy grounding target switch after motion underway physically reachable counterfactual intervention manipulation recover gripper object named moving state LIBERO noun wrong lift"
    where: "Web search, arXiv abstract and experimental-settings passage"
    hits: ["arXiv:2610.06235 Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies"]
    open: "The controlled target replacements start from a fixed initial robot state. They do not certify that both named lifts remain achievable from the project's moving pre-close states."

refs:
  - {id: "arXiv:2611.03103", title: "VLALagBench: Understanding When and Why VLA Inference Latency Matters", url: "https://mast.stanford.edu/pubs/vlalagbench/paper.pdf", checked: "2026-12-12"}
  - {id: "arXiv:2610.06235", title: "Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies", url: "https://arxiv.org/html/2610.06235v1", checked: "2026-12-12"}

papers:
  - id: "arXiv:2610.06235"
    title: "Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies"
    date: "2026-10"
    result: "Across evaluated policies, changing the requested object usually left the scene-associated original object preferred, even though probes recovered the instructed target. The LIBERO representation analysis used 60 scene–target combinations across 10 scenes."
    assumption: "Alternative objects are visible and reachable from the common initial robot state. The manipulation primitive and destination stay fixed."
    endpoint: "Approach and pickup of the original or newly requested object under a scene-preserving noun substitution. Representation decoding is a separate endpoint."
    open: "Whether an instruction can redirect an executing policy from a moving state where both alternative lifts have been demonstrated."
    contradicts: ""
```