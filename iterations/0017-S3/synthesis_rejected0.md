The Object experiments leave open why a reach that begins toward the named object often ends without lifting it. The Spatial calibration leaves a separate question open: the Raspberry Pi and floating-point simulation disagreed on 28 of 210 cells, each tested only once per system. [OBS:knowledge/claims.jsonl] **The highest-value new measurement is fresh within-system and cross-system disagreement on the same Spatial cells.** It can detect repeatable deployment differences that cancel in the average. For Object grounding, the most informative additional comparison is a pair of physically valid approaches that reach the same pose from opposite directions. Neither mechanism has been established. [INFER]

## 1. Convergent

### Object grounding

A *crossed* Object trial requests an object outside its usual training slot. A *replan* produces a new sequence of actions while the robot executes actions already queued. Three measurements motivate the hypotheses, and each has a different denominator. [OBS:prev/synthesis.md]

| Evidence | What was measured |
|---|---|
| C-0002 (deployed policy follows the familiar slot) | On the board, changing the requested name correctly switched the first lift in 1 of 20 paired trials. About 70% of first lifts selected the usual-slot occupant. [OBS:knowledge/claims.jsonl] |
| C-0005 (early heading and completed lifts under mixed supervision), from E-0004 (the 25% decorrelated-expert mixture rollout) | The first window pointed toward the named object in 32% of crossed trials, versus 10–14% for controls. Later eligible windows scored 22%, 19%, and 24%. Across arms, none of 162 slotward starts recovered to the named object. The mixture retained standard placement on 50/50 trials. [OBS:knowledge/claims.jsonl] |
| C-0018 (corrected-history mixture rollout), from E-0010 (one training seed, unaudited simulation) | Of 100 crossed trials, 82 initially headed toward the named object. Of those 82, the first lift was named in 32, usual-slot in 14, another object in 9, and absent in 27. Later eligible windows scored 56%, 50%, 39%, and 24%, with changing episode membership. The paired first-lift switch score was 21% versus 2% for the slot-consistent control. Standard placement was 37/50 versus 50/50 for frozen BCall. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] |

A heading measured under one instruction can point toward the named object even if the policy would issue the same command under the other instruction. C-0025 (does the name steer after motion starts?) therefore requires reproducing the recorded command, then changing only the name with both views, observation history, robot state, queued actions, execution index, and sampled policy noise fixed. [OBS:prev/synthesis.md] [INFER]

For each decision, report the **paired switch fraction** as the percentage of matched noise draws on which *each* prompt directs its command toward its own object. Score the first newly executable action and the net newly executable pre-close sequence separately, using object bearings at the pose after the common queued prefix. Also retain the continuous, unitless difference between the command’s cosine with the named-object bearing and its cosine with the alternative bearing. For incoming-motion alignment, use the cosine between recent realized gripper displacement and the newly commanded displacement. [OBS:prev/synthesis.md] [INFER]

