Both candidates recommend reconstructing the original choices and scores from E-0018 (the off-board evaluation of text models that map paraphrases to canonical robot commands). The cross-reviews support one preregistration that covers all four selectors and keeps the 360 held-out variants separate from the 30 variants reserved for board testing. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] The reconstruction requires zero graphics processing unit (GPU) hours and zero board-hours, but its ability to settle the claim depends on whether independent records of the original choices survived. [INFER]

## Convergent

- E-0018 reported held-out exact-command accuracies of 79% for bge-base-en-v1.5, 72% for Qwen2.5-7B-Instruct choosing from a numbered list, 63% for all-MiniLM-L6-v2, and 38% for gte-Qwen2-7B-instruct. These are the reported results for four selector runs on the same 360 held-out variants, against a 95% threshold for board eligibility. The results log gives aggregate scores and a scoring-script path. The availability of the underlying per-item records is unknown. [OBS:context/latest_results.md]
- To test C-0036 (whether record mismatches inflate command-selection errors), independently recover the canonical command from the benchmark source, the candidate mapping presented to the selector, and the choice from the original output. Compare those records with the saved prediction and historical verdict. Inspect recorded successes as well as failures because a bad key can also award false credit. [OBS:knowledge/claims.jsonl] [INFER]
- Keep the 30 board-panel variants separate. Pass verified keys, score corrections, and unresolved item identifiers to the thread investigating C-0029 (whether a paraphrased command is identifiable from text alone), so its reader study can use a traceable error set. [OBS:context/latest_results.md] [OBS:knowledge/claims.jsonl] [INFER]

## Divergent

- **A** distinguishes four outcomes with different consequences: a verified false error, exact reproduction, record defects with no false errors, and incomplete reconstruction. One verified false error establishes that the mechanism occurred even if a false credit cancels the gain in aggregate accuracy. The two-item control tests that cancellation directly. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]
- **B** proposes an independent implementation of the scorer and targeted controls for candidate-index corruption and prediction-string formatting. Relabeling archived candidates and their identifiers together can check that the decoded command stays fixed. Whitespace, case, and Unicode normalization can be reported as sensitivity checks after reproducing the historical rule. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER]
- **B** proposes inspecting errors shared by all four selectors first and checking their overlap with verified record faults. Shared failures can also arise from difficult or ambiguous paraphrases, so concordance is useful for triage alone. If a verified fault involves records shared with E-0017 (the Raspberry Pi instruction comparison), inspect its separate MiniLM retrieval records. The reported 22 correct retrievals and 23 successful robot episodes out of 30 measure different outcomes. [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [OBS:context/latest_results.md] [INFER]

## Conflicts

| Disagreement | Cheapest resolving action and cost |
|---|---|
| **A** covers all four selectors from the outset. **B** starts with the board panel, all recorded bge-base errors, and 30 sampled bge-base successes, then expands after finding a discrepancy. | Inventory the archives and use the initial subset to check feasibility or inspect high-priority rows first. Continue through all four selectors for a run-wide verdict and exact corrected accuracies. A clean subset supports a conclusion only for the checked cases. Cost is 0 GPU-hours and 0 board-hours. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER] |
| **A** requires the archived output to establish the historical choice. **B** also proposes fresh runs and candidate reordering to expose mapping faults. | Freeze the archived choice and consistently relabel the candidate table and its identifiers. Check whether decoded identity and score stay fixed at 0 GPU-hours and 0 board-hours. If archived output is missing, a targeted fresh run can test present-day reproducibility, while the historical choice remains unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER] |
| **A** requires a historical error to become correct. **B** initially treats either direction of change as evidence for error inflation and expects aggregate accuracy to change. | Trace every changed verdict to its source and count false errors and false credits separately. Equal counts leave accuracy unchanged. A false credit documents a record defect, while the inflation claim requires a false error. Cost is 0 GPU-hours and 0 board-hours. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_B.md] [INFER] |

