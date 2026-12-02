Both candidates identify a blinded text-only reader panel as the cheapest way to determine whether LIBERO-Plus Spatial paraphrases uniquely specify the intended robot command. [OBS:candidates/A.md] [OBS:candidates/B.md] The synthesis preregisters a human panel and retains a conditional matched-image comparison to distinguish ambiguity resolved by the scene from ambiguity that persists in a clear scene. [INFER] The existing image-panel preregistration names a starting-pose experiment as its source of text judgments, while its queue entry has empty dependency and target lists. [OBS:experiment/prereg.md] [OBS:STATE.yaml] The design is ready for review, and human-reader availability and exact Spatial image availability remain unverified. [INFER]

## Convergent

- C-0029 (whether humans can identify the intended command from text alone) separates human recoverability from selector accuracy. E-0017 (the paired board wording comparison) reported 30 of 30 successes with canonical commands and 24 of 30 with raw paraphrases, with one episode per cell per condition for the same frozen policy. E-0018 (the off-board command-selector comparison) reported 79% exact-command accuracy for bge-base, a sentence-embedding retrieval model, on 360 variants outside the 30-cell board panel, against a 95% board-eligibility threshold. The later 120-item policy-training holdout is a separate denominator. [OBS:context/latest_results.md] [OBS:knowledge/claims.jsonl]
- Both candidates would show blinded readers the paraphrase and the ten canonical commands, record the forced choice separately from the full compatible set, and test the protocol with planted unique and ambiguous examples. The same-item overlay with verified selector predictions can identify errors for which readers can explain why the intended command is uniquely recoverable. A correct forced choice can coexist with a defensible alternative. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
- E-0026 (the locked image-assisted model-reader panel) requires ambiguity labels from E-0024 (a Robot-init starting-pose diagnostic that produces no such labels). E-0026 is queued with empty dependency and target lists, and its experiment report records that it has yet to run. Its locked preregistration uses a `yaml` fence and comparison operators where the supplied template requires a `predictions` fence and `above` or `below`. Both candidates recommend queue review before execution. [OBS:experiment/prereg.md] [OBS:STATE.yaml] [OBS:experiment/poc.md] [OBS:experiment_template/prereg.md] [OBS:candidates/A.md] [OBS:candidates/B.md]

## Divergent

### C-0031 (scene facts resolve ambiguous references)

**A.** Retain a matched-image human follow-up. Start with text-panel items for which three readers retain the benchmark key and the same specific rival. Verify the exact Spatial variant and the visibility of the objects and landmarks before sampling 10–20 clear matches across base tasks. The source log confirms a two-camera dump for an Object study. Exact Spatial matches remain unverified. A provenance screen on up to 20 task-spread records can check early whether the source records link to usable images. Record unmatched and occluded items against the eligible denominator. Fewer than ten clear matches would leave the image comparison inconclusive. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:context/latest_results.md] [INFER]

Use six fresh human readers, three per condition on each item, and balance each reader’s assignments across items. A reader sees any given item once. A scene resolution requires fresh text readers to retain the key and a common rival, image readers to independently select the key alone and name a visible fact that rules out the rival, and a reviewer blinded to the key to verify that fact. Report the paired change in unanimous unique-key rates with a 95% interval resampling base tasks, alongside verified item-level resolutions. The estimated cost is zero graphics processing unit (GPU) hours and zero board-hours if existing images suffice, with up to 120 human item judgments plus controls and visual verification. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

### C-0035 (a distinguishing detail is missing even with a clear scene)

**A.** Use the same follow-up to test persistent ambiguity. Count an item only if fresh text and image readers retain the key and the same rival, and the image readers identify an actual referent for each interpretation that a blinded reviewer can verify. Report verified resolutions and verified persistent readings separately over all tested items because both can occur even when the average change in unique-key rates is small. If fresh text readers already isolate the key, the original ambiguity failed to replicate. An obscured landmark or an unverifiable visual justification leaves the item inconclusive. Interleave two synthetic scene pairs with fixed wording, each with one scene containing a sole valid referent and one containing two. Require the majority compatible set to match the planted result on every image and retain both readings in the text-only controls. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

