I reject the synthesis for queue admission. For C-0043, the hypothesis that BCall inherited its teacher’s sensitivity to a perturbed robot starting pose, the proposed records analysis can measure whether both policies failed on the same starts. The synthesis omits the runnable experiment that changes only the starting pose, retains both causal errors flagged in review, and supplies three prediction blocks that the experiment engine cannot score as written. [OBS:synthesis.md] [OBS:reviews/review_of_A.md] [OBS:experiment_template/prereg.md]

### Faithfulness and interpretation

- **The closed-loop experiment is described as preregistered but has no preregistration.** Both candidates proposed restoring the nominal robot pose while keeping the scene fixed. Candidate B specified common timing, three paired rollout seeds, losses and recoveries under the pose change, and whether the first failure occurred at lift or placement. The synthesis’s estimate of 3–6 GPU-hours comes from Candidate A’s smaller design, which assumed reuse of perturbed teacher runs. It does not cover Candidate B’s full design of 180 teacher episodes at common timing. Either retain the paired rollout within the three-ticket limit or explicitly defer it with its measures, dependencies and timing pilot intact. A clean opening command still leaves this experiment worth running. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:synthesis.md]
- **Shared scene difficulty can produce strong failure overlap.** The success-overlap prediction table assigns weak overlap to the explanation that some scenes defeat both policies. If the same intrinsically difficult scenes defeat both, teacher failures can concentrate precisely on the student’s failures. A positive contrast therefore warrants a shared-failure observation after audit. Teacher success on all ten board-failure cells would contradict the overlap prediction for that single run under the two systems’ different timings. Neither outcome identifies how distillation affected the student. The added threshold of six joint failures has no stated rationale and does not appear in the positive decision rule. [OBS:candidates/B.md] [OBS:synthesis.md] [INFER]
- **The command and coverage decisions retain both reviewed fatal errors.** A near-zero change in average teacher–student command distance can occur when the commands are far apart at both poses, or when opposite changes cancel across scenes. Require absolute agreement and matching signed errors on individual pairs. A clean opening leaves later pose-induced failures unresolved. Finding perturbed poses in the training corpus establishes exposure only to the extent that the relevant examples were actually sampled. To investigate inheritance, trace the implicated erroneous action to the original teacher label, checkpoint and student sampling record. Absence of comparable training starts would document a coverage gap while leaving its causal contribution open. [OBS:reviews/review_of_A.md] [OBS:synthesis.md] [INFER]
- **The fabrication finding is incorrect.** `RESEARCH.md` is present in the bundle and describes the planned paired-start study. The count of 180 teacher episodes is design arithmetic from 30 cells, two poses and three seeds. Correct the attribution and withdraw the fabrication allegation. The supplied queue log also confirms that g360, the planned teacher simulation, uses five actions per decision and zero delay. It establishes the plan only. [OBS:RESEARCH.md] [OBS:candidates/B.md] [OBS:context/selection_line_queue.md]
- **The synthesis overstates agreement.** Candidate A prioritized the opening-command comparison. Candidate B prioritized the outcome join and grouped competing explanations by their observable consequences. The parent problem has eight recorded explanations, and neither candidate demonstrated that the three shortlisted diagnostics separate five of them. The synthesis also drops Candidate A’s literature context without a stated disposition. The supplied literature matrix summarizes camera and starting-pose sensitivity jointly, which gives a reason to omit the candidate’s pose-only numerical attribution. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [OBS:knowledge/literature/matrix.csv]

### Queue admission and PI brief

All three `predictions` blocks are YAML mappings. The template requires a **list** with `claim`, `metric`, `group`, `direction`, numeric `threshold`, and `why` for each primary prediction. The preregistrations also omit the experiment type, explicit dependency field, maximum wall-clock time and pseudocode. The claim update uses an existing ID and makes no formal status change, so there is no new claim-numbering error. Its notes nevertheless preserve the unsupported causal interpretation. The reference block repeats an existing bibliography entry without documenting a current-session lookup. [OBS:experiment_template/prereg.md] [OBS:synthesis.md] [OBS:knowledge/literature/refs.jsonl]

