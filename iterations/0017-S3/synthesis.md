The strongest new board measurement is to repeat the same LIBERO-Plus Spatial cells on the Raspberry Pi and in floating-point simulation. The systems disagreed on 28 of 210 cells tested once each, and the existing data cannot tell whether those differences recur. [OBS:knowledge/claims.jsonl] A separate Object-task measurement can distinguish two explanations for reaching toward the usual slot: bring the gripper to the same pose from opposite directions, change the requested name, and observe which way the next command points. Neither mechanism has been established. [INFER]

## 1. Convergent

**The grounding evidence comes from three different comparisons.** A *crossed* Object trial requests an object outside its usual target slot. A *paired switch* requires the policy to direct its response toward each respective object when queried under both names. A heading toward the named object under one prompt can occur even if the policy would issue the same command under the other prompt. [OBS:knowledge/claims.jsonl] [INFER]

| Comparison | What was measured |
|---|---|
| C-0002 (crossed-object failure on the board) | The deployed heads switched the first lift correctly in 1 of 20 paired trials. About 70% of first lifts went to the occupant of the usual slot. [OBS:knowledge/claims.jsonl] |
| E-0004 (mixed-supervision rollout), recorded as C-0005 (early steering with poor lift conversion) | With a 25% expert stream in which the usual slot did not predict the requested object, 32% of first windows headed toward the name, versus 10–14% for controls. Later windows scored 22%, 19%, and 24%. Across arms, none of 162 slotward starts recovered to a named lift. The mixture retained standard placement on 50/50 trials. [OBS:knowledge/claims.jsonl] |
| E-0010 (corrected-history mixture), recorded as C-0018 (single-seed closed-loop gain) | In this unaudited simulation, 82 of 100 crossed trials started toward the named object. Of those 82, 32 first lifted it, 14 lifted the usual-slot occupant, 9 lifted another object, and 27 lifted nothing. Later heading rates were 56%, 50%, 39%, and 24% among changing sets of eligible episodes. The paired lift-switch score was 21% versus 2% for the slot-consistent control. Standard placement was 37/50 versus 50/50 for frozen BCall. The three-training-seed reset-plan comparison was a separate experiment. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] |

**Object-task discrimination.** For each held-state name swap, first reproduce the factual command. Hold both camera views, robot state and observation history, queued prefix, execution index, and policy noise fixed while changing the name. Score the first newly executable action and the net newly executable pre-close chunk separately, using the object bearings where execution begins. Report paired switches as a fraction of eligible decisions. A continuous heading margin is the cosine toward the requested object minus the cosine toward the alternative, a unitless quantity. Recent motion can likewise be measured against the current hand-to-slot bearing, retaining its sign so travel away from the slot remains distinguishable. [OBS:prev/synthesis.md] [INFER]

| Hypothesis and prior | Distinguishing measurement and prediction | What would count against it and why it matters |
|---|---|---|
| **C-0013 (recent motion substitutes for the name).** Medium prior. The absence of recoveries is consistent with persistence, but the hand also approached the slot. [OBS:E-0004] [INFER] | At the same current pose, compare physically realized opposing recent histories. Commands should follow their respective incoming directions under both names, including on a pass moving away from the usual slot. [INFER] | Reliable name-directed reversals under both histories, with a tight bound on the history effect, would exclude material substitution at that decision. A positive result would identify motion history as a target-selection cue. [INFER] |
| **C-0015 (usual-slot proximity attracts the reach).** Medium to medium-high prior across the proposals. Slot-consistent supervision makes it plausible, but pooled recoveries cannot distinguish geometry from motion. [OBS:E-0004] [INFER] | Match phase, incoming direction, and distance to the named object. Slotward commands should increase closer to the usual slot and weaken as the two object bearings separate at comparable slot distance. The near-slot, moving-away comparison separates the predictions of proximity and motion. [INFER] | Precise nulls for both geometric contrasts would count against the mechanism over the sampled workspace. A positive result would locate where the familiar position starts to dominate. [INFER] |
| **C-0016 (requested target remains represented but weakly influences action).** Medium to medium-high prior across the proposals. E-0014 (auxiliary target-position supervision) produced a name-dependent readout in a separately trained head, with a reported switch increment of +2 percentage points, interval −3 to +8. [OBS:knowledge/graveyard.jsonl] | On held-out moving scenes, decode the requested **location** from a frozen prompt-conditioned layer with both names in both slot assignments. It should beat text-only and geometry-only controls on the very states where changing the name barely redirects action. [INFER] | Strong command reversal through failed approaches challenges weak action influence. Loss of location information challenges retention at the tested layer only if the decoder works at reset and passes moving-state sensitivity controls. A positive dissociation would locate a gap between available target information and executable commands. [INFER] |
| **C-0017 (training-seed variation inflates the mixture effect).** Medium prior for inflation of the magnitude. E-0010 used one fit, although related reset steering appeared across multiple fits. [OBS:knowledge/claims.jsonl] [INFER] | Evaluate independently trained mixture and slot-consistent heads on identical pinned cells and rollout-noise draws. Seed inflation predicts shrinkage of both the mixture’s reset advantage and the within-cell association between a named start and a named first lift. [INFER] | Reproducing both quantities with narrow between-fit intervals would exclude material inflation. Confirmation would change the uncertainty assigned to deployment gains. Additional noise draws from one checkpoint measure a different source of variation. [INFER] |

