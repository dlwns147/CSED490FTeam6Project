In E-0010 (the single-seed simulation of the distilled robot policy with corrected observation history), the gripper initially moved toward the requested object in 82 of 100 trials where the name conflicted with the usual slot. Of those 82 trials, 32 produced a named first lift, 14 a lift of the usual-slot occupant, 9 a lift of another object, and 27 no lift. These are reported, unaudited trajectory counts. [OBS:experiment/results/gate2_trajectories.txt] The highest-value diagnostic is to reproduce the first decision after motion starts, change only the object name, and score the first command that can reach the robot. That test can establish when the instruction influences steering, while the cause of any later failure remains open. [INFER]

## 1. Convergent

- **C-0025 (does the name steer the first moving command?).** Both proposals use a *replan*, the decision that generates a new group of actions while the robot is executing the previous group. Holding both camera views, history, robot state, queued actions and sampled policy noise fixed makes the name the only changed input. The relevant target bearings are those at the pose where the new command first takes effect. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
- **The existing reset and lift scores measure different events.** On 272 eligible reset frames, the single trained checkpoint directed its eight-action plan toward the respective requested object under **both** names on 84.7% and 81.3% of pairs in the two layouts. On a different reset panel, its closed-loop paired first-lift switch score was 21%, against 2% for the slot-consistent training control. Standard placement was 37/50 for the trained checkpoint and 50/50 for frozen BCall, the deployed 12-million-parameter baseline head. Neither panel measures the command on a moving, held-fixed state. [OBS:experiment/results/gate1_p_reach.txt] [OBS:experiment/results/gate2_p_mix.txt]
- **C-0026 (teacher and TurboVLA behavior on the same crossed Object trials).** Both proposals measure which object the π0.5 teacher and the 216-million-parameter TurboVLA adapted by behavior cloning first lift and which object they place. A *crossed* trial requests the object outside the usual target slot. Standard placement uses the original layout and original instruction. Results must be reported per model because the teacher and TurboVLA could behave differently. A weak teacher cannot establish a student ceiling because the student also received actions from an independent privileged simulator expert, ExpertP. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent

| Source | Contribution retained after review |
|---|---|
| A | Replay the **last eligible decision before closure** as well as the first. A first-replan switch followed by a late loss of steering suggests a different follow-up from a switch that persists near the named object before a missed grasp. Compare decisions within the same episodes and show exclusions. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A | Use the full pre-close trajectory, where available, to describe how steering varies with incoming motion, slot distance, distance to expert-bank examples, and decision index. Report predictor correlations and uncertainty. These associations can identify informative matched comparisons for C-0013 (recent motion substitutes for the name), C-0014 (weak student steering outside expert coverage), and C-0015 (attraction to the nearby usual slot). [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A | Preserve the question behind C-0016 (requested identity is decodable but weakly influences commands). A separately qualified downstream, prompt-conditioned decoder on held-out moving states could distinguish retained identity information from loss of that information. The earlier image-cell decoder identified the *visible* object. G-0014 (auxiliary target-position supervision with unchanged behavior) gives a concrete reason to measure action alongside decoding. [OBS:knowledge/claims.jsonl] [OBS:knowledge/graveyard.jsonl] |
| A | Query ExpertP on restored learner states and measure the **student’s** paired prompt response on matched learner and held-out expert states. The first measurement tests whether learner states can be labeled for C-0023 (relabeling learner-visited approaches). The second addresses C-0014. C-0020 (using a learned donor head to steer the baseline) requires querying that learned head directly. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md] |
| B | Use a synthetic queue whose old actions point toward the wrong object, compare reset and replan at the same one-action horizon, and qualify that horizon with ExpertP on the restored moving states. Tiny commands stay in the denominator. [OBS:candidates/B.md] [OBS:reviews/R1.md] |
| B | Validate named-placement scoring under **both** names, log each model’s realized execution schedule, and cross-tabulate first-lift identity with placement for each episode. Historical agreement with the environment flag on 298/300 A-prompt rows leaves B-prompt credit untested. [OBS:experiment/results/gate2_p_mix.txt] [OBS:reviews/R1.md] |

