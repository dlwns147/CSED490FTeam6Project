**Prefer B for C-0029, the question of whether a reader can recover the intended robot command from a paraphrase and ten candidate commands.** B gives readers the original inputs and asks which choices the wording permits, so a correct guess can be distinguished from a uniquely justified answer. [OBS:candidates/B.md] A contributes a useful hypothesis about how a selector ranks commands, but its glossary-assisted reader test cannot establish what readers could recover from the original inputs alone. [INFER] Confidence in that design judgment is high. The cause of the selector errors remains open because the supplied results contain no matched human judgments. [OBS:context/latest_results.md]

## Candidate A

- **Fatal flaws.** A gives readers a glossary in its primary text-only condition, then treats high recovery as grounds to rule out missing scene information. A glossary can supply the very description-to-name mapping under investigation. In the image follow-up, A also treats persistent reader disagreement with the answer key as label noise. An incomplete description, an occluded landmark, or a reader mistake could produce the same result with a correctly recorded key. Both flaws invalidate the proposed decision rule. [INFER]
- **Evidence problems.** E-0018, the off-board command-selection experiment, reports 79% exact-command accuracy for bge-base on 360 off-panel paraphrases against a 95% eligibility threshold. The log documents neither the claimed glossary nor an independent vocabulary test for the seven-billion-parameter chooser. Its 72% score therefore cannot establish that it understood the vocabulary and failed at composition. [OBS:context/latest_results.md] E-0017, the board comparison on 30 language variants, recorded 30 successes with the intended commands and 24 with raw paraphrases. That difference shows the value of supplying the command on those trials. It does not identify the source of each selector error. [OBS:context/latest_results.md] [INFER]
- **Fixable weaknesses.** A proposes classifying saved wrong choices as object-name errors or relation errors. When choices differ by spatial relation, misunderstanding an object description can produce exactly the same wrong choice as misunderstanding the relation. A controlled wording pair is needed to distinguish those explanations. Likewise, restricting choices to objects present in a scene supplies new information and must be evaluated separately from changing the decision rule on fixed text embeddings. [INFER]
- **Unique value.** Preserve the distinction between information encoded in a frozen text embedding and information recovered by the existing similarity score. A prespecified alternative scoring rule, evaluated on held-out paraphrases with the same ten candidates, could show that the embedding retained information the original score missed. Failure of one alternative rule would leave that question open. [INFER]
- **Clarity.** “Near ceiling” and “large image lift” need explicit metrics. A reader’s forced-choice accuracy, the fraction of items for which only the keyed command fits, and the change after adding an image answer different questions. The 95% threshold applies to selector eligibility for board testing. [OBS:context/latest_results.md] [INFER]

## Candidate B

- **Fatal flaws.** None identified. The first measurement directly addresses the stated question, and its interpretation remains useful even if the image follow-up proves infeasible. [INFER]
- **Evidence problems.** The reported selector and board scores match the results log. B correctly describes the five lexical cases among eight simulation-reproducible policy failures as indirect evidence about selector errors. It also treats a selector script crash as insufficient evidence of a wrong answer key. One prerequisite remains unverified: the log does not establish that a corresponding, sufficiently clear scene image is available for every off-panel paraphrase. [OBS:context/latest_results.md]
- **Fixable weaknesses.** Use a fresh, blinded **text-only** reader group on the same items selected for image follow-up. Selecting items because the first readers disagreed can produce greater agreement on a second reading even without an image. Also check that each proposed reversal of object roles has a valid answer among the ten commands before counting a selector failure. The full first pass requires 1,080 reader–item judgments for 360 items at three readers per item, so annotation time matters even at zero graphics-processing-unit hours. [INFER]
- **Unique value.** Recording all compatible commands, including “none,” alongside a forced choice separates ambiguity from guessing. B also distinguishes omitted wording from an answer-key error: readers can demonstrate two valid interpretations by identifying both referents, whereas a scoring error requires tracing the source command to a specific mismatched record. These checks support different conclusions even when aggregate accuracy is identical. [INFER]
- **Clarity.** Define how three reader responses produce the primary item score. For example, reserve “unanimously unique” for items where all three independently select the keyed command as the sole compatible choice, and report split judgments separately. A reader who includes the key among two plausible commands has supplied evidence of compatibility, a different outcome from unique recovery. [INFER]

## Head-to-head judgment

B offers the stronger next experiment because its first pass preserves the selector’s information and measures ambiguity directly. Retain A’s fixed-embedding scoring test for the subset where readers uniquely recover the intended command and the selector fails. That sequence keeps the human and model questions independently interpretable. [INFER]

```verdict
preferred: B
fatal:
  A:
    - "The glossary-assisted reader test cannot establish recoverability from the selector's original inputs."
    - "Persistent reader disagreement with an image cannot establish answer-key noise."
  B: []
fabrication_suspected:
  A: []
  B: []
```