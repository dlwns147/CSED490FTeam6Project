I now have everything I need for the Phase C synthesis. Writing the merged result below.

---

# Phase C Synthesis — Thread T02, Iteration 8 (Stage S1 Diagnose): Is the paraphrase command identifiable from text alone?

## Summary

Both candidates propose the same highest-value diagnostic — a blinded reader panel on 360 held-out LIBERO-Plus Spatial paraphrases where readers mark every compatible command before giving a forced best choice — and this convergence is strong. Only candidate B adds the near-free re-score of saved selector embeddings (C-0032/C-0033/C-0034 triage), which both reviews affirm as the highest-ROI secondary test and was explicitly wanted from the previous iteration's decision. Only candidate A adds a fresh text-only control arm in the image experiment, which both reviews identify as essential to avoid confounding the image benefit with regression to unanimity on a selected subset. After incorporating both contributions and bounding the dispute about how to interpret model-reader failures, the merged result is a coherent three-step diagnostic with the first two steps runnable in parallel at essentially zero board cost.

---

## 1. Convergent

**The core diagnostic: blinded reader panel on 360 paraphrases.**
Both candidates converge on the following design. Give R ≥ 3 independent, mutually blinded readers each of the 360 off-panel LIBERO-Plus Spatial paraphrases together with all 10 canonical candidate commands in randomized order — the same inputs the off-board selectors received in E-0018 (off-board command selection, bge-base 0.79, all-MiniLM 0.63, gte-Qwen2 0.38 exact accuracy; none exceeded the 0.95 board-eligibility bar). [OBS:context/latest_results.md] Each reader: (a) marks the complete set of candidates compatible with the wording, allowing "none"; (b) gives one forced best choice; (c) quotes the phrase or logic justifying the judgment. Readers are blinded to the task identifier, the benchmark key, the selector output, the robot outcome, and each other. No glossary, images, or correctness feedback in this primary pass. Keep the 30-cell board panel untouched throughout. [INFER]

**Primary metric: unanimous unique recovery (U_text).**
Count an item as uniquely recovered only when all R readers independently mark the keyed command as their sole compatible choice. Report U_text over all 360 items, broken down by bge-base-correct vs. bge-base-error items (error items ≈ 75 at the 79% rate), and by the 240-train / 120-test split. Report secondary statistics: Fleiss' κ on the compatible-set labels, forced-choice exact accuracy (benchmark: 0.79 on the same 360 items from E-0018), key-inclusion rate (key ∈ reader's compatible set), and the fraction of items where ≥ 2 commands are unanimously compatible (the ambiguity candidates feeding the image arm). Cluster all uncertainty intervals by base task. [INFER]

**Three-step dependency structure: P1 partitions items; P2 and P3 depend on its labels.**
Items P1 identifies as text-recoverable (high U_text: all readers mark only the key) are the valid input for P2 (embedding re-score and error triage; tests C-0032/C-0033/C-0034). Items P1 identifies as text-ambiguous (≥ 2 unanimously compatible commands) are the valid input for P3 (image arm; tests C-0031 vs. C-0035). Applying P2's selector-mechanism labels to text-ambiguous items, or P3's scene-dependence label to text-recoverable items, is a category error. [INFER]

**Routing unanimously wrong answers to T03/C-0036.**
Items where all readers independently agree on the same non-key command and provide a justified reason are routed to thread T03's record-mismatch investigation (C-0036 — record mismatches inflate command-selection errors), not counted as text-ambiguous or text-recoverable here. [OBS:STATE.yaml] [INFER]

**Cross-thread consequence.**
If P1 shows that a material fraction of selector errors involve text-ambiguous items (U_text low, ≥ 2 valid commands unanimously), that recontextualizes the E-0006 board comparison (BCall 22 vs. TurboVLA 29 of 30 Language cells) and the main thread's plan to train a stronger text encoder: the Language-family gap would be partly a benchmark property rather than a fixable model deficiency. The main thread should hear this result before committing further resources to paraphrase-training. [OBS:context/latest_results.md] [INFER]

