## Round 29 — Observation

**Use the idle Pi first to test whether a verified canonical instruction rescues BCall on the same Language cells.** The proposed deployment fix is to retrieve that instruction from the user’s wording with a frozen off-board sentence encoder, then give FiLM the exact 1024-dimensional CLIP vector BCall learned with. The intervention changes one input to the deployed policy and gives us a direct test of why it works.

| Audit | Evidence | Verdict |
|---|---|---|
| E-0015 | π0.5 lifted and placed the other bowl under the counterfactual instruction in 6/10 layouts. In layouts 0, 2 and 8 it lifted the usual bowl on all ten trials. Layout 4 was ambiguous. | Accept the six layouts for testing canonical relation following. The other-bowl placement record matters because the environment success flag scores the original target. |
| E-0016 | On the six accepted layouts, frozen BCall already switched correctly on 25/30 pairs, \(C=0.83\). Crossed training reached 0.93. Its gain over the matched control was +0.10 [0.00, +0.30], below the +0.15 margin. Nominal retention was −0.03 [−0.20, +0.10], missing the −0.05 lower-bound gate. All three heads scored 0.45 on transfer layouts. | Uphold **not qualified**. Familiar wording can select the other bowl on the accepted layouts. Whether unfamiliar wording explains the board failures is still open. |
| Q-Pi40 | Across 210 paired Spatial cells, 12M BCall scored 172/210 and 216M BC-adapted TurboVLA 166/210. BCall − Turbo was +2.9 points [−2.9, +8.6], with 24 BCall-only and 18 Turbo-only successes. Camera was 25/30 vs. 17/30. Language was 22/30 vs. 29/30, with remote π0.5 also at 29/30. | **Competitive** under the registered −5-point margin. The interval spans zero. The Language result motivates a text intervention, but the full-policy comparison cannot isolate Turbo’s encoder. |
| E-0013 | On 272 matched reset frames, E-0010’s decorrelated Object head retained \(C_{\rm plan}=0.84/0.81\) through both Hailo camera views. Float-to-HEF differences were ≤0.008 across tested heads and layouts. | Accept transfer of the **reset-plan name response**. Closed-loop Spatial paraphrase handling is a separate endpoint. |

## Research Gap

The intended canonical replay in g372 fed **identical text** to both arms. Of the eight board failures, five reproduced in float sim. Three used descriptive object or landmark names, including “darkhued rounded container” and “timber storage unit.” Two wrapped “next to the ramekin” in conversational language. The other three succeeded in sim. Four of the eight board failures involved a wrong-object lift.

The missing measurement is a within-cell change in first lifted object and final placement when **only the wording vector changes**. This is especially important for “next to the ramekin,” where even familiar words can leave a difficult spatial discrimination.

## Hypothesis

For Spatial commands already represented in BCall’s training vocabulary, some paraphrases land outside the region of CLIP text space where FiLM produces the intended behaviour. A stronger sentence encoder may retrieve the correct full command even when direct CLIP encoding gives poor conditioning. Returning the familiar CLIP vector would then restore the policy’s learned response. The hypothesis predicts two observable events on a rescued cell: retrieval preserves the commanded relation, and the board finishes the task with that vector.

## Falsification

Use three arms with the same frozen Spatial checkpoint. **Raw** uses the actual instruction’s CLIP vector. **Canonical** uses an independently verified, meaning-equivalent training instruction. **Retrieved** selects an instruction automatically from text alone. Verify the variant-to-base mapping against the intended bowl, reference object, relation and destination. Log the literal strings and vector identities before rollout. A mapping that changes any of those roles is invalid for the canonical diagnostic.

If Canonical produces no net rescues on Q-Pi39, the card loses its proposed explanation for the observed gap. If Canonical rescues cells and Retrieved selects the wrong commands, the failure is semantic retrieval. If Retrieved supplies the exact Canonical vector and their outcomes diverge, examine paired repeat variability and board timing. If gains appear only on the inspected Q-Pi39 wording, the generalisation claim fails.

## Minimal PoC + Theory + Board

**Exact rule.** Build one catalog from all distinct canonical full commands used to train Spatial BCall. Freeze the catalog and one off-board sentence encoder, proposed here as `all-mpnet-base-v2`, before scoring either panel. For an exact canonical string, return its existing BCall vector. Otherwise, L2-normalize the sentence embeddings, select the catalog command with maximum cosine similarity to the input, and return its existing BCall vector with the original scale and preprocessing. Resolve exact ties by fixed catalog order. The retriever sees only the instruction. Task IDs, layout, images and evaluator mappings are reserved for scoring.

This is a nearest-neighbour test of **coverage of known commands**. A correct match puts FiLM exactly at a training input. A fluent but incorrect match can select the wrong bowl by confusing “on” with “next to” or exchanging landmark and target. Record the selected command, the runner-up and their cosine margin, and score role errors against the blinded canonical annotation. The real robot receives its instruction before the episode, so off-board encoding and caching are legitimate. The Pi looks up one 1024-dimensional vector at episode start and runs the 12M policy. Report preparation time separately from measured decision latency.

| Proposed board line | Paired design | Decision |
|---|---|---|
| Q-Pi39 Language, fingerprint `f99e35` | Run Raw and Canonical first on all 30 original cells, then Retrieved on the same cells. Use g339’s init 0, seed 5000, one episode per variant, E8 async, NFE4 and measured delay. Report all eight historical failures and any losses among the 22 historical successes. | Proposed PoC gate: Retrieved reaches **≥26/30** and gains **≥4 net successes** over contemporaneous Raw, closing at least four of the historical seven-success gap. |
| Held-out paraphrases | Lock 60 new cells before board scoring: six independently authored paraphrases for each of ten Spatial tasks, on pinned resets. Hold out wording templates and descriptive phrases. Include near-identical commands that change the relation or landmark and score each against its intended bowl. Run Raw and Retrieved on every cell. | Require **≥6 net successes out of 60** over Raw and a positive lower bound on the paired 95% interval, resampling by base task. |
| Deployment and mechanism | Interleave arm order within cell. Report treatment-only and Raw-only wins, first lifted object ID, named-bowl placement, median and p95 decision latency, and executed delay. | Advance only if both success gates pass and median board decision latency stays within the **~50 ms** budget. Report any interval spanning the target as inconclusive for that effect size. |

The panel size and gates above are proposed for registration. **29/30 is the measured reference, not a forecast.** The earlier Q-Pi31 paraphrase-rollout recipe remains the grounded alternative if a verified canonical vector still leaves substantial execution failures. Its Goal and LIBERO-10 board result was 70/90 combined. The canonical intervention costs no policy fit and determines whether Spatial needs one.