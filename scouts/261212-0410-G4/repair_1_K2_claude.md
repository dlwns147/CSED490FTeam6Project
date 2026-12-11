## K2

The gate's objections hold against the version it judged, so I rebuilt the test around fixed handoff states and dropped the conditioning on each policy's own reaches.

Answering all the objections at once needs three changes:
- **Fix the arrival state.** Both policies must start from identical commanded pre-grasp states, not from their own reaches.
- **Vary three directions independently.** The direction to the named object's training position is crossed with the approach direction, and the training position is either occupied or emptied.
- **Compare remedies, not just diagnose.** The grounding remedy (guidance) and the execution remedy (augmentation) are tested side by side at board cost.

- title: "Does a small distilled student's grasp drift toward the training position from identical pre-grasp states, and is that fixed by position augmentation or by grounding guidance?"

- root_question: "Start a ≤20M distilled policy from the same commanded pre-grasp state next to the named object. Is its close point pulled toward that object's training position, independent of approach direction and of what sits there? And does an execution-side remedy (object-centric re-layout of demonstrations) beat a grounding-side remedy (instruction-contrast guidance) at matched board cost?"

- contribution: "If the hypothesis wins: from identical pre-grasp states, a 12M student distilled from π0.5 closes its gripper offset toward the named object's training position. This happens when that position is empty and whatever the approach direction, while π0.5 shows no such bias. Re-laying out the training demonstrations removes the bias and raises named-object task completion on the board; instruction-contrast guidance does neither, at twice the head cost. People building small or edge VLAs would put their effort into data re-layout rather than grounding guidance. People reporting decomposed grounding metrics, following 'execution is reliable' (arXiv:2602.24143), would stop assuming that holds for small distilled students."

- source_type: "bridge (our observation x a paper's account)"

- source: |
    1. **Observation E-0004/E-0010.** 32-82% of first windows head toward the named object, but the named object is lifted far less often, and 0/162 starts toward the training position recover. This is the phenomenon; without it there is no question.
    2. **arXiv:2612.03777 'Where Should VLA Policies Take Over?' §6.3.** π0.5's stable-grasp rate after commanded handoffs runs from 41.19% (top third of poses) to 11.59% (bottom third). The paper reaches handoffs by commanded pose with arrival criteria (≤1 cm, ≤5°, settled for 3 observations). It supplies both the handoff protocol and the arrival-geometry rival. Without it I would have no protocol to fix arrival states and no rival R1, and the test would be confounded again.
    3. **arXiv:2611.32206 'Seeing Is Not Reaching' §5.2 / App. C.** π0.5 completes 83/110 reached Position-Object episodes; with PSG, 204/263. On a Goal subset where every target was reached, PSG raised completion from 47.5% to 85.0%. This shows grounding guidance can help after the reach, so it must be an arm, scored on task completion (its unit). Without it the guidance comparator and the completion endpoint lose their basis.
    4. **arXiv:2611.23517 RageVLA.** It splits demos into object-centric phases, moves the gripper trajectory with the object, re-simulates and keeps only successes. It reports LIBERO-Object 0.965→0.215 when the object positions given to the policy are shuffled. This is the execution-side remedy. Without it there would be no tested recipe for the augmentation arm.

    I dropped arXiv:2602.24143 (Robust Skills) from the source list. It states the belief the result would update, but it changes neither the rival nor the test.

- first_pass: "Stage-2 K2, rebuilt after the value-gate round-1 REJECT. Changed: the reach-conditioned difference-in-differences is replaced by commanded identical handoffs with a factorial design (training-position direction × approach direction × position occupied/emptied); the endpoint moved from a 5 cm lift to official task completion; a remedy comparison with a guidance arm was added."

- thesis: "serves T-1 (instruction grounding on the board)"

