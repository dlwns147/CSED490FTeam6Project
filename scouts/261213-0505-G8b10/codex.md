```gaps
gaps: []
```

**First-pass disposition — dropped.** The independent value of external-event sensing remains unresolved, but the proposed intervention cannot establish the claimed mechanism on the available evidence.

- **Counterexample.** Suppose early and late reversals produce aligned-schedule success of 60% and 60%, crossed-schedule success of 50% and 50%, and phase-only success of 50%. Both proposed WIN clauses fire, with a 10-point gain and a positive alignment interaction. Yet an oracle scheduling a query immediately after reversal can achieve this entirely through fresher position observations. A realizable event detector might recognize the reversal only after the useful correction window closes. The experiment would establish the value of privileged timing information while leaving the deployment decision unresolved.
- **Stronger existing alternative.** [TUD](https://arxiv.org/html/2610.05025v1) already triggers expensive inference from changes in action predictions. [LIBERO-Pro2.0](https://arxiv.org/html/2610.24587v1) demonstrates that observation frequency has non-monotonic effects on dynamic robustness. Together these results make a fixed-horizon or phase-only comparison insufficient for recommending explicit external-event sensing.
- **Measured damage.** E-0034 identifies 34 placement-phase failures among 54 F3 failures. It does not establish how many occur during a detectable reversal with enough remaining time for corrective inference. E-0033 and E-0034 also undermine the assumption that faster successful episodes alone deliver a throughput advantage.
- **Resolution.** Even granting 100 independent paired F3 cells, a hypothetical 20% discordance gives an approximate 95% half-width of 8.7 percentage points around a five-point difference, before accounting for task clustering. Resolving five points at that discordance requires approximately 304 independent pairs. The eligible reversal count, clustered precision and simulation cost for the stronger comparison are unverified.

The new intervention would need to compare physically available external-motion evidence against prediction-change triggering at equal deployment cost. The current packet establishes neither the necessary damaged population nor a realizable timing advantage.

```yaml
leads:
- "Goal C / D2 — Establish whether any material share of F3 failures contains a visually detectable reversal early enough for an additional Pi inference to change placement, beyond the opportunity already available to prediction-change triggering."
- "Goal C / T-3 — G-0002's lag-1 head-time autocorrelation of −0.01 weakens a CPU-burst explanation. Full observation-to-action delay ordering remains unverified, and E-0025's family-level flip difference is unresolved."
- "Goal A2 / D3 — E-0032's recovery contrast of −1.9 pp [−10.7,+7.1] leaves meaningful gains and harms possible. The 48 accepted recoveries do not establish which teacher corrections a student can subsequently sustain."
```

```searches
searches:
- query: "robot VLA moving destination reversal timing randomized disturbance replan success phase conditioned external motion benchmark 2026 after:2026-09-01"
  where: "Web and arXiv"
  hits: ["arXiv:2610.24587 LIBERO-Pro2.0: A Benchmark for Evaluating the Robustness of Embodied Foundation Models"]
  open: "Replanning frequency is non-monotonic. Independent value of causal external-event detection at matched inference count remains unresolved."
- query: "VLA asynchronous manipulation 2026 timeout throughput failures task completion deadline success moving target stop and think TurboVLA tail"
  where: "Web and arXiv"
  hits: ["arXiv:2612.12567 Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study", "arXiv:2611.03103 VLALagBench: Understanding When and Why VLA Inference Latency Matters"]
  open: "Timeout accounting explains why faster successful episodes need not improve aggregate resource efficiency. It does not locate the cause of F3 timeouts."
- query: "site:arxiv.org VLA 2026 adaptive action horizon phase matched schedule perturbation disturbance oracle trigger interruptions robot phase-aware chunking"
  where: "Web and arXiv"
  hits: ["arXiv:2610.05025 Triggering Generalist Reasoning via Predictive Uncertainty for Dual-System VLA", "arXiv:2609.15005 IMPACT-VLA: Interaction-aware Multimodal Propagation Attribution via Counterfactual Trajectories for Vision-Language-Action Policies"]
  open: "Prediction-change triggering provides a stronger existing alternative. Its applicability and execution cost on the single-student Pi architecture remain unverified."
refs:
- {id: "arXiv:2610.24587", title: "LIBERO-Pro2.0: A Benchmark for Evaluating the Robustness of Embodied Foundation Models", url: "https://arxiv.org/html/2610.24587v1", checked: "2026-12-13"}
- {id: "arXiv:2610.05025", title: "Triggering Generalist Reasoning via Predictive Uncertainty for Dual-System VLA", url: "https://arxiv.org/html/2610.05025v1", checked: "2026-12-13"}
- {id: "arXiv:2612.12567", title: "Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study", url: "https://arxiv.org/html/2612.12567v1", checked: "2026-12-13"}
papers:
- id: "arXiv:2610.24587"
  title: "LIBERO-Pro2.0: A Benchmark for Evaluating the Robustness of Embodied Foundation Models"
  date: "2026-10"
  result: "Figure 6 reports average success of 21.6%, 24.1% and 19.2% at execution ratios 1, 1/2 and 1/8 respectively."
  assumption: "The prediction horizon remains fixed while the number of actions executed before re-observation changes."
  endpoint: "Simulation success across five dynamic perturbation types covering target, goal, feasibility, path and recovery replanning."
  open: "Whether the timing of external changes adds useful information beyond interaction state and prediction disagreement at fixed inference cost."
  contradicts: ""
- id: "arXiv:2610.05025"
  title: "Triggering Generalist Reasoning via Predictive Uncertainty for Dual-System VLA"
  date: "2026-10"
  result: "Table 4 reports 86.7% success at 17.8 generalist calls and 82.8% at 9.0 calls. Physical experiments report 75% fewer generalist calls than the strongest fixed-interval baseline."
  assumption: "The specialist already produces predictions from which uncertainty can be computed without an additional uncertainty model."
  endpoint: "Closed-loop task success versus expensive generalist calls in a dual-system architecture."
  open: "Whether an independently moving target requires external-motion sensing beyond action-prediction changes, and whether either signal is available cheaply enough on the Pi student."
  contradicts: ""
- id: "arXiv:2612.12567"
  title: "Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study"
  date: "2026-12"
  result: "204 completions per contract across 246 paired blocks. Timeouts represent approximately 17% of attempts and half of compute energy. Aggregate energy ratio 0.92 [0.82,1.04]."
  assumption: "Both execution contracts share a 120-second timeout and whole-kit compute-energy boundary."
  endpoint: "Physical SO-101 task completion and compute energy, including timeouts."
  open: "Whether intervention on the cause of moving-receptacle failures changes throughput under the project's 60-second deployment contract."
  contradicts: ""
```

**Unverified evidence.** I could not establish the number of eligible reversal events, their visual detection latency, the cost of an equivalent prediction-change baseline on the Pi, or a budget-feasible clustered comparison at the proposed five-point margin. No new gap clears those requirements.