# Revised candidates after repair round 1 (authors' repairs; ids unchanged)

## K1

- **title:** "For a small distilled student on long-horizon tasks, where should a fixed teacher-query budget go: into a completion cue the head is forced to use, or into teacher corrections at the robot states the student actually reaches?"
- **root_question:** "At fixed deployment cost, sim rollouts and teacher-query budget, does a ≤20M student distilled from π0.5 gain more LIBERO-10 board success from a completion bottleneck, or from teacher action labels at its own visited robot states (DAgger)? The bottleneck is an order-free predicate estimate, read from vision and fed as an input to the flow head."
- **contribution:** "If the bottleneck wins: the long-horizon loss of small VLA students comes from a completion cue the small encoder does not resolve. It is not drift, so teacher queries spent on recovery states do not recover it. A forced-input completion bottleneck does, at near-zero inference cost. Edge-VLA distillers would then spend supervision on completion labels, which the simulator gives for free, rather than on DAgger queries. If DAgger wins, the opposite holds and the stage-supervision line (ProgVLA, MAP-VLA, NS-VLA) is not the lever for small students."
- **source_type:** "bridge (our observation x a paper's account)"
- **source:** Each source, and what removing it would change:
  - **(1) Our README / PI_RESULTS line.** The board student trails π0.5 by 4.7 (Spatial), 7.6 (Object) and 18.1 (LIBERO-10). This is the phenomenon and the board endpoint; without it there is no board question.
  - **(2) arXiv:2610.02832 FastOPD, Alg. 1 steps 3-5.** The teacher is queried at student *denoising* states while the robot observation is drawn from the dataset; Long is 59.6 vs a teacher at 94.8. Removing it removes the shared base (FastOPD-style flow supervision common to both arms). It also removes the reason robot-state correction is an untested comparator rather than a settled one.
  - **(3) arXiv:2605.28231 ProgVLA (0.1B).** Its progress heads are training-time losses only and not an input at deployment. The target is temporal progress, not completion. Long goes 85.1→88.6, with no intervention showing the action path uses progress and no on-policy comparison. This is the closest prior stage supervision for a small flow policy; removing it removes the reason the method must be a forced input with a completion target, and the aux-only arm's expected size.
  - **(4) MAP-VLA arXiv:2511.09516 §IV-E and NS-VLA arXiv:2603.09542.** Both inject stage information (stage-specific prompts; a parsed plan with a monotone stage pointer) into large policies. Removing them would leave the novelty claim unchecked. They set it as: no language parser, no fixed order, and a deployable ≤20M student.
  - **(5) Internal E-0014 / G-0014.** A privileged auxiliary target loss was retired, with a closed-loop switch increment of +0.02 [−0.03, +0.08]. Removing it removes the causal-use requirement (the flip test) and the reason for a bottleneck instead of an auxiliary loss.
  - **Dropped:** G-0001, because the 1-step boundary prediction cannot meet its timing-matched revival condition here. Also the unidentified "LIBERO-10 needs no memory" paper, which changes nothing in the test.
- **first_pass:** "K1 from stage 2. The repair turns the probe/oracle diagnosis into a matched method comparison (completion bottleneck vs robot-state DAgger on a common FastOPD-style base). Wrong-subgoal scoring is now order-free. Drift-free teacher handover states separate unresolved-cue failures from drift. A flip test on the learned stage signal is added."
- **thesis:** "new: what limits a distilled student's long-horizon ability, and where transfer supervision should be spent (frontier Goal A2, 'what no method does yet')"
- **hypothesis:**
  - **Mechanism.** The completion cue (e.g., whether the soup can is already in the basket) is a small visual feature. Imitation gradients reach it only on the ~2-5% of frames near a boundary, so the int8 encoder discards it. DAgger labels at student states add more action targets of the same kind and almost no gradient on that feature.
  - **Method (arm S).** A 2-layer completion head on encoder features predicts the order-free vector c ∈ {0,1}^k of BDDL goal predicates. Sim gives these labels for free on every frame, including the shared student rollouts. The predicted ĉ is the flow head's only stage input (a bottleneck: ĉ is concatenated and the head is trained on predicted ĉ, not true ĉ), so the head cannot ignore it the way it ignored the G-0014 auxiliary readout.
  - **Predictions.**
    - (a) At drift-free teacher handover states, the base student makes wrong-subgoal moves in ≥20% of handovers.
    - (b) S beats R on board LIBERO-10 success by ≥8 points.
    - (c) Flipping ĉ at handover states switches the approached object in ≥30% of cases.
    - (d) S's encoder decodes completion within 5 points of the teacher's features, while R's does not.
  - **The weaker alternative intervention, and why I dropped it.** The alternative was a proprioceptive event memory: a count of gripper close-open cycles fed to the head. It cannot tell which object was placed in order-free tasks. It also miscounts after drops and regrasps, which are exactly the drift events the rival invokes, so it would confound the contrast it is meant to decide.