**Spatial deployment discrimination.** C-0028 (whether board–simulation disagreements recur) concerns frozen BCall on a different benchmark. E-0001 (Spatial board calibration) gave a family-weighted board-minus-simulation difference of −1.0 percentage point, interval −5.7 to +3.8, with one run per system on each of 210 cells. Thirteen cells succeeded only on the board and 15 only in simulation. Both proposals retain three explanations, each provisionally plausible because those single runs provide neither a within-system baseline nor a controlled crossover. [OBS:knowledge/claims.jsonl] [INFER]

| Hypothesis | Independent repeats at native timing | Crossover prediction and falsifier |
|---|---|---|
| **C-0050 (run variation explains Spatial disagreements).** Borderline episodes can change outcome under either system. [SPEC] | Between-system disagreement should equal mean within-system disagreement in expectation. The original winner should have no fresh directional advantage under the equal-probability null. [INFER] | A precisely positive excess challenges variation alone. A tightly bounded small excess would quantify the resolution of single-cell deployment comparisons. [INFER] |
| **C-0051 (execution timing changes Spatial outcomes).** Plan arrival changes which action can execute and when the next observation is taken. [OBS:experiment/code/rt_eval_e22.py] [SPEC] | An excess may recur at native timing, potentially with opposite signs across cells. [INFER] | Replay measured request-and-arrival schedules on one frozen implementation. Consequential divergence should follow the assigned schedule. A recurring gap at common timing with a precisely negligible schedule effect challenges timing as its explanation. [INFER] |
| **C-0052 (deployed inference changes consequential commands).** The implementations may produce different actions on identical inputs. [SPEC] | An excess can persist at common timing. [INFER] | Fix images, history, noise, queue, and schedule. A command difference should precede trajectory divergence, and paired continuations should change outcome when the command source is exchanged. Agreement within a validated tolerance throughout the critical segment challenges this account. A positive result would motivate component-level attribution. [INFER] |

## 2. Divergent

**A — A quantitative test for repeatability.** Within one cell, let \(p_B,p_F\) be the success probabilities on the board and in float simulation. Let \(D_{BF}\) be the probability that two independent episodes, one on each system, disagree. Define \(D_{BB}\) and \(D_{FF}\) using distinct episodes from the same system. Then [INFER]

\[
D_{BF}-\tfrac12(D_{BB}+D_{FF})
=p_B+p_F-2p_Bp_F-p_B(1-p_B)-p_F(1-p_F)
=(p_B-p_F)^2.
\]

Estimate the contrast **within each cell before averaging**. Include both original discordance directions and a prespecified sample of original agreements. Exclude the selecting runs from the estimate, report strata separately, weight by original stratum frequencies, and cluster uncertainty by task. Also report fresh signed differences oriented by the original winner against a null preserving cell identity and selection. A specified discordance direction has probability \(p(1-p)\) under equal probabilities, whereas disagreement in either direction has probability \(2p(1-p)\). [INFER]

At least two fresh episodes per system per sampled cell are needed for the within-system estimate. B suggests three to five repeats on the 28 discordant cells plus concordant controls. Neither count guarantees adequate precision. Verify physical resets, interleave cell order across sequential board runs, and retain schedules and run order. Serial dependence from thermal drift or state carry-over can invalidate the independent-repeat identity. Coordinate overlapping cell keys with E-0025 (Robot-init family-ranking repeats), whose family-ranking endpoint answers a different question. [OBS:STATE.yaml] [INFER]

