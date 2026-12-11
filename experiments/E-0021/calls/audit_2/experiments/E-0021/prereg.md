# Preregistration — Which policies lift and place the named object?

**In plain words.** Give the teacher and the larger comparison model the same crossed scenes used to test the distilled policy. Record the first object lifted and the object placed so that a model can receive credit for selecting the right object even when it fails to finish the task. [INFER]

- Type: diagnostic
- Target claims: C-0026 (teacher and TurboVLA on crossed Object scenes), C-0002 (usual-slot first lifts by deployed Object heads).
- Depends on: none
- Question: Which tested policies show a named-first-lift or named-placement advantage over frozen BCall on matched crossed trials while retaining standard Object placement?

## Machine-readable predictions

```predictions
- claim: C-0026
  metric: crossed_named_first_lift_difference_vs_bcall
  group: pi05
  direction: above
  threshold: 0
  why: "A positive paired difference means that the teacher first lifted the requested object more often than frozen BCall on the same crossed cells."
- claim: C-0026
  metric: crossed_named_placement_difference_vs_bcall
  group: pi05
  direction: above
  threshold: 0
  why: "A positive paired difference means that the teacher placed the requested object more often than frozen BCall."
- claim: C-0026
  metric: crossed_named_first_lift_difference_vs_bcall
  group: turbovla
  direction: above
  threshold: 0
  why: "A positive paired difference means that TurboVLA first lifted the requested object more often than frozen BCall on the same crossed cells."
- claim: C-0026
  metric: crossed_named_placement_difference_vs_bcall
  group: turbovla
  direction: above
  threshold: 0
  why: "A positive paired difference means that TurboVLA placed the requested object more often than frozen BCall."
```

## Hypotheses under test & predictions

| Explanation | If true | Observation against it |
|---|---|---|
| Usual-slot behavior is shared across the tested systems. | Both larger systems retain standard competence and frequently first lift the slot occupant on crossed scenes. | Either system reliably lifts the named object more often than the slot occupant and exceeds BCall on matched scenes. |
| At least one comparison policy follows the instruction more reliably. | That model has a positive paired named-lift difference with retained standard placement. | Its paired interval excludes a positive advantage, or poor standard competence prevents a grounding interpretation. |
| An advantage in target selection is lost later in the episode. | Paired episode records identify extra named lifts that fail to yield named placements. | The same extra named lifts regularly lead to successful named placements. |

## Design

Use frozen π0.5 and behavior-cloning-adapted TurboVLA. For each, run ten Object tasks × five pinned resets × two crossed layouts, plus 50 original-layout, original-instruction standard controls. Use one run per model per cell, rollout seed 9500, for comparability with E-0010. This benchmark covers one rollout seed and one checkpoint per system. Preserve matched frozen BCall and decorrelated-student rows only after checking physical reset states, object identities and execution settings. [OBS:experiment/results/g363.jobs] [INFER]

Manipulate the policy. Match the action scaling, episode limit, eight-action execution interval and two-step asynchronous delay. Smoke-test on original-layout Object controls and log realized action indices, horizon and delay. If a system cannot implement the common schedule, report its native-schedule panel separately, identified as a system-plus-schedule measurement. Verify the TurboVLA checkpoint’s Object-suite applicability before running the panel. [INFER]

**Known-answer scorer test.** Score trajectories that lift and place only object A, only object B, and neither. Rescore the identical trajectory under each name. Credit must change to the identity actually placed, and a no-lift trajectory must yield no named lift. Check both layouts against physical object identities. [INFER]

## Metrics

For each model and layout, report unconditional named-first-lift and named-placement counts and fractions. Include every no-lift episode. Cross-tabulate first lift (named, slot occupant, other, none) against named placement and report no-lift versus post-lift failures. Report standard-placement success separately. Give equally weighted crossed-layout differences versus BCall and per-layout differences, using paired 95% intervals from 20,000 whole-task bootstrap draws, seed 20261201. [INFER]

## Decision rule

| Outcome | Interpretation and ledger action | Next stage |
|---|---|---|
| A matched interval for a model’s lift or placement advantage lies above zero. | Record the model, endpoint and layouts under C-0026. Interpret grounding differences alongside standard competence. Use the joint episode table to locate any lift-to-placement discrepancy. | S8 after audit, then S3 for the implicated phase. |
| Both comparison models retain standard competence and favor the slot occupant. | Record the observed shared behavioral pattern. Different training data and architectures leave the cause unresolved. | S8. |
| A model has poor standard placement, incompatible timing or wide intervals. | Report its absolute rates and uncertainty. Keep the affected attribution open. An interval spanning zero gives no equivalence verdict. | S8 for valid rates, S1 for the unresolved comparison. |

Use the project’s existing standard-retention convention for the controlled comparison: the lower bound for standard placement versus frozen BCall must exceed −5 percentage points. This is a prospective control on interpretation. [OBS:experiment/prereg.md] [INFER]

## Budget

- Max GPU-hours: 6. Expected cost for 150 cells per model is 2–4 GPU-hours.
- Max wall-clock: 12 hours. No training or board time. [SPEC]

## Pseudocode

```
validate both requested identities on known lift and placement trajectories
check checkpoint compatibility and actual timing on standard Object controls
for each model and pinned cell, verify physical reset and record rollout
score first-lift identity and named placement jointly
compute paired differences only for compatible schedules and verified cells
```