## 3. Conflicts

| Disagreement | Cheapest resolving action and estimated cost |
|---|---|
| **One action or eight?** B prioritizes the first newly executable action. A prioritizes the net command across eight actions. One action may be too short to reveal a choice, while an eight-action sum can hide a wrong first move. [OBS:candidates/A.md] [OBS:candidates/B.md] | Score both horizons at reset and replan from the same forward passes, with separate expert qualification at each horizon. The first action directly answers C-0025. A qualified chunk result answers the longer-horizon question even when the first-action assay fails. Scoring both adds no rollout and little compute within the estimated 1 graphics processing unit hour (GPU-hour) replay. [INFER] [SPEC] |
| **Can trajectory regressions distinguish mechanisms?** A and one review expect substantial discrimination. B and the other review emphasize that time, motion, proximity and departure from expert examples can change together. [OBS:reviews/R1.md] [OBS:reviews/R2.md] | Inspect predictor overlap, variance inflation and matched subsets before interpreting coefficients. With saved states, this requires approximately zero additional GPU-hours. If the data lack opposing physically valid histories at comparable geometry, the motion mechanism still requires a separate controlled measurement whose cost is unknown. [INFER] [SPEC] |
| **Does expert fidelity diagnose coverage?** The reviews differ on the inference licensed by querying ExpertP on learner states. [OBS:reviews/R1.md] [OBS:reviews/R2.md] | Measure expert label validity and student prompt reversal separately, using a held-out expert reference distribution. The combined diagnostic is estimated at 0.3–1 GPU-hour if states can be restored. [INFER] [SPEC] |
| **Common or native timing, and how many baseline cells?** A proposes native configurations and 200 cells per new model. B proposes a common schedule on 150 cells per model. The documented teacher reference acts every five steps with zero delay. TurboVLA’s documented deployment acts synchronously in twelve-action groups. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:context/selection_line_queue.md] | Smoke-test the common schedule on original-layout Object trials and inspect actual dispatch and execution indices. Include the test in the 2–4 GPU-hour estimate for the smaller panel. If incompatible, report native-schedule results separately. The full four-cell design costs an estimated 4–6 GPU-hours. A later deployment-timed TurboVLA comparison would cost an estimated 4.4–8.9 sequential board-hours for 100–200 episodes. [SPEC] |
| **Can existing traces support cheap replay?** A estimates 0.3–0.5 GPU-hours from saved inputs. B budgets about 1 GPU-hour and explicitly allows missing inputs. [OBS:candidates/A.md] [OBS:candidates/B.md] | Inspect one crossed record per layout, including its queue, both views, noise and execution pose, then reproduce the factual action. Inspection requires zero GPU-hours. Both estimates allow up to 3 GPU-hours for prospective prefix capture. [INFER] [SPEC] |

## 4. Dropped

