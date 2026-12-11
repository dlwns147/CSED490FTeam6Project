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

```repair
repair:
- {id: "K1", answers: ["drift can produce the probe gap, boundary returns and oracle value -> drift-free teacher handover gate (Step 1); the rival predicts ≤5% wrong-subgoal there, and WIN needs ≥20%", "a linear-probe gap does not show the head uses the cue -> forced-input completion bottleneck + flip test at handover states (switch ≥0.30), meeting the G-0014 revival condition", "wrong subgoal undefined for order-free tasks; oracle supplies a plan -> order-free BDDL completion vector; wrong subgoal = acting on an already-satisfied predicate; no oracle at test time", "MAP-VLA / NS-VLA already use stage information -> novelty restricted to a parser-free, order-free, learned completion input on a ≤20M student, compared with robot-state correction; ProgVLA (aux-only, temporal target, no intervention, no DAgger) is the closest prior and motivates the bottleneck", "make the matched method comparison primary, FastOPD-style supervision common -> arms S vs R on a common FastOPD-style base, same rollouts and teacher-query budget Q, board success as the estimand", "500 starts over 10 tasks do not give a 3-pt task-cluster SE; valid boundaries not counted -> Step 0 measures between-task SD and per-task valid boundaries; MDE stated (≈8 pts if SD≈10); add LIBERO-90 multi-predicate clusters if SD>12", "G-0001 boundary correlation does not meet the timing-matched revival -> G-0001 dropped from sources and predictions"], changed: "mechanism: completion cue unresolved by the small encoder because imitation gradients on it are sparse; method: order-free completion bottleneck as the head's input; test: matched-budget S vs R on the board, gated by drift-free handovers, with a causal flip test; GPU need ≈17-18 h (over the cap; user approval needed)", dropped: ""}
```

```searches
searches:
- {query: "subtask progress completion predictor bottleneck VLA policy LIBERO-Long learned stage estimate without language model 2026 DAgger student states", where: "arXiv / CVPR", hits: ["arXiv:2605.28231 ProgVLA", "arXiv:2601.07060 PALM", "arXiv:2604.15671 Long-Term Memory for VLA-based Agents (Skill-VLA)", "arXiv:2603.09292 See, Plan, Rewind", "arXiv:2603.27670 ProgressVLA", "arXiv:2610.32776 Predictive Long-Horizon Progress Modeling"], open: "no stage signal as a forced input with a causal test; no comparison with robot-state DAgger at matched query budget"}
- {query: "NS-VLA arXiv:2603.09542 abstract", where: "arXiv", hits: ["arXiv:2603.09542 NS-VLA: Towards Neuro-Symbolic Vision-Language-Action Models"], open: "whether the stage pointer needs a parser/LM at inference; model size unstated"}
refs:
- {id: "arXiv:2605.28231", title: "ProgVLA (NAVER LABS; title as seen in search)", url: "https://arxiv.org/html/2605.28231", checked: "2026-12-12"}
- {id: "arXiv:2603.09542", title: "NS-VLA: Towards Neuro-Symbolic Vision-Language-Action Models", url: "https://arxiv.org/abs/2603.09542", checked: "2026-12-12"}
- {id: "arXiv:2601.07060", title: "PALM: Progress-Aware Policy Learning via Affordance Reasoning for Long-Horizon Robotic Manipulation", url: "https://arxiv.org/abs/2601.07060v1", checked: "2026-12-12"}
papers:
- {id: "arXiv:2605.28231", title: "ProgVLA", date: "2026-05", result: "0.1B flow policy with auxiliary progress heads: LIBERO Long 85.1→88.6, average 88.8→91.1; heads used only in training (loss + per-sample reweighting)", assumption: "temporal progress target r_t = max(0, 1−(T−t)/500); successful demos only", endpoint: "LIBERO suite success", open: "no subgoal target, no intervention showing the action path uses progress, no on-policy comparison", contradicts: ""}
- {id: "arXiv:2603.09542", title: "NS-VLA", date: "2026-03 (v4 2026-11)", result: "LIBERO 76.5 / LIBERO-Plus 51.8 vs backbone 71.2 / 45.4; long-horizon +12.7 over the strongest baseline; real robot 40→60%", assumption: "instruction parsed into a primitive plan tracked by a gated monotone stage pointer", endpoint: "success %", open: "parser at inference unclear; ordered plan; size unstated", contradicts: ""}
- {id: "arXiv:2601.07060", title: "PALM", date: "2026-01", result: "LIBERO-LONG 91.8 with within-subtask progress prediction", assumption: "affordance reasoning alongside progress", endpoint: "success %", open: "LM use at inference unverified", contradicts: ""}
```

**What I could not verify:**
- **Our own data.** The LIBERO-10 per-task effects and boundary counts, the student's input history, and whether π0.5 velocity queries fit the Q budget as estimated.
- **Literature.** How many LIBERO-90 tasks have ≥2 goal predicates; whether NS-VLA needs a parser at inference; PALM's inference inputs.

Sources:
- [ProgVLA (arXiv:2605.28231)](https://arxiv.org/html/2605.28231)
- [NS-VLA (arXiv:2603.09542)](https://arxiv.org/abs/2603.09542)
- [PALM (arXiv:2601.07060)](https://arxiv.org/abs/2601.07060v1)
- [PALM, CVPR 2026 poster](https://cvpr.thecvf.com/virtual/2026/poster/38810)
- [Skill-VLA (arXiv:2604.15671)](https://arxiv.org/pdf/2604.15671)
- [See, Plan, Rewind (arXiv:2603.09292)](https://arxiv.org/html/2603.09292)
- [ProgressVLA (arXiv:2603.27670)](https://arxiv.org/abs/2603.27670)
- [Predictive Long-Horizon Progress Modeling (arXiv:2610.32776)](https://arxiv.org/pdf/2610.32776)