| Hypothesis | Distinguishing measurement and prediction | What would count against it | Prior and research implication |
|---|---|---|---|
| **C-0013 (recent motion substitutes for the name).** | At matched current geometry, two physically realized, opposing incoming histories pull the next command in their respective directions under both names. A near-slot approach traveling *away* from the slot is especially informative. [INFER] | Reliable name-directed reversals under both histories, with enough precision to exclude a material history effect, would defeat motion substitution at that decision. [INFER] | Both assign medium plausibility. Zero recoveries motivate testing persistence, but proximity changed alongside motion. Confirmation would identify recent history as a target-selection cue. [OBS:knowledge/claims.jsonl] [INFER] |
| **C-0015 (proximity strengthens attraction to the usual slot).** | At comparable incoming history, phase, and named-object distance, commands turn more slotward nearer the usual slot. At comparable slot distance, greater separation between the object bearings reduces reversion. [INFER] | Precise null results for both geometry contrasts over a range with adequate overlap would count against the account. [INFER] | A assigns medium and B medium-high plausibility. The familiar slot dominates training, but the window summaries do not track a fixed cohort. Confirmation would locate the workspace region where geometry overrides the instruction. [OBS:knowledge/claims.jsonl] [INFER] |
| **C-0016 (the requested target remains represented but weakly influences action).** | On held-out moving scenes with names crossed over slots, a decoder from a frozen, prompt-conditioned layer recovers the *requested object’s location* beyond text-only and geometry-only controls, while the paired commands on those states show weak redirection. [INFER] | Strong paired command reversal through failed approaches defeats weak action influence there. Loss of location information in a decoder qualified at reset and on moving-state controls counts against retention at that layer. An unqualified decoder failure is inconclusive. [INFER] | A assigns medium and B medium-high plausibility. G-0014 (retired auxiliary target-position supervision) produced a name-dependent readout in a separately trained policy, with a closed-loop switch increment of 2 percentage points, interval −3 to +8. Confirmation in the frozen student would localize the gap between available information and commanded action. [OBS:knowledge/graveyard.jsonl] [INFER] |
| **C-0017 (training-seed variation inflated the historical effect).** | Independent mixture and slot-consistent training fits, evaluated on common pinned cells and rollout-noise draws, show both a smaller reset advantage and a weaker within-cell association between named starts and named lifts. [INFER] | Reproducing both effects with narrow between-fit intervals would exclude material inflation. Additional noise draws from one checkpoint cannot test this claim. [INFER] | Both assign medium plausibility to inflation of the magnitude. The closed-loop report used one fit, although a related reset experiment found steering across three fits. Confirmation would change the uncertainty attached to deployment claims. [OBS:knowledge/claims.jsonl] [INFER] |

### Spatial deployment

C-0028 (repeatability of cell-level board–simulation disagreement) concerns frozen BCall on LIBERO-Plus Spatial. E-0001 (the Spatial board calibration) found a family-weighted board-minus-simulation gap of −1.0 percentage point, interval −5.7 to +3.8, over 210 cells. Thirteen cells succeeded only on the board and fifteen only in simulation. One episode per system per cell gives no within-system baseline. [OBS:knowledge/claims.jsonl]

| Hypothesis | Fresh repeats at native timing | Crossover on cells with recurring gaps | Falsifier and implication |
|---|---|---|---|
| **C-0045 (run variation accounts for discordance).** Borderline episodes sometimes succeed on either system. [SPEC] | Cross-system disagreement matches average within-system disagreement. The original winner has no reproducible advantage. [INFER] | Neither schedule nor inference implementation consistently predicts the outcome. [INFER] | A positive excess with recurring original directions defeats variation alone. A tightly bounded near-zero excess would guide how many repeats future comparisons need. [INFER] |
| **C-0046 (execution timing changes outcomes).** Request and arrival times change which action executes and which observation informs the next plan. [SPEC] | A stable native-timing gap can favor either system, depending on the cell. [INFER] | With one frozen inference implementation, the first consequential divergence and success probability follow the assigned board or simulation schedule. [INFER] | A precise negligible schedule effect plus a persistent common-timing gap defeats timing as the explanation on those cells. Confirmation would identify timing-sensitive decisions. [INFER] |
| **C-0047 (deployment computation changes consequential commands).** The board and float implementations issue different commands on identical inputs. [SPEC] | A recurring gap can persist at common timing. [INFER] | At fixed views, history, noise, queued prefix, and schedule, an implementation-specific command difference precedes trajectory divergence. Paired continuations link the command source to the outcome. [INFER] | Agreement within a qualified action tolerance throughout the critical segment, or a gap fully reproduced by schedule alone, counts against computation as the cause. Confirmation would justify isolating the responsible component. [INFER] |

The three Spatial explanations have medium working plausibility in A. The counts fit both run variation and stable effects of opposite signs. The runner implements arrival-dependent action indexing, and the deployment includes an 8-bit encoder, but neither observation identifies a cause on the discordant cells. [OBS:experiment/code/rt_eval_e22.py] [OBS:CHARTER.md] [INFER]

## 2. Divergent

