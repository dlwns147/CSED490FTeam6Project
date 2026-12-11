The board policy switched its first lift to match a changed object name in only 1 of 20 paired trials. The most informative next measurement is whether the policy can still locate the named object on the *same moving states* where changing the name barely changes its command. [OBS:knowledge/claims.jsonl] [INFER]

I propose one frozen-policy diagnostic and two independent simulation tests. The diagnostic can distinguish a readable target from a usable command. The solution tests require a change in closed-loop behavior, with ordinary placement preserved. All three claims remain hypothesized. [INFER]

## Analysis

### 1. C-0016 — The requested object remains represented during approach

A decoder that repeats the prompt can identify the requested *name* without locating anything. Conversely, a command can miss one object while still responding strongly to the name change. The experiment therefore asks two questions on each identical state: can a frozen-layer readout locate the object under **both** names and layouts, and how far does the executable command move along the axis that distinguishes those objects when the name changes? Measuring the two outcomes jointly prevents separate groups of episodes from producing an apparent dissociation. [INFER]

E-0020 (moving-state prompt replay) already tests the command side. Its qualified replay records can supply the factual command, action index and starting pose. The new measurement is the paired internal readout, including a comparison between reset and approach. This does not repeat the retired coarse visual identity probe or train the policy with an auxiliary position loss. [OBS:STATE.yaml] [OBS:knowledge/graveyard.jsonl] [INFER]

### 2. C-0019 — Expert heading with the frozen policy’s motor profile

E-0010 (corrected-history mixed training) reported strong reset steering and weaker closed-loop performance in one unaudited fit. That motivates a test but supplies neither a reliable effect size nor evidence that long reaches caused the failures. The discriminating control gives both students exactly the same speed and nonplanar targets, then changes which object supplies the heading. Testing trained students also answers whether the proposed supervision transfers to a policy that runs alone. [OBS:knowledge/claims.jsonl] [INFER]

### 3. C-0021 — Penalizing motion toward the usual slot

C-0003 (reset steering under decorrelated, decision-weighted supervision) supplies a supported baseline. A penalty on a hidden position decoder would revisit a failed approach. A penalty on the **issued planar command** instead makes a distinct prediction: the robot should switch its first lift more often under paired names, including when the named object occupies the usual slot. Merely learning to avoid that slot should fail the paired test. [OBS:knowledge/claims.jsonl] [OBS:knowledge/graveyard.jsonl] [INFER]

## Open questions

The bundle does not establish whether the replay archive contains intermediate activations, whether the two candidate bearings are distinguishable at execution time, or how many independent reset groups survive these checks. The cheapest checks are a manifest inspection and a factual replay of one complete prompt pair. For the training tickets, the corresponding checks are a same-state donor query, a post-clipping target comparison, and a timed training batch before fitting any head. [INFER]

## Ranked shortlist and knowledge updates

1. **Frozen readout and command replay.** This can localize a failure within one deployed-policy candidate without retraining it. [INFER]
2. **Heading and motor supervision.** This directly tests a named-lift improvement against a speed-matched student. [INFER]
3. **Slot-position penalty.** This tests a cheaper change to the training objective, but even a positive result identifies only the benefit of the specified penalty. [INFER]

The following thresholds, sample sizes and budgets are prospective design choices. No new measurements or ledger status changes are claimed.

### 1. Frozen readout and command replay

```concept
flowchart LR
  S[Same moving scene and history] --> H[Frozen conditioned action head]
  N["Object name (changed)"] --> H
  H --> Z[Final conditioned hidden state]
  Z --> R[Decode named position]
  H --> Q[Replay executable command]
  R --> J[Score both on each state]
  Q --> J
```

~~~prereg
# Preregistration — Can the head locate a target it fails to steer toward?

**In plain words.** Ask the same frozen policy for each candidate object while keeping the moving scene fixed. A readout that locates both objects when requested, alongside a small change in executable motion, would support a gap between target representation and action at the tested decision.

- Type: discriminative
- Target claims: C-0016
- Depends on: E-0020 (moving-state prompt replay supplies the qualified replay panel and execution alignment).
- Question: On failed crossed-object approaches, is the named position still readable at the first moving replan where the executable command responds weakly to the name?