- hypothesis: |
    **Mechanism kept.** The student's estimate of where to grasp the named object is pulled toward that object's training position. In teacher rollouts on fixed LIBERO layouts, the object's identity and the robot state predict the grasp pose almost perfectly, so this shortcut costs nothing in training.

    **Predictions.**
    - At identical handoffs with the training position emptied, the close-point offset has a component along the unit vector toward the training position (β_slot) of ≥1.5 cm. Offsets are measured in the object frame, minus the student's own offset when the object sits at its training position (which removes shape-driven grasp offsets).
    - β_slot is larger than the approach-direction component |β_app| and exceeds π0.5's β_slot by ≥1.0 cm.
    - Completion from crossed-position handoffs is ≥20 points below completion from training-position handoffs, more than π0.5's drop.
    - A linear probe of object position from the encoder's features is biased toward the training position, which says whether the shortcut sits in the encoder or the head (secondary).

    **Second mechanism, rejected.** Grounding fades near the object: the instruction's influence drops late in the approach and a visual prior for the object usually found at that place takes over. This is PSG's account. It is weaker as a hypothesis because it needs a visible distractor at the training position and predicts guidance fixes the failure. The occupied/emptied factor tests it directly, so it serves as rival R2 rather than being dropped untested.

    **Second intervention, rejected.** An object-relative action frame, where the head predicts the grasp relative to the localised named object, is weaker than re-layout augmentation. It depends on localising the named object correctly, which is grounding, so it would confound the two mechanisms. It would also change the deployed architecture and its board cost.

- rival: |
    - **R1, arrival geometry / approach undershoot (arXiv:2612.03777).** The offset follows the approach direction (β_app dominates) and β_slot ≈ 0, because the training-position direction is varied independently of the approach.
    - **R2, late re-targeting to a distractor / grounding (arXiv:2611.32206).** β_slot > 0 and re-targeting events (gripper moves >6 cm toward another object before closing) appear only when another object occupies the training position. Both vanish when it is emptied, and guidance restores completion at the handoffs.
    - **R3, a generic location prior.** The offset points toward where any object was grasped in training. Adding the direction to the nearest training grasp location of other objects as a third regressor separates it: under R3 that regressor's coefficient is about equal to β_slot.

- estimand: "Student-minus-teacher β_slot in cm, with the training position emptied, from regressing the object-frame close-point offset (minus the policy's own offset at the training position) on u_slot, u_app and u_other. Cluster bootstrap by cell."