**A — A quantitative repeatability measurement.** For one pinned cell, let \(p_B,p_F\) be board and float success probabilities. Let \(D_{BF}\) be the probability that independent episodes on different systems disagree, and \(D_{BB},D_{FF}\) the corresponding probabilities for distinct episodes on the same system. Under independent draws with stable probabilities within each system,

\[
D_{BF}-\tfrac12(D_{BB}+D_{FF})=(p_B-p_F)^2.
\]

This follows because \(D_{BF}=p_B+p_F-2p_Bp_F\) and each within-system disagreement probability is \(2p(1-p)\). Estimate the contrast **within each cell before averaging**. Stable advantages of opposite signs then contribute in the same direction. Sequential correlation from thermal drift or state carry-over can invalidate the identity for observed pairs. Verify physical resets, vary cell order across repeat rounds, and retain realized schedules and run order. [INFER]

Sample both original discordance directions and prespecify concordant controls. Exclude the selecting episodes from the estimate, report strata separately, weight by their original panel frequencies, and cluster uncertainty by task. Alongside the squared-gap estimate, orient each fresh signed success difference by its original direction and compare recurrence against a null preserving cell identity and selection. For equal success probabilities \(p\), one *specified* direction has probability \(p(1-p)\), while disagreement in *either* direction has probability \(2p(1-p)\). Comparing those raw rates directly would give the wrong baseline. [INFER]

**A — The running coverage assay differs from its locked design.** E-0022 (student steering on learner versus expert approach states) records up to eight queried student actions but scores only the first. Its matcher restricts bearing-angle overlap within task and layout but omits incoming direction. The capture stores displacement from reset as `incoming`, which can point opposite to recent travel after a turn. The locked outcome uses the net newly executable pre-close sequence. The execution report and pre-audit feedback supply neither completed metrics nor a passing sanity check. The partial episodes stop at capture, so their zero completion flags say nothing about grasp success. [OBS:experiment/prereg.md] [OBS:experiment/code/score_e22.py] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_feedback.md]

**B — Keep expert coverage as a competing explanation.** C-0014 (weak steering outside expert coverage) predicts stronger student switching on matched held-out expert approaches than on learner approaches, and stronger switching on learner states near the expert examples than far from them. E-0022 prespecifies positive lower bounds for both contrasts, with adequate overlap. Upper bounds below 10 percentage points for both would exclude gradients of that size for the chosen feature-distance proxy. A source gradient would remain associational. ExpertP, the privileged simulator controller, has a separate role: valid headings on restored learner states would qualify labels for C-0023 (learner-state relabeling). Its own accuracy cannot establish what the student learned. The prior is medium, and no result is available. [OBS:experiment/prereg.md] [OBS:STATE.yaml] [INFER]

**B — Separate three ways the heading trend could mislead.**

| Explanation | Measurement that distinguishes it | Observation against it |
|---|---|---|
| **C-0048 (queued actions enter the heading score).** Later windows could give different weight to actions committed before the current decision. [SPEC] | Reconstruct the historical action indices, then rescore only newly executable actions on the same episode pool. An accounting contribution requires actual contamination and a smaller decline after correction. [INFER] | Correctly indexed windows throughout exclude this explanation. A fixed execution schedule alone supplies no evidence that contamination grows later. [INFER] |
| **C-0049 (changing eligibility alters the window average).** Early closures or lifts may remove episodes with different headings from later windows. [SPEC] | Report counts and reasons for exit at every decision. Compare early and late headings within the same episodes alongside the original changing-cohort estimates. A smaller decline in the fixed cohort supports a composition contribution. [INFER] | Stable cohort composition, or a comparable decline within episodes with sufficient precision, weighs against attrition explaining the measured decline. Episodes eligible throughout describe a selected subset. [INFER] |
| **Generic motor loss.** A poorly executed approach can fail under either name despite preserved prompt sensitivity. [SPEC] | On comparable approaches, examine overshoot, height, closure timing, target proximity, and paired prompt response under both names. Motor failures following correct steering would support C-0012 (correct selection followed by grasp failure). [INFER] | Reliable turns toward the wrong slot before grasp range, with competent grasp execution on comparable named approaches, count against a grasp-only explanation. Independent training fits separately test seed inflation. [OBS:knowledge/claims.jsonl] [INFER] |

