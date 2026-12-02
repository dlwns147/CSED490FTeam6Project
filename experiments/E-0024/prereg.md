# Preregistration — Paired nominal and perturbed starts

**In plain words.** Restore the same scene with the nominal and perturbed arm poses and compare placement success. Track the first eight executed actions to see whether any reach error originates in the policy command or emerges as the arm executes it. Use lift identity and final placement to identify failures that emerge later. [INFER]

- Type: discriminative
- Target claims: C-0027 (observed Robot-init weakness), C-0037 (faulty opening command), C-0038 (posture-dependent execution limit), C-0040 (shared base-task difficulty).
- Depends on: none
- Question: Does changing only the realized initial robot pose reduce placement success, and where does the first detectable error arise?

## Machine-readable predictions

```predictions
- claim: C-0027
  metric: nominal_minus_perturbed_placement
  group: benchmark_pairs
  direction: above
  threshold: 0
  why: "A positive paired difference means the nominal start restores more placements than the perturbed start."
- claim: C-0037
  metric: replicated_command_signature_tasks
  group: qualified_benchmark_pairs
  direction: above
  threshold: 1
  why: "A deficient command tracked by the gripper on repeatable nominal-start rescues across multiple base tasks supports an opening-command contribution."
- claim: C-0038
  metric: replicated_posture_signature_tasks
  group: qualified_benchmark_pairs
  direction: above
  threshold: 1
  why: "A contact-linked or joint-limit-linked tracking shortfall on repeatable nominal-start rescues across multiple base tasks supports a posture contribution."
- claim: C-0040
  metric: nominal_minus_perturbed_placement
  group: benchmark_pairs
  direction: below
  threshold: 0.10
  why: "A small paired penalty is consistent with shared task difficulty when the same scenes repeatedly fail at the same stage and task composition accounts for the original family gap."
```

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0037, faulty opening command | Nominal starts repeatedly rescue placements. Qualified shifted starts leave a commanded endpoint residual toward the start side across opposite offsets, or clipping removes a required correction. The gripper tracks the issued targets. | Deficit-accounting episodes have qualified opening commands and either lose motion during execution or diverge at a later stage. |
| C-0038, posture-dependent execution limit | With comparable gripper-to-target geometry and qualified commands, the lower-clearance posture loses motion as contact or a joint limit occurs. | Target-directed motion tracks through the critical segment with adequate clearance and joint range, or the error is already in the issued command. |
| C-0040, shared base-task difficulty | Both starts repeatedly fail at the same stage in the same scenes, pose effects are small in both directions, and the original family gap shrinks on common task weights. | Nominal starts repeatedly rescue the same scenes across base tasks. |

## Design

- Manipulated variable: The realized initial arm pose, nominal versus the original Robot-init pose.
- Controlled variables: Nonrobot scene state, object poses, instruction, reset history, queued actions, action execution schedule, delay, and episode horizon. Pin the reset state and replay the same policy-noise draw across poses. Check the realized start after settling. Require exact frame agreement for a no-op replay and verify scene invariants directly across the two pose arms.
- Strongest simple baseline: The same frozen BCall Spatial checkpoint at the nominal start, using floating-point inference with four flow-model evaluations per decision and a fixed two-control-step delay, as in the original simulation panel. [OBS:context/selection_line_queue.md]
- Model / data: Inventory all 30 original Robot-init cells before examining individual outcomes. Record reconstructible pairs, exclusions, opposite-sided offsets, geometry-matched postures, and availability of comparable training-start records. Screen the original board and simulation panels for shared task coverage, failures and trials by task, overlap of failed-task sets, task-standardized gaps, failure stages, and successful episode lengths. Use every verified benchmark pair for the placement analysis and report denominators separately for each mechanism readout. Maximum 180 rollout episodes.
- Seeds: Three independent policy-noise seeds, fixed before evaluation and shared across pose arms. Hold each realized start fixed across seeds.
- Known-answer / sanity test: Verify exact no-op replay through the eighth action. Test the task screen with a duplicated failing task and about five manually labeled lift outcomes. Require the motion scorer to separate an intentionally short, accurately tracked command from a feasible command truncated by a planted constraint, with the same realized endpoint in both cases. Mirroring the scoring axis must reverse the signed error. Verify normal tracking on a successful nominal calibration trace.