- poc: |
    **Experiment 1, diagnostic (≈6-7 GPU-h, 0 board-hours required).**
    - Units: 20 LIBERO-Object crossed-position cells, where the named object sits in another object's training position.
    - Handoffs: commanded pre-grasp poses 8 cm from the named object, from 4 horizontal directions (0°, 90°, 180° and 270° relative to u_slot), with 2612.03777's arrival criteria.
    - Factor: training position occupied as in the benchmark, or emptied with everything else fixed.
    - Count: 20 cells × 4 directions × 2 occupancy × 5 rollouts = 800 episodes per policy, plus 400 at the training position as the baseline (20 × 4 × 5).
    - Policies: the deployed student (sim, int8 encoder emulated) and π0.5, from the same simulator states.
    - Scorer (automatic, from simulator poses): the gripper-centre offset at first close, a re-targeting event (>6 cm toward another object before closing), official task completion, and lift ≥5 cm as a secondary measure.
    - Precision: assuming an offset SD of ~2 cm and 20 clusters, the SE of β is ≈0.3 cm. The SE of the completion difference is ≈0.05.
    - Cost: π0.5 sim ≈4-5 GPU-h, student <1 GPU-h, probe ≈0.5 GPU-h.
    - Feasibility facts to check first, on one cell (≤0.5 GPU-h): that our LIBERO build accepts commanded handoffs and edits removing an object, and that the student's sim pipeline runs from a mid-episode state.

    **Experiment 2, remedy (only after a WIN; ≤12 GPU-h, ≤12 board-hours).**
    - Arms, all with the same head: (a) the deployed student; (b) the student plus instruction-contrast guidance (PSG/CIG-style: two head passes, instruction vs null instruction; board latency measured and reported); (c) the student retrained on RageVLA-style re-laid-out demonstrations (object-centric phases moved with the object to other objects' positions, re-simulated, kept only on success). Arm (c) has the same architecture and the same board latency.
    - Training cost: ≈7 GPU-h for (c), plus CPU replay.
    - Endpoints: named-object completion on the board, from the standard initial states of the crossed-position cells; completion from the Experiment-1 handoffs in sim; retention on the 210 LIBERO-Plus Spatial board cells.
    - Statistics: paired cluster bootstrap, 20k draws, seed 20261201.

- win_kill: |
    **WIN (Experiment 1).** All of the following, which together count as evidence of a training-position-tied grasp in the student:
    - with the position emptied, student β_slot ≥1.5 cm (CI > 0);
    - student − teacher β_slot ≥1.0 cm (CI > 0);
    - β_slot > |β_app| and β_slot > β_other;
    - re-targeting events in <10% of episodes in both occupancy conditions;
    - the student's completion drop from training-position to crossed-position handoffs exceeds π0.5's by ≥20 points (CI > 0).

    The 1.5 cm threshold is about one third of a LIBERO-Object item's width, the scale at which grasps slip. The 20-point threshold is below the 30-point spread that 2612.03777 reports from arrival geometry alone, which our fixed handoffs remove.

    **KILL.** Any one of these:
    - β_slot CI includes 0 with the position emptied;
    - β_app dominates (the student undershoots its approach: R1);
    - β_slot appears only with the position occupied, together with re-targeting (R2, grounding).

    Under R2, Experiment 2 switches to testing guidance. Under R1, the project's lever is handoff or approach control, not data.

    **Experiment 2.** It confirms the method only if arm (c) beats (b) on named completion on the board by ≥10 points (CI > 0) at ≤ its latency, with retention on Spatial ≥ −3 points. If (b) ≥ (c), the PSG result (47.5→85 after the reach) carries over to small students and the grasp offset is real but not the bottleneck: report it as a mechanism without method value.

    **Counterexample check.**
    - Rival true and the WIN still firing would need:
      - a bias aligned with the training position that does not depend on distractors (excluded by emptying the position);
      - one that does not depend on approach (excluded by the 4 directions);
      - and one that is not caused by object shape (excluded by subtracting the training-position offset in the object frame).
    - The remaining case is a localisation bias in the encoder, which is still position-tied rather than grounding. The probe reports it. It does not change the Experiment-2 decision, because re-layout targets both encoder and head.

```repair
repair:
- {id: "K2", answers: ["approach undershoot from the old-position side yields the same signed offset -> 4 commanded approach directions crossed with u_slot; the offset regressed on u_slot and u_app separately; WIN needs β_slot > |β_app|", "conditioning on each policy's own reaches selects different arrival poses -> identical commanded handoff states for student and teacher (2612.03777 arrival criteria); no reach conditioning", "arrival geometry alone moves grasp success by more than the threshold (41.19 vs 11.59%) -> geometry fixed by design; threshold set below that spread and applied only to same-state contrasts", "PSG counts are task completions, not a 5 cm lift -> primary endpoint is official task completion; lift is secondary", "PSG raised completion on reached targets 47.5→85, so failure after reach does not rule out guidance -> guidance is an explicit arm in Experiment 2 and in the KILL logic; WIN on mechanism alone no longer prescribes the remedy", "no denominator for close-within-5-cm episodes; precision assumed -> the design sets its own counts (800 + 400 per policy), SE derived from them; a one-cell feasibility check comes first", "a null conditional contrast leaves late re-targeting unproven -> re-targeting events scored directly, and the occupied/emptied factor separates distractor re-targeting (R2) from a position-tied grasp", "association-as-mechanism -> interventions: emptying the training position, varying the approach direction, and in Experiment 2 breaking the association by re-layout, compared with guidance at matched board cost"], changed: "test: identical-handoff factorial (training-position direction × approach direction × occupancy) with object-frame offsets; mechanism narrowed to a training-position-tied grasp-location estimate (encoder vs head separated by a probe); method: RageVLA-style object-centric re-layout of distillation data vs instruction-contrast guidance at matched board latency, scored on board named-object completion", dropped: ""}
```

```searches
searches:
- {query: "demonstration augmentation relocate objects re-anchor grasp trajectory replay LIBERO position generalization MimicGen-style VLA 2026", where: "arXiv / NeurIPS", hits: ["arXiv:2611.23517 RageVLA", "NeurIPS2026-155020 Pose6DAug", "NeurIPS2026-162907 Self-Bootstrapping Frozen VLAs on Empirically Zero-Success Layouts", "arXiv:2602.06512 Approaching-Phase Augmentation", "arXiv:2602.06556 LIBERO-X", "arXiv:2605.02757"], open: "no paper compares re-layout augmentation with grounding guidance at fixed handoffs or at matched device cost"}
refs:
- {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over? Learning Capability Regions for Handoff State Selection", url: "https://arxiv.org/html/2612.03777", checked: "2026-12-12"}
- {id: "NeurIPS2026-162907", title: "Self-Bootstrapping Frozen VLAs on Empirically Zero-Success Layouts", url: "https://neurips.cc/virtual/2026/162907", checked: "2026-12-12"}
- {id: "NeurIPS2026-155020", title: "Pose6DAug: Physically Plausible Multi-View Object Swapping for Robot Data Augmentation", url: "https://neurips.cc/virtual/2026/poster/155020", checked: "2026-12-12"}
- {id: "arXiv:2602.06556", title: "LIBERO-X", url: "https://arxiv.org/pdf/2602.06556", checked: "2026-12-12"}
papers:
- {id: "arXiv:2612.03777", title: "Where Should VLA Policies Take Over?", date: "2026-12", result: "π0.5 stable-grasp rate after commanded handoffs: top third of poses 41.19%, middle 13.88%, bottom 11.59% (80 scenes; top beats bottom in 70/80); Fig. 5(a) bar heights disagree with the text", assumption: "a pose scorer ranks candidate handoffs; arrival ≤1 cm / ≤5°", endpoint: "stable grasp after handoff, LIBERO-Object swaps", open: "no analysis of offset direction relative to training positions; no small policies", contradicts: ""}
- {id: "arXiv:2611.23517", title: "RageVLA (method detail)", date: "2026-11", result: "object-centric phase splitting, trajectory moved with the object, re-simulated and kept on success; LIBERO-Object 0.965→0.215 when the object positions given to the policy are shuffled", assumption: "the policy takes perception outputs (object positions)", endpoint: "LIBERO / PRO success", open: "no comparison with grounding guidance; no on-device cost", contradicts: ""}
```

**What I could not verify:**
- the student's offset SD (I assumed 2 cm);
- whether our LIBERO build supports commanded handoffs and object removal (the first check in Experiment 1 settles both);
- whether PSG can be implemented on our architecture (arm (b) is a PSG/CIG-style instruction contrast, not PSG itself);
- RageVLA's ablation that separates action augmentation from perception augmentation (not seen in the abstract);
- the discrepancy between the text and Fig. 5(a) in 2612.03777.

Sources:
- [Where Should VLA Policies Take Over? (arXiv:2612.03777)](https://arxiv.org/html/2612.03777)
- [Seeing Is Not Reaching (arXiv:2611.32206)](https://arxiv.org/html/2611.32206)
- [RageVLA (arXiv:2611.23517)](https://arxiv.org/pdf/2611.23517)
- [Self-Bootstrapping Frozen VLAs (NeurIPS 2026)](https://neurips.cc/virtual/2026/162907)
- [Pose6DAug (NeurIPS 2026)](https://neurips.cc/virtual/2026/poster/155020)
- [Approaching-Phase Augmentation (arXiv:2602.06512)](https://www.arxiv.org/pdf/2602.06512)
- [LIBERO-X (arXiv:2602.06556)](https://arxiv.org/pdf/2602.06556)
- [arXiv:2605.02757](https://arxiv.org/html/2605.02757)
- [SynthDemo-RL (arXiv:2609.21650)](https://arxiv.org/pdf/2609.21650)
- [Tutorial note on simulated VLA data (arXiv:2508.06547)](https://arxiv.org/pdf/2508.06547)
- [arXiv:2510.17640](https://www.arxiv.org/pdf/2510.17640)
- [TempoVLA (arXiv:2606.06491)](https://arxiv.org/pdf/2606.06491)
