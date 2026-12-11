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