**B — Extend replay only where late decisions can be restored.** E-0020 (moving-state name-swap replay) already specifies first and last eligible decisions and exploratory trajectory associations. An all-window extension could describe prompt response by recent motion, slot distance, bearing separation, approach phase, and expert distance. First inspect one *late* record per layout for both views, history, queue, execution pose, and original policy noise, then reproduce the factual command. The E-0022 capture ends after the first eligible moving decision. Its one-graphics-processing-unit-hour budget does not establish the cost of the extension. [OBS:prev/synthesis.md] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/prereg.md] [INFER]

## 3. Conflicts

| Disagreement | Cheapest resolving action and cost |
|---|---|
| **Which measurement comes first?** A prioritizes Spatial repeats for direct board evidence. B prioritizes Object replay across windows because it bears on more grounding hypotheses. [OBS:candidates/A.md] [OBS:candidates/B.md] | Check one late record per layout, inventory the distinct comparisons already covered by E-0020, and inspect existing Spatial episode runtimes and overlap with E-0025 (within-system repeats for the initial-pose family ranking). Record inspection uses zero additional graphics processing unit hours or board-hours. Factual replay requires inference. These checks establish the marginal cost and coverage of each proposal. [OBS:STATE.yaml] [INFER] |
| **How much can the Object replay establish?** B expects joint predictors to distinguish mechanisms cheaply. A requires independent variation in history and geometry. [OBS:candidates/A.md] [OBS:candidates/B.md] | Tabulate common support before fitting: seek the same pose reached from opposite recent directions and comparable directions at different slot distances. Existing-record inspection needs no new rollout. If those contrasts are absent, prospectively generating valid histories has an unknown cost. The quoted 0.3–1 graphics processing unit hours for all-window replay is conditional on verified inputs. [INFER] [SPEC] |
| **How specific is a deployment-computation diagnosis?** B nominates 8-bit encoder error, potentially concentrated on low-contrast or unfamiliar images. A identifies the entire deployed inference implementation as the first controlled contrast. [OBS:candidates/A.md] [OBS:candidates/B.md] | On a recurring cell, exchange recorded schedules within one implementation, then compare implementations at fixed inputs and common timing. An encoder-only comparison could localize a surviving command difference if the matched implementations exist. This uses inference and paired continuations without training. Runtime is unknown. [INFER] |
| **How many repeats suffice?** A specifies at least two fresh independent episodes per system per cell to estimate within-system disagreement. B suggests three to five on the 28 discordant cells plus controls. [OBS:candidates/A.md] [OBS:candidates/B.md] | Use historical runtimes and prospective interval-width calculations to size a sequential board panel. Two is an estimator minimum. Three to five remains a pilot if its interval admits material cell differences. Design costs zero board-hours, and execution cost depends on panel size and measured duration. [INFER] |

## 4. Dropped