## Machine-readable predictions

```predictions
- claim: C-0016
  metric: joint_readable_weak_fraction
  group: failed_crossed_approach
  direction: above
  threshold: 0.50
  why: "A majority of eligible failed approaches should retain a grounded two-name readout from reset while showing weak command response on those same moving states."
```

## Hypotheses under test & predictions

| Explanation | Expected signature |
|---|---|
| C-0016, retained target with weak action influence | The same scene passes the grounded readout at reset and approach, but its approach command changes little with the name. |
| The tested layer loses readable target information | A qualified readout succeeds at reset and loses the named position during approach. |
| A later execution or grasp failure dominates | The readout succeeds and changing the name strongly redirects the executable reach, even on trajectories whose factual first lift fails. |
| The probe exploits a lexical or layout shortcut | A shortcut control matches it, or its success disappears in one layout. The representation result is uninterpretable. |

## Design

- **Manipulation.** Query both true candidate names on each saved reset and first eligible post-reset pre-close replan. Replay the factual prompt before querying its counterpart. Hold both camera histories, proprioception, queue, solver steps, flow noise and execution timing fixed.
- **Panel.** Use the corrected-history mixed-policy checkpoint recorded in the dependency. Use every eligible crossed episode in its locked panel. A failed episode includes a wrong first lift or no lift. Keep successful episodes as a secondary stratum. List every original episode, including those ending before a replan. The inferential population is the eligible failed approaches of this checkpoint.
- **Readout.** Before scoring, identify the last prompt-conditioned hidden tensor entering the final action projection. Use its flattened executable-token slice at the last solver evaluation. Freeze this choice and the policy. Fit standardized ridge regression to predict the named object's gripper-relative planar coordinates, using simulator coordinates only as labels. Use ridge strength 1 with mean squared loss after standardization. Train on both phases and layouts, weighting each equally. Use grouped five-fold cross-fitting by physical reset within task, keeping both layouts, prompts, phases and episode descendants of each reset together. No fold may contribute to its own preprocessing or fit.
- **Grounded pass.** For *each* prompt, the prediction must fall within one quarter of the inter-object distance of the correct object. Both prompts must pass. Evaluate each layout separately. Use a matched prompt-only readout, scene-only readout and additive scene-plus-prompt readout with identical splits, ridge strength and tuning allowance. The additive baseline can exploit task-specific name and slot priors. A within-task shuffle of scene assignments with names preserved checks layout leakage.
- **Command response.** From the pose where the new chunk first acts, let \(u_A,u_B\) be unit bearings to the two objects and \(v_A,v_B\) the post-clipping planar displacements summed over the first available executable prefix, capped at eight actions and identical in length for both queries. Let \(D\) be the median nonzero prefix path length of the unstyled named expert on the training folds at the same phase and prefix length. Define \(r=(v_A-v_B)\cdot(u_A-u_B)/(D\|u_A-u_B\|^2)\). A reference traveling distance \(D\) toward each named object gives 1. Weak response requires \(|r|<0.20\). Strong directed response requires \(r>0.50\) and each command to project more positively toward its own object. Report reversed responses separately.
- **Eligibility and seeds.** Require distinct object identities, finite positions, bearing separation of at least 30 degrees, a positive reference scale and at least one action from the new decision. Retain stationary student commands. Use three common flow-noise seeds, 101, 202 and 303, with the factual logged noise used separately for replay qualification. Classify a scene by majority across noise draws. These are inference repeats of one fitted policy.
- **Known answers.** A synthetic hidden tensor containing the requested coordinates must pass both prompts. A tensor containing only a name on balanced swapped layouts must fail the two-layout qualification. Identical commands must yield \(r=0\), expert-length bearing commands \(r=1\), and exchanging those commands \(r=-1\). Reproduce every included factual executable prefix within \(10^{-5}\) in normalized action units. A mismatch triggers repair and replay of the full panel before analysis.

## Metrics

