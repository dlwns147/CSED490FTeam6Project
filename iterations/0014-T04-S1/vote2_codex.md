I vote to return to diagnosis (S1) for C-0043, the hypothesis that BCall inherited sensitivity to perturbed starting poses from its π0.5 teacher. Calibration has passed, both diagnostics are queued, and the thread has no results in its inbox. [OBS:STATE.yaml] The locked decision rules can misclassify outcomes, so validating revised rules on known-answer cases is the cheapest next step and needs no graphics processor time. [INFER]

- E-0027 (matched teacher and student rollout comparison) needs teacher failure rates on both board-success and board-failure cells to test selective overlap. Its pose-effect analysis also needs verified repeats at both poses and a confirmed source for the matched student outcomes. [OBS:current/synthesis.md] [INFER]
- E-0028 (opening-command comparison) can declare shared under-correction when the student’s error is negligible. Validate the scorer with constructed commands of known direction and require a meaningful error relative to the nominal-start baseline for each model. [OBS:experiment/prereg.md] [INFER]
- Verified training-label provenance can establish exposure to teacher errors. Establishing that the student learned those errors requires a comparison that changes the supervision while holding training-state coverage fixed. [INFER]

```vote
next: S1
focus: [C-0043]
reason: "For C-0043, the hypothesis that BCall inherited starting-pose sensitivity from its teacher, repair and validate the rollout and opening-command decision rules on known-answer cases before spending compute on new rollouts."
est_cost_gpu_h: 0
unresolved_fatal:
  - "E-0027, the matched rollout comparison, can declare selective teacher failure without measuring teacher failure on cells where the deployed student succeeded."
  - "E-0027, the matched rollout comparison, lacks verified repeats at both starting poses and a confirmed dependency for the matched student pose comparison."
  - "E-0028, the opening-command comparison, can declare shared under-correction without a meaningful student error, and its scorer checks assume the teacher behaves as predicted."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "The two locked diagnostics are already queued. Please review their readiness for execution because the current rules can report selective teacher failure or shared opening-command error without the comparisons those conclusions require."
```