## Dropped

- A clean partial audit as grounds for refuting the hypothesis across E-0018. The unchecked records could contain selector-specific faults, and exact revised accuracy requires coverage of both flip directions across the full denominator. [OBS:reviews/review_of_B.md] [INFER]
- A standalone experiment that changes candidate order during inference. Changing the presented order can change the selector’s choice even when index handling is correct. A mapping fault can also survive the tested permutations. The fixed-output check survives inside the reconstruction. [OBS:reviews/review_of_B.md] [INFER]
- A standalone cross-selector concordance experiment, the proposed nesting of errors by model capacity, and the estimate of roughly 250 variants in the error union. The aggregate accuracies establish neither nesting nor overlap. Compute the overlap from item records if available. [OBS:reviews/review_of_B.md] [INFER]
- The generalization that benchmark record errors systematically understate accuracy. The review found that the cited studies do not justify that direction of effect, and this synthesis has no independently verified literature citations. [OBS:reviews/review_of_B.md]
- The suggested new observation under C-0037 (the existing hypothesis about faulty opening commands under perturbed robot starts). The identifier is occupied, and the reconstruction has yet to produce an observation. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_B.md]

## Ranked shortlist

1. **Independently reconstruct and rescore E-0018.** This is the only reviewed proposal that can locate a historical false error and also exclude the mechanism across the archived evaluation if coverage is complete. Include fixed-output mapping checks and use cross-selector concordance to order inspections. [INFER]

## Knowledge updates

C-0036 (record mismatches inflate command-selection errors) remains hypothesized. The proposals and reviews contain no new item-level result, so the ledger and graveyard require no changes. [OBS:knowledge/claims.jsonl] [OBS:knowledge/SCHEMA.md] [INFER]

```concept
flowchart LR
  S[Benchmark source] --> K["Source command (changed)"]
  R[Archived output and candidate order] --> D["Independent choice decoding (changed)"]
  K --> V[Reconstructed verdict]
  D --> V
  H[Historical verdict] --> C[Compare by variant and selector]
  V --> C
  C --> F[False errors, false credits, unresolved]
```

~~~prereg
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
~~~

~~~brief
**What changed.** We narrowed the diagnosis to one audit that can show whether the original evaluation counted correct choices as errors.

**Question.** In E-0018 (the off-board text-selector evaluation), did a mismatch between the benchmark’s intended command, the model’s original choice, and the saved records make any correct choices look wrong?

**Result.** Both models recommend reconstructing the scores item by item for all four selectors. The best reported selector, bge-base, matched the intended command on 79% of 360 held-out paraphrases in its reported run, against a 95% threshold for board testing. The audit also checks the 30 board-panel paraphrases separately.

**Why we think so.** The results log reports aggregate scores. The proposed diagnosis is based on reasoning alone, and we don’t know yet whether independent records of the original choices survive. The cheapest check is to inventory the archived outputs, candidate lists, and scoring records.

**What would prove it wrong.** Complete reconstruction with zero falsely recorded errors would rule out record mismatch as a source of apparent errors in these runs.

**Disagreements.** One model favored complete coverage from the start. The other favored beginning with a subset and expanding if it found a defect.

**Next.** Inventory and reconstruct the records, with up to two hours of elapsed time as a planning estimate, zero graphics processing unit hours, and zero Raspberry Pi time.
~~~

## Vote reasoning

Calibration has passed, and the current thread has neither a result in its inbox nor an already pending experiment. [OBS:STATE.yaml] [OBS:PROMPT.md] While the proposed reconstruction enters the queue, problem discovery can trace which downstream language comparisons reuse the same recorded keys or choices. That determines where an audited correction would affect another conclusion. [INFER]

```vote
next: S2
focus: [C-0036]
reason: "For C-0036, the hypothesis that record mismatches inflate command-selection errors, trace which downstream language comparisons reuse the same keys or saved predictions so any audited correction can be applied to the affected comparisons."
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