- **Primary.** Fraction of eligible failed episodes that pass the two-name readout at both reset and approach and have weak approach command response. Weight tasks equally. Bootstrap whole tasks 20,000 times with seed 2501, retaining all linked records. Use two-sided 95% intervals. Report counts, individual task contributions, both layouts and leave-one-task-out estimates.
- **Qualification.** Require at least three distinct held-out reset groups per layout in each contributing task and eight contributing tasks. In each layout the lower bound on reset grounded-pass rate must exceed 0.75 and the lower bound on improvement over the best shortcut control must exceed 0.10. For a positive conclusion the moving readout must also beat the best moving shortcut by that margin in each layout. For a loss-of-readability interpretation, validate the moving pipeline with the planted-coordinate control in each layout.
- **Secondary.** Report approach and reset readout errors, command response, prefix lengths, signed per-prompt margins, weak/strong/reversed fractions, and exclusions by task, layout and factual trajectory outcome. Report first-action and full-prefix results separately. Report the same joint measure among successes. Conditioning on failure describes the failed panel and cannot establish that the dissociation caused a failed lift.

## Decision rule

| Outcome | Interpretation and proposed claim status | Next stage |
|---|---|---|
| All qualifications pass and the primary lower bound exceeds 0.50. | Propose support for C-0016 on this checkpoint and decision horizon. | A, then P for a causal action-path intervention. |
| The strong directed-response fraction has a lower bound above 0.50 on failed approaches. | Propose refutation of majority weak influence on this panel. | A, then P for later control or grasp failure. |
| Reset qualifies, moving positive controls pass, and the upper bound on moving grounded passes is below 0.50. | Refute retention under the specified readout at this layer only. Other encodings remain possible. | A, then P. |
| The primary upper bound is below 0.50 with qualified measurements but mixed mechanisms. | Reject the operational majority prediction and retain the broader claim as hypothesized. | A. |
| Replay, coverage, controls or precision fail. | Retain hypothesized status and identify the failed qualification. | A. |

## Budget

- Max GPU-hours: 2.
- Max wall-clock: 5 hours, with zero board-hours. Reuse the dependency's states. Stop inconclusive if the archive or budget cannot support the qualified panel.

## Pseudocode

```
verify checkpoint, episode identities, replay alignment and executable indices
assign physical resets to folds before creating either prompt query
for each fold:
    fit frozen-feature readout and shortcut controls on training groups
    derive expert reference lengths from training groups
    replay factual records and query both names on held-out states
    score both positions and both executable displacements on the same records
join reset and approach records to factual first-lift outcome
publish eligibility flow, task-level metrics, paired intervals and control results
```
~~~

### 2. Heading and motor supervision

```concept
flowchart LR
  S[Same training state] --> D[Decorrelated expert]
  S --> B[Frozen BCall]
  D --> H["Named or slot heading (changed)"]
  B --> M[Step speeds and other motor targets]
  H --> T[Train one student per arm]
  M --> T
  T --> L[Paired first lifts and placement]
```

~~~prereg
# Preregistration — Does named heading improve first lifts at matched speed?

**In plain words.** Train two students on identical reaches. Give both the frozen policy's speed, height, rotation and gripper targets, but give only one the heading for the requested object. Test whether it first lifts that object more often while retaining ordinary placement.

- Type: poc
- Target claims: C-0019
- Depends on: none.
- Question: Does named heading across the full pre-close phase improve unconditional named first lifts by at least 10 percentage points on swapped-layout requests for object A?

## Machine-readable predictions

```predictions
- claim: C-0019
  metric: swapped_A_named_first_lift_difference
  group: named_minus_speed_matched
  direction: above
  threshold: 0.10
  why: "The trained named-heading student should improve first lifts over a direction-preserving student with identical per-step speed targets."
- claim: C-0019
  metric: nominal_placement_difference
  group: named_minus_frozen
  direction: above
  threshold: -0.05
  why: "Ordinary placement should remain within five percentage points of frozen BCall."
- claim: C-0019
  metric: excess_displacement_fraction_removed
  group: named_heading
  direction: above
  threshold: 0.50
  why: "The student should remove at least half the original mixture's excess first-window commanded displacement."
```

## Hypotheses under test & predictions

