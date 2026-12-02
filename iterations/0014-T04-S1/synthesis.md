Now I have all the context needed. Writing the synthesis.

---

# S1 Diagnose — Phase C Synthesis — Thread T04, Iteration 14
# C-0043: Teacher-inherited behaviour under init shift

## Summary

This synthesis covers two independent S1 Diagnose proposals for thread T04, which owns hypothesis C-0043: that the π0.5 teacher which produced BCall's distillation targets is itself brittle to perturbed starting-pose shifts, so the student's Robot-init failures reflect behaviour shared with the supervision source. BCall (the deployed policy: a 9.5M-parameter 8-bit vision encoder on the Hailo-8L accelerator plus a 12M-parameter action head) scores 20 out of 30 on the Robot-init perturbation family of the LIBERO-Plus Spatial benchmark, and ten board episodes are failures. The teacher's behaviour on those exact ten cells is unknown. Both candidates agree on the core design — compare teacher and student outcomes on the matched 30 Robot-init cells, and use nominal-start controls to separate pose sensitivity from scene difficulty — but neither candidate's framing correctly handles the central interpretive limit: behavioral co-failure establishes correlation, not causal inheritance from supervision. Two preregistrations follow: a behavioral overlap and nominal-start paired rollout experiment (0–8 GPU-h depending on whether the planned teacher run g360 has completed), and a cheap open-loop first-chunk command comparison (0.3–0.5 GPU-h). The check_feedback from the prior faithfulness check is addressed throughout.

---

## 1. Convergent

Both candidates agree on the following, and these points survive both cross-reviews:

**1a. Behavioral overlap is the minimum first test.** Compare whether the π0.5 teacher fails on the same 30 Robot-init cells where BCall fails, using the planned g360 teacher simulation (π0.5, native timing, all 210 Spatial cells) as the perturbed-start teacher arm. If g360 is complete, this analysis costs zero marginal GPU-h. The join must be verified: match records by base task, variant, instruction, and realized initial state; a planted duplicate key must invalidate the join. [OBS:knowledge/claims.jsonl, C-0043]

**1b. A nominal-start control is essential to discriminate shared pose sensitivity from shared scene difficulty.** C-0040 (shared base-task difficulty) predicts that teacher and student fail the same scenes from the nominal start as well — the pose perturbation adds no selective deficit. A within-scene paired rollout (identical scene, perturbed vs. nominal start, same episode horizon) tests whether restoring the starting pose rescues both models. Without this control, teacher-student co-failure cannot be distinguished from both models finding the same scenes intrinsically hard. [INFER]

**1c. Reuse T01's student nominal-start panel.** Thread T01 (Robot-init is the weakest observed board family, scope C-0027) owns the within-scene paired start comparison for BCall; T04 consumes those results by reference rather than re-running the student. If T01's panel is not yet complete, the pose-penalty correlation metric is deferred (see preregistration decision rule).

**1d. Behavioral co-failure does not establish causal inheritance from supervision.** Both candidates acknowledge this — it is stated explicitly in C-0043's `falsified_by` clause. Teacher and student co-failing on the same scenes is consistent with shared architectural response to perturbed geometry, shared scene difficulty, or genuine inheritance of labelled errors; distinguishing these requires tracing which teacher-generated labels BCall actually received during distillation. [INFER]

**1e. A free records check is a prerequisite.** Before running any rollout, verify: (i) each of the 30 Robot-init perturbed cells has a matched nominal-start counterpart; (ii) opposite-sided start offsets exist among the 30 cells; (iii) the teacher checkpoint maps to a unique distillation source; (iv) whether the teacher's distillation labels covered perturbed starts or only nominal ones. This determines whether "inherited" in C-0043 means "the teacher's policy is brittle and the student copies it" (C-0043 proper) or "no supervision existed at perturbed starts" (C-0039, training-coverage gap). [INFER]

**1f. Task-clustered resampling.** Resample whole base tasks with their cell-pairs intact (not individual episodes) for all bootstrap uncertainty intervals; this is the correct method for correlated clustered data. (From B.)

**1g. First-missed-milestone analysis.** For every cell and seed, record whether each failure occurs before the target object is lifted or after lifting (place/release stage). If teacher and student fail at the same stage, the mechanistic explanation is narrowed; if they fail at different stages, the inheritance story is complicated. (From B.)