**Cost.** ≤ 2 GPU-h if readers are local models on GS11; 0 board-hours. Well under the CHARTER ≤ 12 GPU-h/experiment cap. [OBS:CHARTER.md] [INFER]

**Known-answer sanity check (convergent).**
Positive control: inject the 30 E-0017 (board instruction comparison) canonical commands, which are by construction the uniquely correct command for their scenes; must yield U_text ≈ 1.0 — if not, the protocol is broken. [OBS:context/latest_results.md] [INFER]

---

## 2. Divergent

**B only: Embedding re-score and error triage (P2), ≈ 0 GPU-h** [retained by review_of_A as the highest-ROI secondary test; accepted with scope narrowing by review_of_B]

The saved E-0018 embeddings and predictions can be reused at essentially no compute to triage the three selector-limited mechanisms. Two sub-analyses:

(a) *Fixed-embedding re-score*: holding the saved bge-base / all-MiniLM / gte-Qwen2 embeddings and the 10 candidates per item fixed, evaluate a small set of preregistered alternative scoring rules — per-task mean-centred cosine; leave-task-out logistic re-ranker trained on 240-train, scored on 120-test — against the original top-1 cosine; primary metric is held-out exact-command accuracy and the paired per-item recovery rate on bge-base error items. [INFER]

(b) *Error-pattern triage*: tabulate the saved wrong predictions for the inverse-choice rate (selector picks the command with target and landmark roles swapped), role-reversal consistency, and recurring object-phrase substitutions that appear in ≥ 3 errors. This triage narrows which items are worth targeting with controlled mechanistic experiments (matched wording edits, role-reversal pairs) in a later stage; it cannot by itself confirm any mechanism (see §4). [INFER]

P2 can be launched in parallel with P1 (the existing E-0018 artifacts suffice); its mechanistic interpretation is only valid on the text-recoverable items P1 identifies, so per-item labels should be held until P1 output arrives.

Known-answer sanity check (P2): plant a synthetic embedding set where the alternative score separates the key but top-1 cosine does not (inject a controlled per-task offset) and confirm the pipeline reports recovery; plant known role-reversed pairs and confirm the inverse-choice detector flags them. [INFER]

**A only: Fresh text-only control arm in the image experiment** [retained by both reviews as essential; B's image arm lacks it and was listed as a fatal flaw by review_of_B]

In the image arm (P3), the per-item image benefit must be measured against fresh text-only readers on the same items, not against the original P1 readers. The reason: items are selected for P3 because P1 showed initial non-unanimity; a fresh sample of text-only readers will often converge on the key more than P1's readers simply by chance (regression to the mean on a selected subset). Without this control, U_image − U_text conflates the genuine image effect with this selection artifact. The correct design: for each P3 item, assign three fresh readers to text-only and three to text + image, randomly balanced, with no reader seeing any item twice. The primary estimate is the paired difference in U_image − U_text on the same items, clustered by base task. [INFER]

**A only: Planted "striped-bowl" control for the image arm** [retained by review_of_A as a correctly specified sanity check that tests both outcomes of interest]

For P3: construct two planted scenes using a "pick the striped bowl" paraphrase with left-bowl and right-bowl candidates. Scene A has only the left bowl striped (one compatible command); Scene B has both bowls striped (two compatible commands). Expected compatible-command sets differ, so this checks that the instrument can both resolve ambiguity with an image (Scene A) and preserve it when two valid referents remain visible (Scene B), which is the C-0035 signature. [INFER]

---

## 3. Conflicts

| Disputed inference | Both candidates' positions | Cheapest resolving action and cost |
|---|---|---|
| **Can model-reader failure definitively establish text insufficiency?** B argues that because a strong model reader is far stronger than the deployable 12M-budget selectors, model-reader failure is strong evidence the text is insufficient; no text-only method can reach eligibility on that item. Review_of_B argues the opposite: different models share the same blind spots and can agree on the wrong command by guessing the more familiar choice; unanimous model-reader failure is therefore not a proof of text ambiguity. A's formulation implicitly assumes human readers (matching C-0029's exact wording) but leaves reader identity undefined, so avoids the problem without solving it. | B: asymmetric-epistemics framing (reader failure → insufficient; success → upper bound only). A: implicit human readers, "0 GPU-hours," "human-recoverable" ledger label. | **Accepted bounded position:** model-reader failure on an item is treated as a strong signal of text ambiguity, not a definitive proof; it narrows the set of items where additional evidence is needed. Human PI spot-checks on the boundary items (items where ≥ 2 distinct model families mark ≥ 2 compatible commands but do not fully agree) are reserved as a cheap verification step before making ledger status updates. The measured quantity is stated precisely as *model-reader text identifiability*, not *human text identifiability*. No ledger entry claims "human-recoverable" on the basis of model-reader evidence alone. This check costs one PI checkpoint and zero GPU-hours. |

