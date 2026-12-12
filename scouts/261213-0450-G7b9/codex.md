```gaps
gaps: []
first_pass_disposition:
- title: "Terminal velocity matching versus landing-position correction on F3"
  verdict: "Drop"
  frontier: "Goal C rows 2 and 3"
  reason: "The second source prompted a check of the actual success predicate. Upstream LIBERO ObjectState.check_ontop requires contact, vertical ordering and horizontal separation below 3 cm. It does not require sustained retention. VLALagBench v2 Appendix likewise counts a set-down hit when the task completes during contact. Consequently, preventing subsequent slip cannot improve an episode already scored successful. The project's 34 placement-phase failures establish neither the number of eligible free-flight contacts nor the number lost between first contact and scoring."
  counterexample: "Suppose 12 of 100 fresh episodes have an off-center first impact and a brief rebound. Matching tangential velocity lets those objects enter the spatial acceptance region during a later contact, while reversing velocity reverses their drift. Spread the 12 rescues across all ten tasks, with eight tasks gaining one success and two gaining two. The original ≥10 pp effect, positive clustered interval and signed-drift clauses all pass. Yet the spatial account remains sufficient: the intervention changes where the object is when contact is scored. It has not established a separate requirement for post-contact retention. Conversely, restricting the comparison to already accepted centered contacts leaves no success improvement available under an immediate-success scorer."
  precision: "The proposed threshold requires 10 net rescues per 100 episodes, approximately 29% of the 34 reported placement failures if the denominators coincide. Even with 10 rescues and zero harms, the independent-cell normal approximation gives a 95% half-width of about 5.9 pp before task clustering. The actual eligible count and task distribution are unknown. The reported 50% success and 54 failures also remain unreconciled."
  decision: "Retire the proposed contact-retention claim for this batch. Do not build a terminal velocity controller from these observations. This is a feasibility and identification failure, not evidence that terminal velocity is physically irrelevant."
leads:
- "F3 requires an existing-trace accounting of no attempt, release outside the receptacle, contact without acceptance, and acceptance followed by loss. A substantial population in the third category could motivate a different causal question. The fourth matters only if the deployed scorer actually requires retention."
- "F2 remains without a localized deficit that distinguishes an irreversible commitment error from ordinary recovery-state coverage. E-0035 already tests the latter."
- "Goal A2 row 1 gains a stronger comparator from TILDE. The literature map reports that recovery demonstrations outperform OPD alone on its real tasks. Without a measured residual after E-0035, a new distillation contest would be premature."
```

```searches
searches:
- query: "site:github.com/Lifelong-Robot-Learning/LIBERO On top check_contact check_ontop predicates.py object_states.py"
  where: "GitHub, upstream LIBERO source"
  hits:
  - "LIBERO object_states/base_object_states.py"
  - "LIBERO predicates/base_predicates.py"
  open: "The upstream object-on-object predicate has no duration requirement. The project's F3 scorer, custom object classes and success polling frequency remain unverified."
- query: "VLALagBench v2 set-down attempt contact hit task completes during contact"
  where: "arXiv PDF, Appendix, page 16"
  hits:
  - "arXiv:2611.03103v2 VLALagBench: Understanding When and Why VLA Inference Latency Matters"
  open: "The attempt definition does not establish an independent post-contact retention endpoint or a position-controlled velocity effect."
- query: "Multilevel Evaluation of Reactive Velocity Control conveyor acquisition attachment release payload"
  where: "MDPI, Section 3.6"
  hits:
  - "doi:10.3390/robotics15110228 Multilevel Evaluation of Reactive Velocity Control for Moving Targets in Conveyor-Based Construction and Demolition Waste Sorting"
  open: "The payload is kinematically attached after acquisition and becomes dynamic at release. This design cannot establish a carried-object slip mechanism for F3."
- query: "site:arxiv.org VLA placing object on moving surface relative velocity slip contact set down post release after:2026-12-12"
  where: "Web and arXiv"
  hits: []
  open: "No newer primary result resolving this contrast surfaced."
refs:
- id: "LIBERO:ObjectState"
  title: "LIBERO/libero/libero/envs/object_states/base_object_states.py"
  url: "https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/libero/libero/envs/object_states/base_object_states.py#L71-L87"
  checked: "2026-12-13"
- id: "LIBERO:Predicates"
  title: "LIBERO/libero/libero/envs/predicates/base_predicates.py"
  url: "https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/libero/libero/envs/predicates/base_predicates.py#L54-L61"
  checked: "2026-12-13"
- id: "arXiv:2611.03103v2"
  title: "VLALagBench: Understanding When and Why VLA Inference Latency Matters"
  url: "https://arxiv.org/pdf/2611.03103v2#page=16"
  checked: "2026-12-13"
- id: "doi:10.3390/robotics15110228"
  title: "Multilevel Evaluation of Reactive Velocity Control for Moving Targets in Conveyor-Based Construction and Demolition Waste Sorting"
  url: "https://www.mdpi.com/2218-6581/15/11/228"
  checked: "2026-12-13"
papers:
- id: "arXiv:2611.03103v2"
  title: "VLALagBench: Understanding When and Why VLA Inference Latency Matters"
  date: "2026-11"
  result: "At 0.1 m/s, adding 100 ms reduces set-down success from 71.5% to 40.5%. Appendix attempt accounting merges contact gaps shorter than three samples and awards a hit when completion occurs during contact."
  assumption: "Contact-time spatial precision provides an informative explanation of latency sensitivity."
  endpoint: "Episode success and contact-defined attempts on moving destinations."
  open: "No independent intervention on terminal relative velocity at fixed scored geometry."
  contradicts: ""
- id: "doi:10.3390/robotics15110228"
  title: "Multilevel Evaluation of Reactive Velocity Control for Moving Targets in Conveyor-Based Construction and Demolition Waste Sorting"
  date: "2026-11"
  result: "Acquisition requires three geometric contacts. Mean grip durations range from 0.14 to 0.29 s under a 1.0 s maximum. The acquired object remains kinematically attached until release."
  assumption: "Geometric acquisition and rigid attachment approximate successful transport."
  endpoint: "Conveyor acquisition and bin recovery in Unity simulation."
  open: "Transport stability under free contact dynamics and moving-destination retention."
  contradicts: ""
unverified:
- "Exact F3 success predicate, polling cadence, motion implementation, contact physics and whether the object is released before first support contact."
- "E-0034 per-episode traces, eligibility counts, task-cluster distribution and the difference between reported success and failure denominators."
- "Whether KRA's existing displacement compensation already removes the relevant F3 deficit at matched Pi latency."
- "E-0035 outcome and residual failures."
```