**1h. Cross-check the teacher-student overlap against g338.** g338 is the existing float BCall simulation with a fixed two-step execution delay. After computing teacher-student overlap against g360 (native teacher timing), re-run the same join against g338 to verify that the interpretation does not depend on which student execution setting is used. (From B.)

---

## 2. Divergent

**From A only (surviving review with caveats applied):**

**2a. Open-loop first-chunk command comparison.** Candidate A proposes querying both teacher and student for their first 8-action chunk from identical perturbed and nominal reset states, without running any episode rollout. The key readout is the absolute signed approach-heading error per cell (angle between the first-chunk planar heading and the direction to the intended target, signed to indicate whether the error points toward the start-offset side), not primarily the teacher–student divergence delta. Review of A correctly noted that the difference-in-differences metric (ΔΔ = Δ_perturbed − Δ_nominal) cannot distinguish C-0039 from C-0044 — both predict a student-specific deviation — and the synthesis accepts this: ΔΔ is retained as a secondary readout only. The primary question is whether the teacher emits the same signed under-correction as BCall from perturbed starts. This experiment also covers the C-0037 (opening-command error from unfamiliar start) measurement: BCall's signed heading error from perturbed starts.

**2b. No-op replay sanity check.** Before reading any new command outputs, reproduce the recorded BCall factual command for each reset state to a max element-wise difference of < 1e-5, following the established project discipline from prior runs g357 and g361. This ensures the harness is loading the identical state for both models. (From A.)

**From B only (surviving review):**

**2c. Join design with duplicate-key invalidation.** Before any metrics are computed, plant a synthetic duplicate key in the teacher records and verify that the join is invalidated. This protects against silent data-alignment errors that would produce misleading teacher-student overlap counts. (From B; confirmed as unique value by review of B.)

**2d. g338 float-sim sensitivity comparison.** Already listed in Convergent section 1h but originated from B; retained.

---

## 3. Conflicts

