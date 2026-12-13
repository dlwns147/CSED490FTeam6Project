## K2

- title: Does stage ambiguity in the student's own inputs, rather than execution continuity or extra fine-tuning, explain why DAgger labels barely help the 12M Pi student on LIBERO-10? And does action history beat the best history-free recipe at matched Pi cost?
- root_question: Original field decision: when distilling a memoryless VLA into a compressed edge student, should the next recipe change be a history or memory pathway in the student, or more and better on-policy labels and execution fixes? The rival that makes it consequential is "history helps only as execution continuity or as extra optimisation." That rival predicts that the cheapest history-free recipes (continued training, an auxiliary loss, last-action conditioning) win. On Plus L10 this question is: does K=8 executed-action history beat the strongest history-free recipe by ≥10 pp at ≤1.10× head latency? The decision also needs a mechanism read, which is whether the student's inputs leave the teacher's action ambiguous at subtask boundaries.
- contribution: If history wins over every history-free arm and the mechanism read holds, then a compressed student of a memoryless teacher needs state its teacher does not. Anyone distilling VLAs to the edge should add a cheap action-history pathway instead of more DAgger rounds. If a history-free arm wins, that arm ships and memory heads are retired for this student on fully observable L10. If K=1 matches K=8, the cheaper continuity recipe ships and the stage-aliasing claim is retired.
- source_type: bridge (our observation x a paper's account), now with a single named replacement for the rejected probe.
- source:
  - (1) Obs line 3, L10 board 62.9 vs π0.5 81.0. Without it there is no deficit.
  - (2) E-0032, C 60.0 vs base 58.1 and R−C −1.9 [−10.7, +7.1]. Without it there is no stalled-DAgger puzzle.
  - (3) E-0042 p0 describes head N, so the gate says it does not establish C's interface. Feasibility fact 1 below is to read C's actual input spec from its config and code before any training.
  - (4) CritiQ arXiv:2505.09546. It supplies the unrealizable-label mechanism, and it supplies the measurable definition below: teacher-action conflict conditional on the student's full input. Without it the mechanism has no testable form.
  - (5) ActMem-VLA arXiv:2609.37307 and the gate-cited Table I (55.0% vs 40.6% over T6–T8 against a history-free trainable expert, and the history-free variant wins T8). I have not opened Table I myself. It makes the A arm and a no-regression check on non-aliased tasks mandatory.
  - (6) PTP arXiv:2505.09561 for the past-action auxiliary loss. Removing it drops that loss from H and A only.
  - (7) 2611.32245, the handoff rival, known only from the project's map. Removing it removes the K=1 and re-homing contrast.
  - E-0032 per-task heterogeneity is dropped as decoration.
- first_pass: Repair of stage-2 K2 after the Codex REJECT and Claude PARK.
- thesis: new: when does a distilled edge student need state the teacher does not?
- hypothesis: Mechanism kept: aliasing induced by student compression, with a measurable prediction of its own. Mechanism dropped: the stage probe, which can decode poorly without any conflicting teacher actions, and which a history gain can also satisfy through velocity or grasp continuity. Both of those were the gate's objection.
  - Estimand for the mechanism: on student-visited states from E-0032 C rollouts, teacher chunks are labelled by π0.5 at those exact states, with fixed noise seeds. Conditional teacher-action conflict is the held-out flow-matching label loss of a head given the student's full input (both frames' features, 8-d state, instruction) and nothing else.
  - Offline arms, all fine-tuned from C on the same cached labels for the same steps (cached features, so no sim): C′ (C continued, no change); A (past-action auxiliary loss only, history zeroed); K1 (last executed action + state velocity only, i.e. continuity); K8 (8 executed chunks via GRU, plus the auxiliary loss); K8s (K8 evaluated with history from another episode of the same task); Fh (8 cached past encoder-feature frames, which costs no NPU work, at matched head latency).
  - Predictions under aliasing: K8 reduces held-out label loss at boundary states (±10 ticks of a predicate-defined subtask boundary) by ≥10% relative vs K1, with a clustered CI above 0. The reduction at non-boundary states is ≤⅓ of that. K8s gives ≤⅓ of K8's boundary gain.
  - Predictions under the rivals:
    - Continuity: K1 recovers ≥⅔ of K8's gain, spread uniformly over states.
    - Extra optimisation: C′ ≈ A ≈ K8 ≈ K8s.
    - Handoff: no label-loss gain from any history arm, and failures cluster at re-homed handoff poses.
  - Method design follows from this. If aliasing holds, the minimal sufficient history is the shortest K whose boundary gain saturates, and the K sweep is the offline run itself. So the shipped recipe is chosen by the offline curve, not tuned online.
