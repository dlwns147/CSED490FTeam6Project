**Reject both preregistrations for queue admission.** The rollout plan can declare selective teacher failure without using any of the 20 starts where the board policy succeeded. The command plan can declare that the student under-corrects without requiring its measured error to exceed the registered threshold. Either rule could produce a positive ledger entry when the corresponding measurement shows no effect. [OBS:synthesis.md] [INFER]

### Faithfulness and validity findings

1. **The primary overlap statistic changed.** Candidate B proposed subtracting the teacher failure rate on the 20 board successes from its failure rate on the ten board failures, with one board episode per start. B never proposed a six-of-ten cutoff. Section 4c attributes that cutoff to B and says it was dropped, yet the registered threshold of `> 0.5` on ten cells reinstates it. A teacher that fails every cell passes that threshold while its selective-overlap contrast is exactly zero percentage points. Restore the full paired table, contrast, and task-clustered interval in the predictions, scorer, and decision rule. The listed teacher-failure/student-success count cannot be computed within the ten student failures. [OBS:candidates/B.md] [OBS:synthesis.md] [INFER]

2. **The pose comparison lost its controls.** Candidate B paired nominal and perturbed runs within each policy under common timing, counted losses in both directions, and checked whether both policies lost the same placement at the same milestone. The synthesis substitutes a correlation that combines the parent thread’s nominal student outcomes with a separate single-run perturbed simulation. Its pseudocode records milestones only for the teacher. A high nominal failure rate alone cannot establish that scene difficulty dominates because restoring the pose could still rescue many placements. Use both arms of E-0024 (the parent thread’s paired student starting-pose experiment), verify matching timing, snapshots and seeds, and count shared losses and persistent failures. Declare the dependency if the correlation remains primary. Keep the native-timing comparison as a separate descriptive screen. [OBS:candidates/B.md] [OBS:STATE.yaml] [OBS:synthesis.md] [INFER]

3. **The rollout budget assumes unavailable repeats.** The record for g360 (the planned native-timing teacher simulation) specifies the board panel’s episode keys and does not document three perturbed runs per cell. The pseudocode loads three seeds whenever that run is complete. Even if all perturbed records were reusable, the nominal teacher arm still requires new rollouts. Inventory the actual seeds and realized resets, budget missing pairs using the candidate’s timed pilot, and specify the outcome if the panel exceeds eight graphics-processing-unit hours. Put duplicate-key invalidation into the executable sanity checks. Remove the 210-cell teacher aggregate as a calibration target for the selected 30 nominal starts. [OBS:context/selection_line_queue.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:synthesis.md]

4. **The opening-command sanity tests assume the answer.** A competent teacher can initially steer around an obstacle, and a correctly compensating teacher can respond to a synthetic start offset with zero heading error. Either behavior can invalidate the run under the proposed checks. Plant *commands* with known headings and magnitudes, including zero error and errors of both signs. Independently replay each model with its actual reset-history convention and verify the required Robot-init snapshots and factual commands exist. Compare a common executable interval in physical units. The teacher replans after five actions, while the probe scores eight. [OBS:reviews/review_of_A.md] [OBS:context/selection_line_queue.md] [OBS:synthesis.md] [INFER]

5. **Sign agreement does not establish a shared error of meaningful size.** A negligible positive student error on every cell could yield perfect sign agreement with a teacher that substantially under-corrects. The positive decision would then mark C-0037 (student opening-command under-correction or clipping) confirmed. Conversely, a large negative teacher error passes the rule for an “accurate” teacher. Require a meaningful error in each model on the same pairs, measure the change from nominal, and define an absolute tolerance for accuracy and agreement. Specify how zero motion, offset orientation, seed aggregation and inconclusive results are scored. Preserve the correction-magnitude readout or explain its omission. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:synthesis.md] [INFER]

6. **The brief and ledger overstate what the experiments can establish.** Candidate B explicitly limited co-failure to a behavioral observation. The synthesis summary misattributes causal overreach to both candidates. The brief also says that teacher success on all ten board failures would establish a student-specific gap, although the teacher has zero simulated delay and the board uses measured delay. Sections 1e and 5 imply that label coverage decides between C-0043 (inheritance of a teacher error under starting-pose shift) and C-0039 (insufficient training coverage of shifted starts). Both mechanisms can coexist. Trace the actual sampled labels, teacher checkpoint, and commands on relevant states, and leave causal inheritance open where that link is unavailable. The review’s allegation of a fabricated `RESEARCH.md` reference was correctly dismissed because the supplied overview exists. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:RESEARCH.md] [OBS:synthesis.md] [INFER]

7. **Queue identifiers and the PI brief need correction.** The supplied next-free identifier C-0045 is for a **claim**. It does not allocate the experiment identifiers E-0045 and E-0046 used in the tickets, and the ledger note refers to those same designs by the unresolved placeholders `E-new1` and `E-new2`. Use engine-assigned experiment identifiers consistently. The prediction rows contain metric, direction, and threshold fields, and the claim update makes no formal status promotion. The brief should describe the experiments as proposed, state that teacher records are unverified, distinguish the cost of joining existing records from the cost of new rollouts, and define `T04`, `g360`, `CPU`, and `GPU-h` at first use. [OBS:PROMPT.md] [OBS:synthesis.md]

```verdict
approved: false
issues:
  - "Restore the full teacher-by-board outcome table and the failure-rate contrast across both board outcome groups. Remove the invented attribution of a six-of-ten rule to candidate B."
  - "Use matched repeats, common timing, both student pose arms, and paired failure milestones for the pose-effect decision. Declare the parent experiment dependency or make the comparison a separate conditional analysis."
  - "Verify teacher records and seeds, enforce duplicate-key rejection, and time the missing rollouts against the cap. Correct the zero-cost description of the nominal arm."
  - "Replace assumed teacher behavior with synthetic commands of known direction and magnitude. Verify replay inputs and use a common executable action interval."
  - "Require meaningful paired errors in both policies before recording shared under-correction. Define accuracy, agreement, seed aggregation, and inconclusive outcomes."
  - "Correct the summary, brief, and ledger note so that timing differences, label coverage, and shared command errors leave their respective causal alternatives open."
  - "Use valid experiment identifiers consistently and explain the run identifiers, compute units, and proposed status in the PI brief."
```

I vote for **S1 (diagnostic design)**. Repairing the overlap scorer against synthetic records costs zero GPU-hours and directly tests whether it can distinguish universal teacher failure from failure concentrated on the student’s difficult starts. This thread has no pending experiment or result to analyze. [OBS:PROMPT.md] [INFER]

```vote
next: S1
focus: [C-0043]
reason: "For C-0043, the hypothesis that the student inherited the teacher’s starting-pose errors, first repair the paired failure comparison and validate its scorer on known outcomes before spending compute on new rollouts."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The rollout decision can report selective failure without comparing teacher outcomes on board successes."
  - "The pose-effect decision lacks verified matched repeats and a runnable dependency for its primary student comparison."
  - "The opening-command decision can confirm student under-correction without a meaningful student error, and its sanity checks can reject valid policy behavior."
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