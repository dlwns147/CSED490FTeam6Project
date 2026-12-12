```first_pass
first_pass:
- question: "Does detecting an unexpected target movement improve moving-receptacle success by at least 5 percentage points beyond what a controller can achieve by allocating the same inference budget according to manipulation phase alone?"
  source: "Goal C / D2, event-triggered π0.5 row, arXiv:2609.22587 §§V-A.2 and VI-B.2, Fig. 5. The operator relocates the plate as the robot approaches it. Event-triggering achieves 85% versus 60% for the best fixed gap. The protocol couples external disturbances to robot progress. Goal A2 / D3, IGAC row, arXiv:2612.16123, supplies a competing account based on interaction state. KPE-AC, arXiv:2612.10401 Table 1, controls the marginal horizon distribution but independently resamples each horizon."
  rival: "The event-triggering account predicts that aligning inference with an unpredictable external change has independent value. The rival is that adaptive execution succeeds by preserving uninterrupted motion during precision-sensitive phases and concentrating updates during transport. That account predicts that a schedule learned from robot progress alone retains the advantage when external motion timing is randomized. Existing fixed-gap and independently randomized controls destroy this phase structure."
  test: "Suite v1 F3 v10, fresh paired task × init × seed cells, frozen BCall E8, one 50 ms environment clock. First verify that a calibrated phase-dependent schedule and a target-aware schedule have comparable decision budgets and that the latter actually improves over the best calibrated fixed horizon. Then fork identical pre-reversal simulator states, including the action queue and policy noise, into early and late random reversals within the same transport phase. Cross each reversal with an early or late extra observation and replan, replacing the same subsequent scheduled query so both schedules spend the same number of calls. Keep the observation supplied to the policy truthful in all arms, with identical blending and replayed Pi delay traces. The diagonal versus off-diagonal contrast isolates alignment with external motion while balancing absolute query times. Compare the aligned arm also against the best held-out phase-only allocation at that budget. Score full-episode success at 60 s and successes/minute including timeouts, with Suite v1 paired task-cluster intervals. A ≥5 pp gain over phase-only with a positive alignment interaction supports investing in external-event sensing. Equivalence within ±5 pp despite verified schedule separation favors phase-based execution. An imprecise interval or no baseline scheduling advantage leaves the question unresolved. Use simulator reversal time only for this causal screen, within 12 GPU-h and a 4 h stage. Require a realizable visual detector and matched measured Pi median/p95 latency before claiming deployment value. Energy remains unmeasured."
```