| Explanation | Expected signature |
|---|---|
| C-0019, selecting the named heading improves the reach | Named lifts improve over the speed-matched student, the reset plan follows both prompts, and nominal placement is retained. |
| Restoring motor scale explains the improvement | The two speed-matched students improve similarly despite distinct donor headings. |
| The donor or imitation step fails | Same-state donor headings do not switch, or trained commands fail to reproduce distinct, qualified targets. |

## Design

- **Manipulation and strongest baseline.** On every sampled pre-close state, query the same frozen, unstyled decorrelated expert twice, once for the requested object and once for the occupant of the trained slot. The treatment preserves the direction of each named-donor planar increment. The speed-matched control preserves the direction of each slot-donor increment. Keep the student's input prompt factual in both arms. Nominal examples where the two donors name the same object are an internal identity control.
- **Construction.** For each open-gripper step set the common speed to the norm of frozen BCall's post-clipping planar increment on that state. Scale the two unit donor directions to this speed. If actuator limits bind, use the largest common feasible speed no greater than the target on both rays. For either undefined donor direction use BCall direction in both arms, or zero if BCall is stationary. Copy all other action coordinates from the same BCall query. Apply the identical existing training targets after the first close in a chunk. Check equality after the actual normalization, clipping and inverse transformation to physical units.
- **Controls and data.** Start both students from the same BCall Object weights. Use the episode-correct mixed recipe with 25% decorrelated expert draws and identical ordered states, source-by-phase weights, solver noise, updates and optimizer settings. Replace pre-close targets across both sources. Preserve original post-close supervision. Lock the executed recipe and hash its realized sampling manifest before fitting. Use frozen BCall and the original corrected-history mixed checkpoint as evaluation references.
- **Seeds and panel.** Fit three paired student seeds, 101, 202 and 303. Use ten Object tasks, both layouts and both prompts on the same ten fresh reset IDs per task, selected in ascending order from IDs disjoint from all training and prior evaluation panels. Pin one episode per reset invocation. This gives 100 swapped-layout object-A episodes per fit and 100 ordinary object-A placement episodes per fit. Count missing lifts, wrong lifts and early termination as failures.
- **Known answers and donor qualification.** Orthogonal donor headings at a common nonzero speed must yield orthogonal targets of identical speed. Equal headings must give identical target vectors. Require per-step speed differences below \(10^{-5}\) in normalized units on all paired targets. On held-out, nonstationary, bearing-separated pre-close states, require the named donor's two-prompt net heading to prefer the respective object on more than half of pairs, with a task-clustered lower bound above 0.50 in each layout. Report phase coverage, fallbacks and clipping; failure of donor qualification makes a mechanism verdict inconclusive.

## Metrics

- **Primary.** Paired percentage-point difference in unconditional swapped-layout object-A named first lifts. For this and retention, bootstrap tasks 20,000 times, retaining all arms, resets and fits per task, seed 2502. Use two-sided 95% intervals conditional on the three fits. Also report each fit and ten leave-one-task-out estimates; require a positive lift difference in each fit for advancement.
- **Separate gates.** The nominal-placement lower bound against frozen BCall must exceed −0.05. On reset, the paired fraction whose first eight commands prefer the correct object under both names must reach 0.75 in each layout, with lower bounds above 0.50. Measure first-eight displacement as cumulative post-clipping planar path length in millimeters on common reset states. With \(M,F,T\) the original mixture, frozen BCall and treatment means, report \((M-T)/(M-F)\). Require a positive lower bound for \(M-F\) before interpreting the ratio and a ratio of at least 0.50.
- **Secondary.** Report pairwise correct first-lift switches in each layout, named placements, motor-target imitation error, realized command speeds and first-lift categories. Ten task clusters can leave a 10-point difference unresolved; neither episode counts nor repeated fits increase the task count.

## Decision rule

| Outcome | Interpretation and proposed claim status | Next stage |
|---|---|---|
| Lift gain is at least 0.10 with lower bound above zero, both retention and reset gates pass, and displacement qualifies. | Propose support for the trained simulation recipe. | A, then seek independent board confirmation when available. |
| Speed and donor checks pass, nominal retention passes, and the lift-gain upper bound is below 0.10. | Propose refutation of the material lift gain for this construction. | A, then P. |
| Nominal-placement upper bound is at or below −0.05, or a precise reset or displacement result excludes its gate. | The corresponding part of the combined recipe fails even if crossed lifts improve. Propose refutation of that scoped prediction. | A. |
| A check fails or intervals span a required boundary without meeting advancement criteria. | Retain hypothesized status and identify whether donor quality, imitation, retention or precision remained unresolved. | A. |

