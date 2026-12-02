# Phase C synthesis — Robot-init diagnosis

On the LIBERO-Plus Spatial robustness benchmark, Robot-init, the family with perturbed robot starting poses, was the weakest family for BCall, the deployed policy with a 9.5-million-parameter 8-bit vision encoder and a 12-million-parameter action head. BCall completed 20 of 30 Robot-init placements on the Raspberry Pi 5 and 19 of 30 in floating-point simulation, with one episode per cell on each system. The 216-million-parameter TurboVLA baseline adapted by behavior cloning completed 18 of 30 on the board. [OBS:context/selection_line_queue.md] [OBS:context/latest_results.md] Both candidates propose changing the start pose within the same scene and measuring what the policy commands and what the gripper actually does. The existing results leave both the cause of the failures and the repeatability of the board ranking open. [INFER]

## 1. Convergent

- **Test the pose effect within each scene.** C-0027 (the observed Robot-init weakness) comes from a panel with no matched nominal-start comparison on those scenes. Compare placement from verified nominal and perturbed starts using the same frozen policy, scene, instruction, timing, and policy-noise draw. Repeated nominal-start rescues across base tasks would establish a pose effect on the eligible scenes. Repeated failures at the same stage from both starts, together with evidence that the family overrepresents difficult tasks, would support C-0040 (shared base-task difficulty). [OBS:knowledge/claims.jsonl] [INFER]
- **Locate the first reach error at the controller interface.** C-0037 (faulty opening command) predicts that the command leaves a signed error toward the side where the gripper started, or that clipping removes a needed correction, while the gripper tracks the issued command. C-0038 (posture-dependent execution limit) predicts that a qualified approach command loses realized motion at an identifiable contact or joint limit. Opposite-sided offsets and geometry-matched postures determine which signatures the panel can test. [OBS:knowledge/claims.jsonl] [INFER]
- **Verify physical states before running the comparison.** Earlier project replays found initial gripper differences of 1–3 cm in 408 of 600 nominally matched episodes. Inventory realized joints, gripper and object poses, target identities, base-task keys, and any training-start records before examining individual outcomes. Missing training records limit a coverage analysis, and missing matched postures limit the mechanical attribution. Verified nominal–perturbed pairs still answer the placement question. [OBS:context/selection_line_queue.md] [INFER]
- **Identify what was lifted.** The 210-cell board panel recorded five failures before any lift, so at least five of the ten Robot-init board failures occurred after some lift. This bounds explanations that require failure before any lift. A first-command error could still lead to lifting the wrong object or to a later placement failure. [OBS:context/selection_line_queue.md] [INFER]
- **Measure ranking repeatability within one system.** C-0042 (single-run family-ranking variance) requires repeated trials on Robot-init and at least one comparison family. A real within-scene pose penalty and an unstable ordering of family scores can coexist. Keep the separate π0.5 teacher comparison, C-0043 (teacher-shared behavior under start-pose shift), with its assigned research thread. [OBS:knowledge/claims.jsonl] [OBS:STATE.yaml] [INFER]

## 2. Divergent

- **B — Screen the existing panels on the central processing unit (CPU).** On the completed 210-cell board and simulation panels, report failures and trials by base task, overlap of failed task sets on shared coverage, and the family deficit after standardizing to the same task weights. Also report failures before and after lift and successful episode lengths in control steps. A planted failing task and a hand-labeled sample of about five episodes check the extraction. This takes zero graphics processing unit (GPU) hours and can identify task-composition patterns and missing records. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]
- **A — Repeat Robot-init and Language on the Pi.** Language was the closest family in the original board run at 22 of 30 placements versus Robot-init’s 20 of 30. A later raw-instruction Language run scored 24 of 30 without a concurrent Robot-init repeat. Three fresh seeds on both original 30-cell panels give 180 board episodes. Coordinate the cell manifest and repeat identifiers with C-0028 (repeatability of per-cell board versus simulation disagreements) so shared board observations can be reused. [OBS:context/latest_results.md] [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]
- **A — Retain a later-failure outcome and test the scorer directly.** If both starts produce comparable opening reaches and intended-object lifts but shifted starts lose placement, inspect carry, release, and the episode cutoff. This observation would motivate a test of C-0041 (episode-horizon exhaustion), whose decisive measurement is placement after continuing from the original cutoff. For the opening-motion scorer, use two traces with the same realized endpoint, one with an intentionally short command and one with truncated tracking, then mirror the scoring axis. An eight-action residual can also reflect a valid longer approach, so interpret it with target progress and the eventual lift and placement. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:knowledge/claims.jsonl] [INFER]
- **B — Construct matched starts if the benchmark lacks the needed contrasts.** The proposed simulation uses about six scenes, five offset starts and five posture starts per scene, and four draws per start, for about 240 episodes and an estimated five GPU-hours. Verify that the starts and approach paths are feasible. At matched gripper poses, replay a common feasible command across joint configurations to test the mechanical effect separately from changes in the policy command. An offset-linked command residual and a contact-linked tracking shortfall predict different readings. A null result bounds the tested range, and transfer depends on how well that range covers the benchmark. Retain this as a conditional follow-up to the inventory. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [SPEC]