---

## 4. Dropped

- **B's image arm without fresh text-only control arm.** B's Proposal 3 compares fresh image-readers' U_image against P1's original text readers on a subset selected for initial non-unanimity. Both reviews identify this as a fatal flaw: on the selected items, unanimous unique text-only recovery is zero by construction (that was the selection criterion), so any U_image > 0 looks like a positive image effect even from pure fresh-reader variance. Replaced by A's paired fresh-text-only vs. fresh-text-plus-image design. [INFER]

- **A's implicit human readers and "0 GPU-hours" claim.** A never specifies who the readers are, lists "0 GPU-hours" as the cost, and labels the result "human-recoverable." All three are unsupported: model inference is not free; the loop's available readers are models, not humans; and "human-recoverable" cannot be established by model-only evidence. Reader identity and cost must be stated explicitly. [INFER]

- **B's framing of P2 as mechanistically confirming C-0032/C-0033/C-0034.** Review_of_B correctly notes that a fixed-embedding re-score gain alone confirms that a scoring rule can recover the distinction, not that the original rule "misses" it in the C-0032 sense; and that tabulating object-phrase substitutions and inverse choices does not confirm C-0033/C-0034 without controlled wording edits or role-reversal pairs. P2 is retained as a *triage and narrowing* tool that identifies items worth targeting with controlled experiments later; it does not confirm any mechanism on its own. [INFER]

- **B's stale budget figure ("$62.55 used").** STATE.yaml records usd_used: 75.797. Minor error; no effect on any design. [OBS:STATE.yaml]

---

## 5. Ranked shortlist

| Rank | Experiment | Hypotheses targeted | Expected output | Justification |
|---|---|---|---|---|
| 1 | P1: Blinded model-reader panel on 360 paraphrases (≤ 2 GPU-h) | C-0029 directly; produces per-item labels for all T02 hypotheses | U_text; per-item text-recoverable / text-ambiguous partition; reader κ | Only test that answers C-0029 head-on; precondition for valid use of P2 and P3; near-zero cost; previous iteration designed toward exactly this measurement; zero board-hours. |
| 2 | P2: Embedding re-score and error triage on saved E-0018 artifacts (< 0.1 GPU-h) | C-0032; triage signals for C-0033/C-0034 | Held-out accuracy under alternative scoring; inverse-choice rate; object-phrase patterns | Near-zero cost; reuses existing artifacts; runs immediately in parallel with P1; pinpoints which error type to target with controlled experiments; interpretation gated on P1 labels. |
| 3 | P3: Image-assisted reader arm on P1-flagged ambiguous items (≤ 3 GPU-h; depends on P1 and image availability) | C-0031 (scene resolves reference) vs. C-0035 (distinction absent even with scene) | Paired difference U_image − U_text; resolving scene facts or persisting dual referents | Only valid after P1 partitions; uses correct paired fresh-text-only control arm; directly tests the highest-prior hypothesis (C-0031) against C-0035; image availability must be verified first. |

---

## 6. Knowledge updates