- rival: The strongest eligible history-free recipe is C′ or A, trained with identical extra steps, and it costs 1.00× head latency. Counterexample from the Codex objection, with H at 150/210 (+11.4 pp), A at 162/210 (+17.1 pp) and C at 126/210. The old rule adopted H. The new rule compares H against max(C′, A, K1) as the incumbent. H−A = −5.7 fails the WIN clause, so A ships. K1 is on the same footing. It beats C′ at 1.01× latency, and if K1 ≥ K8 − 3 pp then K1 ships over K8. The causal read ("history carries stage") is secondary and is reported only if K8 − K8s ≥ +7 and K8 − K1 ≥ +7 on the closed-loop endpoint, as well as the offline label-loss prediction.
- estimand: (primary, method) paired success difference between the best history arm and max(C′, A, K1) on the same Plus L10 episodes, task-cluster bootstrap (20k draws, seed 20261201). (secondary, mechanism) boundary-state held-out label-loss reduction of K8 over K1, clustered over tasks.
- poc:
  - Stage 0, no sim (≈2–3 GPU-h, a projection, since the arm-level training cost is unmeasured):
    - Read C's input spec.
    - Time K1, K8 and Fh heads on the Pi CPU with random weights (minutes). Pass if p95 ≤ 1.10× C's 26.6 ms head time.
    - Label E-0032 C failures by predicate (wrong or repeated subtask vs a failure inside the correct subtask).
    - Train the six offline arms on cached features and evaluate held-out label loss, with a task-held-out split so that no state in the test split shares a task-episode with training.
  - Stage 1, closed loop, only if the stage-0 gate passes: C′, A, K1 and the best of K8/Fh, 210 Plus L10 episodes each (105 cells × 2 draws). Sim cost ≈0.5–1 GPU-h per arm. Training reuses the stage-0 checkpoints, so stage 1 adds sim only (≈3–4 GPU-h). Total ≈6–8 GPU-h, below the 12 GPU-h cap. The two E-0032 figures (≈16.9 GPU-h for the whole experiment, from the gate's reading of HISTORY) are the only cost record, so this total is unverified.
  - Wall clock: stage 0 in one 4 h cycle, stage 1 in one more.
  - Precision: ten task clusters, ≈±9 pp paired half-width (obs line 13). So stage 1 can only certify a difference of about 12 pp or more. The decision margin is stated as 10 pp, so the interval-crossing case is named below.
- win_kill:
  - Stage-0 gate, mandatory (AND), so the handoff rival cannot pass it:
    - (a) K8 vs K1 held-out boundary label loss −10% or better, CI excluding 0;
    - (b) K8s gain ≤ ⅓ of K8's;
    - (c) wrong or repeated subtask failures ≥ 30% of C's failures;
    - (d) head time within 1.10×.
  - Why it is absolute and not relative: the gate asked for matched-dimension probes. The label-loss measure needs no probe, and (a) uses an input-matched comparison where K1 and K8 differ only in history length.
  - WIN (method contest): best history arm − max(C′, A, K1) ≥ +10 pp with a 95% lower bound > 0 and head latency ≤ 1.10× C. Ships: that history arm goes to a board L10 contest against t2_l10_dagger3bcall. Charge training steps and the history encoder's Pi cost to the history arm.
  - If a history-free arm wins (A or C′ ≥ history arm − 3 pp, or history − max(...) < +10): that arm ships and history is retired for ≤20M students on L10. If A wins, the general lesson is that the past-action auxiliary loss, not memory, drove the gain.
  - If K1 ≥ K8 − 3 pp and K1 − max(C′, A) ≥ +10: K1 ships as the cheaper recipe, and the stage-aliasing claim is retired.
  - Cached-feature history Fh matches K8 within 3 pp: it ships over K8 only if it costs less head time. It adds no Hailo work.
  - Stage-0 gate fails: stop. No closed-loop GPU time. The retired claim is limited to K8 history as a stage-aliasing remedy for this student. Execution and handoff then become the L10 lever, e.g. teacher labels on re-homed handoff states.
  - Inconclusive: the best history arm minus the incumbent is within [+5, +10], or the interval crosses +10. Reported as such, no board time, because 210 episodes cannot resolve below ≈12 pp.
- arithmetic:
  - Device cost per decision:
    - C: encoder on Hailo ≈8.8 ms/frame (unchanged), head 26.6 ms.
    - K1 adds 7+8 floats, which is negligible.
    - K8 adds 8×(8 steps × 7-d)=448 floats and a ≈0.1M-param GRU. The <0.5 ms figure is an estimate until stage 0 times it on the Pi.
    - Fh adds 8 cached feature vectors to the head's input and needs the head's interface to take them. Its cost is measured in stage 0.
  - Training: every arm is fine-tuned from C with identical extra steps, so no arm gets optimisation the others lack. This answers the gate's second confound.
  - Borrowed effect sizes, none used as a prediction:
    - ActMem +15.6 pp over π0.5 (LIBERO-Mem, constructed ambiguity, large model);
    - ActMem Table I 55.0 vs 40.6 (gate-cited, unopened);
    - HELM +5.4 pp (history 8→32, OpenVLA, LIBERO-Long);
    - 2611.32245 chaining 14.2 vs re-homed 82.8 (frozen π0.5, LIBERO-Goal pairs).

```repair
repair:
- {id: "K2", answers: ["Codex: WIN can select a dominated recipe (H +11.4 vs A +17.1) -> win_kill: incumbent is max(C', A, K1); A or K1 ships when it matches or beats the history arm", "Codex: H and A get extra optimisation C lacks -> every arm is fine-tuned from C with identical extra steps; C' (continued, no change) is the incumbent", "Codex: shuffled and zeroed history satisfy a continuity benefit -> K1 (last action + velocity) arm; the aliasing read needs K8-K1 >= +7 as well as K8-K8s >= +7", "Codex: poor linear stage decoding does not show conflicting teacher actions -> probe removed; mechanism estimand is held-out teacher-label loss given the student's full input, K8 vs K1 at boundary states", "Codex: small probe gap or few wrong-subtask errors cannot retire history as an execution aid -> loss retires only the K8 stage-aliasing remedy; K1 and A remain live and ship if they win", "Codex: precision and compute unverified -> stage 0 times the head on the Pi and reads C's input spec; budget ≈6-8 GPU-h flagged as a projection; ±9 pp means stage 1 can only certify ≈12 pp", "Claude: step-0 OR lets the handoff rival pass -> gate is AND and includes the shuffled-history clause", "Claude: probe gap confounded by feature dimension -> probe removed; comparison is input-matched (K1 vs K8)", "Claude: add cached encoder-feature history arm -> Fh arm at matched head latency", "Claude: at ±9 pp stage 1 kills only at about -4 -> stage 0 carries the kill and the inconclusive band [+5,+10] is named"], changed: "Method contest against max(C', A, K1) at matched training steps and Pi cost; mechanism measured offline as conditional teacher-label loss (K8 vs K1, boundary vs non-boundary, shuffled control) instead of a stage probe; adds K1 and Fh arms; each outcome names what ships or retires.", dropped: ""}
```

```searches
searches:
- {query: "none new in this repair", where: "n/a", hits: [], open: "No new component was searched. The repair reuses PTP (2505.09561), CritiQ (2505.09546) and ActMem (2609.37307) from earlier. Not verified by me: ActMem Table I (55.0 vs 40.6) and the PhaseVLA README, both cited only through the Codex objection; the 2611.32245 numbers, from the project's map; and all GPU-hour figures, which are projections."}
refs: []
papers: []
```