| Proposed ticket | Required repair before admission |
|---|---|
| Teacher–student outcome join | Verify that g360 produced the records, or identify a real queued prerequisite or a separately budgeted, capped acquisition plan. The 12 GPU-hour ceiling is not a throughput estimate. Freeze the one-to-one join and incomplete-pair rule, including what happens when a resampled group has no denominator. Identify the available evidence as one episode per cell. [OBS:synthesis.md] [OBS:context/selection_line_queue.md] [INFER] |
| Opening-command comparison | Verify availability of replayable reset observations and factual commands. Freeze a common executable interval, coordinate system, action scaling, signed-error definition, noise handling, and numerical agreement tolerance. The teacher replans after five actions, so comparing eight predicted actions needs an explicit interpretation. Use planted commands with known sign and magnitude as the scoring control. A real policy’s oblique nominal reach cannot certify an axis error. [OBS:synthesis.md] [OBS:reviews/review_of_A.md] |
| Training-coverage audit | Define a comparable perturbed start in measurable coordinates, identify the training manifest and an independently documented count, and allow an unknown result when provenance is incomplete. The sanity test currently assumes a known Robot-init training episode even though the audit asks whether any exist. Resolve reset-pair availability before locking the command ticket, or predefine its eligibility and stopping rules. [OBS:synthesis.md] [OBS:experiment_template/prereg.md] |

The **brief** has all seven sections and is in English, but its question obscures the denominator. BCall **succeeded on 20 of 30 perturbed starts on the board and failed on ten**, with one episode per cell. The brief calls the experiments ready, claims five-way discrimination, and cites model agreement as justification. Replace those statements with the measured student result, the unknown teacher result, and the cheapest check for matching teacher records. Explain `g360` and `S8` where used, expand GPU and CPU, and identify BCall as the deployed student. The body and durable claim note also need to describe the 12-million-parameter **action head** and separate 9.5-million-parameter vision encoder, and explain the command-distance statistic and claim IDs where they first appear. No new `research-md` block was submitted for this stage. [OBS:synthesis.md] [OBS:CHARTER.md] [OBS:knowledge/claims.jsonl]

```verdict
approved: false
issues:
  - "Correct the paired-rollout record. Supply a complete ticket within the three-experiment limit or mark the common-timing rollout deferred, preserving its paired transitions, failure milestones, student-arm dependency and timing pilot."
  - "Restrict the outcome join to single-run behavioral overlap. Shared task difficulty can produce strong overlap. Reconcile the six-of-ten threshold with the actual decision rule."
  - "Require absolute per-pair command agreement and signed errors. Leave later pose sensitivity open after a clean opening, and trace actual sampled teacher labels before attributing an error to supervision."
  - "Withdraw the fabrication allegation about the supplied research overview, correct the candidate attributions, and explain the exclusion of the pose-only literature estimate."
  - "Replace all three prediction mappings with schema-valid metric rows and complete the preregistration fields, budgets, dependencies, and execution procedures."
  - "Verify the teacher records and reset artifacts, freeze the common executable interval and tolerances, and define how missing pairs or incomplete training provenance affect each decision."
  - "Correct the PI brief and ledger note to state the ten board failures, the unknown teacher result, and the limits of the proposed diagnostics in standalone language."
```

I vote for **S1 (diagnostic design)**. The thread has neither an admitted pending experiment nor an inbox result, so S8 (results analysis) is unavailable. Verifying the teacher-record prerequisite and repairing the overlap decision rule can advance the board comparison without new rollouts. [OBS:PROMPT.md] [OBS:synthesis.md] [INFER]

```vote
next: S1
focus: [C-0043]
reason: "For C-0043, the hypothesis that BCall inherited its teacher’s sensitivity to starting pose, first verify that teacher records exist for the ten board failures and lock a comparison that measures shared failures without attributing their cause."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The proposed tickets lack scoreable predictions and verified execution prerequisites."
  - "The decision rules still infer task difficulty from a clean opening and supervision inheritance from command similarity and training coverage."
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