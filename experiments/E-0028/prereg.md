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
- Known-answer / sanity test: (a) No-op replay — reproduce the recorded BCall factual command for each cell from its recorded reset frame; max element-wise absolute difference must be < 1e-5. If any cell fails, void that cell's records. (b) Reference stability: for each model and cell, the nominal-start first-chunk planar displacement D_nom = sum of xy over plan[0:8] must be defined (|D_nom| >= 0.01 m in all 3 seeds) and seed-stable (circular SD of its angle over the 3 seeds < 0.2 rad); a cell failing for either model is excluded and counted (excluded cells reported by base task). The run is void if fewer than 20 of 30 cells remain. (c) Inject a synthetic start offset of known sign (+0.1 m in the x-axis) on a held-out nominal cell; the signed heading error must be positive (tracks the offset direction). (d) Verify reset pair isolation: each perturbed-vs-nominal pair must differ only in robot starting configuration; flag and exclude any cell that fails.

## Metrics
- Primary:
  1. `teacher_signed_heading_error_perturbed` — mean signed approach-heading error, in radians, positive = toward the start-offset side. Model-relative reference: W = hand_nom + mean over seeds of D_nom (the waypoint the same model heads for from the matched nominal start); error = wrap(angle(D_pert) - angle(W - hand_pert)), signed by the side of the offset d = hand_pert - hand_nom (positive when the perturbed chunk leans toward the side the hand was moved to, i.e. under-correction). D_* = sum of xy over plan[0:8] of the first chunk (action xy = world xy, verified by sanity c). Teacher, on 30 perturbed-start cells, 3 seeds, task-clustered bootstrap 95% interval
  2. `bcall_signed_heading_error_perturbed` — same metric for BCall (also the C-0037 direct measurement)
  3. `teacher_student_heading_sign_agreement_rate` — fraction of 30 cells where teacher and student heading-error signs agree on the perturbed starts (majority vote over 3 seeds), with bootstrap 95% interval
- Secondary:
  - Clipping / saturation rate for teacher and BCall first chunks (perturbed vs. nominal arms)
  - Geometric-target heading (hand -> first object of interest, the r0 convention) reported for both arms as a descriptive secondary only.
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

# Step 3: Reference stability (replaces the r0 nominal-target check)
for model in [teacher_pi05, bcall_student]:
    for c in verified_pairs:
        D = [xy_sum(first_chunk[model]['nominal'][s][c][0:8]) for s in [0,1,2]]
        if min(norm(D)) < 0.01 or circ_sd(angles(D)) >= 0.2: exclude(c)
assert len(remaining_cells) >= 20  # void run if fails
W[model][c] = hand_nom[c] + mean(D)   # model-relative waypoint

# Step 4: Inject synthetic offset sanity check
synthetic = inject_offset(held_out_nominal_cell, offset_x=+0.1)
err = signed_heading_error(teacher_pi05.forward(synthetic), ...)
assert err > 0  # must track the offset direction

# Step 5: Primary metrics
for model in [teacher_pi05, bcall_student]:
    errors[model] = {c: majority_signed_error_over_seeds(first_chunk[model]['perturbed'], c, ref=W[model][c], hand=hand_pert[c], offset=hand_pert[c]-hand_nom[c])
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

## Revision history
- Revision 1: 2026-12-12, before any data (smoke only, 2 cells). What: the heading reference changes from an undefined geometric "target direction" to a model-relative waypoint (the same model's nominal-start first-chunk endpoint); sanity (b) changes from "teacher nominal |error| < 0.05 rad, else void" to a per-cell reference-stability check with a 20-of-30 void floor; the geometric-target heading becomes a descriptive secondary. Why: r0 never defined the target; with the executor's convention (hand -> black bowl) the smoke gave teacher nominal |error| 0.31 rad (cell 270 ~0.6, cell 291 ~0.03): an 8-step chunk need not point at the object (curved approach, pre-grasp lift), so a geometric target voids the run for a reason unrelated to the question. The model-relative reference asks exactly the registered question: from a perturbed start, does the first chunk correct toward where the same model goes from the matched nominal start, or keep the nominal heading (lean to the offset side)? Superseded r0 wording: "(b) Teacher nominal-start first chunk must be target-directed: mean absolute signed heading error < 0.05 radians and clipping rate < 10% across all 30 cells and 3 seeds; if not, the signed-error axis/orientation convention is wrong and the run is voided." and primary metric 1 "teacher first-chunk planar heading vs. target direction". Thresholds (0.1 rad, lower CI > 0, agreement 0.6), arms, cells, seeds and the decision table are unchanged.
