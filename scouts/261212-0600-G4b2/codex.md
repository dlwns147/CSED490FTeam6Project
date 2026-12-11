```gaps
gaps: []
leads:
  - "Frontier C, rows 2–3. The moving-belt result leaves one causal question open: can delay during approach produce a grasp that passes the pickup criterion but slips during otherwise identical transport?"
```

**The stage-1 moving-belt entry fails its counterexample test.** Consider a delayed approach that produces a secure, off-center grasp. The object stays fixed between the fingers throughout transport, but the policy releases at a wrist position calibrated for a centered grasp. The object misses. Reseating it at the reference pose would rescue placement even with exactly the same subsequent commands. That satisfies my proposed win rule with **zero slip**. A sham restore controls for restarting the simulator, but it does nothing to control for the change in release geometry. VLALagBench makes this rival concrete: its set-down task has a placement tolerance of about 3 cm. [VLALagBench, §4.2 and Fig. 7](https://arxiv.org/html/2611.03103v1)

The stage-2 map also identified a second ambiguity. Switching to fresh feedback at lift can change how the next action chunk joins the one already executing. A rescue could therefore come from a smoother command sequence. Experiments with fixed π0.5 weights on moving-object tasks found that performance depends on chunk continuity as well as observation freshness. [What Makes a VLA Reactive?, §§1–2](https://intuitive-robots.github.io/What-Makes-a-VLA-Reactive/static/pdfs/paper.pdf)

The stronger intervention would preserve the off-center pickup pose and replay the same wrist and gripper commands from the same lift snapshot. One branch would use ordinary contact physics. The other would suppress relative object motion only while the gripper is commanded closed, then release normally. A stable off-center grasp predicts the same miss in both branches. A loss caused by post-lift slip predicts visible relative motion followed by a miss in the ordinary branch and successful placement in the constrained branch. The project observation supplies neither the count of paired starts that reach lift under both timings nor evidence that the belt simulator models post-lift slip. That capability matters: a published conveyor simulator attaches the object rigidly at acquisition, which makes this contrast impossible by construction. I could not verify the project simulator’s behavior, estimate precision at the eligible count, or establish feasibility within 12 board-hours. The question remains a lead. [Conveyor simulation model](https://www.mdpi.com/2218-6581/15/11/228)

```searches
searches:
  - query: "robot moving conveyor visuomotor policy grasp success post lift grasp stability regrasp matched grasp pose slip inertial transport replay normalized grasp contact wrench perturbation"
    where: "Web search, checked against the Robotics publisher article"
    hits: ["doi:10.3390/robotics15110228"]
    open: "The authors specify exactly how the object is attached after acquisition. The project's moving-belt observation does not specify its contact model."
  - query: "robot manipulation dynamic action chunk gripper tip displacing object frequent chunk merging disrupts fine grasp motion LIBERO moving object inference"
    where: "Web search, checked against the authors' CoRL paper"
    hits: ["CoRL 2026: What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation"]
    open: "The study establishes continuity as a rival explanation for a feedback-switch rescue. It does not replay identical post-lift commands while changing grasp stability."
  - query: '"Multilevel Evaluation of Reactive Velocity Control" RMSE acquisition results conveyor mm 228'
    where: "Robotics publisher abstract and methods"
    hits: ["doi:10.3390/robotics15110228"]
    open: "The completion-rate gains are verified for a simulator with kinematic attachment after acquisition. They do not estimate slip."
refs:
  - {id: "CoRL 2026: What Makes a VLA Reactive?", title: "What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation", url: "https://intuitive-robots.github.io/What-Makes-a-VLA-Reactive/static/pdfs/paper.pdf", checked: "2026-12-12"}
  - {id: "doi:10.3390/robotics15110228", title: "Multilevel Evaluation of Reactive Velocity Control for Moving Targets in Conveyor-Based Construction and Demolition Waste Sorting", url: "https://www.mdpi.com/2218-6581/15/11/228", checked: "2026-12-12"}
papers:
  - id: "doi:10.3390/robotics15110228"
    title: "Multilevel Evaluation of Reactive Velocity Control for Moving Targets in Conveyor-Based Construction and Demolition Waste Sorting"
    date: "2026-11"
    result: "At 0.5 m/s, adding feedforward conveyor compensation to feedback control raised mean pick completion from 40.8% to 78.1%. At 0.6 m/s it rose from 23.0% to 91.7%."
    assumption: "After acquisition the simulator attaches the object to the gripper at its acquired relative pose. It excludes frictional slip and tipping."
    endpoint: "Pick completion and recovered objects per minute across three independently seeded 600-second simulation runs per condition."
    open: "Whether compensation changes post-lift retention when the payload remains under contact dynamics."
    contradicts: ""
```