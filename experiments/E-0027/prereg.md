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