## 3. Conflicts

| Disagreement | Cheapest resolving action and cost |
|---|---|
| B ranks the existing-record screen first by information per GPU-hour. A ranks the paired simulation first because it supplies the missing causal comparison. | Run the record and task-coverage screen at zero GPU-hours. Use the paired nominal-start outcomes to determine whether task composition accounts for the deficit or a pose penalty remains. [INFER] |
| A proposes three draws per start and 4–6 GPU-hours for up to 180 episodes. B proposes six draws and estimates about 7 GPU-hours including a neighboring family. The full six-draw design with that neighbor would require 540 episodes. | Time one complete pair, verify replay, and project cost from measured throughput. Lock three draws for the initial paired experiment. Treat a wide interval as inconclusive and use the observed variation to price additional draws. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [SPEC] |
| B includes family-rank repeats in simulation. A proposes a separate board test. | A simulation repeat can establish the floating-point ordering. The cheapest proposed measurement of the deployed ordering repeats the original Robot-init and Language cells on the Pi for up to 12 board-hours and zero GPU-hours. [INFER] [SPEC] |
| A retains the placement comparison when some mechanism contrasts are missing. B proposes synthetic starts when those contrasts are unavailable. | Use the zero-GPU inventory to determine which benchmark pairs can be reconstructed and which qualify for each mechanism test. If the missing contrast still matters after the paired test, validate the synthetic starts and common-command replay before spending the proposed five GPU-hours. [INFER] [SPEC] |

## 4. Dropped

- **Causal conclusions from retrospective overlap.** Shared difficult tasks and an additional pose penalty can occur together. Set overlap also varies with task coverage and family failure rates. The review retains the screen with task-level numerators and denominators. [OBS:reviews/review_of_B.md]
- **Displacement, clipping, or planar heading alone as a mechanism verdict.** The review requires a qualified reference endpoint, actual executed controller targets, time-aligned tracking, and contact or joint-limit evidence. It also identifies a planted large start offset as an inadequate known answer because the policy response is unknown. [OBS:reviews/review_of_B.md]
- **Automatic separation of offset and posture in synthetic starts.** Moving the gripper can alter joint configuration, and changing joint configuration can alter the policy’s visual input. The synthetic design survives with feasible-path checks and common-command controls. [OBS:reviews/review_of_B.md]
- **Changes to claim status from an imprecise or limited comparison.** A near-zero mean can combine substantial rescues in both directions, and repeating two families measures only that ordering. The review requires task-aware uncertainty and an audit before any mechanism status changes. No fabricated citations or graveyard duplicates were identified. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Existing-record screen and paired-start simulation.** Begin with the zero-GPU inventory and task screen, then spend an estimated 4–6 GPU-hours on verified pairs. This is the strongest causal comparison and uses the same episodes to locate early command, execution, and later placement failures. [INFER] [SPEC]
2. **Robot-init versus Language board repeats.** Use up to 12 board-hours to determine whether the original two-placement gap reproduces on the deployed system. This answers a separate question about the reliability of the family ranking. [INFER] [SPEC]

The synthetic matched-start test remains a fallback. The inventory will show whether its contrasts are needed, and the benchmark rollouts will show whether they would resolve an important ambiguity. [INFER]

## 6. Knowledge updates

The ledger retains C-0027 as an observed ranking and the competing explanations as hypothesized. This iteration generated experimental designs and no new measurements. The preregistrations use the ledger’s Robot-init claim identifiers. The proposed 10-percentage-point threshold is a board-replication decision threshold, equivalent to three net placements per 30 scenes at equal scene weights. It is larger than the original two-placement gap between families and carries no power guarantee. [OBS:knowledge/claims.jsonl] [INFER]

```concept
flowchart LR
  R[Existing panel records] --> V[Verify scene and start]
  V --> P["Simulation start pose (changed)"]
  P --> C[Opening controller targets]
  C --> M[Realized gripper motion]
  M --> L[Lift identity and placement]
  V --> B["Pi evaluation seed (changed)"]
  B --> F[Robot-init and Language]
  F --> S[Outcome reversals and rank]
```

~~~prereg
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
~~~

~~~prereg
# Preregistration — Repeat Robot-init and Language on the Pi

**In plain words.** Robot-init finished two placements behind Language in the original board evaluation, with one episode per cell. Repeat both families on the same deployed policy to see whether that ordering holds and to measure how often individual cell outcomes reverse. [OBS:context/latest_results.md] [INFER]

- Type: discriminative
- Target claims: C-0042 (single-run family-ranking variance), C-0027 (observed Robot-init weakness).
- Depends on: none
- Question: Does Robot-init reproducibly finish below Language on the original Raspberry Pi panels?

## Machine-readable predictions