- **rival:**
  - **Account.** Compounding error from student-visited robot states (DAgger theory; the open point of FastOPD). This is the gate's scenario: earlier motor error can, for example, leave the wrist partly covering the basket, which hides the cue and causes returns at the boundary.
  - **Predictions on the same units.**
    - (a) At drift-free teacher handover states, the base student rarely makes wrong-subgoal moves (≤5%), because the cue is clear and those states are in its training distribution (it was trained on teacher rollouts).
    - (b) R beats or ties S on board success.
    - (c) Any gain from S does not depend on ĉ: the flip switches <10% of approaches.
- **estimand:** "Board LIBERO-10 success, S − R, in points: paired by task and initial state, task-cluster bootstrap (20k draws, seed 20261201). It is read only if handover diagnostic (a) passes."
- **poc:**
  - **Units.** The 10 LIBERO-10 tasks (task clusters) × the board comparison's initial states. Every BDDL goal is a conjunction, so wrong-subgoal means: approaching to within 5 cm and closing on an object whose goal predicate is already true, or undoing a satisfied predicate. Any valid order counts as progress. No demonstrator order is imposed.
  - **Step 0 (feasibility facts, ≈1 GPU-h, existing trajectories).**
    - Count the valid boundaries per task: episodes with ≥1 predicate satisfied and the task incomplete.
    - Compute the between-task SD of the paired student−teacher effect from per-task results.
    - If that SD is >12 points, 10 clusters cannot resolve 8 points (t₉ half-width ≈ 2.26·SD/√10). In that case, add LIBERO-90 tasks with ≥2 goal predicates as extra clusters. I could not verify their count.
  - **Step 1 (drift-free handover diagnostic, ≈1.5 GPU-h).** π0.5 runs in sim until the first predicate is satisfied, then the base student takes over; 20 handovers per task. Score the wrong-subgoal rate and success from handover. This is the gate.
  - **Step 2 (the two arms, common base).** The base is the current head with FastOPD-style teacher-velocity supervision on dataset observations. Both arms use the same 2 rounds × 500 student rollouts and Q ≈ 50k teacher action-chunk queries.
    - **R:** the Q queries label student-visited states.
    - **S:** the Q queries label additional teacher-rollout states, plus the completion bottleneck trained on predicate labels from the same student rollouts.
    - In both arms the encoder is fine-tuned and requantised and the Hailo model is recompiled on the host, so the arms match on encoder capacity and on-board cost (one MLP of ≈0.1M parameters; latency within 1 ms, measured).
    - Cost: ≈12 GPU-h for both trainings plus ≈3 GPU-h for sim screening (500 episodes per arm) and the flip test at handover states.
  - **Step 3 (board).** Both arms, 10 tasks × 20 initial states, 400 episodes, ≈7 board-hours.
  - **Precision.** If the between-task SD is ≈10, SE ≈ 3.2, so the 8-point effect is just resolvable.
  - **Total ≈17-18 GPU-h, above the 12 GPU-h cap.** The PI needs to ask the user. The board run is within its cap.