**A — The running coverage assay has a consequential scoring mismatch.** E-0022 (expert-versus-learner approach coverage) locks the net newly executable pre-close chunk and matching on incoming direction as well as bearing separation. The capture stores up to eight student actions, but the scorer reads only the first. Its matcher uses overlapping bearing ranges within task and layout. The saved `incoming` vector points from reset to the current hand position and can point the wrong way after a turn. The capture ends after one eligible decision per episode. The pre-audit reports missing metrics and no passing known-answer result. These records establish neither a coverage effect nor a failure to lift. [OBS:experiment/prereg.md] [OBS:experiment/code/score_e22.py] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/audit_feedback.md]

**B — Retain C-0014 (weak steering outside expert coverage) as an active competitor.** At matched geometry, phase, and recent direction, the student should switch more often on held-out expert approaches than on learner approaches, and more often on learner states near expert examples than on distant ones. Equally weak switching on qualified expert states or an adequately precise absent gradient would challenge the account. Its prior is medium. Expert-only motor loss is indirect evidence. A positive gradient would motivate testing learner-state supervision, while the privileged expert’s ability to label a learner state establishes only label feasibility. E-0022 already owns these comparisons, with a budget of one graphics processing unit hour (GPU-hour). [OBS:experiment/prereg.md] [INFER]

**B — Separate three explanations that require different controls.** [OBS:reviews/review_of_B.md]

| Explanation | Cheapest discriminating check | Interpretation |
|---|---|---|
| **Queue accounting** | Reconstruct which action indices entered each historical window. Rescore newly executable actions with the eligible episode pool held fixed. [INFER] | If the old metric already excluded queued actions, prefix contamination cannot explain the trend. An eight-action schedule with two steps of delay alone predicts no increasing queued share across complete windows. [INFER] |
| **Episode attrition** | Report eligible counts and reasons for exit at every window. Compare the original trend with the within-episode trend for episodes eligible at all compared windows, keeping the action definition fixed. [INFER] | A smaller decline in the common cohort implicates composition. That cohort describes longer-eligible episodes and can omit early successes. A persistent within-episode decline challenges attrition alone. [INFER] |
| **Generic motor loss** | Compare both prompts on common approaches, measure overshoot and closure timing, and relate them to matched successful grasps and standard placement. [INFER] | Preserved name-directed selection followed by motor error can explain failed lifts. Consistent slotward turns before grasp range despite intact comparable grasps challenge a motor-only account. Motor impairment imposes no necessary prediction about decoder accuracy. [INFER] |

**B — Extend the name swap across windows only where feasible.** E-0020 (moving-state name replay) already covers first and last eligible decisions and exploratory trajectory associations. Inspect one *late* record per layout for both views, correct history, queued prefix, execution pose and index, and original noise. Reproduce the factual command before using its lift outcome. If these checks pass, intermediate windows could locate where sensitivity changes. B’s estimate of 0.3–1 GPU-hour and zero board-hours is conditional on reusable inputs. New capture has an unknown cost for an all-window panel. [OBS:prev/synthesis.md] [OBS:reviews/review_of_B.md] [INFER]

## 3. Conflicts

| Disagreement | Cheapest resolving action and cost |
|---|---|
| **Which measurement has the highest marginal value?** A selects Spatial repeats for direct board evidence. B selects all-window Object replay for broader coverage of the grounding hypotheses. [OBS:candidates/A.md] [OBS:candidates/B.md] | Inspect one late record per layout and the previous board episode runtimes. This inventory needs zero new rollout GPU-hours or board-hours. Verify factual replay, estimate fresh board time, and identify which windows would add information beyond E-0020. The experiments answer independent questions. [INFER] |
| **How much can trajectory regression discriminate?** B expects joint associations to distinguish several mechanisms. A requires independent variation of motion and geometry. [OBS:candidates/A.md] [OBS:candidates/B.md] | Tabulate overlap in recent direction, slot distance, bearing separation, phase, and expert distance before inspecting prompt outcomes. Existing-record inspection costs zero rollout hours. If opposing histories at matched geometry are missing, a controlled simulation is needed. Its cost is unknown. [INFER] |
| **Does the frozen student retain the requested target during approach?** B gives auxiliary readout evidence more weight. A emphasizes the change of checkpoint. [OBS:candidates/A.md] [OBS:candidates/B.md] | Qualify a location decoder on held-out moving states of the frozen student and score its paired commands on the same states. This requires no new rollouts if suitable activations and inputs exist. Decoder fitting and any recapture have unmeasured cost. [INFER] |
| **How specifically can a recurring deployment gap be attributed?** B proposes 8-bit inference as a possible source, particularly on visually difficult inputs. A tests the full implementation first. [OBS:candidates/A.md] [OBS:candidates/B.md] | After establishing recurrence, swap measured schedules within one implementation, then swap implementation at fixed timing and input. A precision-only comparison is informative if the implementation effect survives. Paired continuations require new inference and potentially board time. No crossover runtime is available. [INFER] |