```predictions
- claim: C-0042
  metric: minimum_language_minus_robot_init_placements
  group: fresh_board_repeats
  direction: below
  threshold: 0
  why: "A negative gap is a strict reversal of the original ordering."
- claim: C-0042
  metric: maximum_language_minus_robot_init_placements
  group: fresh_board_repeats
  direction: above
  threshold: 0
  why: "A positive gap alongside a negative gap shows both strict orderings among fresh repeats."
```

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0042, ranking instability | Fresh complete runs produce both strict orderings, and within-cell outcome changes are large enough to account for the original two-placement gap. | Robot-init finishes lower on every fresh seed and the task-aware interval for the mean gap excludes zero. |

## Design

- Manipulated variable: Evaluation seed within each original board cell.
- Controlled variables: Frozen deployed BCall, original raw instructions, the same 30 cells per family, realized cell starts, and deployment configuration. Randomize and interleave family order within each seed. Record measured inference delay and run one board job at a time. Reuse compatible repeat records from the board versus simulation repeatability study when provenance matches the locked design.
- Strongest simple baseline: Language on the same Pi and deployed policy. The original board counts were 22 of 30 Language placements and 20 of 30 Robot-init placements, with one episode per cell. [OBS:context/latest_results.md]
- Model / data: Thirty original cells per family and three new seeds, for 180 board episodes.
- Seeds: Three independent evaluation seeds fixed before execution, each applied to both panels.
- Known-answer / sanity test: Duplicate a score file and verify zero reversals. Flip one planted result in a 30-cell file and verify one reversal and a one-placement change.

## Metrics

- Primary: Language placements minus Robot-init placements for each complete seed and the minimum and maximum of those differences.
- Secondary: Within-cell reversal rates by family for all pairs of fresh seeds, placement counts, and a 95% interval for the mean fixed-panel gap. Preserve both families’ seed blocks and keep repetitions of each cell and shared base tasks together in the uncertainty analysis. Report measured delay and any deviations in realized starts.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change after audit | Next stage |
|---|---|---|---|
| Both strict orderings occur and within-cell outcome changes account for at least the original two-placement gap | The observed ordering is unstable on these two board panels. | Support C-0042 for the Robot-init–Language comparison and preserve the original C-0027 observation. | S8 |
| Robot-init scores lower on all three fresh seeds and the interval excludes zero | The two-family gap is reproducible under the tested board configuration. | Weaken C-0042 for this comparator and add an audited board observation. The remaining five family rankings are open. | S8 |
| Ties alone, wide uncertainty, incomplete seed blocks, or family-specific timing drift | The test leaves the ranking unresolved. | Preserve the claim statuses. | S8 |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: 12 board-hours. Time the first balanced block and stop at the cap if the full panel cannot finish. [SPEC]

## Pseudocode

```
verify original cell manifests and freeze fresh seeds
validate the reversal scorer
for each seed:
    interleave the two board families in randomized order
    verify each realized start and record placement and measured delay
compute complete-block gaps and within-cell reversals
apply the decision rules to audited metrics
```
~~~

~~~brief
**What changed.** We turned the low score for perturbed arm starts into two tests, one for the cause and one for whether the board ranking repeats.
**Question.** Does changing the arm’s starting pose cause the placement losses, and does the deployed policy consistently perform worse on these scenes than on the Language family?
**Result.** The deployed policy completed 20 of 30 placements with perturbed starts, compared with 22 of 30 Language placements in the same board evaluation, with one run per cell. Compare nominal and perturbed starts in identical simulated scenes and record the opening commands, actual gripper motion, and which object lifts.
**Why we think so.** This design is based on reasoning and existing logs. At least five of the ten perturbed-start board failures followed some lift. We don’t know yet which objects lifted or where those failures began. The cheapest check is to inspect the saved traces.
**What would prove it wrong.** A precise, small pose difference with the same scenes repeatedly failing at the same stage would undermine a material pose penalty. Comparable opening motion followed by later losses would undermine an opening-reach explanation.
**Disagreements.** One model prioritized screening the existing records. The other prioritized the paired simulation. They also differed on measuring ranking repeatability in simulation or on the board.
**Next.** Check the saved starts and traces without accelerator compute, then run the paired simulation for an estimated four to six graphics processing unit hours. Repeat both board families within twelve board-hours.
~~~

## Next-stage reasoning

The two preregistrations cover the pose effect and the board ranking. C-0041 (episode-horizon exhaustion) remains separable from carry or release errors, and the existing traces are the cheapest way to sharpen that distinction before proposing another rollout. Calibration has passed, and this thread has no results in its inbox. [OBS:STATE.yaml] [OBS:knowledge/claims.jsonl] [INFER]

```vote
next: S3
focus: [C-0027, C-0041]
reason: "While the paired-start and board repeat experiments enter the queue, use the saved Robot-init trajectories to sharpen the episode-horizon hypothesis by separating episodes that still hold the intended object at cutoff from those that have already failed during carry or release."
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