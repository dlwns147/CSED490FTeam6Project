The independent record reconstruction is the strongest proposal for testing C-0036 (whether record mismatches inflate command-selection errors). Its proposed negative verdict goes beyond the cases it audits, and its ability to verify saved predictions depends on records whose availability is still unknown [OBS:knowledge/claims.jsonl][INFER]. Candidate reordering can test index handling if the model output is held fixed. Cross-selector agreement is useful for choosing which records to inspect first [INFER].

## Fatal flaws

- **A clean subset cannot refute the full claim.** The candidate proposes auditing all 30 board-panel variants, all reported held-out errors for bge-base, and a sample of bge-base successes. It extends the audit to the other selectors’ errors only if that first pass finds a discrepancy. A clean first pass could therefore miss a fault specific to another selector or an unchecked variant. The ledger’s falsifier explicitly applies to checked cases. Limit the conclusion to the selector–variant pairs actually verified, or audit every apparent error across all four selectors before refuting the claim for E-0018 (the off-board command-selection evaluation). Exact corrected accuracy also requires accounting for both directions of score change across the full denominator [OBS:candidate.md][OBS:knowledge/claims.jsonl][INFER].
- **Reordering candidates during inference confounds the mapping test.** A model asked to pick a numbered command can change its choice when the prompt order changes, even with correct scoring. Conversely, a fixed mapping defect can survive the tested permutations without flipping a verdict. Freeze the original output, permute the candidate table and its identifiers consistently, and require the decoded command identity and score to stay fixed. Treat a fresh inference run as a separate reproducibility check [OBS:candidate.md][INFER].

## Evidence problems

- The project log supports the reported aggregate scores, the 360 off-panel and 30 board-panel variants, and the 95% eligibility threshold. It gives the scoring script path but leaves the archival status of the per-item prompts, candidate order, and raw outputs unknown. The quickest feasibility check is to inventory those artifacts for the original run. A second scorer reading the same saved prediction can verify how it was scored. Verifying that the prediction was saved correctly requires an independent record of the original output [OBS:context/latest_results.md][INFER].
- Both papers are genuine and correctly titled. The first documents widespread label errors and effects on model rankings. The second reports upward score revisions in its case studies. The candidate’s claim that errors “systematically understate” accuracy goes beyond those findings. A bad key can also give credit to a wrong prediction, as the candidate itself recognizes [FACT:arXiv:2103.14749][FACT:arXiv:2410.18889][INFER]. [Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks (arXiv:2103.14749)](https://arxiv.org/abs/2103.14749) · [Are LLMs Better than Reported? Detecting Label Errors and Mitigating Their Effect on Model Performance (arXiv:2410.18889)](https://arxiv.org/abs/2410.18889)
- The estimated cross-selector error union of roughly 250 variants cannot be derived from the four aggregate accuracies. Calculate it from the per-item records. The current run information also gives eight queue slots, whereas the candidate reports seven [OBS:context/latest_results.md][OBS:PROMPT.md][INFER].

## Fixable weaknesses

- Report discrepancies that leave the score unchanged, error-to-correct flips, and correct-to-error flips. The first shows a record discrepancy, the second demonstrates a falsely counted error, and the third shows false credit. The difference between the two flip counts determines the net accuracy correction. Reproduce the original equality rule first and report normalization as a sensitivity analysis unless the scoring specification requires it [OBS:candidate.md][INFER].
- Use cross-selector agreement to order inspections. Shared difficulty can make all four selectors fail, and a corrupted prediction can affect only one selector. Aggregate accuracy rankings do not imply nested error sets. A synthetic example with nested errors only demonstrates behavior under that constructed example [OBS:candidate.md][INFER].

## Unique value

Keep the independent reconstruction of the source key, the candidate identifiers, and the saved prediction. Keep the planted-fault and clean-record controls, including records originally marked correct to detect false credit. A verified correction should go back to the paraphrase-identifiability thread so its reader study can use the corrected keys and error set [OBS:candidate.md][INFER].

## Clarity

Call bge-base the highest-scoring tested selector. Its reported held-out accuracy was 79% across 360 variants against the 95% eligibility threshold. Distinguish E-0018’s exact-command accuracy from E-0017 (the Raspberry Pi instruction comparison), where MiniLM selected the intended command on 22 of 30 variants and the robot completed 23 of 30 episodes with retrieved commands. Leave any new claim ID unassigned in the review. C-0037 already denotes the opening-command error hypothesis for perturbed robot starts [OBS:context/latest_results.md][OBS:knowledge/claims.jsonl][INFER].

```verdict
fatal:
  - "A clean audit of the proposed subset cannot refute record mismatches across all selectors."
  - "Reordering candidates during inference confounds model choice with index handling."
fabrication_suspected: []
unique_value:
  - "Independently reconstruct the source key, candidate mapping, and prediction provenance."
  - "Use planted faults and clean controls, including originally correct records, to test score flips in both directions."
```