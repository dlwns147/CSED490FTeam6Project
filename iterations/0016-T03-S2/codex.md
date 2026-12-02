The most consequential open question is whether a command-record mismatch could change how we interpret the Raspberry Pi language results. E-0023 (the audit that reconstructs historical selector scores) is listed as running, and the supplied experiment report contains no item-level findings. [OBS:STATE.yaml] [OBS:experiment/poc.md] The audit can establish whether C-0036 (record mismatches inflate command-selection errors) occurred, while the effect on downstream conclusions depends on which records each comparison actually used. [OBS:experiment/prereg.md] [INFER]

## 1. Did a record mismatch reach the board evaluation?

**Kind — question.** Did any mismatch in command records change the instruction supplied to the deployed policy, the goal used to score the episode, or the interpretation of the board result? [SPEC]

**Evidence.** E-0017 (the Raspberry Pi comparison of raw, canonical, and retrieved instructions) reports 24/30, 30/30, and 23/30 successful episodes, respectively, with one reported episode per arm per cell for the same frozen policy. The retrieved arm succeeded on 1/8 episodes classified as having an incorrect retrieval. E-0018 (the off-board selector evaluation) also reports 22/30 correct MiniLM retrievals on the board panel. Those matching counts leave item-level reuse of the choices and keys unverified. [OBS:context/latest_results.md] [INFER]

**Scientific significance and classification.** A scoring-key mismatch could change the reported link between retrieval correctness and task success. A mismatch in the delivered command or episode goal could change what the experiment tested. The record fault would be an engineering issue with consequences for the interpretation of the board evidence. [INFER]

**Closest work.** *LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models* evaluates language as a controlled perturbation. *Auditing Instruction-Trajectory Mismatches in Multimodal Robot Demonstrations* studies instruction-to-trajectory mismatches in training data. That work leaves open whether this evaluation’s recorded choice, delivered instruction, and scored goal agree. [FACT:arXiv:2510.13626] [FACT:arXiv:2608.07895] [LIBERO-Plus](https://arxiv.org/abs/2510.13626), [Auditing Instruction-Trajectory Mismatches](https://arxiv.org/abs/2608.07895)

**Cheapest test and non-problem condition.** For the 30 board cells, join the benchmark variant and parent goal to the archived selector choice, the exact instruction logged for each arm, the evaluated goal, and the recorded outcome. Recompute the retrieval-correctness breakdown against the verified key. If the supplied instructions, goals, and correctness assignments all agree, record mismatch does not explain the result on this panel. Treat missing inputs or goals as unresolved. Estimated cost is 0 graphics processing unit hours (GPU-h) and 0 new board-hours. [INFER]

## 2. Can a partial archive settle the board-eligibility decision?

**Kind — question.** Could unresolved historical records change whether any of the four tested selectors meets the 95% exact-command threshold for board testing? [SPEC]

**Evidence.** The strongest reported selector, bge-base, scored 79% on 360 held-out variants in its single reported run. The locked audit anticipates missing or conflicting records and allows one verified false error to establish that the mechanism occurred. The threshold decision depends on the net effect of false errors and false credits, including what remains unresolved. [OBS:context/latest_results.md] [OBS:experiment/prereg.md] [INFER]

**Scientific significance and classification.** This is a question about what the historical evidence can establish. A single verified false error settles whether the mechanism occurred. The range of scores compatible with the archive determines whether it could affect eligibility. [INFER]

**Closest work.** *Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks* shows that confirmed label corrections can change model rankings. *Classifier Risk Estimation under Limited Labeling Resources* studies performance estimation with limited labels. Here the missing evidence may be the historical model choice or candidate mapping, which a new annotation cannot recover. [FACT:arXiv:2103.14749] [FACT:arXiv:1607.02665] [Pervasive Label Errors in Test Sets](https://arxiv.org/abs/2103.14749), [Classifier Risk Estimation](https://arxiv.org/abs/1607.02665)

**Cheapest test and non-problem condition.** Use the locked audit’s counts for each selector’s held-out run. With \(K\) verified correct choices and \(U\) unresolved choices, the corrected count lies between \(K\) and \(K+U\), regardless of why records are missing. The 95% gate requires 342 correct choices out of 360. If every selector’s upper bound falls below 342, archive uncertainty cannot change the reported ineligibility decision. Keep the 30 board-panel items outside that calculation. Estimated cost is 0 incremental GPU-h and 0 board-hours. [OBS:experiment/prereg.md] [INFER]

## 3. Could score corrections change which paraphrases are studied?

**Kind — question.** If the reader study uses historical selector errors to pick examples, would correcting those verdicts change the cases used to assess whether text alone identifies the intended command? [SPEC]

**Evidence.** C-0029 (whether a paraphrase identifies the intended command from text alone) calls for separate measurements of reader agreement and compatibility with the benchmark key. The previous iteration identified the historical error set as a possible input to that study. The supplied files do not establish whether its sample has been drawn or which record version it uses. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] [OBS:prev/synthesis.md]

**Scientific significance and classification.** The engineering issue is provenance. The scientific issue is which population the reader results describe. Corrected verdicts can change membership in an error-enriched sample while leaving aggregate selector accuracy unchanged. A corrected reference key can also change benchmark agreement for the same frozen reader answers. [INFER]

**Closest work.** *Investigating Reasons for Disagreement in Natural Language Inference* documents distinct sources of annotation disagreement, including uncertainty about meaning and task artifacts. It does not establish whether the proposed robot-language study inherits errors from the selector records used to select or score its examples. [FACT:arXiv:2209.03392] [Investigating Reasons for Disagreement in Natural Language Inference](https://arxiv.org/abs/2209.03392)

**Cheapest test and non-problem condition.** Compare study eligibility and key assignments under the historical records and the audited records, using the same variant identifiers and sampling rule. If reader judgments already exist, hold them fixed and compare agreement with the old and verified keys. If sampling was independent of selector verdicts and the study keys and scene links verify, the dependency is absent. Pass affected identifiers, corrected keys, and unresolved cases to the paraphrase-identifiability thread. Estimated cost is 0 incremental GPU-h and 0 board-hours. [INFER]

## Ranking

1. **Board interpretation** ranks first. It bears directly on measured deployment behavior, and the shared panel makes the archive check small even though a shared fault is unverified. [INFER]
2. **Eligibility under partial coverage** ranks second. The bounds are cheap to compute from the queued audit, and the reported 79% versus 95% gap makes a reversal a lower-priority possibility. [INFER]
3. **Reader-study membership** ranks third. The check is cheap, while its impact depends on whether the study actually reused the affected verdicts or keys. [INFER]

The generated E-0023 experiment summary displays a prediction below zero, while the locked preregistration specifies **above zero** verified false errors. I used the preregistered direction for this analysis. [OBS:experiment/poc.md] [OBS:experiment/prereg.md]