- **A unique causal verdict from the largest regression coefficient.** Task resampling quantifies sampling uncertainty but cannot generate missing comparisons. One verified reversal establishes sensitivity at that decision only. A grasp-execution explanation, C-0012 (correct selection followed by grasp failure), requires evidence that steering persists into grasp range. C-0011 (a single-prompt heading overcounts name-induced choices) remains distinct and requires checking paired prompt margins among apparent named starts. [OBS:reviews/R1.md] [OBS:knowledge/claims.jsonl]
- **The reversed coverage inference.** A privileged expert may supply excellent labels in a region absent from student training. Poor expert labels undermine the proposed relabeling prerequisite. Neither outcome alone establishes student coverage or learned-donor behavior. [OBS:reviews/R1.md] [INFER]
- **Unqualified reuse of the image-cell decoder.** G-0004 (the failed board qualification of the exchanged-feature identity assay) requires at least 95% per-layout deployed-feature identity accuracy for revival. The supplied evidence does not meet that condition. A new prompt-conditioned readout would need its own moving-state validation, including a control for merely decoding the instruction text. [OBS:knowledge/graveyard.jsonl] [OBS:reviews/R2.md] [INFER]
- **Unsupported artifact and calibration claims.** The manifest requests **20 crossed output paths per head, five episodes each**. It does not certify 100 files or their contents. The checksum list covers the two trained heads. Exact factual replay at reset, the eight-action scores on resets 35–49, and ExpertP’s 400/400 named first lifts on its own bank are three distinct checks. None supplies a known first-action answer on moving states from resets 60–64. [OBS:experiment/results/g363.jobs] [OBS:experiment/results/checkpoint_md5.txt] [OBS:experiment/results/gate1_p_reach.txt] [OBS:context/selection_line_queue.md]
- **Cross-suite competence thresholds and aggregate transport attribution.** The teacher’s Spatial headline cannot qualify Object-suite motor competence. A named-lift advantage without a placement advantage can arise from lifting on different trials. The applicable controls are original-layout Object episodes and episode-level joint outcomes. [OBS:reviews/R1.md] [INFER]
- **Paper-based support.** Three identifiers used by A appear in the supplied reference ledger, but the papers were not fetched in this session. The verification gap supplies no evidence of fabricated papers. No literature update is proposed. [OBS:candidates/A.md] [OBS:knowledge/literature/refs.jsonl]

## 5. Ranked shortlist

1. **Replay the first moving command under both names.** This changes one input at the decision of interest and can distinguish an early loss of steering from an early response that warrants checking later decisions. Estimated cost is about 1 GPU-hour with complete records, capped at 3 GPU-hours. [INFER] [SPEC]
2. **Compare π0.5 and TurboVLA on the exact crossed scenes.** This independently establishes which tested systems lift and place the requested object, with original-layout motor competence measured on the same suite. Estimated cost is 2–4 GPU-hours for the smaller panel. [INFER] [SPEC]
3. **Compare student steering across matched learner and expert states.** This tests a narrower coverage prediction and independently checks whether ExpertP can label learner states. Its value depends on adequate state restoration and overlap. Estimated cost is 0.3–1 GPU-hour. [INFER] [SPEC]

**Why the top proposal beats the others.** The baseline can reveal a system difference without locating the decision where it emerges. The coverage comparison can reveal a source-dependent difference only where expert and learner states overlap sufficiently. The held-state replay directly measures instruction influence on the command in question and provides a useful answer even if only one layout or horizon qualifies. [INFER]

## 6. Knowledge updates

Both focus questions remain open. The ledger clarification below preserves the distinction between identifying a prompt effect and identifying its mechanism. The numerical qualification and interpretation margins in the preregistrations are prospective design choices. No new measurement was made in this synthesis. [INFER]

```claims-jsonl
{"op":"update","id":"C-0025","status":"open","notes":"A factual-command-matched object-name swap can establish steering at the tested execution horizon. Associations with incoming motion, slot distance, time and expert-bank distance can guide subsequent comparisons. Correlated predictors cannot identify a unique mechanism without matched variation or intervention."}
```

```concept
flowchart LR
  S["Restored moving state"] --> P["Object name (changed)"]
  P --> H["Frozen student"]
  H --> Q["Skip shared queued prefix"]
  Q --> A["First executable action"]
  Q --> C["Net executable chunk"]
  A --> R["Compare both target bearings"]
  C --> R
  S --> E["Expert horizon check"]
  E --> R
  T["Same crossed resets"] --> M["Policy (changed)"]
  M --> L["First lift and placement"]
```

~~~prereg
# Preregistration — Does the object name steer the first moving command?

**In plain words.** Restore a decision the student reached after it started moving. Ask for each object in turn, then check whether the first new action points toward the requested object. Repeating the test just before closure can distinguish an early response from one that persists near grasp. [INFER]