**Conflict 1: Experiment ordering.** Candidate A ranks the open-loop command comparison first (cheapest GPU cost, most mechanistically precise at the first-chunk level). Candidate B ranks the behavioral overlap analysis first (zero marginal GPU-h if g360 is complete, most direct test of C-0043's stated prediction). The cheapest resolving action requires knowing the status of g360: if g360 is complete, the behavioral overlap experiment dominates on information gain per GPU-h and runs first; the command probe is queued in parallel. If g360 is pending, both experiments can be queued simultaneously. The synthesis adopts this conditional order. Estimated cost of resolving: 0 GPU-h (check g360 status).

**Conflict 2: Strength of the command-level interpretation.** Candidate A treated ΔΔ ≈ 0 combined with a teacher under-correction signature as "decisive" evidence for C-0043. Review of A and the check_feedback both flag this as a causal overreach: shared command under-correction is compatible with both models responding independently to identical difficult geometry, and cannot establish that the similarity originates from the teacher's supervision labels. The synthesis resolves this in favor of the review: the command probe establishes whether both models issue a similar under-correcting first action from the same state (a behavioral fact), not that the similarity was transmitted through distillation. Tracing actual sampled teacher labels for the failing cells is a separate CPU-only records step.

---

## 4. Dropped

**4a. The claim that a single 2×2 readout separates C-0043, C-0044, C-0039, and C-0040.** Candidate A's Proposal 1 asserted a four-way discrimination from the divergence ΔΔ × teacher signed-error table. Review of A correctly identified that C-0039 (training-coverage gap) and C-0044 (12M capacity / int8 precision limit) predict identical command-divergence readouts: in both cases the student deviates from the teacher on perturbed starts. The table is at best a three-way test; the C-0039 / C-0044 separation requires the records check for training label coverage. Dropped as stated; the experiment remains useful as a two-way behavioral test.

**4b. The fabrication allegation against the RESEARCH.md citation.** Review of B flagged the citation `[OBS:RESEARCH.md]` in Candidate B's second proposal as a fabrication, claiming "no file named RESEARCH.md appears in the project index." RESEARCH.md does exist in the project root directory. The allegation is withdrawn per check_feedback item 4. The underlying arithmetic (30 cells × 2 poses × 3 seeds = 180 teacher episodes) is correct arithmetic and needs no file reference; it is tagged [INFER] in both preregistrations.

**4c. The "six-of-ten threshold" as a decision criterion.** Candidate B implied that teacher failures on six or more of BCall's ten board failures constitute positive evidence for C-0043. This threshold has no pre-specified statistical justification and shared scene difficulty (C-0040) can produce equal or higher overlap by design. Dropped; replaced by a paired contrast (teacher failure rate on board-failure cells minus teacher failure rate on board-success cells, with task-clustered bootstrap 95% interval).

**4d. "Clean teacher first chunk implies C-0040."** Candidate A's decision table treated a target-directed, unclipped teacher first chunk as evidence for C-0040 (shared difficulty). A pose perturbation can degrade later replanning, arm clearance, or time remaining to complete placement without any first-chunk signature. A clean first chunk from the teacher narrows the question to later failure stages; it does not establish that difficulty, not pose, drives the losses. Dropped; "clean teacher first chunk" is logged as an observation, not a ruling.

**4e. The LIBERO-Plus 95%→<30% estimate as a Robot-init-only prior.** C-0043's ledger entry and Candidate A cite arXiv:2510.13626 for a cross-model phenomenon. Review of A notes that the paper's reported range of roughly 95% to below 30% covers a combined camera-and-robot-start perturbation summary across many VLAs, not a Robot-init-only estimate on our 30 cells. This estimate cannot be directly applied as a bound on our 30-cell Robot-init family. It is excluded from the decision rules in both preregistrations; the citation is retained only as contextual motivation for why the teacher might also be brittle.

---

## 5. Ranked shortlist

Ranked by expected information gain per GPU-h, targeting C-0043:

1. **Records check and pair verification** (0 GPU-h, CPU only) — Confirm matched-pair availability, opposite-offset existence, teacher-checkpoint identity, and training-label coverage of perturbed starts. Must precede GPU work. Separates the two senses of "inherited" (C-0043 proper vs. C-0039) and validates all metrics that depend on matched pairs.

2. **Teacher behavioral overlap and nominal-start paired rollouts** (0–8 GPU-h) — Tests C-0043's first prediction and the C-0040 difficulty confound in one experiment. High information gain per GPU-h because the perturbed-start arm (g360) is already planned and may cost zero additional GPU-h. First-missed-milestone and task-clustered bootstrap included.

3. **Open-loop first-chunk command comparison** (0.3–0.5 GPU-h) — Directly tests whether the under-correction signature from C-0037 is shared with the teacher. Cheap because it requires only forward passes. Can run in parallel with experiment 2.

---

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0043","notes":"Two distinct senses of 'inherited': (a) the teacher's policy is itself brittle to init shift and the student copies this behaviour at test time — C-0043 proper, requires teacher failure on same cells plus command-level similarity at the same perturbed state; (b) the teacher never generated training labels at perturbed starts so the student is simply OOD there — C-0039. These predict the same raw success overlap but different things for a remedy. Experiment E-new1 (behavioral overlap + nominal-start paired rollouts) tests whether the teacher fails selectively on the pose-perturbed cells. Experiment E-new2 (open-loop command comparison) tests whether teacher and student share a first-chunk under-correction signature. Neither result alone establishes causal inheritance; tracing actual sampled teacher labels for the failing cells (free CPU records check) is required. T04-S1 iteration 14. Literature prior: arXiv:2510.13626 reports cross-model robot-start brittleness but its reported 95-to-less-than-30-percent range covers combined camera-and-robot-start sensitivity, not Robot-init alone, and cannot be used as a Robot-init-specific bound."}
```

---

~~~brief
**What changed.** Thread T04 moves from an open question ("does the teacher also fail under init shift?") to two preregistered diagnostic experiments and a free prerequisite records check, with explicit guard rails on what behavioral co-failure can and cannot establish.
**Question.** Does the π0.5 teacher — the model whose rollouts supplied BCall's distillation targets — also fail on the same LIBERO-Plus Spatial Robot-init cells where BCall scores 20 out of 30, and do both models share the same first-chunk under-correcting heading error from perturbed starts?
**Result.** Two experiments are preregistered: (1) a behavioral overlap and within-scene nominal-start comparison for the teacher on the 30 Robot-init cells, costing 0–8 GPU-h depending on whether a planned teacher simulation has already completed; (2) a cheap open-loop first-chunk command comparison — querying teacher and student commands from identical reset states without running full episodes — costing 0.3–0.5 GPU-h. A free CPU records check (whether the teacher's distillation labels covered perturbed starts) is a prerequisite that determines how to interpret both experiments.
**Why we think so.** The proposals are grounded in the structure of the problem and in prior board runs establishing BCall's per-cell outcomes; no teacher results on these cells exist yet, so both experiments are designs, not findings.
**What would prove it wrong.** If the teacher succeeds all ten BCall board failures from perturbed starts (experiment 1), inherited behaviour is refuted on this panel and the gap is student-specific. If both models emit target-directed first chunks from perturbed starts (experiment 2), the under-correction signature is absent and later failure modes become the priority.
**Disagreements.** Both models agreed on the core design and on the key limitation that shared failure does not prove supervision causality. The main resolved difference was experiment ordering, settled by conditioning on g360 completion status.
**Next.** Records check (free, CPU only), then run both preregistered experiments; total estimated cost 1–9 GPU-h. While they run, advance T04 to S3 to sharpen the mechanistic distinction between inherited policy brittleness and training-coverage gap, so the thread has a prepared interpretation for each outcome.
~~~

---

~~~prereg
# Preregistration — E-0045: Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells

**In plain words:** BCall, the deployed robot policy (12M-parameter action head + 9.5M-parameter 8-bit vision encoder on the Hailo-8L accelerator), succeeds 20 of 30 LIBERO-Plus Spatial Robot-init cells on the board; the teacher model (π0.5) that produced BCall's distillation training targets has not yet been evaluated on these same cells. This experiment runs the teacher on those 30 cells from both their perturbed starting poses (from the planned g360 simulation) and their matched nominal starting poses (new rollouts), and asks: does the teacher fail where the student fails (testing C-0043, teacher-inherited behaviour), and does restoring the nominal start rescue both models on the same scenes (discriminating C-0043 from C-0040, shared scene difficulty)?

- Type: discriminative
- Target claims: C-0043, C-0040
- Depends on: none (the perturbed teacher arm is the g360-equivalent; nominal-start arm is new)
- Question (one sentence): Does the π0.5 teacher fail selectively on the same Robot-init cells where the board-deployed BCall fails, and does this selective deficit disappear when only the starting robot pose is restored to nominal?

## Machine-readable predictions
```predictions
- claim: C-0043
  metric: teacher_failure_rate_on_board_failures
  group: teacher_perturbed
  direction: above
  threshold: 0.5
  why: "If C-0043 holds, the teacher fails more than half of the 10 BCall board failures under perturbed starts"
- claim: C-0043
  metric: teacher_vs_student_pose_penalty_correlation
  group: paired_scenes
  direction: above
  threshold: 0.4
  why: "If C-0043 holds, scenes where the teacher loses more from pose perturbation correlate with scenes where BCall loses more (Pearson r > 0.4 across 30 cells)"
- claim: C-0040
  metric: teacher_nominal_failure_rate
  group: teacher_nominal
  direction: above
  threshold: 0.3
  why: "If C-0040 (shared difficulty) holds, the teacher fails many cells from the nominal start too; a rate above 0.3 on nominal starts suggests difficulty dominates pose"
```

## Hypotheses under test & predictions

| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0043: teacher-inherited behaviour | teacher_failure_rate_on_board_failures > 0.5; teacher-student pose-penalty correlation r > 0.4; teacher_nominal_failure_rate < 0.3 | Teacher succeeds BCall's board failures (teacher_failure_rate_on_board_failures < 0.3); or teacher-student pose penalties are uncorrelated |
| C-0040: shared base-task difficulty confound | teacher_nominal_failure_rate > 0.3; teacher fails many cells from both poses; pose perturbation adds small net penalty for teacher | Restoring nominal start reproducibly rescues cells for the teacher; teacher_nominal_failure_rate < 0.15 on these cells |
| C-0039 / C-0044: student-specific gap | Teacher succeeds BCall's board failures from perturbed starts (teacher_failure_rate_on_board_failures < 0.3) | Teacher also fails those cells — not consistent with purely student-side explanations |

Note: shared task difficulty (C-0040) can produce identical behavioral overlap to C-0043 on a single-run panel; the nominal-start arm is the discriminator.

## Design
- Manipulated variable: starting robot pose (perturbed vs. nominal), matched within scene for each of the 30 Robot-init cells
- Controlled variables: base scene layout, instruction text, object positions, evaluation episode horizon, teacher checkpoint, harness version; execution window is native π0.5 timing (5 actions per decision, zero simulated delay) for all teacher arms
- Strongest simple baseline: BCall's own nominal-start outcomes on the same 30 scenes, from T01's planned paired-start panel (consumed by reference; deferred if T01's panel is not yet available — the correlation metric is deferred accordingly, not the main failure-rate metrics)
- Model / data: π0.5 teacher in float simulation; 30 Robot-init cell keys from the board run g339 (20 successes, 10 failures); teacher perturbed arm from g360 or fresh equivalent; teacher nominal arm is new
- Seeds: 3 seeds per cell per arm (perturbed teacher: from g360 if complete, else fresh; nominal teacher: new)
- Known-answer / sanity test: (a) Plant 5 synthetic teacher-success / BCall-failure records in the join; the join must recover exactly 5 discordant cells. (b) Apply a known teacher-column permutation; the overlap count must shift by the expected integer. (c) Confirm teacher checkpoint hash against the distillation source record before execution. (d) Teacher success rate on nominal starts across the 30 cells must be plausibly near the π0.5 aggregate (89.5% on the full 210-cell Spatial panel per CHARTER); a value below 50% on nominal starts is a harness warning (not a void, because 30 cells is a small and unrepresentative sample). (e) Verify that each reset pair changes only the robot start: same scene objects, lighting, instruction; flag any cell where this fails as unverifiable and exclude from primary metrics.

## Metrics
- Primary:
  1. `teacher_failure_rate_on_board_failures` — fraction of BCall's 10 board failures (from g339) on which the teacher also fails under perturbed starts (3 seeds per cell, majority vote); task-clustered bootstrap 95% interval, resampling whole base tasks
  2. `teacher_vs_student_pose_penalty_correlation` — Pearson r of per-scene teacher pose penalty (mean nominal success rate minus mean perturbed success rate, 3 seeds) vs. per-scene BCall pose penalty (from T01's nominal-start panel; deferred if unavailable)
  3. `teacher_nominal_failure_rate` — fraction of all 30 cells where teacher fails from nominal starts (3 seeds, majority vote); bootstrap 95% interval
- Secondary:
  - Discordant counts: (teacher fails, BCall succeeds) and (teacher succeeds, BCall fails) on the 10 board failures
  - First-missed-milestone breakdown (failure before lift vs. failure after lift) for teacher and BCall, per cell and arm
  - Cross-check: recompute `teacher_failure_rate_on_board_failures` using g338 (float BCall, two-step execution delay) board-failures instead of g339, to test timing sensitivity

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| `teacher_failure_rate_on_board_failures` > 0.5 (lower CI > 0.3) AND r > 0.4 AND `teacher_nominal_failure_rate` < 0.3 | Teacher selectively fails BCall's board failures and the effect is pose-driven; behaviorally supports C-0043; causal inheritance still open pending label-provenance records check | C-0043 notes updated: "first prediction supported behaviourally on this 30-cell panel; label provenance pending"; C-0040 weakened but not refuted | S3 to sharpen mechanism; label-provenance CPU check |
| `teacher_failure_rate_on_board_failures` < 0.3 (upper CI < 0.5) | Teacher succeeds BCall's board failures; C-0043's first prediction is refuted on this panel; gap is on the student or deployment side | C-0043 notes updated: "first prediction refuted — teacher succeeds BCall's 10 board failures on this panel; gap localized to student side" | T01 for C-0039 / C-0044 follow-up |
| `teacher_nominal_failure_rate` > 0.4 | Scene difficulty dominates; teacher fails many cells from both poses; perturbation adds little selective deficit | C-0040 notes updated: "teacher fails many cells from nominal start on the 30-cell panel; difficulty confound plausible" | T01 |
| Wide interval or fewer than 20 verifiable pairs | Underpowered; retain C-0043 as hypothesized | No change | Add seeds in next experiment |
| Missing pairs or T01 nominal arm unavailable | Report `teacher_failure_rate_on_board_failures` and `teacher_nominal_failure_rate` only; defer correlation metric | No change to claim status | Record gap; return to S1 for correlation design |

## Budget
- Max GPU-hours: 8 (teacher perturbed arm from g360: 0 marginal if g360 complete, else ~4 GPU-h for 30 cells × 3 seeds; teacher nominal arm: ~4 GPU-h for 30 cells × 3 seeds; student nominal arm is T01's, 0 cost here)
- Max wall-clock: 12 hours
- If g360 is not complete, the perturbed-arm cost and nominal-arm cost overlap and total GPU-h is bounded at 8.

## Pseudocode
```
# Step 0: Records check (CPU, free — run before GPU steps)
verified_pairs = verify_matched_pairs(robot_init_cells, check_opposite_offsets=True)
verify_teacher_checkpoint(checkpoint_id, distillation_source_hash)
labels_cover_perturbed = check_training_label_coverage(robot_init_states)
# If fewer than 20 verifiable pairs: abort, record gap, return to S1

# Step 1: Teacher perturbed rollouts
if g360_complete:
    teacher_perturbed = load_g360_robot_init_subset(cells=verified_pairs, n_seeds=3)
else:
    teacher_perturbed = run_teacher_sim(cells=verified_pairs, pose='perturbed',
                                        seeds=[0,1,2], timing='native_pi05',
                                        horizon=episode_horizon)

# Step 2: Teacher nominal rollouts (new)
teacher_nominal = run_teacher_sim(cells=verified_pairs, pose='nominal',
                                   seeds=[0,1,2], timing='native_pi05',
                                   horizon=episode_horizon)

# Step 3: Sanity checks
sanity_check_join(teacher_perturbed, board_outcomes_g339, plant_n_synthetics=5)
verify_checkpoint_hash(teacher_perturbed, expected_hash)
warn_if_nominal_success_rate_below(teacher_nominal, threshold=0.50)

# Step 4: Primary metrics
board_failures = [c for c in robot_init_cells if not g339_success[c]]
# teacher_failure_rate_on_board_failures
tfr = majority_failure_rate(teacher_perturbed, cells=board_failures)
tfr_ci = task_clustered_bootstrap(teacher_perturbed, board_failures, n=10000)
# teacher_nominal_failure_rate
tnfr = majority_failure_rate(teacher_nominal, cells=verified_pairs)

# Step 5: Correlation (if T01 BCall nominal panel available)
if t01_nominal_available:
    bcall_pose_penalty = {c: t01_nominal_success[c] - g338_success[c]
                          for c in verified_pairs}
    teacher_pose_penalty = {c: teacher_nominal_success[c] - teacher_perturbed_success[c]
                             for c in verified_pairs}
    r = pearson_r(bcall_pose_penalty, teacher_pose_penalty)

# Step 6: First-missed-milestone per cell
for c in verified_pairs:
    for arm in [teacher_perturbed, teacher_nominal]:
        record_failure_stage(arm[c], stages=['pre_lift', 'post_lift'])

# Step 7: g338 cross-check
g338_failures = [c for c in robot_init_cells if not g338_success[c]]
tfr_g338 = majority_failure_rate(teacher_perturbed, cells=g338_failures)
```
~~~

~~~prereg
# Preregistration — E-0046: Open-loop first-chunk command comparison on matched Robot-init states

**In plain words:** We query the π0.5 teacher and BCall student for their first 8-action chunks from identical reset states for each of the 30 Robot-init cells — both from perturbed and from matched nominal starting poses — without running any episode rollout. The question is whether both models emit a first command that under-corrects for the pose offset (the planar heading points toward the perturbed-start side rather than directly at the target). If the teacher and student share the same signed heading error direction from perturbed starts, that is a behavioural fact consistent with C-0043 (teacher-inherited behaviour) at the first-action level. If the teacher is accurate and the student under-corrects, the first-chunk gap is student-specific. This experiment also directly measures the C-0037 (opening-command error from unfamiliar start) signature for BCall and extends it to the teacher. It costs approximately 0.3–0.5 GPU-h because only forward passes are needed; no episode rollouts are run.

- Type: discriminative
- Target claims: C-0043, C-0037
- Depends on: none
- Question (one sentence): Do the π0.5 teacher and BCall student both emit a first-chunk planar heading error that tracks the start-offset direction from perturbed Robot-init states, as measured by their first 8-action chunks on identical verified reset frames?

## Machine-readable predictions
```predictions
- claim: C-0043
  metric: teacher_signed_heading_error_perturbed
  group: teacher_perturbed_starts
  direction: above
  threshold: 0.1
  why: "If C-0043 holds, the teacher under-corrects on perturbed starts (mean signed heading error > 0.1 rad), matching the C-0037 signature expected in the student"
- claim: C-0043
  metric: teacher_student_heading_sign_agreement_rate
  group: paired_reset_states
  direction: above
  threshold: 0.6
  why: "If C-0043 holds, teacher and student heading errors point the same direction on more than 60% of perturbed-start cells (3 seeds, majority vote per cell)"
- claim: C-0037
  metric: bcall_signed_heading_error_perturbed
  group: bcall_perturbed_starts
  direction: above
  threshold: 0.1
  why: "C-0037 (opening-command error) predicts BCall's first chunk under-corrects from perturbed starts; this is the direct measurement using open-loop forward passes"
```

## Hypotheses under test & predictions

| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0043: teacher-inherited behaviour | teacher_signed_heading_error_perturbed > 0.1 (lower CI > 0.0); teacher_student_heading_sign_agreement_rate > 0.6 | Teacher heading error near zero (target-directed) on perturbed starts; agreement rate near 0.5 (chance) |
| C-0037: opening-command error from BCall | bcall_signed_heading_error_perturbed > 0.1 (lower CI > 0.0); elevated clipping/saturation rate for BCall perturbed starts | BCall heading error near zero from perturbed starts; unclipped |
| C-0044: student-specific capacity/precision limit | Teacher heading error near zero (accurate); bcall_signed_heading_error_perturbed > 0.1; teacher_student_heading_sign_agreement_rate < 0.5 | Same sign for teacher and student — not consistent with purely student-side first-chunk failure |

Note: C-0039 (training-coverage gap) and C-0044 predict the same outcome (student deviates, teacher is accurate). This experiment cannot distinguish them. That separation requires the records check for training label coverage.

## Design
- Manipulated variable: starting robot pose (perturbed vs. nominal), within-cell pairs
- Controlled variables: base scene layout, instruction, object positions, camera views, observation history (empty at reset), policy-noise seed (3 fixed seeds, identical across teacher and student); no simulated delay
- Strongest simple baseline: teacher on matched nominal starts (must be target-directed and unclipped — this is the known-answer check)
- Model / data: π0.5 teacher (float, forward-pass only) and BCall student (float encoder + action head, forward-pass only); 30 Robot-init cells, matched perturbed and nominal verified reset frames
- Seeds: 3 policy-noise seeds per cell per pose per model
- Known-answer / sanity test: (a) No-op replay — reproduce the recorded BCall factual command for each cell from its recorded reset frame; max element-wise absolute difference must be < 1e-5. If any cell fails, void that cell's records. (b) Teacher nominal-start first chunk must be target-directed: mean absolute signed heading error < 0.05 radians and clipping rate < 10% across all 30 cells and 3 seeds; if not, the signed-error axis/orientation convention is wrong and the run is voided. (c) Inject a synthetic start offset of known sign (+0.1 m in the x-axis) on a held-out nominal cell; the signed heading error must be positive (tracks the offset direction). (d) Verify reset pair isolation: each perturbed-vs-nominal pair must differ only in robot starting configuration; flag and exclude any cell that fails.

## Metrics
- Primary:
  1. `teacher_signed_heading_error_perturbed` — mean signed approach-heading error (teacher first-chunk planar heading vs. target direction, in radians, positive = toward start-offset side) on 30 perturbed-start cells, 3 seeds, task-clustered bootstrap 95% interval
  2. `bcall_signed_heading_error_perturbed` — same metric for BCall (also the C-0037 direct measurement)
  3. `teacher_student_heading_sign_agreement_rate` — fraction of 30 cells where teacher and student heading-error signs agree on the perturbed starts (majority vote over 3 seeds), with bootstrap 95% interval
- Secondary:
  - Clipping / saturation rate for teacher and BCall first chunks (perturbed vs. nominal arms)
  - Nominal-start values for all primary metrics (reference; both should be near zero)
  - Per-dimension L2 teacher–student action divergence on perturbed vs. nominal starts (ΔΔ = Δ_perturbed − Δ_nominal): reported as a secondary observation only, not used for the C-0043 decision (cannot distinguish C-0039 from C-0044)

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| `teacher_signed_heading_error_perturbed` > 0.1 (lower CI > 0.0) AND `teacher_student_heading_sign_agreement_rate` > 0.6 | Teacher first chunk under-corrects and matches BCall's direction; behaviorally consistent with C-0043 at the first-action level; not proof of supervision causality | C-0043 notes: "first-chunk under-correction is shared: teacher and BCall both under-correct on perturbed starts (open-loop, 30 cells)"; C-0037 notes: "BCall under-correction signature confirmed open-loop" | S3 to refine mechanistic claim; label-provenance CPU check for causal attribution |
| `teacher_signed_heading_error_perturbed` < 0.0 AND `bcall_signed_heading_error_perturbed` > 0.1 | Teacher is target-directed; BCall under-corrects in the first chunk; gap is student-specific in the opening action | C-0043 notes: "first-chunk command diverges: teacher accurate, BCall under-corrects — command-level inheritance weakened"; C-0044 / C-0039 gains relative support for the first-chunk | T01 for student-specific first-chunk follow-up |
| Both `teacher_signed_heading_error_perturbed` and `bcall_signed_heading_error_perturbed` near zero (< 0.05 absolute) | No strong first-chunk under-correction in either model; pose effect may arise in later replanning, clearance, or horizon | C-0037 weakened for the first chunk; C-0041 (horizon exhaustion) or C-0038 (posture / clearance limit) are not ruled out | S3 to generate hypotheses about later failure stages |
| Wide interval or fewer than 20 verifiable pairs | Underpowered | No change | Add seeds in next experiment |

## Budget
- Max GPU-hours: 1 (open-loop forward passes for teacher and student; 30 cells × 2 poses × 3 seeds × 2 models = 360 forward passes; dominated by π0.5 startup overhead)
- Max wall-clock: 4 hours

## Pseudocode
```
# Step 0: Records check and pair verification
verified_pairs = verify_matched_pairs(robot_init_cells, check_opposite_offsets=True)
verify_reset_isolation(verified_pairs)  # each pair differs only in robot start

# Step 1: No-op replay sanity check
for c in verified_pairs:
    replay = bcall_student.forward(load_reset_frame(c), instruction=c.instruction,
                                   history=[], noise_seed=RECORDED_SEED)
    assert max_abs(replay - recorded_factual_command[c]) < 1e-5

# Step 2: Forward-pass query (no rollout)
for model in [teacher_pi05, bcall_student]:
    for pose in ['perturbed', 'nominal']:
        for seed in [0, 1, 2]:
            for c in verified_pairs:
                first_chunk[model][pose][seed][c] = model.forward(
                    reset_frame=load_reset(c, pose),
                    instruction=c.instruction,
                    history=[],
                    noise_seed=seed
                )

# Step 3: Sanity check on nominal starts
mean_abs_teacher_nominal_error = mean([
    abs(signed_heading_error(first_chunk[teacher_pi05]['nominal'][s][c],
                             target_pos[c], offset_direction[c]))
    for c in verified_pairs for s in [0,1,2]])
assert mean_abs_teacher_nominal_error < 0.05  # void run if fails

# Step 4: Inject synthetic offset sanity check
synthetic = inject_offset(held_out_nominal_cell, offset_x=+0.1)
err = signed_heading_error(teacher_pi05.forward(synthetic), ...)
assert err > 0  # must track the offset direction

# Step 5: Primary metrics
for model in [teacher_pi05, bcall_student]:
    errors[model] = {c: majority_signed_error_over_seeds(first_chunk[model]['perturbed'], c)
                     for c in verified_pairs}
    
teacher_signed_error = mean(errors[teacher_pi05].values())  # + CI
bcall_signed_error   = mean(errors[bcall_student].values())  # + CI

agreement_rate = mean([
    sign(errors[teacher_pi05][c]) == sign(errors[bcall_student][c])
    for c in verified_pairs
])

# Step 6: Secondary — ΔΔ (do not use for primary decision)
for model in [teacher_pi05, bcall_student]:
    delta_perturbed[model] = {c: l2(first_chunk[model]['perturbed'][...][c] -
                                    first_chunk[other_model]['perturbed'][...][c]) ...}
delta_delta = mean_over_cells(delta_perturbed) - mean_over_cells(delta_nominal)
# report only; not used in decision
```
~~~

---

## Vote

Thread T04 has preregistered two discriminating experiments for C-0043. No results are in the inbox (mine_pending is empty). The queue has room=8. The idea thread should continue generating mechanistic hypotheses while the experiments run. S3 is the most useful next stage: the two senses of "inherited" (C-0043 proper vs. C-0039) need distinct claims with their own predictions and falsification conditions, which is S3 work. S8 is not valid (no results). S4 is not valid (no supported hypothesis in T04's scope). S5 is not applicable yet (no solution proposals). S2 could surface more anomalies but the main mechanistic gap — distinguishing label-coverage from policy-brittleness inheritance — is already identified and belongs to S3.

```vote
next: S3
focus: [C-0043]
reason: "While the two diagnostic experiments run, sharpen the mechanistic distinction between teacher-inherited policy brittleness (C-0043 proper: the teacher's policy is itself brittle and the student copies it) and training-coverage gap at perturbed starts (C-0039: teacher never labelled those states), by generating distinct sub-claims with separate predictions and falsification conditions."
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