### C-0045 (destination-directed transport stalls after the intended lift)

Neither candidate supplied a new result or design for this hypothesis, which belongs to T01’s Robot-init investigation. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:STATE.yaml] [OBS:knowledge/claims.jsonl]

### Additional diagnostics within the paraphrase thread

- **B.** Retain the model-reader panel as a fallback pilot. Use at least three fresh model families distinct from the selectors, with the same blinded task and planted controls. B would cover verified selector errors and task-matched correct cases, expanding toward all 360 off-panel items if priced within the application programming interface (API) budget. Its additional readouts include forced-choice unanimity and Fleiss’ kappa, compatible-set sizes, key inclusion, modal-choice accuracy, and overlays for the other stored selectors. A roughly 20-item human spot-check at the boundary between model-unique and model-ambiguous cases could reveal individual disagreements. Its targeted sampling leaves human prevalence unknown. The model pilot needs a separate interpretation and an API price estimate. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]
- **B.** Retain the reviewed version of the selector diagnostic for human-verified, uniquely recoverable items. For C-0033 (equivalent object descriptions disrupt command selection), measure recovery toward the key after a verified meaning-preserving object-phrase simplification, compared with a similarly substantial edit elsewhere. For C-0034 (selectors confuse target and landmark roles), use verified role-reversal pairs with both answers among the ten choices and score correct tracking, repeated choices, and inverse choices separately. Check source commands, candidate mappings, and replay predictions item by item. B estimates at most two GPU-hours for re-embedding and zero board-hours. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/claims.jsonl]
- **B.** Retain the literal relation and object-token check as inexpensive triage on the 360 items. Use planted text-unique controls to test the filter, and retain the frozen human sampling plan. The filter can flag cases for inspection because compatible sets can change once a reader interprets synonyms and indirect descriptions. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]

## Conflicts

| Disagreement | Cheapest resolving action and cost |
|---|---|
| A proposes a directly sampled human panel. B expects model readers to be easier to obtain and suggests a targeted human spot-check. The reviews find human availability unverified and identify shared model errors as a risk to interpreting model agreement. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] | Confirm three independent human readers and the availability of a blinded adjudicator. The human pilot takes up to 180 main judgments plus 24 control judgments, with zero GPU-hours and zero board-hours. If availability prevents the human pilot, price a separately labeled model pilot before calling any reader models. [INFER] |
| A expects the key and a shared rival to remain compatible in text under either ambiguity hypothesis. B’s original table predicts frequent key exclusion and lower forced-choice agreement. [OBS:candidates/A.md] [OBS:candidates/B.md] | Record key inclusion, shared rivals, and forced-choice agreement separately in the text panel. For replicated key-and-rival cases, compare fresh readers with and without the exact matching image. The image comparison takes up to 120 main judgments plus controls and visual verification, with zero GPU-hours and zero board-hours if existing images suffice. [INFER] |

## Dropped