## Metrics

- Primary placement metric: Nominal minus perturbed placement success, stored as a fraction and reported in percentage points with a paired 95% interval clustered by base task. Average draws within scene, keep matched arms together, and report each direction of discordance and its distribution across tasks.
- Primary mechanism metrics: For the first eight actions actually executed from the opening decision, align the raw commands, clipped and scaled operational-space controller targets, realized gripper positions, contacts, and joint-limit margins by execution step. Reconstruct the command endpoint from the verified start using the logged controller’s frame and scaling conventions. Use the world-horizontal axis perpendicular to the nominal gripper-to-target bearing, oriented by the right-hand rule around world up. Measure signed endpoint residuals in millimetres against a step-eight reference from successful nominal calibration traces. Qualify the reference in advance for approach direction, height, timing, and reachability from both starts. Freeze waypoint and tracking tolerances using calibration traces before scoring the test pairs. Where this lateral axis or the reference is unqualified, retain placement data and leave the corresponding mechanism test inconclusive.
- Count a base task toward a mechanism metric when a qualifying scene gives nominal-only success with that signature in at least two of three draws. For signed under-correction, require the direction of residual error to recur on both sides of the axis across qualified scenes. For clipping, require measured loss of a needed correction and normal tracking of the clipped targets. For the posture signature, require comparable geometry, a qualified command, and a tracking shortfall beginning at an identifiable contact or joint limit.
- Secondary: Clipping fraction, targetward progress, tracking direction and magnitude, first contact or joint-limit step, intended-object lift, other-object lift, no lift, intended lift followed by failed placement, and episode length. Report mixed signatures and later failures separately.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change after audit | Next stage |
|---|---|---|---|
| Pose penalty at least 10 percentage points, paired lower bound above zero, and repeatable nominal rescues across base tasks | A material pose effect merits a matched sequential Pi replication at measured deployment timing. | Retain C-0027 as the original observation and record the audited simulation effect separately. | S8, then preregister the board replication. |
| Repeatable qualified command or posture signature across multiple base tasks | The readout locates a contributor on qualified cells. Both can contribute. | Support C-0037 or C-0038 for the measured contribution. Formal falsification still requires the relevant ledger controls, including the successful teacher comparison for C-0037 and qualified posture contrasts for C-0038. | S8, then S1 for remaining mechanisms. |
| Interval within ±10 percentage points, few rescues in either direction, reproducible same-stage failures from both poses, and the family gap shrinks after task standardization | Shared task difficulty accounts for the measured pattern. | Support C-0040 if the task-composition and paired results both qualify. Preserve C-0027. | S8. |
| Comparable opening reaches and intended lifts, followed by shifted-start placement losses | The remaining deficit emerges during carry, release, or at the cutoff. | Record the phase-specific observation. C-0041 remains hypothesized pending a cutoff continuation. | S8, then S1 if a later-phase test is warranted. |
| Wide interval, substantial discordance in both directions, failed replay, or missing qualifying contrasts | The affected aggregate or mechanism verdict is unresolved. | Preserve the affected claim statuses. | S8, then S1 for the missing comparison if warranted. |

## Budget

- Max GPU-hours: 12. The estimate is 4–6 GPU-hours. Time a complete pair before committing the full panel. [SPEC]
- Max wall-clock: 12 hours for the screen and simulation as a proposed planning cap. Board replication requires a separate budget and ticket. [SPEC]

## Pseudocode

```
inventory all benchmark starts and lock pair eligibility
summarize original outcomes on shared base tasks
validate reset replay, motion scoring, and calibration tolerances
for each verified scene and each fixed seed:
    run matched nominal and perturbed starts
    score placement, lift identity, and time-aligned opening motion
aggregate paired outcomes by scene and base task
apply the decision rules to audited metrics
```