No new claims are added this iteration; C-0031 through C-0036 were added in iteration 7 and all remain in `hypothesized` status — no new evidence changes them. No external papers were cited by either candidate, so no refs-jsonl or matrix-csv entries are needed.

```concept
flowchart LR
  Para["paraphrase + 10 candidates"] --> Panel["blinded readers\n(mark compat. set, changed)"]
  Panel --> Recov["text-recoverable items"]
  Panel --> Ambig["text-ambiguous items"]
  Recov --> AltScore["alt. scoring rule (changed)"]
  Ambig --> ImgArm["+ scene image (changed)\nvs. fresh text-only arm"]
```

---

~~~prereg
# Preregistration — Blinded reader identifiability panel on 360 paraphrases

**Thread:** T02 — "Is the paraphrase command identifiable from text alone"
**Stage this prereg feeds:** S1 → data for S8
**Hypotheses targeted:** C-0029 (paraphrase identifiability); per-item partition for C-0031/C-0032/C-0033/C-0034/C-0035
**GPU-h estimate:** ≤ 2 GPU-h (R ≥ 3 model readers × 360 items × ~1–2k tokens on GS11)
**Board-h estimate:** 0

## Setup

Data: the 360 off-panel LIBERO-Plus Spatial paraphrases (all variants outside the 30-cell board panel) with the 10 canonical candidate commands per task from the existing `rt_gate/spatial_lang_split.json` split (seed 20261202; 240 train / 120 held-out test).

Readers: R ≥ 3 independent model readers drawn from at least two distinct families (e.g., one instruction-tuned model and one chain-of-thought variant from a different family). Each reader is given: the paraphrase, a randomized list of the 10 candidate commands, and instructions to: (a) mark every candidate compatible with the paraphrase, allowing "none"; (b) give one forced best choice; (c) quote the phrase or logic justifying the judgment. Readers are blinded to the task identifier, benchmark key, selector output, robot outcome, and each other.

No glossary, no images, no feedback in this primary pass. The 30-cell board panel is not touched.

## Primary metric

**U_text**: the fraction of 360 items on which all R readers independently mark only the keyed command as their sole compatible choice (unanimous unique recovery). Report U_text: overall; on bge-base error items (≈ 75); on bge-base correct items. Report secondary statistics: Fleiss' κ on compatible-set labels; forced-choice exact accuracy (benchmark: bge-base 0.79 on the same 360 items from E-0018 [OBS:context/latest_results.md]); key-in-set rate; fraction of items with ≥ 2 unanimously compatible commands. Cluster all intervals by base task.

## Predictions under each hypothesis

| Hypothesis | U_text on bge-base error items | ≥2-command-unanimous rate | Reader κ |
|---|---|---|---|
| C-0031 or C-0035 (ambiguity family) | low (< 0.5) | high | low–moderate |
| C-0032/C-0033/C-0034 (selector-limited) | high (> 0.7) | low | high |
| C-0036 (record mismatch) | n/a (routed to T03) | — | — |

A high U_text on error items means the information is in the text and the selector is the bottleneck. A low U_text means text-only methods cannot recover those items, and they feed P3.

## Sanity checks

- Positive control: inject the 30 E-0017 canonical commands; must yield U_text ≈ 1.0 — otherwise the protocol is broken.
- Negative control: inject synthetic items created by deleting the distinguishing relation word so that two commands become genuinely compatible; every reader must mark ≥ 2 compatible.
- Both controls must pass before benchmark judgments are accepted.

## Routing

- Items where all readers agree on the same non-key command with justification: route to T03/C-0036.
- Items with ≥ 2 unanimously compatible commands: flag for P3, pending image availability check.
- Items with high U_text on bge-base errors: flag as text-recoverable; valid input for P2.

## Measured quantity and reader-identity note

The measured quantity is *model-reader text identifiability*, not *human text identifiability*. Model-reader failure is treated as a strong signal of text ambiguity (a reader stronger than any deployable 12M-budget selector cannot recover the key) but not as proof; human PI spot-checks are reserved for items near the decision boundary.

