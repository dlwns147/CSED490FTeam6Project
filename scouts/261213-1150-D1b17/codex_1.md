```first_pass
first_pass:
- question: "On native LIBERO-Plus LIBERO-10 handoffs, would correcting what the Pi student sees of an already completed subgoal recover at least 5 percentage points more full-task success than removing the corresponding physical obstruction, enough to prioritize the head’s use of visual context over geometric clearance?"
  source: "Goal P, P1 rank 1 (BCall), and Goal A / D1. The question comes from arXiv:2611.32245 §II, Fig. 2a. For re-homed π0.5 skills, a rendering reset gained 1.7 points and a world reset gained 10.0 points. The world reset moved the props and changed their appearance together. arXiv:2610.10810 §V shows that scene restoration can recover skill chains but likewise changes both. On the project’s 105 Plus LIBERO-10 cells, E-0032 measured 60.0% for the student-state-label control. The share of failures attributable to either handoff mechanism is still unmeasured."
  rival: "The 3D Skill Envelopes account predicts that, at a fixed robot pose, displaced objects defeat the successor chiefly by obstructing its habitual sweep. Suppressing the obstructing contact should recover more native task successes than changing the rendering alone. The competing account predicts that the compact head takes the wrong successor action before contact because the visible outcome of the previous skill differs from its demonstrations. Under that account, changing the rendering should recover more successes even when contact is suppressed."
  test: "Replay the strongest audited LIBERO-10 head, t2_l10_dagger3bcall, with its native NFE 4 and async E8 settings. On fresh Suite v1 task × init × seed cells, save the first naturally reached handoff where a completed goal must remain true and the successor need not touch the object that satisfies it. Count how many cells reach this handoff and subsequently fail, using all cells as the denominator. Fork each saved state with matched sampler seeds in a 2 × 2. Independently (1) render that object at a demonstration pose satisfying the same goal predicate while leaving physics intact and (2) suppress only robot contact with that object during successor approach, while preserving its visibility, support, and other contacts. Keep the instruction, robot state, remaining episode time, and success scorer fixed. Compare the single interventions on paired native full-task success across the full panel, with a task-cluster interval, and use pre-contact trajectories and predicate retention to interpret the result. A visual advantage of at least 5 points with an interval excluding zero prioritizes how the head interprets the previous skill’s visible outcome. The reverse prioritizes clearance. A gain confined to the combined arm indicates an interaction. If fewer than six of 105 baseline failures are eligible, this mechanism cannot meet the proposed 5-point bar on that panel. This is a no-training sim screen capped at 12 GPU-hours and four wall-clock hours. Any resulting head must beat the incumbent on the same Pi 5 + Hailo-8L chain at matched median and p95 decision latency."
```

```searches
searches:
- query: "robot manipulation learned policy reversible subgoals, handoff capability regions, and successor clearance on LIBERO"
  where: "Web search and arXiv"
  hits: ["arXiv:2611.32245 VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation", "arXiv:2612.03777 Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection"]
  open: "A successful handoff pose and a clear swept volume are both useful predictors. Neither establishes which intervention rescues a compact whole-task head when the previous goal must remain true."
- query: "BOSS observation-space shift at long-horizon skill seams and scene restoration"
  where: "Web search and arXiv"
  hits: ["arXiv:2502.15679 BOSS: Benchmark for Observation Space Shift in Long-Horizon Task", "arXiv:2610.10810 Diagnosing and Recovering from Observation-Space Shift at Long-Horizon Skill Seams"]
  open: "Restoring displaced scene components can help, but restoration changes both pixels and physical obstruction."
- query: "after:2026-12-13 edge tabletop vision language action Pi 5 Hailo LIBERO Plus long horizon skill envelopes goal retention handoff"
  where: "Web search"
  hits: []
  open: "No verified result newer than the frontier refresh resolved the contrast or displaced the Pi-class incumbent."
refs:
- {id: "arXiv:2611.32245", title: "VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation", url: "https://arxiv.org/html/2611.32245v2", checked: "2026-12-13"}
- {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection", url: "https://arxiv.org/abs/2612.03777", checked: "2026-12-13"}
- {id: "arXiv:2502.15679", title: "BOSS: Benchmark for Observation Space Shift in Long-Horizon Task", url: "https://arxiv.org/abs/2502.15679", checked: "2026-12-13"}
- {id: "arXiv:2610.10810", title: "Diagnosing and Recovering from Observation-Space Shift at Long-Horizon Skill Seams", url: "https://arxiv.org/html/2610.10810v1", checked: "2026-12-13"}
papers:
- id: "arXiv:2610.10810"
  title: "Diagnosing and Recovering from Observation-Space Shift at Long-Horizon Skill Seams"
  date: "2026-10"
  result: "Detect, restore, and resume raised BOSS-44 full-chain success from 7.6% to 26.5%, recovering 51% of the gain from privileged restoration."
  assumption: "Displaced scene components are a principal cause of the failed handoff."
  endpoint: "Executed full-chain success on BOSS-44."
  open: "Scene restoration leaves the visual and physical contributions unresolved when an earlier native goal must be preserved."
  contradicts: ""
- id: "arXiv:2612.03777"
  title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection"
  date: "2026-12"
  result: "Capability-guided handoff achieved 86.2%, 55.0%, and 37.0% full-task success for π0.5, OpenVLA-OFT, and GR00T N1.7, respectively, above fixed-center handoff and pure VLA execution."
  assumption: "Grasp outcomes from verified arrival poses reveal where the downstream policy can take over reliably."
  endpoint: "Grasp and executed full-task success across ten fixed LIBERO-Object swap scenes."
  open: "Grasp-supervised pose ranking does not identify the cause of failure when both handoff arms start at the same pose with a prior goal already satisfied."
  contradicts: ""
```