## 4. Dropped

- **One continuous steering-decay curve and a causal reading of headings.** The cross-review found a fatal attribution error: the 32% first-window value, the 82% first-window value, and the three-seed reset-plan result belong to different comparisons. Neither a single-prompt heading nor a changing denominator demonstrates declining instruction influence. [OBS:reviews/review_of_B.md] [OBS:knowledge/claims.jsonl]
- **A decisive all-window regression at a guaranteed replay cost.** The review found both causal identification and availability of late records unsupported. A factual name swap identifies a prompt effect at that state. Correlated predictors across states need matched variation or intervention. The proposed replay remains a conditional diagnostic. [OBS:reviews/review_of_B.md]
- **Queue contamination as an established new mechanism, and variance, attrition, and motor loss as one claim.** The review found no basis for a growing queued fraction, and the three alternative explanations have different falsifiers. Keep the index and eligibility checks. Keep training-seed variation under its existing claim. [OBS:reviews/review_of_B.md]
- **Necessary flat, nonzero prompt effects and absent identity decoding.** Weak action influence can vary across states or reach zero. A motor-impaired policy can still represent the requested location. The earlier auxiliary loss supplies precedent on a different model. Its graveyard revival condition has not been met. [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]
- **Unverified audit and hardware attributions.** The supplied ledger records supported calibration and mixed-supervision claims, but the underlying audit files for those historical runs are absent here. Neither longer board latency nor low-contrast quantization failure has been demonstrated on the discordant Spatial cells. No review identified a fabricated citation. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 5. Ranked shortlist

1. **Run variation versus a stable deployment effect.** Fresh within- and between-system disagreement is the highest-value *new board measurement*. It detects opposing cell effects hidden by the mean and determines whether a timing or inference crossover is worth running. It answers the Spatial question alone. [INFER]
2. **Recent motion versus usual-slot proximity.** Keep both hypotheses in one opposing-history experiment. A near-slot hand moving away from the slot gives competing directional predictions. First check factual replay and overlap at zero new rollout cost. [INFER]
3. **Represented location versus weak action influence.** A qualified location decoder paired with commands tests a question that history reversal cannot settle. It can proceed as an independent diagnostic on the frozen checkpoint. [INFER]
4. **Training-seed inflation.** Independent mixture and control fits are the only proposed test of between-fit shrinkage of both the reset advantage and its lift association. Price the fits separately from inference replay. [INFER]
5. **Coverage, accounting, and motor execution.** Correctly scoring the existing coverage experiment and checking historical indices and exits avoid duplicate rollouts. If a qualified name switch survives near grasp, examine the subsequent grasp error. [INFER]

## 6. Knowledge updates

The three new Spatial claims are hypotheses. No new experiment result entered the main-thread inbox. The Object mechanisms already have ledger entries. [OBS:STATE.yaml] [OBS:knowledge/claims.jsonl]