## Budget

- Max GPU-hours: 12 total for both arms, references and evaluation.
- Max wall-clock: 16 hours, zero board-hours. Time one paired update block and one evaluation cell before committing to the full design. If projected cost exceeds the cap, stop before fitting and return the measured cost.

## Pseudocode

```
freeze training and evaluation manifests and validate the two donor queries
construct both targets on every shared pre-close state
audit post-clipping speeds, nonplanar equality and close masks
fit both students for each paired seed
roll out both students and frozen references on pinned fresh cells
score unconditional lifts, ordinary placement, reset switches and displacement
compute paired task intervals and publish seed-level outcomes
```
~~~

### 3. Slot-position penalty

```concept
flowchart LR
  S[Same weighted training frames] --> H[Student command]
  H --> L[Existing action loss]
  H --> P["Slot-directed motion penalty (changed)"]
  L --> T[Fit paired students]
  P --> T
  T --> B[Two-name first-lift switches]
```

~~~prereg
# Preregistration — Does a slot-directed command penalty improve switching?

**In plain words.** During training, penalize the part of the predicted reach that favors the usual slot when another object was requested. Test the result by asking for both objects in the same scene. A student that simply avoids the usual slot will fail one request.

- Type: poc
- Target claims: C-0021
- Depends on: none.
- Question: At fixed decision-frame weighting, does one specified penalty improve paired first-lift switching while retaining nominal placement?

## Machine-readable predictions

```predictions
- claim: C-0021
  metric: paired_first_lift_switch_difference
  group: penalty_minus_zero
  direction: above
  threshold: 0.10
  why: "The specified dose should improve correct two-prompt first-lift switching by a materially useful ten percentage points."
- claim: C-0021
  metric: nominal_placement_difference
  group: penalty_minus_frozen
  direction: above
  threshold: -0.05
  why: "The penalized student should retain ordinary placement within five percentage points of frozen BCall."
```

## Hypotheses under test & predictions

| Explanation | Expected signature |
|---|---|
| C-0021, the position penalty adds useful steering | Correct paired first-lift switches increase over decision weighting alone, including correct lifts when the usual slot is requested. |
| Decision weighting already supplies the gain | The treatment and zero-penalty control achieve comparable switching. |
| Avoidance or suppressed movement explains a lower penalty | Slotward commands decline, but ordinary lifts, overall movement or nominal placement also decline and paired switches fail to improve. |

## Design

- **Manipulation.** On decorrelated expert frames before closure where the named object is outside the trained slot, form unit planar bearings \(u_s,u_n\) toward the slot occupant and named object. For a differentiably decoded first-eight-action planar sum \(v\), add \(P=\max(0,v\cdot(u_s-u_n)/d)\), where \(d\) is the frozen median nonzero expert eight-step planar path length on training frames. Use the mean over the original weighted batch, with zero penalty on ineligible frames. Exclude bearings separated by less than 30 degrees and log their frequency. Use the same action normalization, solver and clipping as evaluation. A stopped command receives zero penalty, so log path length and no-lift rate.
- **Dose and strongest baseline.** Compare the same corrected-history, decision-weighted, 25% decorrelated mixed recipe with coefficient zero versus a single positive coefficient. On the first 32 prespecified training batches, set the coefficient once to give a penalty-gradient norm equal to 10% of the ordinary action-loss gradient norm on the final action projection, using the ratio of mean norms at initialization. Apply the same calibration procedure separately within each paired seed. A zero or nonfinite denominator fails qualification. Run identical forward passes, calibration and update counts in the zero arm, with the penalty coefficient set to zero for its updates. No validation sweep.
- **Controls and data.** Match initialization, draws, frame weights, flow samples, compute allocation and post-close loss. Give both arms the same simulator position labels for computing diagnostics. Only the treatment gradient differs. Compare ordinary placement against frozen BCall as a separate retention reference.
- **Seeds and panel.** Use paired training seeds 101, 202 and 303. For ten Object tasks, run both prompts and both layouts on ten fresh, training-disjoint reset IDs per task, pinned in single-episode invocations. Select IDs in ascending order after excluding prior evaluation panels. This yields 200 physical scene pairs per fit. Keep the two prompts of each pair together. A pair succeeds only if each requested object is the certified first lift in its own rollout.
- **Known answers.** A synthetic slotward displacement on a crossed frame must incur positive penalty; named-directed and zero displacements must yield zero. Verify against a finite difference away from the hinge that the treatment gradient reduces the slotward component. Nominal and post-close examples must have zero penalty gradient. Reversing the prompts of a perfect simulated lift scorer must change its paired score from one to zero.