## Ledger consequences after audit

- U_text ≥ 0.80 on error items: C-0031/C-0035 weakened toward *park*; C-0032/C-0033/C-0034 remain live for P2 follow-up.
- U_text ≤ 0.50 on error items: C-0031/C-0035 remain live; P3 triggered; main-thread Language-gap narrative may need revision before further paraphrase-training investment.
- Status updates to `supported` or `refuted` require the synthesis + audit path, not this design alone.

```predictions
U_text_error_items:
  high_threshold: "> 0.70"
  low_threshold: "< 0.50"
ambig_rate:
  metric: "fraction of 360 items with >= 2 unanimously compatible commands"
reader_kappa:
  metric: "Fleiss kappa on compatible-set labels across R readers"
forced_choice_accuracy:
  metric: "fraction of 360 items where forced-choice top-1 equals key"
  baseline: "bge-base 0.79 on the same 360 items (E-0018)"
```
~~~

~~~prereg
# Preregistration — Fixed-embedding re-score and error-pattern triage

**Thread:** T02 — "Is the paraphrase command identifiable from text alone"
**Stage this prereg feeds:** S1 → triage data for S8; mechanistic interpretation gated on P1 labels
**Hypotheses targeted:** C-0032 (scoring-rule loss), C-0033 (object-description sensitivity, triage only), C-0034 (relational-role confusion, triage only)
**GPU-h estimate:** < 0.1 GPU-h (CPU + at most minutes of re-encoding on GS11)
**Board-h estimate:** 0

## Setup

Reuse the saved E-0018 outputs: embeddings for the 360 paraphrases and 10 candidates per task (from bge-base, all-MiniLM, gte-Qwen2), saved predictions, and `rt_gate/analysis/p_canon.py`. Re-encode missing embeddings if any are absent (minutes on GS11).

## Part A: Fixed-embedding re-score

Hold the saved embeddings and candidate set fixed. Evaluate two prespecified alternative scoring rules against the original top-1 cosine:
1. Per-task mean-centred cosine (subtract the centroid of the 10 candidate embeddings from both query and candidate before computing similarity).
2. Leave-task-out logistic re-ranker trained on the 240-train items, scored on the 120-test items only (held-out).

Primary metric: held-out exact-command accuracy, reported as point estimate and 95% bootstrap interval clustered by base task. Secondary: paired per-item recovery rate on bge-base error items (fraction of bge-base errors where the alternative rule scores the key first).

## Part B: Error-pattern triage

On all saved wrong predictions from bge-base:
- **Inverse-choice rate**: fraction of errors where the selector chose the command with target and landmark roles swapped relative to the key.
- **Role-reversal consistency**: for items where both the key and its role-reversed counterpart are among the 10 candidates, record whether the selector consistently repeats the inverse choice.
- **Object-phrase tabulation**: group errors by the object-phrase type in the paraphrase; flag phrases appearing in ≥ 3 errors as candidates for C-0033 controlled edits in a later stage.

## Predictions under each hypothesis (on text-recoverable items from P1)

| Hypothesis | Re-score recovers error items? | Inverse-choice rate elevated? | Recovery concentrates on object-phrase patterns? |
|---|---|---|---|
| C-0032 (scoring loss) | yes | not specifically | no |
| C-0033 (description sensitivity) | partial or no | no | yes |
| C-0034 (role confusion) | no | yes | no |
| C-0031/C-0035 (ambiguity) | no | no | no |

Rows are distinguishable, so the triage separates the three mechanisms and provides a check that ambiguity items show the all-no signature.

## Sanity checks

- Plant a synthetic embedding set where the alternative score separates the key but top-1 cosine does not (inject a controlled per-task offset); confirm the pipeline reports recovery.
- Confirm random-label items score ≈ 0.10 chance accuracy under both rules.
- Plant known role-reversed pairs; confirm the inverse-choice detector flags them.

## Interpretation scope