```claims-jsonl
{"op":"add","id":"C-0050","kind":"hypothesis","title":"Run variation explains Spatial disagreements","statement":"On pinned LIBERO-Plus Spatial cells, independent run variation can explain the original board and float outcome disagreements for frozen BCall with equal per-cell success probabilities across systems.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["The expected fresh between-system disagreement minus average within-system disagreement is zero within each cell.","Fresh board-minus-float success differences oriented by the original winning system have expectation zero under the cell-preserving selection null."],"falsified_by":"A task-clustered lower confidence bound above zero for the stratified fresh excess disagreement rejects pure run variation under verified independent stationary repeats.","source":"both"}
{"op":"add","id":"C-0051","kind":"hypothesis","title":"Execution timing changes Spatial outcomes","statement":"On some LIBERO-Plus Spatial cells with recurring board and float differences, the request-and-arrival schedule changes which action executes and thereby changes frozen BCall's success probability.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["On affected cells, assigning the original winning system's schedule to a fixed inference implementation yields a positive oriented success difference and moves the first consequential divergence with the schedule."],"falsified_by":"A recurring gap at common timing together with an upper confidence bound below the prospectively specified material schedule effect excludes timing as an explanation of that size on the tested cells.","source":"both"}
{"op":"add","id":"C-0052","kind":"hypothesis","title":"Deployed inference changes consequential commands","statement":"On some LIBERO-Plus Spatial cells with recurring board and float differences, the deployed inference implementation changes a command on identical inputs sufficiently to change a later behavioral outcome at fixed timing.","status":"hypothesized","evidence":[],"parents":["C-0028"],"predictions":["A command difference exceeding a prospectively validated action tolerance precedes trajectory divergence, and the oriented success difference between command sources is positive in paired continuations at common timing."],"falsified_by":"Agreement within the validated action tolerance throughout the critical segment, or full reproduction of the recurring gap by schedule exchange with a precisely negligible implementation contrast, excludes a consequential implementation difference for the tested segment.","source":"both"}
```

```threads
threads:
  - problem: C-0002
    key_hypothesis: C-0003
    key_solution: C-0021
    why: "The supported reset-frame dependence on training examples and decision-frame weighting supplies a matched behavioral baseline for the proposed slot-position penalty."
  - problem: C-0024
    key_hypothesis: C-0014
    key_solution: C-0023
    why: "The running comparison of student steering on expert and learner approaches tests the coverage premise behind relabeling learner states, provided the scored horizon and history matching meet the design."
  - problem: C-0027
    key_hypothesis: C-0037
    key_solution: null
    why: "Comparing issued commands with realized opening motion from paired starts can distinguish an early command error from a posture constraint."
  - problem: C-0029
    key_hypothesis: C-0031
    key_solution: null
    why: "Independent readers with and without the matching scene can determine whether visual information resolves an ambiguous command."
```

~~~brief
**What changed.** We now have a way to measure whether individual Raspberry Pi and simulation disagreements recur, even when their average success rates are close.

**Question.** Do the same scenes reliably favor one system? Separately, when a reach returns to an object's usual slot, did the policy follow its recent motion or the nearby slot?

**Result.** Repeat the same scenes independently on both systems and compare disagreement across systems with disagreement within each. For grounding, compare two reaches arriving at the same pose from opposite directions, including a hand close to the usual slot but moving away. Change the object name under each history.

**Why we think so.** The calibration recorded 13 board-only successes and 15 simulation-only successes in 210 scenes tested once per system. The repeat comparison follows from probability theory. The motion and proximity mechanisms are reasoning only. An earlier single-seed simulation reported 82 named starts in 100 crossed trials, of which only 32 first lifted the named object.

**What would prove it wrong.** A precisely positive excess between systems would rule out run variation alone. Reliable name-directed reversals under opposing histories would weaken motion substitution.

**Disagreements.** One model prioritizes fresh board evidence. The other prioritizes replaying later approach decisions, whose saved inputs have yet to be verified.

**Next.** Check historical episode runtimes and one late record per layout at zero new rollout cost. Use those checks to size sequential board repeats and the matched-history simulation.
~~~

~~~research-md
# Grounding and robustness of a distilled Raspberry Pi robot policy

## Problem

BCall uses a 9.5-million-parameter 8-bit vision encoder on the Hailo-8L and a 12-million-parameter action head on a Raspberry Pi 5. The project aims to improve board-measured behavior on harder tasks and compare it with its π0.5 teacher and other policies at deployment timing. When an Object instruction names an object outside its usual slot, the deployed policy correctly switches its first lift in only 1 of 20 paired board trials. Two other weaknesses concern paraphrased commands and perturbed starting poses.

## What is established

The ledger records the following as experiment-backed supported or refuted claims. The underlying historical audit files were unavailable for independent inspection this iteration.

- C-0001 (board calibration), from E-0001 (fresh Spatial evaluation), reports 81.9% family-weighted board success, interval 76.7–86.7%, over 210 cells tested once per system. Board minus float simulation was −1.0 percentage point, interval −5.7 to +3.8. The 79.76% floor remains inconclusive.
- C-0003 (reset-frame name steering), from E-0002 (paired versus decorrelated names) and E-0003 (decision-frame weighting), supports giving early decisions enough supervision on examples where the usual slot rule fails. C-0004 (additional benefit from within-scene name pairs) was refuted for a gain of at least 10 percentage points at the plain dose. C-0009 (name-blind reset plans), from E-0008 (one-name-per-scene heads), found nearly identical plans under both names in the tested heads.
- C-0005 (early steering with poor lift conversion), from E-0004 (mixed supervision), reports 32% name-directed first windows versus 10–14% for controls, 50/50 standard placements, and zero named recoveries among 162 slotward starts pooled across arms. C-0007 (motor retention under expert-only fine-tuning) was refuted in E-0007 (expert-only Object training), with 16–32% standard placement versus 100% for frozen BCall.

