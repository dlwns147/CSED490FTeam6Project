# Literature map: paraphrase, language robustness, text encoder, LIBERO-Para

6 papers (newest 2026-11); showing 6. Ids listed here need not be searched again.

- arXiv:2611.24076 (2026-11) Meaning Reaches Object Choice but Not Completion: Where Is a VLA Vulnerable to Landmark Synonyms?
  - result: GR00T N1.7 on 2 LIBERO-Spatial tasks. Unseen synonyms keep the correct bowl choice, but completion is 67.6% vs 100%. Pasting the other landmark's tokens before the connector flips choice. Retraining only the connector on diversified words repairs completion.
  - assumption: Choice is decided at the connector; completion still uses language tokens downstream
  - endpoint: Closed-loop object choice and completion, separately
  - open: One model, two tasks. No small or pooled-text policy. No paraphrase beyond landmarks.
  - contradicts: arXiv:2603.28301 (failures read as early wrong-object/planning divergence)
- arXiv:2611.22395 (2026-11) CoBoVLA: Decoupling Language from Action with Discrete Codes for Robust and Interpretable Robot Manipulation
  - result: The 250M model reached 81.1% across 4,092 unseen paraphrases. On matched episodes it scored 78.5% against 36.5% for paraphrase-tuned SmolVLA. Success was 91.0% with correct instruction codes and 27.2% otherwise.
  - assumption: A discrete instruction code can guide a visual planner and language-independent actor.
  - endpoint: Closed-loop LIBERO-Goal and LIBERO-Para success.
  - open: Whether correct codes suffice when the named object and its training position are crossed at Pi deployment cost.
- arXiv:2609.25562 (2026-09) IndustrialVLA-Bench
  - result: Clean→Para drop π0.5 25.19 pp; Plus-language rank ≠ Para rank
  - endpoint: pp
  - open: unverified beyond snippet
  - contradicts: using LIBERO-Plus Language as a paraphrase measure
- arXiv:2609.30913 (2026-09) Causeway: Restoring Task Accessibility for Instruction Switching in VLA Policies
  - result: Across 71 cross-object pairs, three switch timings and three architectures, reported success rose from 3–26% for a bare switch to 47–65% with Causeway.
  - assumption: A prior task can move the robot into a state from which the newly requested task is hard for the policy to access.
  - endpoint: Closed-loop completion after changing the requested object on LIBERO-Goal.
  - open: The task changes at the switch. Equivalent paraphrases preserve the intended object.
- arXiv:2607.25487 (2026-07) CoTinyVLA
  - result: 0.9B student on LIBERO-Plus; removing paraphrase augmentation costs 12.3 pts on the Language axis only
  - assumption: language robustness comes from augmentation, not the teacher
  - endpoint: LIBERO-Plus per-axis success
  - open: inheritance of teacher robustness
- arXiv:2603.28301 (2026-03) LIBERO-Para
  - result: π0.5 97.6→71.4; VLA-Adapter 98.2→46.3; object paraphrase costs 19.8–51.0 pp; 79.5–95.5% of failures are planning-level
  - assumption: LIBERO-Goal shared initial state
  - endpoint: SR %, PRIDE
  - open: sim only; one axis at a time; no model <0.6B

## Searches already made

- LIBERO small policies paraphrases counterfactual grounding paired language intervention; Anchor-Align Spatial position swap; MicroVLA seqGRU role-swapped instructions -> Order sensitivity, target grounding and closed-loop completion are distinct endpoints.
- paraphrase robustness VLA LIBERO 2026 -> no ≤0.3B model tested
- VLA distillation small student instruction paraphrase robustness inherits teacher language generalization LIBERO-Plus December 2026 -> student vs teacher paraphrase inheritance untested
- LIBERO paraphrase, synonym canonicalization, mid-execution instruction switching and trajectory divergence -> Published work already separates lexical sensitivity from several physical causes of failed instruction switches. The project's 29/30 paraphrase-trained score alone does not distinguish semantic transfer from learning the tested forms.
- after:2026-12-11 VLA robot LIBERO paraphrase grounding jitter latency grasp delay benchmark -> No newer primary study resolving the matched-lift comparison surfaced.
- VLA object synonym paraphrase failure text encoder embedding small policy December 2026 -> choice-vs-completion split tested on one 3B-class model, two tasks; no small/pooled-text student
- after:2026-11-15 LIBERO robot paraphrase source destination noun role reversal correct pickup wrong placement intervention distillation PRO action grounding swap -> CoBoVLA supplies a stronger compact-model grounding baseline than frontier B lists. Its executed paraphrase result rules out proposing small-model paraphrase success alone as a gap.
- "CoBoVLA" oracle ground truth step codes intervention execution paraphrase corrected codes after:2026-11-17 -> The paper already separates instruction codes, planning and execution. The supplied evidence gives no distinct matched-cost contest against that account.
