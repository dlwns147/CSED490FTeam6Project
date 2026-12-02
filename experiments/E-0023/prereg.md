# Preregistration — Reconstruct historical selector scores

**In plain words.** E-0018 (the off-board command-selection evaluation) tested four text selectors against ten candidate robot commands per paraphrase. We will check whether the benchmark’s source command, the choice made by each selector, and the saved verdict agree for each historical item. A verified false error would show that the records contributed to the reported errors, while a complete reconstruction with no false errors would exclude that explanation for these runs. [OBS:context/latest_results.md] [INFER]

- Type: discriminative
- Target claims: C-0036 (whether record mismatches inflate command-selection errors)
- Depends on: none
- Question: Did a traceable mismatch in the source command, candidate mapping, or saved prediction cause any original selector choice to be scored incorrectly as a failure?

## Machine-readable predictions

```predictions
- claim: C-0036
  metric: verified_false_error_count
  group: reconstruction
  direction: above
  threshold: 0
  why: "A positive count means an original choice matched the source command but a documented record mismatch caused the evaluation to mark it wrong."
```

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0036 (some historical selector errors were caused by record mismatches). | At least one recorded failure independently decodes to the source command and has a traceable mismatch that explains its verdict. [INFER] | Complete reconstruction yields zero verified false errors. Any defects are score-preserving or gave false credit. [INFER] |

## Design

- **Manipulated variable** — Use independently reconstructed source commands and decoded choices when comparing with the archived evaluation. Hold the original selector output fixed. [INFER]
- **Controlled variables** — Use the benchmark revision, split, exact paraphrase, candidate strings and order, tie or response-parsing rule, and matching specification from each reported run. Build the source reference table before opening predictions by tracing each stable variant identifier to its parent task and canonical command. Join one-to-one by variant and selector. [INFER]
- **Strongest simple baseline** — Use the archived item verdict under the specified historical scoring rule. First reproduce the original rule on the historical inputs. Compare that result with the independent reconstruction and localize the first inconsistent link. [INFER]
- **Model / data** — Inventory the original benchmark metadata, split manifest, run-specific candidate lists or displayed prompts, independent raw rankings or chooser responses, saved predictions, and item verdicts. Audit one archived evaluation per selector across all 360 held-out variants and all 30 board-panel variants. The selectors are bge-base-en-v1.5, Qwen2.5-7B-Instruct, all-MiniLM-L6-v2, and gte-Qwen2-7B-instruct. Report each stratum separately. Mark missing output, conflicting provenance, or irreconcilable identifiers as unresolved for the affected comparison. A saved prediction alone can establish how the saved string was scored. Verifying that it preserves the original choice requires independent output provenance. [OBS:context/latest_results.md] [INFER]
- **Seeds** — There is one deterministic reconstruction of each archived selector run. Use three fixed shuffle seeds, 0, 1, and 2, for synthetic record-order and candidate-identifier checks. These shuffles test the scorer and supply no independent model runs. [SPEC]
- **Known-answer / sanity test** — Start with two synthetic items with distinct source commands, one recorded correct and one recorded wrong. Shuffle rows with their identifiers intact and require both verdicts to reproduce. Swap the two scored keys and require exactly one false error and one false credit, with unchanged aggregate accuracy. Remove an original output and require an unresolved result for that row. In separate fixtures, plant a wrong candidate index and a whitespace or case change, and verify which link is flagged under the historical rule and under normalization. An untouched control must round-trip exactly. Consistent relabeling of a candidate table and its frozen output identifier must preserve decoded command and verdict. [INFER]

## Metrics

- **Primary** — `verified_false_error_count` in group `reconstruction`, counting only historical failures whose original output independently decodes to the source command and whose discrepancy is localized. Break out the count by selector and stratum. [INFER]
- **Secondary** — False credits, score-preserving discrepancies, counts and reasons for unresolved rows, and the share of original errors verified as false. For a completely reconstructed selector, report corrected accuracy and the held-out change in percentage points as `100 × (false errors − false credits) / 360`, relative to its original exact item count. Report board-panel counts out of 30 separately. Report whether the 95% eligibility decision changes where the evidence permits. Treat normalization and cross-selector overlap as descriptive checks. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation and claim status | Next stage |
|---|---|---|
| At least one verified false error, even with partial coverage. | A record mismatch caused an apparent selector failure. After a passing audit, support C-0036 for the verified cases. Prevalence remains unresolved wherever coverage is incomplete. [INFER] | S8 (analyze results). Send corrected records and coverage to the paraphrase-identifiability thread. |
| Complete reconstruction with exact reproduction. | After a passing audit, refute C-0036 for the audited E-0018 runs. [INFER] | S8. Send the verified error set to the paraphrase-identifiability thread. |
| Complete reconstruction finds defects and zero false errors. | After a passing audit, refute error inflation for the audited runs and document score-preserving defects or false credits separately. [INFER] | S8. Send any corrected verdicts to the paraphrase-identifiability thread. |
| Incomplete reconstruction with zero verified false errors, or a failed sanity check. | Keep C-0036 hypothesized. Report the missing artifacts and affected counts, or the specific check that failed. [INFER] | S8 to record the limits. Return to S1 (diagnosis) if a specific recoverable artifact can make the test decisive. |

## Budget

- **Max GPU-hours** — 0.
- **Max wall-clock** — 2 hours as a planning cap for artifact inventory and deterministic reconstruction. Record any coverage still unresolved at the cap. Board use is 0 hours. [SPEC]

## Pseudocode

```
Inventory the original inputs, candidate mappings, outputs, and verdicts.
Build the reference commands from the benchmark source before inspecting choices.
Require the known-answer controls to pass.
For each selector and variant, verify the record links and reproduce the historical rule.
Decode the archived choice independently and compare the corrected and original verdicts.
Save the first discrepancy and its provenance, or record why a comparison is unresolved.
Report counts by selector and stratum, with exact corrected accuracy for complete strata.
```