- Type: diagnostic
- Target claims: C-0025 (name control after motion starts), C-0011 (apparent named starts), C-0012 (grasp failure despite correct selection).
- Depends on: none
- Question: At the first eligible moving replan, how often do the two prompts direct the first executable action toward their respective objects?

## Machine-readable predictions

```predictions
- claim: C-0025
  metric: first_action_switch_fraction
  group: decorrelated_layout0
  direction: above
  threshold: 0.5
  why: "A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-zero states."
- claim: C-0025
  metric: first_action_switch_fraction
  group: decorrelated_layout1
  direction: above
  threshold: 0.5
  why: "A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-one states."
```

## Hypotheses under test & predictions

| Hypothesis | If true | Observation against it |
|---|---|---|
| The name commonly steers the first moving command. | Both prompts produce their respective directed actions on most eligible states. | A qualified assay places the switch rate below one half. |
| Steering weakens after reset. | The first-action switch rate declines within the same episodes. | Moving decisions switch as frequently as matched reset decisions, with a precise paired estimate. |
| One action is insufficient to reveal choice. | Even ExpertP produces tiny or common first actions, potentially followed by distinct net chunks. | ExpertP reliably redirects the first action on the same moving states. |

## Design

Use the frozen decorrelated E-0010 student, trained with seed 0. The source panel contains ten Object tasks, resets 60–64, two crossed layouts and rollout seed 9500, totaling 100 episodes. The runner uses eight-action chunks and two steps of asynchronous delay. This historical replay estimates behavior for one trained checkpoint and one rollout seed. Three independent training fits are unavailable. [OBS:experiment/prereg.md] [OBS:experiment/results/g363.jobs]

Inspect one record per layout. Require both views, episode-correct observation history, robot and object poses, sampled flow noise, clipped commands, queue contents and execution indices. If missing, capture short prefixes prospectively on the same pinned keys and identify them as newly collected data. Do not attach a historical lift outcome to a new prefix without verifying trajectory identity. [INFER]

Before inspecting either prompt response or lift outcome, select the first post-reset replan with measured gripper displacement of at least 2 mm from reset, a newly executable action before first closure, and object bearings at least 15° apart at execution. Use the pose after the common queued prefix. Reproduce the factual queue index exactly and each clipped factual action component within an absolute tolerance of 0.00001 in normalized action units. Recover or report failed records explicitly. Change only the name. [INFER]

A hit requires at least 2 mm of commanded planar displacement after controller scaling, positive projection toward the named object, and a smaller angle to that object than to its alternative. Both prompts must hit for a switch. Count sub-floor actions as non-switches and retain continuous projections, angular margins and the frequency below the floor. The one-action floor is prospective. The historical floor applied to an eight-action sum. [OBS:context/selection_line_queue.md] [INFER]

**Controls.** A synthetic slotward queued prefix followed by opposed directed commands must score a switch. Duplicating one command under both prompts must score zero. Query ExpertP on exactly restored learner states. For each layout and horizon, require at least eight contributing tasks, expert single-prompt hit rate at least 0.75 and paired switch rate at least 0.60. Apply these proposed gates before reading student results. Use frozen BCall and the slot-consistent trained head as secondary behavioral references on common inputs, subject to checkpoint verification. [INFER]

## Metrics

Report first-action switch counts, task-weighted fractions and 95% intervals by layout. Resample whole tasks 20,000 times with bootstrap seed 20261201, preserving all within-task pairings. Score reset and first replan with identical one-action and eight-action metrics. For the chunk outcome, use only newly executable actions and report truncation at closure. Report eligibility, exclusions and distinct tasks at every index. [INFER]

Pair reset, first and last eligible pre-close decisions within episodes. Report how often first and last are the same decision. For an index trend, use the episodes eligible at every compared index and show how many are lost. Join verified factual first-lift identities and inspect continuous reset margins among apparent named starts. Exploratory associations with slot distance, incident motion, expert-bank distance and time require reporting predictor overlap and collinearity. [INFER]