- **One combined steering trajectory.** Review identified a fatal attribution error. The three-seed reset comparison, E-0004 mixture rollout, and single-seed E-0010 corrected-history rollout use different fits, panels, or endpoints. Declining single-prompt headings alone cannot establish declining instruction influence. [OBS:reviews/review_of_B.md] [OBS:knowledge/claims.jsonl]
- **A decisive, nearly free regression.** Review identified a fatal identification and feasibility error. Correlated predictors can share a trajectory trend, and the supplied captures establish no complete late-window replay panel. The descriptive analysis and conditional feasibility check survive. [OBS:reviews/review_of_B.md] [OBS:experiment/code/rt_eval_e22.py]
- **A single variance–attrition–motor hypothesis and mandatory flat decoder signatures.** These mechanisms have different falsifiers. Motor impairment can coexist with strong decoding or paired prompt reversal. Weak action influence can be zero or vary over the approach. [OBS:reviews/review_of_B.md] [INFER]
- **Timing or quantization attribution from correlates alone.** Mean head time, image contrast, and unfamiliar appearances are candidate stratifiers. None has been demonstrated to explain these cells. [OBS:reviews/review_of_B.md]
- **Fresh audit certification from a ledger entry.** The supplied overview identifies historical experiments as audited, and the ledger records their statuses. Individual historical audit reports were unavailable for independent inspection here. The corrected-history reset comparison E-0009 has a recorded provenance issue, and E-0010 remains unaudited. The auxiliary target-position result supplies precedent only, with no graveyard revival. Neither review suspected fabrication. [OBS:RESEARCH.md] [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 5. Ranked shortlist

1. **Measure excess Spatial disagreement on fresh pinned repeats.** This is the highest-value *new* measurement because it directly tests whether a deployment difference exists while Object diagnostics run. It separates variation alone from recurring cell effects. Attribution to timing or computation requires the later crossover. [INFER]
2. **Compare opposing recent histories at matched geometry under both names.** This directly separates motion persistence from slot attraction where the two point in opposite directions. Check record availability, factual replay, and overlap first. [INFER]
3. **Reconstruct window membership and executed indices separately.** These inexpensive checks determine how much of the historical heading trend persists in comparable decisions and episodes. [INFER]
4. **Qualify coverage and requested-location measurements on the same moving states.** Reconcile E-0022 with its locked horizon and matching rules, then pair a controlled location readout with action where weak steering persists. These measurements distinguish potential loci of failure without assuming a unique cause. [INFER]
5. **Replicate the mixture across independent training fits.** This is the direct test of seed inflation and requires new training. It can proceed independently of the board repeat design. [INFER]

## 6. Knowledge updates

The additions record testable hypotheses. No new experiment completed in this synthesis. Material-equivalence margins and required precision for the new contrasts belong in the diagnostic preregistration. [OBS:STATE.yaml] [INFER]

```claims-jsonl
{"op":"add","id":"C-0045","kind":"hypothesis","title":"Run variation explains Spatial discordance","statement":"On pinned LIBERO-Plus Spatial cells, independent execution variability accounts for the observed board–float discordances even when the frozen policy has equal cell-specific success probabilities on both systems.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["The expected fresh cross-system disagreement minus average within-system disagreement equals zero within each cell under independent stationary repeats.","Fresh signed success differences oriented by the original discordance have expectation zero under the cell-preserving null."],"falsified_by":"A task-clustered lower confidence bound above zero for panel-weighted excess disagreement rejects variation alone under verified repeat independence and reset matching.","source":"both"}
{"op":"add","id":"C-0046","kind":"hypothesis","title":"Execution schedules change Spatial outcomes","statement":"On some LIBERO-Plus Spatial cells with a recurring deployment gap, the request and arrival schedule changes executable action indices enough to alter frozen-policy success.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["Assigning the two recorded schedules to one inference implementation shifts success in the direction of the native cell gap and reproduces a consequential trajectory divergence."],"falsified_by":"At adequate precision, a schedule crossover effect bounded below the prespecified material margin together with a persistent common-timing implementation gap excludes timing as the explanation of the material gap on the tested cells.","source":"both"}
{"op":"add","id":"C-0047","kind":"hypothesis","title":"Deployed inference changes consequential commands","statement":"On some LIBERO-Plus Spatial cells with a recurring deployment gap, the board inference implementation changes a command sufficiently to alter success at common timing.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["On matched pre-divergence inputs the implementation difference exceeds a qualified command tolerance, and paired continuations follow the implementation supplying the command."],"falsified_by":"Command agreement within a prospectively verified tolerance throughout the critical segment and a common-timing success gap bounded within the material-equivalence margin exclude consequential implementation divergence on the tested cells.","source":"both"}
{"op":"add","id":"C-0048","kind":"hypothesis","title":"Queued actions distort approach heading scores","statement":"On corrected-history crossed Object rollouts, differential inclusion of previously committed actions across decision windows contributes to the reported decline in headings toward the named object.","status":"hypothesized","evidence":[],"parents":["C-0024"],"predictions":["Historical index reconstruction identifies committed actions in the heading score, and removing them on a fixed episode pool reduces the early-minus-late heading difference by more than zero."],"falsified_by":"Zero committed actions in all scored windows excludes the accounting mechanism, and a precise nonpositive reduction excludes its predicted contribution on the tested episodes.","source":"B"}
{"op":"add","id":"C-0049","kind":"hypothesis","title":"Eligibility changes the approach heading average","statement":"On corrected-history crossed Object rollouts, selective exit before later pre-close decisions contributes to the reported decline in headings toward the named object.","status":"hypothesized","evidence":[],"parents":["C-0024"],"predictions":["Episode exits differ by early heading or outcome, and the early-minus-late heading difference is smaller on a fixed eligible cohort than in the changing window pools."],"falsified_by":"Identical episode membership across compared windows excludes attrition, and a precisely nonpositive difference between the changing-pool and fixed-cohort declines excludes the predicted attenuation for that comparison.","source":"B"}
```

~~~brief
**What changed.** We now have a way to measure whether the Raspberry Pi and simulation disagree reproducibly on individual scenes, even when their average success rates are close.

**Question.** Do deployment differences recur on the same Spatial scenes? Separately, when a reach starts toward the named object and later fails, does recent motion or the familiar object slot steer the next command?

**Result.** Repeat scenes independently on each system and compare disagreement across systems with disagreement within each system. For reaches, the clearest test compares two approaches that arrive at the same pose from opposite directions, then changes the requested name on each.

**Why we think so.** The calibration recorded 28 disagreements in 210 scenes tested once per system. In a separate, unaudited simulation using one trained checkpoint, only 32 of 82 initially name-directed reaches first lifted that object. The proposed explanations are reasoning only.

**What would prove it wrong.** A tightly bounded excess disagreement near zero would rule out material recurring deployment differences at that resolution. Reliable name-directed turns under both opposing histories would count against motion substitution.

**Disagreements.** One model prioritizes direct board repeats. The other prioritizes replay across the approach. We don’t know yet whether the late decisions can be replayed faithfully.

**Next.** Check existing episode runtimes, overlap with scheduled board runs, and one late record per layout. Inspection requires zero board-hours or graphics processing unit hours. Fresh repeats require sequential board time, still to be estimated.
~~~

~~~research-md
# Grounding and robustness on Raspberry Pi 5 — research overview

## Problem

BCall is a robot policy distilled from the larger π0.5 teacher. A 9.5-million-parameter 8-bit vision encoder runs on the Hailo-8L accelerator, and a 12-million-parameter action head supplies robot commands. We seek board-measured success on harder LIBERO benchmarks against proper baselines. The main grounding problem is C-0002 (usual-slot first lifts): when names and slots conflict, the deployed policy correctly switched its first lift in 1 of 20 paired board trials. A separate deployment question concerns whether individual board failures recur.

## What is established

The project records the following results from audited experiments. This synthesis used the historical overview and ledger for their audit classifications.

- C-0001 (board calibration), from E-0001 (fresh Spatial panel), gives 81.9% family-weighted board success, interval 76.7–86.7%, over 210 cells tested once per system. Board minus float simulation was −1.0 percentage point, interval −5.7 to +3.8. The prespecified 79.76% floor remains inconclusive.
- C-0003 (two factors in reset steering), from E-0002 (paired versus one-name training) and E-0003 (early decision-frame weighting), shows that breaking the name–slot correlation and emphasizing early decisions both mattered in the tested conditions. C-0004 (extra benefit of within-scene name pairs) was refuted at the ordinary dose for an increment of at least 10 percentage points. E-0008 (one-name-per-scene reset probe) supports C-0009 (nearly identical plans under the two names in the tested heads).
- C-0005 (early steering with poor lift conversion), from E-0004 (mixed supervision), found 32% initially named headings versus 10–14% for controls, zero recoveries from 162 slotward starts across arms, and 50/50 standard placements for the mixture. E-0007 (expert-only fine-tuning) refuted C-0007 (retained motor competence): standard placement fell to 16–32% versus 100% for frozen BCall.

## Current hypotheses

**Crossed Object trials.** C-0024 (a reset-plan pass can coexist with lift failure) was observed in E-0010 (one corrected-history training fit, unaudited). Only 32 of 82 initially named reaches first lifted the named object. Recent motion, attraction to the usual slot, weak action influence of a represented target, poor expert coverage, and training-seed inflation remain hypothesized. Queued-action accounting and changing episode membership could also affect the heading trend. Opposing histories at matched poses test motion versus geometry. A requested-location decoder paired with commands tests representation. Independent training fits test seed inflation. E-0020 (moving-command replay) examines prompt reversal and grasp failure. E-0022 (expert-coverage comparison) needs its scored action horizon and incoming-direction matching reconciled with its locked design. Learner-state relabeling, separate heading and motor supervision, and a slot-position penalty remain proposed solutions.

**Deployment.** C-0028 (cell-level board repeatability) remains open. Independent repeats test run variation. Recurring gaps justify exchanging timing schedules and then inference implementations. E-0006 (larger TurboVLA board baseline) reportedly placed BCall 2.9 percentage points ahead, interval −2.9 to +8.6, on 210 Spatial cells. Superiority remains unestablished. E-0021 (crossed-scene teacher and TurboVLA comparison) is running.

**Other active problems.** C-0027 (weak perturbed robot starts) has eight hypothesized explanations: opening-command error, posture limits, training coverage, shared task difficulty, time limits, ranking variance, teacher behavior, and capacity or precision. Paired starts, command versus realized motion, cutoff continuation, repeats, and matched teacher trials distinguish them. C-0029 (paraphrase identifiability) has six hypotheses: scene dependence, scoring loss, lexical sensitivity, relational-role errors, omitted detail, and record mismatch. Independent readers with and without images, held-out selector tests, and record reconstruction address them. The reported canonical-command control scored 30/30 versus 24/30 raw, while the best tested selector reached 79% against 95% required for board eligibility.

## Tried and dropped

Expert-only tuning lost motor competence. Adaptive flow solving missed its deployment target, deadline conditioning lacked a predictable timing signal, and delay-compensated labels missed the post-pickup failure. Camera-frame and 8-bit sensitivity methods failed in simulation. Feature exchange, destination interventions, destination feed-forward, tangent responses, and coarse identity probes failed qualification or lacked resolving power. The style-matched expert missed the requested object. Auxiliary target-position supervision changed the readout without a demonstrated behavioral gain. The principal investigator closed hybrid server execution.

## Open questions and next step

We don’t know yet whether Spatial disagreements exceed within-system variation. Size a stratified sequential repeat panel using measured runtimes and reuse compatible scheduled episodes. For grounding, inspect one late record per layout for factual replay and physically valid opposing histories. C-0030 (post-pickup loss on a moving belt under two-step delay) remains open.
~~~

```threads
threads:
  - problem: C-0002
    key_hypothesis: C-0003
    key_solution: C-0021
    why: "The established reset-steering result supplies the matched behavioral baseline for testing the proposed slot-position penalty."
  - problem: C-0024
    key_hypothesis: C-0014
    key_solution: C-0023
    why: "A qualified comparison of student steering on expert and learner approaches tests the coverage premise of learner-state relabeling."
  - problem: C-0027
    key_hypothesis: C-0037
    key_solution: null
    why: "Paired starts and a comparison of commanded with realized motion can locate an initial-pose failure in the opening command."
  - problem: C-0029
    key_hypothesis: C-0031
    key_solution: null
    why: "Independent readers with and without the matching scene can establish which commands require visual information."
```

Calibration has passed and the main inbox is empty. A diagnostic design can address Spatial repeatability while the three existing main-thread experiments continue. Motion and geometry belong together in a shared opposing-history comparison. Independent training fits answer a separate question. The vote’s cost covers design only. [OBS:STATE.yaml] [INFER]

```vote
next: S1
focus: [C-0028, C-0045, C-0046, C-0047]
reason: "Design fresh within-system and cross-system repeats on the same Spatial scenes to establish whether a recurring deployment gap warrants a timing or inference crossover."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0013, C-0017]
priority: normal
escalate: false
escalate_reason: ""
```