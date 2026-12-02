I reviewed the candidate’s three diagnostics against the claim ledger, the Robot-init benchmark logs, and the locked opening-command experiment. The records check can establish training coverage, and the paired rollouts can test whether the teacher and student share starting-pose sensitivity. The proposed decision rules overstate what those measurements establish, and the candidate omits all three requested post-lift targets. These findings concern the designs. The bundle contains no results from the proposed diagnostics. [OBS:candidate.md] [OBS:experiment/poc.md]

## C-0043 — Teacher-inherited behavior under starting-pose shift

### Fatal flaws

1. **Training coverage cannot distinguish inherited error from independent failure.** Proposal 1 makes nearby teacher labels a prediction of inheritance and treats their absence as evidence that any co-failure comes from a training-coverage gap, C-0039. Both mechanisms can coexist. A student can generalize a teacher error learned at nearby states, and two policies can independently fail from a well-covered pose. The records check can establish which states and labels entered training. Even a verified match between sampled labels and test-time errors leaves the causal contribution of distillation unresolved. [INFER]

2. **The rollout decision can report shared pose sensitivity when changing the pose rescues neither model.** Proposal 2’s positive rule requires a positive teacher failure-rate contrast between the ten historical BCall board failures and the twenty board successes, plus a teacher nominal failure rate below 30%. A teacher that fails the same small subset of board-failure cells from both poses can pass both conditions. Conversely, a nonpositive contrast can occur when the teacher fails both groups frequently. Make the within-scene change in failure rate primary for the pose question, report both absolute teacher failure rates with uncertainty, and use the paired BCall simulation to test whether the same scenes are rescued in both models. Keep the one-run board grouping as a separate overlap measure. [OBS:candidate.md] [OBS:knowledge/claims.jsonl] [INFER]

3. **The opening-command probe can mistake a shared steering bias for pose-induced under-correction.** Proposal 3 collects nominal controls but decides from perturbed headings alone. A steering offset present at both poses could pass the revised student-error gate and the teacher–student sign-agreement threshold. Score the paired change on a common geometric axis and verify that oppositely directed offsets reverse the error on comparable approaches to the same target. The teacher rollout uses five actions per decision, while the probe scores eight predicted actions. Compare a common executable prefix in controller units before interpreting the result as an error in the command that would actually run. [OBS:candidate.md] [OBS:context/selection_line_queue.md] [INFER]

### Evidence problems and fixable weaknesses

- **The proposed revisions have no demonstrated effect on the queued experiments.** `STATE.yaml` still lists E-0027 (teacher–student rollout comparison) and E-0028 (opening-command comparison) as queued. The supplied E-0028 preregistration still permits a shared-error conclusion without a minimum student error and can void a run because the teacher behaves unexpectedly at nominal starts. Its heading says E-0046, while the experiment summary says E-0028 and renders the prediction inequalities in the opposite direction from the preregistration. Reconcile the experiment identifier and operative rules before interpreting any run. [OBS:STATE.yaml] [OBS:experiment/prereg.md] [OBS:experiment/poc.md]
- **The rollout reuse and replay assumptions need verification.** The queue log describes g360 as a planned teacher simulation on the same cell keys. It does not establish three matching repeats per cell or confirm their availability. The earlier Object instruction experiment supports using a replay check, but the bundle does not establish the proposed `1e-5` tolerance for this Robot-init replay path. Check the recorded seeds, realized starts, checkpoint, and timing before counting reused runs, and validate the tolerance against same-implementation replay. [OBS:context/selection_line_queue.md] [OBS:prev/synthesis.md] [INFER]
- **The earlier manipulation result has limited relevance to this benchmark.** The candidate uses evidence from crossed-name Object trials to lower the priority of the Robot-init opening probe. Those trials establish that some name-directed starts failed to produce the intended lift in that setting. They supply no direct evidence about when the Spatial starting-pose failures begin. [OBS:context/selection_line_queue.md] [INFER]

### Unique value and clarity

Keep the explicit comparison against historical board-success cells, the checkpoint and duplicate-key checks, and the proposal to validate the heading scorer with a synthetic fixture independent of teacher behavior. Define coverage using the actual sampled training records and a calibrated same-task distance, spell out behavior cloning at first use, and distinguish policy-noise repeats from new matched scenes. Additional seeds can improve within-cell precision. Missing matched scenes require a different remedy. [OBS:candidate.md] [INFER]

## C-0047 — Premature release outside the valid region

The proposed binary lift milestone cannot test this target. The cheapest check is whether saved board traces align the **executed** opening command, finger motion, and intended-object separation. A premature release requires that sequence outside a release region validated on successful trials of the same base task. A predicted opening in a chunk that never executed supplies no evidence of release. [OBS:candidate.md] [OBS:knowledge/claims.jsonl] [INFER]

## C-0046 — Grasp slip during carry

The candidate has no readout for this target. On the same traces, check whether the intended object first separates while the executed command still requests closure and before the fingers open. Leave the event unclassified if the available timestamps cannot establish the order. Record subsequent recovery separately so a transient slip is not automatically counted as the cause of episode failure. [OBS:candidate.md] [OBS:knowledge/claims.jsonl] [INFER]

## C-0045 — Destination-directed transport stall after lift

The candidate has no readout for this target. Check whether the intended object remains held off-goal while both commanded and realized transport plateau or repeatedly return to the same region. The saved trace can identify a stall within the original horizon. Distinguishing persistent stall from horizon exhaustion requires a prespecified continuation from the exact cutoff state, if that state and the policy’s execution history can be restored. For all three post-lift targets, verify intended-object identity before counting an episode as eligible. [OBS:candidate.md] [OBS:knowledge/claims.jsonl] [INFER]

```verdict
fatal:
  - "Training-label coverage cannot identify causal inheritance."
  - "The rollout decision can infer a pose effect from unchanged within-scene outcomes."
  - "The heading decision can mistake a nominal steering bias for shared under-correction."
  - "The candidate omits transport stall, grasp slip, and premature release."
fabrication_suspected: []
unique_value:
  - "Compares teacher failure rates on both historical board outcome groups."
  - "Verifies reset pairs and checkpoints and tests the join with a duplicate key."
  - "Validates the heading scorer independently of teacher performance."
```