## Decision rule

| Outcome | Interpretation and ledger action | Next stage |
|---|---|---|
| The qualified first-action interval lies above 0.50. | Record majority steering for that layout and decision under C-0025. A verified switch preceding failure motivates inspection nearer closure. | Analyze after audit in S8, then formulate a phase-specific hypothesis in S3. |
| The interval lies below 0.50. | Record infrequent switching. Call it a decline from reset only if the paired moving-minus-reset interval lies below zero. History, geometry and coverage remain live explanations. | S8, then S3. |
| The interval spans 0.50, or layouts differ. | Record estimates and verified individual switches with their scope. The prevalence verdict is unresolved wherever the interval crosses the boundary. | S8 after audit. |
| Restoration, factual replay or expert qualification fails. | Leave the affected horizon open. Report a qualified eight-action result separately if available. | Return the failed measurement to S1. |

## Budget

- Max GPU-hours: 3, including prospective capture. Expected cost with complete inputs is about 1 GPU-hour.
- Max wall-clock: 6 hours. Board time is zero. [SPEC]

## Pseudocode

```
select eligible decisions from factual geometry and queue timing
restore state and reproduce factual chunk and executable index
run planted queue controls and qualify expert at each horizon
query frozen student with each name using identical sampled noise
score paired reset, first moving and last pre-close actions
aggregate by task and layout, retaining exclusions and joint outcomes
```
~~~

~~~prereg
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
~~~

~~~prereg
# Preregistration — Does student steering weaken away from expert examples?

**In plain words.** A simulator expert can know how to act in a state the student has never seen. Query both policies on learner-visited and held-out expert approaches. The student comparison tests sensitivity to training coverage, while the expert comparison checks whether usable labels exist on learner states. [INFER]

- Type: discriminative
- Target claims: C-0014 (student steering weakens outside expert coverage), C-0023 (learner-state relabeling requires usable expert headings).
- Depends on: none
- Question: At matched approach geometry and history, does student prompt reversal weaken with distance from expert training examples, and can ExpertP supply valid headings there?

## Machine-readable predictions

```predictions
- claim: C-0014
  metric: matched_expert_minus_learner_switch_fraction
  group: decorrelated_student
  direction: above
  threshold: 0
  why: "Stronger student switching on matched held-out expert approaches would be consistent with a training-coverage deficit."
- claim: C-0014
  metric: near_minus_far_switch_fraction
  group: decorrelated_student
  direction: above
  threshold: 0
  why: "A positive matched difference would indicate weaker student steering farther from expert training examples."
```

## Hypotheses under test & predictions

| Explanation | If true | Observation against it |
|---|---|---|
| Student steering depends on expert coverage. | Student reversal is stronger on held-out expert approaches and on expert-near learner states with matched geometry. | Qualified comparisons show similarly weak steering on held-out expert approaches or precisely exclude a meaningful coverage gradient. |
| Weak steering is shared across approach states. | Student reversal remains weak across sources at comparable phase, bearings and incoming motion. | The student shows a reproducible source contrast and a matching distance gradient. |
| ExpertP can label learner approaches. | Its paired headings select both named objects on restored learner states. | ExpertP fails that check despite passing the same-horizon control on expert states. |

## Design

Use the existing single-seed decorrelated student, learner episodes on pinned resets 60–64 with rollout seed 9500, and the reset-pinned expert bank. Split expert episodes by reset before nearest-neighbor lookup or matching. Reserve held-out expert approaches as queries and exclude each query episode from its reference set. A bank self-match checks implementation only. [OBS:experiment/prereg.md] [OBS:context/selection_line_queue.md] [INFER]

Select one first eligible moving pre-close decision per episode before inspecting either policy’s counterfactual output. Verify restoration and factual student replay on learner states. Verify original expert actions on held-out expert states. Query the frozen student and ExpertP under both object names on both sources. Hold views, robot history and sampled student noise fixed for each name pair. Use the net newly executable pre-close chunk at the same horizon across sources. Verify controller scaling, object poses and at least 15° bearing separation. [INFER]

