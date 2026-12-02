## Analysis

The synthesis (iteration 14) produced two preregistered experiments for C-0043: E-0027 (behavioral overlap + nominal-start paired rollouts) and E-0028 (open-loop first-chunk command comparison). Both are queued in `mine_pending` and will run regardless of this vote.

**Evaluating voter 2's three stated fatal flaws:**

1. *"Rollout decision reports selective failure without comparing teacher outcomes on board successes."* This is a real gap in the decision rule for E-0027: teacher_failure_rate_on_board_failures > 0.5 would fire even if the teacher generally struggles on all 30 Robot-init cells. However, the teacher's aggregate Robot-init performance is bounded by the 89.5% Spatial aggregate; the design also measures `teacher_nominal_failure_rate` (which addresses C-0040) and the `teacher_vs_student_pose_penalty_correlation`. The gap weakens the selectivity inference but does not make the experiment misleading — results will still separate C-0040 (difficulty dominates) from C-0043 (pose-selective failure). The fix (add teacher failure rate on board-success cells as a contrast) can be specified as an S8 analysis instruction without rerunning the design; the data will be collected anyway.

2. *"Pose-effect decision lacks verified matched repeats."* The correlation metric is explicitly deferred if T01's nominal panel is unavailable — acknowledged in the preregistration. Not fatal.

3. *"Sanity checks can reject valid policy behavior."* The 0.05 rad threshold on teacher nominal heading error is tight but motivated: if the teacher is not target-directed at nominal start, the signed-heading-error framing has no reference point. This is a methodological detail that can be relaxed in the analysis specification if the threshold proves problematic.

None of voter 2's three items are fatal in the sense of "the experiment will produce invalid or uninterpretable results if run as designed." The behavioral overlap and command comparison experiments will generate useful signal. Doing another S1 pass would not preempt the queued experiments; they run FIFO and E-0027/E-0028 will start before any S1-redesigned successor could queue.

**Value of S3 vs. S1 while the experiments run:**

S3 work here is specific and non-redundant: C-0043's notes (updated this iteration) identify two mechanistically distinct senses of "inherited" — (a) the teacher's policy is itself brittle and the student copies this behavior at test time, requiring both teacher failure on the same cells and command-level similarity; (b) the teacher never generated training labels at perturbed starts so the student is simply OOD (which is C-0039). These two senses predict identical raw success overlap in E-0027 but different things for a remedy and for future experiments. Generating separate claims with their own predictions and falsification conditions uses the queue time productively and ensures T04 has a prepared interpretation for each experimental outcome instead of having to synthesize under a conflated claim.

Voter 2's argument is better suited as an S8 annotation ("also compare teacher failure rate on board-success cells") than as a reason to stay in S1.

```vote
next: S3
focus: [C-0043]
reason: "While experiments E-0027 (teacher behavioral overlap and nominal-start rollouts) and E-0028 (open-loop first-chunk command comparison) run in the queue, sharpen the mechanistic split inside C-0043 — (a) teacher policy is itself brittle to init shift and the student copies this behavior at test time, versus (b) the teacher never generated training labels at perturbed starts so the student is OOD there (C-0039) — into two distinct sub-claims each with their own predictions and falsification conditions, so T04 has a prepared interpretation for either experimental outcome."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```