```searches
searches:
- query: "after:2026-12-13 VLA event triggered inference perturbations matched replan schedule"
  where: "Web and arXiv"
  hits: []
  open: "No indexed result newer than the frontier refresh resolved this comparison."
- query: "robot manipulation VLA event-triggered inference equal budget shuffled trigger schedule counterfactual adaptive horizon 2026 arxiv"
  where: "Web and arXiv"
  hits: ["arXiv:2606.14375 Elastic Queries Reinforcement Learning: Self-Aware Policy Execution for VLA Models", "arXiv:2605.19294 DEFLECT: Delay-Robust Execution via Flow-matching Likelihood-Estimated Counterfactual Tuning for VLA Policies"]
  open: "Joint schedule optimization and fresh-versus-stale supervision leave the independent value of external-event timing unresolved."
- query: "\"matched\" \"random\" adaptive action chunking VLA replay distribution horizons random baseline KPE-AC GRACE-VLA 2026"
  where: "Web and arXiv full text"
  hits: ["arXiv:2612.10401 KPE-AC: Kinetic Path Energy for Adaptive Chunking in Vision-Language-Action Models"]
  open: "The matched random control preserves the histogram of horizons but removes their dependence on manipulation phase as well as on unexpected external motion."
- query: "\"adaptive\" \"horizon\" \"phase\" VLA manipulation matched random control December 2026 GRACE-VLA action chunking state dependent replay action horizon"
  where: "Web and arXiv"
  hits: ["arXiv:2612.16123 How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies"]
  open: "Interaction-dependent scheduling is a credible rival. The checked evidence does not cross exogenous disturbance timing with query timing at fixed interaction state."
- query: "\"event-triggered\" VLA asynchronous inference robot December 2026 adaptive replan external disturbance phase trigger matched frequency moving"
  where: "Web and arXiv full text"
  hits: ["arXiv:2609.22587 React When You Need To: Event-Triggered Asynchronous Inference for VLA Policies"]
  open: "The physical moving-plate protocol makes the timing of relocation depend on approach progress. No phase-preserving counterfactual schedule is reported."
- query: "\"event\" \"replanning\" VLA external changes adaptive chunking visual disturbance detection VLA 2026 robot \"trigger\" after:2026-10-01"
  where: "Web and arXiv"
  hits: ["arXiv:2610.22556 When Plans Change, Remember: Replanning-Guided Visual Memory for Vision-Language-Action Models"]
  open: "Uses replanning disagreement to update visual memory. This does not establish the causal value of scheduling inference around external events."
- query: "site:arxiv.org VLA imitation learning student recoverability teacher takeover handback handoff DAgger intervention recovery continuation 2026 TILDE"
  where: "Web and arXiv full text"
  hits: ["arXiv:2610.25376 TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models"]
  open: "Teacher-executed recovery is established. I found insufficient evidence for a distinct field-level question beyond the recovery comparisons already represented in the map."
- query: "after:2026-12-13 visuomotor distillation recovery teacher takeover handoff student robot"
  where: "Web and arXiv"
  hits: []
  open: "No indexed post-refresh result surfaced."
refs:
- {id: "arXiv:2609.22587", title: "React When You Need To: Event-Triggered Asynchronous Inference for VLA Policies", url: "https://arxiv.org/html/2609.22587v1", checked: "2026-12-13"}
- {id: "arXiv:2612.10401", title: "KPE-AC: Kinetic Path Energy for Adaptive Chunking in Vision-Language-Action Models", url: "https://arxiv.org/html/2612.10401v1", checked: "2026-12-13"}
- {id: "arXiv:2612.16123", title: "How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies", url: "https://arxiv.org/abs/2612.16123", checked: "2026-12-13"}
- {id: "arXiv:2610.25376", title: "TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models", url: "https://arxiv.org/html/2610.25376v1", checked: "2026-12-13"}
papers:
- id: "arXiv:2609.22587"
  title: "React When You Need To: Event-Triggered Asynchronous Inference for VLA Policies"
  date: "2026-09"
  result: "Moving plate 85% versus 60% best fixed gap, 40% RTC and 5% synchronous. Dynamic-obstacle full-task success 100% versus at most 15% for alternatives."
  assumption: "Operator relocation is triggered by robot approach. Fixed-gap ablations retain the other execution components."
  endpoint: "Physical Franka, 20 trials per method per condition, pregrasped moving-plate placement and full obstacle task."
  open: "Whether external-event alignment contributes independently of robot-phase scheduling under exogenously timed disturbances."
  contradicts: ""
- id: "arXiv:2612.10401"
  title: "KPE-AC: Kinetic Path Energy for Adaptive Chunking in Vision-Language-Action Models"
  date: "2026-12"
  result: "RoboCasa overall success 49.62% versus 46.94% for independently sampled horizons matched to the empirical selection histogram."
  assumption: "A marginally matched random schedule controls the benefit of the selected horizon distribution."
  endpoint: "π0.5 on 28 RoboCasa tasks, three environment seeds, 50 episodes per task and seed."
  open: "Independent sampling also breaks the schedule's temporal structure and dependence on task phase. The comparison cannot identify the contribution of unexpected external motion."
  contradicts: ""
- id: "arXiv:2612.16123"
  title: "How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies"
  date: "2026-12"
  result: "Frontier Tables 1–4 report 93.2% clean LIBERO versus 92.6% AAC and 90.9% default, with physical success 48/60 versus 47/60 AutoHorizon."
  assumption: "Candidate disagreement, gripper feedback and wrist-view information can identify when execution should be interrupted."
  endpoint: "Closed-loop manipulation success and query latency, including 177.5 ms versus 69.0 ms for a standard GR00T query on H100."
  open: "Whether interaction-dependent timing alone captures the moving-target benefit of visual event-triggering at equal query cost."
  contradicts: ""
```

The **5-point minimum** is my proposed decision threshold, equivalent to one-fifth of the published moving-plate advantage. The proposed experiment tests a causal explanation. It does not assume that the project's unaudited F3 failures establish that explanation.