Measure nearest-neighbor distance on the same prespecified 64-dimensional agent-view object-cell feature for learner and held-out expert queries. Use the held-out expert median distance within task and layout as the prospective near/far boundary. Match sources on task, layout, chunk index, bearing separation and incoming direction. Report matching tolerances, overlap and discarded states before reading prompt outcomes. Treat feature distance as a proxy and retain a separate expert-versus-learner comparison. [INFER]

**Known-answer tests.** An identical reference feature must have zero distance. Synthetic opposed target-directed chunks must switch, and duplicated chunks must fail. Qualify the chunk horizon on held-out expert approaches using a paired switch rate of at least 0.60 and at least eight contributing tasks per layout. Report ExpertP’s learner-state rate under the identical rule. Its prior 400/400 own-bank lifts establish episode-level fidelity only. [OBS:context/selection_line_queue.md] [INFER]

## Metrics

Use the directed paired switch criterion of forward motion, positive angular preference and at least 2 mm net displacement under both prompts. Report student switch fractions by source, layout and near/far subset, continuous heading margins and estimated distance gradients. Report ExpertP fidelity separately. Use 20,000 task-cluster bootstrap draws with seed 20261201. The one historical student training seed limits checkpoint generalization. [INFER]

## Decision rule

| Outcome | Interpretation and ledger action | Next stage |
|---|---|---|
| Both student contrasts have positive lower bounds with adequate matched overlap. | Record a coverage-associated steering difference under C-0014 after audit. An observational gradient leaves causal attribution open. | S8, then S3. |
| Both upper bounds fall below a prospectively defined 10-percentage-point material difference. | Record that the matched panel excludes a gradient of that size for the chosen proxy. Smaller effects and other coverage measures remain open. | S8. |
| ExpertP provides valid learner-state headings. | Record feasibility of the labeling prerequisite under C-0023. The benefit of training on those labels remains unmeasured. | S8. |
| ExpertP fails on learner states, matching lacks overlap, intervals are wide, or restoration fails. | Record the specific limitation. Poor learner labels undermine relabeling feasibility. Failed matching or restoration leaves student coverage unresolved. | S1 for redesign. |

## Budget

- Max GPU-hours: 1, including short prospective capture if needed. Expected saved-state cost is 0.3–0.5 GPU-hours.
- Max wall-clock: 4 hours. Board time is zero. [SPEC]

## Pseudocode

```
split expert reference and query episodes by reset
restore learner and held-out expert states and verify factual actions
compute reference distances and match source panels before reading responses
query student and privileged expert separately under both names
report student contrasts, expert label validity, overlap and uncertainty
```
~~~

~~~brief
**What changed.** We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure.

**Question.** Once the gripper starts moving, does changing the requested object redirect its next command? Do the π0.5 teacher and the larger TurboVLA policy lift and place the requested object on those same scenes?

**Result.** The first experiment restores a moving decision and changes only the name. It scores the first action that can reach the robot after previously queued actions finish. Repeating the comparison just before closure can reveal a later wrong turn.

**Why we think so.** In one unaudited simulation, 82 of 100 crossed trials began toward the named object. Only 32 of those 82 produced a named first lift. Those counts motivate the experiment. The proposed explanations rest on reasoning only.

**What would prove it wrong.** If the expert reliably redirects one action on the same states and the student produces identical commands under both names, the student shows no name control at those tested decisions. If the expert also gives ambiguous commands, the one-action test is inconclusive.

**Disagreements.** The models differ on whether one action reveals the choice and how much trajectory correlations explain. We will measure both one-action and eight-action responses.

**Next.** Check one saved record per layout. Replay should take about one graphics processing unit hour, capped at three with new capture. The larger-model comparison is estimated at two to four additional hours, with no board time.
~~~