- **B’s human-recoverability verdict from model agreement, and any attempt to favor or downgrade either scene hypothesis from text alone.** The review found that models can share a default or a mistake, and either scene hypothesis can produce the same text-only compatible set. [OBS:reviews/review_of_B.md]
- **B’s raw choice-flip metric, uniform 10% inverse-choice baseline, and aggregate replay gate.** A flip can be a recovery or a regression. A selector’s relation preferences and sampling restricted to errors invalidate the uniform baseline. Reproducing the reported 79% within one percentage point can hide incorrect item joins, and a selected subset need not reproduce the full-panel score. [OBS:reviews/review_of_B.md]
- **B’s claim of a structural accuracy ceiling below 95% and the associated proposal to skip or down-weight items in the reader panel.** Literal token overlap can miss distinctions a reader can recover. An empirical ceiling from collisions would require genuinely identical visible inputs, candidate order randomized independently of the key, and the most frequent observed key counted within each collision group. [OBS:reviews/review_of_B.md] [INFER]
- **The locked E-0026 design as an executable route to the human scene comparison.** It has the wrong upstream study, empty queue metadata, and an incompatible prediction format. The reviewed replacement requires an audited human text manifest, verified scene linkage, and a new preregistration. [OBS:experiment/prereg.md] [OBS:STATE.yaml] [OBS:experiment_template/prereg.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## Ranked shortlist

1. **Preregister the blinded human text-only panel.** It directly tests human recoverability on selector errors and correct selections, and identifies the specific rival a scene would have to rule out. [INFER]
2. **Retain the matched-image comparison for registration after the text ticket has an assigned identifier and scene provenance has been checked.** It distinguishes verified scene resolution from verified persistent ambiguity on the same candidate pair. [INFER]
3. **Defer the reviewed wording and role-reversal diagnostic until the human panel supplies verified, uniquely recoverable selector errors.** It can distinguish two selector mechanisms on eligible items. The literal token screen remains optional triage. [INFER]

## Knowledge updates

The designs generate no new observations in this iteration. C-0029 remains observed, and C-0031 and C-0035 remain hypothesized. E-0023 (the source-record reconstruction) is recorded as failed and its audit did not clear the held-out selector predictions. The text panel requires item-level provenance for the selector overlay and refers discrepancies to T03, the thread that owns C-0036 (whether record mismatches inflate selector errors). [OBS:STATE.yaml] [OBS:knowledge/claims.jsonl] [INFER]

~~~brief
**What changed.** We specified a human text-only test that can supply the missing eligibility judgments for a follow-up with images.

**Question.** Can a reader recover the intended robot command from a paraphrase alone, and when does seeing the scene resolve uncertainty?

**Result.** Three independent readers would choose one command, mark every compatible command, and explain what distinguishes the closest alternatives. On items where readers independently retain the same two commands, fresh readers would compare text alone with text plus the exact matching scene.

**Why we think so.** E-0017 (board wording comparison) reported 30 of 30 successes with canonical commands versus 24 of 30 with paraphrases, one episode per cell per condition. That board result motivates the test. The proposed explanations are based on reasoning. We do not know yet how many selector errors human readers can resolve. The blinded text pilot is the cheapest direct check.

**What would prove it wrong.** If readers consistently recover and justify the intended command on verified selector errors, ambiguity explains little on those checked items. If a clear scene still contains valid referents for both commands, that scene fails to resolve the ambiguity.

**Disagreements.** One model proposed humans first. The other proposed a model-reader pilot with a small human spot-check. Model readers can test the protocol. Human judgments are needed to answer the human question.

**Next.** Run the text pilot after confirming records and readers. It takes up to 204 human judgments including controls, with zero GPU-hours and zero board-hours. E-0026 (the queued image panel) needs queue review because it requests text judgments from a robot starting-pose study.
~~~

```concept
flowchart LR
  I["Paraphrase and ten commands"] --> R["Three blinded human readers"]
  R --> F["Locked best guess"]
  F --> S["All compatible commands and reasons (changed)"]
  S --> J["Compare sets and shared alternatives"]
  K["Verified key and saved selector choice"] --> O["Score recoverability on selector errors"]
  J --> O
  J --> H["Save specific rivals for image follow-up"]
```

~~~prereg
# Preregistration — Blinded human text-only command recovery

Independent human readers will judge which of ten canonical robot commands a LIBERO-Plus Spatial paraphrase could mean. If readers can explain why the intended command is uniquely compatible where a selector erred, the wording supplies a distinction that selector missed. If readers independently retain the intended command and the same defensible rival, the item qualifies for a later test of whether its scene resolves the ambiguity. [INFER]

- Type: diagnostic
- Target claims: C-0029 (whether humans can identify the intended command from text alone)
- Depends on: none
- Question: On held-out paraphrases, can blinded human readers uniquely justify the intended command, including on items where bge-base chose a different command? [INFER]

## Machine-readable predictions

```predictions
- claim: C-0029
  metric: verified_unique_text_recoveries
  group: verified_bge_base_errors
  direction: above
  threshold: 0
  why: "At least one unanimously justified unique key that excludes the saved selector choice identifies an error for which the wording supplied a distinction."
- claim: C-0029
  metric: verified_shared_rival_items
  group: verified_bge_base_errors
  direction: above
  threshold: 0
  why: "At least one independently retained and verified key-and-rival pair identifies a selector error for which the panel found reproducible text ambiguity."
```

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false on a checked item |
|---|---|---|
| The selector misses a distinction available in the text. | All three humans independently retain only the key and cite wording that excludes the saved selector choice. [SPEC] | The panel cannot verify a unique text justification excluding the selector’s choice. Inspect the shared-rival, key-conflict, and disagreement outcomes separately. [INFER] |
| The text admits more than one defensible command. | All three humans independently retain the key and the same specific rival, and a blinded adjudicator verifies both readings. Forced choices may agree. [SPEC] | The readers converge on the key alone and can justify excluding the proposed rival, or the adjudicator cannot reproduce the alleged alternative. [INFER] |
| The recorded key warrants review, or the panel has no reproducible reading. | Readers converge on a different singleton, exclude the key, return empty sets, or disagree without sharing a verified rival. [SPEC] | The panel yields a reproducible key-containing result with a defensible justification. [INFER] |

## Design

- **Manipulated variable.** The reader receives the paraphrase and ten candidate commands in randomized order and gives a locked best guess followed by the full compatible set, including the option of an empty set. Each reader cites the wording that excludes the nearest alternative or explains why an alternative survives. [INFER]
- **Controlled variables.** Hide images, source keys, base-task identifiers, selector outputs, and other readers’ responses. Use three independent human readers and a separate adjudicator who checks textual justifications against neutral candidate identifiers before linkage to the key and selector output. Preserve every raw judgment. [INFER]
- **Strongest simple baseline.** Use the stored bge-base top choice for the same item and compare verified selector errors against task-matched correct selections. Confirm the source paraphrase, canonical key, ten candidate mappings, and stored prediction by stable identifier before using an item in the overlay. Record missing or unverified rows and refer substantive record discrepancies to T03. [INFER]
- **Model / data.** Freeze a manifest of up to 60 distinct items sampled without replacement from E-0018’s 360 off-panel variants. Take up to three verified errors and three verified correct selections per base task. Take all available items in short strata and report each shortfall. Keep the manifest and sampling strata hidden from readers. [OBS:context/latest_results.md] [INFER]
- **Seeds.** Use 20261202 for sampling and the bootstrap. Use 20261202, 20261203, and 20261204 for independent reader-order randomization. These are randomization seeds for one human panel. [INFER]
- **Known-answer / sanity test.** Blindly interleave four synthetic items with one explicitly compatible command and four with exactly two compatible commands after removing the distinguishing relation. Each reader must recover the exact compatible set on at least three of four controls of each kind. A failed control makes the pilot inconclusive. [INFER]

## Metrics

- **Primary.** Over all sampled verified bge-base errors, count items where every reader independently gives the keyed singleton and the adjudicator verifies that the cited wording excludes the actual selector choice. Also count items where every reader retains the key and the same adjudicated rival. These two counts describe different item-level outcomes and can both exceed zero. [INFER]
- **Secondary.** Report exact agreement on compatible sets and first choices, compatible-set sizes, key inclusion across all readers, forced-choice accuracy, and counts by base task and selector outcome. Classify items as `Item-U` when every reader gives the keyed singleton with a valid justification, `Item-MK` when every reader includes the key and at least one alternative, and `Item-X` otherwise. Within `Item-MK`, identify shared rivals separately from reader-specific alternatives. Within `Item-X`, report wrong singletons, key exclusions, empty sets, and other disagreement separately. [INFER]
- **Coverage and uncertainty.** Report source, verified, and sampled counts for each base-task and selector-outcome stratum. For a full-panel estimate, use original stratum frequencies and a 95% interval from 10,000 bootstrap draws resampling whole base tasks. Flag any nonempty stratum without verified sampled coverage and limit weighted estimates to the covered population when necessary. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Controls pass and the panel verifies unique recovery on selector errors. | The wording provides a recoverable distinction on those items. [INFER] | After audit, add counts and justifications to C-0029. Keep individual selector mechanisms hypothesized. | Use P (Propose) to sharpen selector-mechanism predictions, or D (Design) where a qualified comparison is already specified. |
| Controls pass and the panel verifies shared rivals. | The checked items admit multiple readings from text. Scene resolution and persistent omission predict the same result here. [INFER] | After audit, add the item-specific evidence to C-0029. Keep C-0031 and C-0035 hypothesized and release the stable item identifiers and rival sets for the paired follow-up. | Use D to register the image test after confirming exact scene linkage and the assigned upstream experiment identifier. |
| Controls pass and the panel repeatedly rejects the key or fails to replicate a rival. | Key conflicts and disagreement need separate follow-up. [INFER] | Keep disputed items unresolved and refer key conflicts to the source-record thread. | Use D if the unresolved items warrant a revised diagnostic. |
| A planted control fails or provenance prevents the planned comparison. | The affected result is inconclusive. [INFER] | No claim status change. Report the failed check and affected denominator. | Use D for protocol or input recovery. |

## Budget

- **Max GPU-hours.** 0. **Board-hours.** 0. Up to 180 main human item judgments and 24 control judgments, plus blinded adjudication. [INFER]
- **Max wall-clock.** Seven calendar days from the start of feasibility checks, a planning limit for confirming readers and completing the pilot. If readers cannot be confirmed within that window, report the human pilot as unavailable. Any separately priced model-reader fallback tests model-reader recoverability and does not update human recoverability. [INFER]

## Pseudocode

```
verify source items and selector records by stable identifier
freeze the stratified manifest and blinded reader assignments
interleave the planted controls with the sampled items
collect and lock each first choice before collecting the compatible set
adjudicate textual justifications without keys or selector predictions
check each reader against both types of planted control
if controls pass:
    join judgments to verified keys and saved selector choices
    score unique recoveries, shared rivals, and unresolved outcomes
    report stratum coverage, weighted estimates, and task-resampled intervals
    export stable item identifiers, candidate sets, and verified rivals for audit
```
~~~

The run is labeled S1 for this synthesis, while the declared `solo_with_gates` mode uses D for diagnostic design. The thread has no results in its inbox, and its pending image panel cannot supply a valid result under the locked dependency. D is the lowest-cost next stage with useful work available. [OBS:PROMPT.md] [OBS:process/PROCESS.md] [OBS:experiment/prereg.md] [INFER]

```vote
next: D
focus: [C-0029, C-0031, C-0035]
reason: "Use the blinded human panel to test whether paraphrases identify the intended command (C-0029), then check scene provenance for a paired test of visible resolution (C-0031) versus ambiguity that persists in a clear scene (C-0035)."
est_cost_gpu_h: 0
unresolved_fatal:
  - "E-0026, the locked image-assisted panel, requests text-ambiguity labels from E-0024, an unrelated robot starting-pose diagnostic."
  - "E-0026 has empty queue dependency and target lists, and its locked prediction syntax differs from the required experiment template."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "Please review E-0026, the queued image-assisted panel, before execution because its required text judgments point to a robot starting-pose study and its queue entry lacks the dependency and claim targets."
```