## Current hypotheses

C-0024 (reset plans can pass while lifts fail) comes from E-0010 (unaudited corrected-history simulation). One fitted mixture began toward the name on 82/100 crossed trials. Only 32 of those 82 first lifted it. Later windows had changing denominators. E-0020 (moving-state name replay) tests whether changing the name changes the executable command. E-0021 (matched crossed-object baselines) compares named lifts and placements for π0.5 and the 216-million-parameter TurboVLA.

C-0013 (recent motion substitutes for the name) and C-0015 (usual-slot proximity attracts the reach) are hypotheses with a shared test: query both names after physically opposing approaches to the same pose. C-0016 (represented location weakly influences action) requires a scene-grounded decoder and command readout on identical moving states. C-0017 (training-seed inflation) requires independent training fits. Check action indices, episode exits, and grasp errors separately. C-0014 (weak steering outside expert coverage) is under test in E-0022 (expert and learner approach comparison). Its scorer uses one action and omits incoming-direction matching. Coverage remains unresolved. Heading and motor factorization, a slot-position penalty, and learner-state relabeling remain proposed solutions.

C-0028 (per-cell deployment repeatability) concerns 28 disagreements in 210 Spatial cells. Run variation, timing, and consequential numerical differences are hypotheses. Independent repeats test for a stable gap. Exchanging schedules and inference implementations on recurrent cells would locate its source.

C-0029 (paraphrase identifiability) has six hypothesized explanations: scene-dependent reference, weak similarity ranking, unfamiliar equivalent descriptions, reversed relational roles, missing distinctions, and record mismatch. Independent readers with and without images and a reconstruction of scored records address different explanations. An unaudited board comparison reported 30/30 successes with canonical instructions versus 24/30 with raw text. The best tested off-board selector reached 79% against a 95% eligibility bar.

C-0027 (weak perturbed starting poses) has eight hypotheses: opening-command error, limited clearance, missing training coverage, shared task difficulty, timeouts, ranking variance, teacher behavior, and capacity or precision limits. Paired starts, commanded versus realized motion, repeats, and teacher comparisons test different predictions. A reported Spatial baseline gave BCall +2.9 percentage points over behavior-cloning-adapted TurboVLA, interval −2.9 to +8.6, on 210 cells.

## Tried and dropped

Expert-only tuning impaired grasping. Adaptive or one-step solving, deadline-conditioned depth, and delay-compensated labels failed their speed or behavior tests. Camera-frame and numerical-sensitivity methods failed simulation checks. Feature exchange, coarse identity, destination, and tangent probes lacked resolving power. Destination feed-forward lacked predictive accuracy. The style-matched expert missed named objects. Auxiliary target-position supervision changed decoding without improving behavior. The principal investigator closed hybrid execution.

## Open questions and next step

We do not know whether Spatial disagreements recur. Price fresh sequential board repeats from recorded runtimes. Check late Object replay and opposing-history availability in parallel. The post-pickup success cost of a two-step moving-belt delay also remains unexplained.
~~~

## Independent vote

S1 can design fresh Spatial repeats and one shared motion-versus-proximity experiment while the current diagnostics run. Keeping the two Object hypotheses together preserves the decisive near-slot, moving-away comparison. The location decoder and training-seed refits each need a different experiment and can proceed independently. The cost below covers design only. [OBS:STATE.yaml] [INFER]

```vote
next: S1
focus: [C-0028, C-0050, C-0051, C-0052, C-0013, C-0015]
reason: "Design fresh board and simulation repeats to test whether scene-specific differences persist, and a shared opposing-history comparison to distinguish recent-motion steering from attraction to the usual slot."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0016, C-0017]
priority: normal
escalate: true
escalate_reason: "E-0022 (expert-versus-learner approach coverage) currently scores one action and omits recent-direction matching. Please flag these differences for the execution audit before interpreting a coverage result."
```