Mechanistic claims (C-0032 supported, C-0033/C-0034 supported) require a subsequent controlled experiment with matched wording edits or verified role-reversal pairs. This triage narrows which items are worth targeting; it does not confirm any mechanism on its own. P2 results are only interpreted on the text-recoverable items P1 identifies.

## Ledger consequences after audit

- Positive held-out re-score gain: C-0032 moves toward *supported* pending audit; a direction for a low-compute scorer is opened.
- Null held-out gain: C-0032 (this scoring rule) refuted per its own falsifier.
- Elevated systematic inverse-choice rate: flag C-0034 for a controlled role-reversal experiment in S3.
- Object-phrase pattern concentration: flag C-0033 for a controlled simplification experiment in S3.

```predictions
held_out_accuracy_alt_score:
  metric: "exact-command accuracy on 120-test items under each alternative rule"
  baseline: "bge-base top-1 cosine approximately 0.79 on 360 items (E-0018)"
inverse_choice_rate:
  metric: "fraction of bge-base errors with the role-reversed command chosen"
  triage_flag_threshold: "> 0.20"
object_phrase_flag_count:
  metric: "number of distinct object-phrase types with >= 3 errors each"
```
~~~

~~~prereg
# Preregistration — Image-assisted reader arm on text-ambiguous subset

**Thread:** T02 — "Is the paraphrase command identifiable from text alone"
**Depends on:** P1 (blinded reader panel) — use its text-ambiguous item list as input
**Stage this prereg feeds:** S1 → data for S8
**Hypotheses targeted:** C-0031 (scene resolves ambiguous reference) vs. C-0035 (distinction absent even with scene)
**GPU-h estimate:** ≤ 3 GPU-h (render ≤ 120 items × 2 views + vision-reader pass); 0 board-hours
**Board-h estimate:** 0

## Eligibility gate (must run before allocating readers)

1. Verify that the sim renderer used for the g345b camera dumps can render matched Spatial-variant init states.
2. For each P1-flagged ambiguous item (≥ 2 unanimously compatible commands in P1), confirm the render clearly shows the relevant objects, landmarks, and relations (occlusion-free from at least one camera view).

Items failing the visibility check are excluded and reported as inconclusive (not as evidence for either C-0031 or C-0035). Report the eligible count over all P1-ambiguous items.

## Setup

For each eligible P1-ambiguous item, render the matching init-state scene at both camera views. Assign six fresh readers per item in two balanced arms:
- **Text-only arm** (3 fresh readers): same paraphrase + 10 candidates, no image.
- **Text + image arm** (3 fresh readers): same paraphrase + 10 candidates + both rendered views.

No reader sees any item twice; no reader participated in P1 for the same items. Same instrument as P1: mark all compatible commands, give a forced best choice, quote the resolving visual fact (image arm) or decisive phrase (text-only arm). An independent reviewer checks explanations blind to the key.

## Primary metric

**Paired difference U_image − U_text** on the same items (fraction with unanimous unique recovery in the text+image arm minus the text-only arm), with 95% intervals clustered by base task. For image-resolved items (unanimous flip): require the reader to identify the specific visible fact that eliminates the alternative. For unresolved items (both arms non-unanimous): require readers to give a valid referent for each of the ≥ 2 surviving commands.

## Planted controls

- **Striped-bowl positive control:** "pick the striped bowl," left-bowl vs. right-bowl candidates. Scene A: only left bowl striped → one compatible command; Scene B: both bowls striped → two compatible commands. The image arm must both resolve (Scene A) and preserve (Scene B) the ambiguity. This directly tests the C-0035 signature.
- **P1-unique-item invariance check:** items P1 already uniquely resolved must remain uniquely resolved in the fresh text-only arm (image must not break a clear text item).

## Predictions under each hypothesis

| Hypothesis | U_image − U_text on P1-ambiguous items | Residual multi-command rate |
|---|---|---|
| C-0031 (scene resolves reference) | large positive | near zero; readers name a specific resolving fact |
| C-0035 (omitted detail) | ≈ 0 | persistent; readers give a valid referent for ≥ 2 commands |

