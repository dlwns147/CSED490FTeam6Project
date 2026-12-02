**Prefer A.** C-0036 asks whether a selector chose the intended robot command but a record mismatch made that choice look wrong. A proposes a test that can establish one such case even if the overall accuracy stays unchanged. B’s audit could also find a case, but its decision rules permit both premature refutation and support from a discrepancy in the wrong direction. Whether any historical choice was mis-scored remains unknown. [OBS:knowledge/claims.jsonl] [INFER]

## Candidate A

- **Fatal flaws.** None identified. A distinguishes the evidence needed to establish one false error from the coverage needed to exclude false errors across the audited runs. [INFER]
- **Evidence.** E-0018, the off-board evaluation of four command selectors, reports 79% held-out exact-command accuracy for bge-base on 360 paraphrases against a 95% board-eligibility threshold. The supplied results give aggregate scores. A correctly makes the availability of original choices, candidate orders and item scores its first check. [OBS:context/latest_results.md]
- **Fixable weaknesses.** Reproduce the historical aggregation rule before applying \(100(F-R)/360\), where \(F\) counts reported errors recovered as successes and \(R\) counts reported successes recovered as errors. The formula gives the change in equally weighted item accuracy. If the published result weights tasks differently, the eligibility decision requires the historical weights. Also distinguish the original 360 off-panel items from the later policy-training split, which retained only 120 test items. [OBS:context/latest_results.md] [INFER]
- **Unique value.** A decodes each archived output in the candidate order used for that run and explicitly marks missing evidence unresolved. Its synthetic check plants two opposite scoring errors that cancel in aggregate. Recovering both items tests exactly the failure a headline-score comparison would miss. [OBS:candidates/A.md] [INFER]
- **Clarity.** The synthetic example should specify both predictions. If the source commands are X and Y, make both predictions X. Swapping the two reference keys then produces exactly one flip in each direction. Merely specifying that the second prediction was wrong leaves open a third command, Z, which would stay wrong after the swap. [INFER]

## Candidate B

- **Fatal flaws.** A clean audit of bge-base’s errors, a sample of its successes and the board panel leaves errors from the other selectors unexamined. B nevertheless proposes refuting the claim and closing the thread. In the other direction, its rule accepts *any* verdict flip. A historical success corrected to a failure demonstrates an overlooked error, whereas the claim requires a correct choice historically scored as an error. Opposite flips can also cancel, contrary to B’s prediction that corrected accuracy must change. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]
- **Historical attribution.** B treats a changed answer after reordering a chooser’s prompt, a disagreement on a fresh run, or a match under relaxed string equality as evidence of a historical scoring bug. Each can arise with an intact archive. A valid reordering check holds the original output fixed and consistently remaps its identifier. A normalization check requires an independently established rule for which strings denote the same command. [INFER]
- **Evidence problems.** E-0017, the board comparison of raw, canonical and retrieved instructions, reports **22 correct MiniLM retrievals out of 30** and **23 successful robot episodes out of 30** in the retrieved arm. B assigns the latter figure to off-board retrieval. It also attributes eligibility to the 30-item panel, although the reported 95% gate applies to held-out accuracy. The four aggregate accuracies cannot establish B’s estimated error-union size or its suggested nesting of errors because neither quantity is determined by marginal scores. [OBS:context/latest_results.md] [INFER]
- **Citation evidence.** The bundle does not independently verify B’s two paper citations. That alone gives no basis to flag either as fabricated. The broader assertion that record errors systematically understate accuracy is unnecessary here because either direction of score correction is possible. [OBS:knowledge/literature/refs.jsonl] [INFER]
- **Fixable weaknesses.** Keep cross-selector overlap as a way to choose records for inspection. A genuinely ambiguous paraphrase can defeat every selector, while a decoding bug can affect only one. Also remove the proposed assignment of C-0037, which already denotes the hypothesis that a perturbed robot start causes an opening-command error. [OBS:knowledge/claims.jsonl] [INFER]
- **Unique value.** B explicitly calls for an independent implementation of the scorer and separately planted faults in the source key, candidate mapping and saved prediction. Those checks would strengthen A by showing which faulty links the reconstruction can detect. [OBS:candidates/B.md] [INFER]
- **Clarity.** “Selected deployable selector” implies bge-base passed the eligibility gate. “Highest-scoring selector” accurately describes its reported position. Replace “all-four-wrong core” with “items every selector scored incorrectly,” and keep robot episode success and exact-command accuracy labeled wherever they appear together. [OBS:context/latest_results.md] [INFER]

## Head-to-head judgment

Use A’s full historical reconstruction and add B’s independently implemented scorer and separate planted-fault checks. The decisive output is a traceable item showing the source command, original choice and historical score. If records are missing, report which cases remain open before handing the verified errors to the human-readability study. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "A clean subset is used to refute the claim across unexamined selector errors."
    - "Any score flip can trigger support, including a historical success corrected to a failure."
    - "Changed prompts, fresh outputs or relaxed matching are treated as proof of a historical record fault."
fabrication_suspected:
  A: []
  B: []
```