- **win_kill:**
  - **Gate (Step 1).** If the wrong-subgoal rate at clean handovers is ≤5% and success from handover is within 10 points of the teacher, the drift account wins. Stop and spend teacher queries on robot-state correction; no S arm is trained.
  - **WIN.** All of: handover wrong-subgoal rate ≥20%; board S − R ≥ +8 with the CI lower bound >0; flip switch rate ≥0.30 (vs G-0014's +0.02); S's encoder probe within 5 points of the teacher's. Then completion supervision through a forced input is the transfer lever for small students, and the next step is FastOPD + S vs FastOPD + R on LIBERO-Plus Long cells.
  - **KILL.** R − S ≥ +8 with the CI excluding 0, or S − R ≥ 8 but a flip switch rate <0.10, so the gain is not through the stage signal. Drift is the bottleneck and queries go to recovery states.
  - **Inconclusive.** |S − R| < 8: report as unresolved at 10 clusters. No method claim.
  - **Counterexample test (rival true, can WIN still fire?).**
    - *Drift hides the cue.* This cannot fire the gate: handovers come from teacher states, so there is no prior student error.
    - *S wins because the bottleneck is a generic regulariser or adds capacity.* The flip test is there to catch this.
    - *S wins because its predicate labels come from student rollouts.* Those labels carry no action targets, so they teach no recovery behaviour.
    - *S's extra teacher-state queries act as more BC data.* R gets the same Q.
    - No case survives in which drift is true and all four WIN conditions fire.


### Diff vs the judged K1
repair:
- {id: "K1", answers: ["drift can produce the probe gap, boundary returns and oracle value -> drift-free teacher handover gate (Step 1); the rival predicts ≤5% wrong-subgoal there, and WIN needs ≥20%", "a linear-probe gap does not show the head uses the cue -> forced-input completion bottleneck + flip test at handover states (switch ≥0.30), meeting the G-0014 revival condition", "wrong subgoal undefined for order-free tasks; oracle supplies a plan -> order-free BDDL completion vector; wrong subgoal = acting on an already-satisfied predicate; no oracle at test time", "MAP-VLA / NS-VLA already use stage information -> novelty restricted to a parser-free, order-free, learned completion input on a ≤20M student, compared with robot-state correction; ProgVLA (aux-only, temporal target, no intervention, no DAgger) is the closest prior and motivates the bottleneck", "make the matched method comparison primary, FastOPD-style supervision common -> arms S vs R on a common FastOPD-style base, same rollouts and teacher-query budget Q, board success as the estimand", "500 starts over 10 tasks do not give a 3-pt task-cluster SE; valid boundaries not counted -> Step 0 measures between-task SD and per-task valid boundaries; MDE stated (≈8 pts if SD≈10); add LIBERO-90 multi-predicate clusters if SD>12", "G-0001 boundary correlation does not meet the timing-matched revival -> G-0001 dropped from sources and predictions"], changed: "mechanism: completion cue unresolved by the small encod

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


### Diff vs the judged K2
repair:
- {id: "K2", answers: ["approach undershoot from the old-position side yields the same signed offset -> 4 commanded approach directions crossed with u_slot; the offset regressed on u_slot and u_app separately; WIN needs β_slot > |β_app|", "conditioning on each policy's own reaches selects different arrival poses -> identical commanded handoff states for student and teacher (2612.03777 arrival criteria); no reach conditioning", "arrival geometry alone moves grasp success by more than the threshold (41.19 vs 11.59%) -> geometry fixed by design; threshold set below that spread and applied only to same-state contrasts", "PSG counts are task completions, not a 5 cm lift -> primary endpoint is official task completion; lift is secondary", "PSG raised completion on reached targets 47.5→85, so failure after reach does not rule out guidance -> guidance is an explicit arm in Experiment 2 and in the KILL logic; WIN on mechanism alone no longer prescribes the remedy", "no denominator for close-within-5-cm episodes; precision assumed -> the design sets its own counts (800 + 400 per policy), SE derived from them; a one-cell feasibility check comes first", "a null conditional contrast leaves late re-targeting unproven -> re-targeting events scored directly, and the occupied/emptied factor separates distractor re-targeting (R2) from a position-tied grasp", "association-as-mechanism -> interventions: emptying the training position, varying the approach direction, and in Experiment 2 b