The two hypotheses make opposite predictions, so the test discriminates them.

## Ledger consequences after audit

- Large positive U_image − U_text with verified resolving facts: C-0031 moves toward *supported* pending audit; a deployable fix must use scene information, not text canonicalization alone.
- Near-zero U_image − U_text with persistent dual referents: C-0035 moves toward *supported*; those benchmark items are genuinely underdetermined and should be reported/excluded.
- Mixed results: record per-item labels; different mechanisms may apply to different items in the same panel.

```predictions
U_image_minus_U_text:
  metric: "paired difference in unanimous unique recovery rate on P1-ambiguous items"
  C0031_signature: "> 0.3 on eligible items with identified resolving scene facts"
  C0035_signature: "< 0.1 with >= 2 valid referents identified per persistent case"
eligible_items:
  metric: "count of P1-ambiguous items passing the visibility gate"
  denominator: "all P1-flagged ambiguous items"
```
~~~

---

~~~brief
**What changed.** This iteration converts a single selector-accuracy number (79% on 360 paraphrases, below the 95% board-eligibility bar) into a plan for a per-item partition: which commands can be recovered from text alone, which need a scene image, and which may be genuinely ambiguous even in a clear scene.

**Question.** Can an independent reader uniquely recover the intended robot command from a held-out paraphrase and ten choices, without seeing the robot scene?

**Result.** Three ranked off-board experiments, the first two runnable in parallel: (1) a blinded model-reader panel on all 360 paraphrases where readers mark every compatible command before giving a forced best choice; (2) a fixed-embedding re-score and error-pattern triage on the existing selector embeddings at near-zero compute; (3) an image-assisted arm on the text-ambiguous subset, with a fresh text-only control arm included to avoid confounding image benefit with second-reading effects. Experiment 3 depends on experiment 1 and requires confirming scene rendering availability.

**Why we think so.** Reasoning from prior measurements only: the best selector scored 79% on 360 paraphrases and only 1 of 8 wrong retrievals succeeded on the board, so selector accuracy matters. Whether the remaining 21% error rate reflects text ambiguity or a fixable selector limitation is unknown.

**What would prove it wrong.** If readers uniquely recover the key on nearly all selector-error items, text ambiguity is a minor explanation and the focus should shift entirely to the selector mechanism.

**Disagreements.** One reviewer argued that shared model-reader failures cannot definitively establish text ambiguity (models share blind spots and may guess familiar commands). The synthesis accepts this: model-reader failure is treated as a strong signal but not definitive; human spot-checks are reserved for boundary items before any ledger status update.

**Next.** Run experiments 1 and 2 in parallel (roughly 2 GPU-hours combined, zero board-hours), then analyze results.
~~~

---

## Vote reasoning

P1 (blinded reader panel) and P2 (embedding re-score and error triage) have been preregistered in this synthesis and will enter the queue as this thread's pending experiments. P1 is the per-item partition that all five T02 hypotheses (C-0031 through C-0035) depend on; no additional hypothesis sharpening in S3 is productive without knowing which items are text-recoverable vs. text-ambiguous. P2 runs at essentially zero cost in parallel and its interpretation is gated on P1 labels. P3 is preregistered but gated on P1 output and image availability; it will not start until P1 completes. No new problems or hypotheses are uncovered by this iteration that would justify branching further. The right next stage is S8: wait for P1 and P2 results, then analyze to advance C-0029 and partition the five child hypotheses. The S8 guard ("results in this thread's inbox or this thread's experiments queued/running") is satisfied once the preregistrations land in mine_pending.

```vote
next: S8
focus: [C-0029, C-0031, C-0035]
reason: "P1 (blinded reader panel on 360 paraphrases) and P2 (embedding re-score and error triage on saved E-0018 artifacts) are now preregistered; waiting for their results to partition the language gap into text-recoverable vs. text-ambiguous items before advancing hypotheses C-0031 through C-0035."
est_cost_gpu_h: 2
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