## Metrics

- **Primary.** Difference in unconditional correct paired first-lift switch rate, with equal weights for tasks and layouts. Count no-lift and wrong-lift pairs as failures. Bootstrap tasks 20,000 times with seed 2503, retaining paired arms, layouts, prompts, resets and fits. Use two-sided 95% intervals and show each seed and task.
- **Retention.** Ordinary object-A placement against frozen BCall, with a −0.05 noninferiority margin. Report correct first lifts under each prompt, crossed named placement, approach path length and timing of first closure. Training penalty and decoder accuracy cannot qualify behavioral success.

## Decision rule

| Outcome | Interpretation and proposed claim status | Next stage |
|---|---|---|
| Paired gain is at least 0.10, its lower bound exceeds zero, every fit has positive gain, and nominal retention lower bound exceeds −0.05. | Propose support for the specified dose and training recipe in simulation. | A, then consider a board comparison. |
| The paired-gain upper bound is below 0.10 with all checks passing. | Propose refutation of the specified material gain at this dose. A reduction in training penalty does not rescue it. | A, then P. |
| The ordinary-placement upper bound is at or below −0.05. | Propose refutation of retention for the tested recipe. | A. |
| Controls fail, fits disagree, or intervals leave the decision unresolved. | Retain hypothesized status and report the limiting measurement. | A. |

## Budget

- Max GPU-hours: 12 total.
- Max wall-clock: 16 hours, zero board-hours. Price the differentiable solver pass and paired rollouts first. Stop inconclusive if the complete matched design exceeds the cap.

## Pseudocode

```
lock draws, position labels, action decoder and fresh reset IDs
verify synthetic penalty values, gradients and paired lift scoring
for each paired initialization:
    calibrate the positive dose on the fixed training batches
    fit positive-dose and zero-dose students on identical draws
evaluate each trained student and frozen BCall on the common panel
publish paired switches, ordinary placement, missed lifts and task intervals
```
~~~

~~~brief
**What changed.** We now have a test that can distinguish a policy that still locates the requested object but barely steers toward it from one that loses the target during approach.

**Question.** When the object moves out of its usual slot, where does following the name break down, and can either of two training changes improve actual lifts?

**Result.** The first experiment reads the requested position from the frozen policy and measures the command change on the same moving scene. The second trains students with identical speed targets but different sources of heading. The third penalizes motion toward the usual slot when the request points elsewhere. Both training tests require the robot to retain ordinary placement.

**Why we think so.** The board log reports only one correct first-lift switch in 20 paired trials. A single unaudited simulation fit suggests initial steering can fade during approach. The proposed explanations and remedies are reasoning only.

**What would prove it wrong.** Strong command reversals on failed approaches would challenge weak steering. A sufficiently precise loss of target readability would challenge retention at the tested layer. Either training change can fail through inadequate lift gains or lost ordinary placement.

**Disagreements.** None recorded. Independent review is pending.

**Next.** We do not know yet whether the replay archive supports the internal readout. Check one complete pair first. The diagnostic is capped at two graphics-processor hours and each training test at twelve. No board time is requested.
~~~

The next decision needs matched measurements. Once the design gate admits the tickets, analysis can use their audited results without duplicating the running replay experiment. [INFER]

```vote
next: A
focus: [C-0016, C-0019, C-0021]
reason: "Analyze whether the frozen policy can locate the named object while steering weakly, and whether heading supervision or a slot-position penalty improves actual lifts while preserving ordinary placement."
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