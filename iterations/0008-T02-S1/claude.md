I now have what I need. Writing my S1 (Diagnose) independent-phase output for thread **T02 — "Is the paraphrase command identifiable from text alone"** (scope C-0029; focus C-0029, C-0031, C-0035).

---

# S1 Diagnose — Thread T02 (C-0029): is the paraphrase command identifiable from text alone?

## Summary

The LIBERO-Plus Spatial "Language" gap is currently a single number (best off-board selector 0.79 exact-command accuracy on 360 held-out paraphrases, well under the 0.95 board-eligibility bar) that conflates two very different failures: paraphrases whose intended command *cannot* be recovered from the text at all (a benchmark property), and paraphrases that *can* be recovered but defeat the tested similarity/choice selectors (a fixable text-method property) [OBS:context/latest_results.md]. I propose three off-board, zero-board-hour diagnostics, ranked by information gain per GPU-hour. The decisive one (Proposal 1) measures, per item, whether independent blinded readers uniquely recover the keyed command from text alone; it partitions every selector error into "text-ambiguous" vs "text-recoverable" and so tells every downstream hypothesis in this thread where it is allowed to apply. Proposal 2 reuses the already-computed selector embeddings and saved predictions at ~0 GPU-h to separate the three text-recoverable mechanisms (scoring-rule loss C-0032, object-description sensitivity C-0033, relational-role confusion C-0034). Proposal 3 adds the matching scene image on the subset Proposal 1 flags as text-ambiguous, which is the only test that separates C-0031 (the scene resolves it) from C-0035 (it stays ambiguous even with the scene). I am moderately confident Proposal 1 is correctly specified and highly confident it is the highest-value next measurement; its main risk is the reader-identity confound, handled explicitly below.

## Shared setup and what already exists (read once, applies to all three)

- **Data.** 390 LIBERO-Plus Spatial language variants (paraphrases of the benchmark instruction), split by `rt_gate/spatial_lang_split.json` (seed 20261202) into 240 train / 120 held-out test / 30 board panel; E-0018 scored off-board canonicalizers on the 360 off-panel items (everything but the 30-cell board panel) [OBS:context/latest_results.md]. Each item is one paraphrase plus a benchmark "key" (the intended canonical command) and a candidate set of 10 canonical commands per task that differ only in the spatial relation, while the paraphrase rewrites the referring expression (e.g. "dark rounded container on the cooking appliance") [OBS:context/latest_results.md].
- **Prior selector numbers (the baseline every proposal is compared to).** Held-out exact-command accuracy: bge-base 0.79 [0.66, 0.90], Qwen2.5-7B-Instruct constrained chooser 0.72 [0.52, 0.89], all-MiniLM-L6-v2 0.63 [0.50, 0.75], gte-Qwen2-7B-instruct 0.38 [0.22, 0.53]; board-eligibility bar is 0.95 [OBS:context/latest_results.md]. On the board itself the same frozen 12M head solved 30/30 cells with the intended command, 24/30 with the raw paraphrase, and only 1/8 of the MiniLM wrong retrievals succeeded (E-0017) [OBS:context/latest_results.md].
- **Reusable artifacts.** `rt_gate/analysis/p_canon.py` produced the per-item exact-command scores with bootstrap CIs, so per-item selector predictions and the candidate-command strings are saved or trivially recomputable (encoding ~360 paraphrases + 10 candidates/task is seconds-to-minutes of GPU even for the 7B encoders) [OBS:context/latest_results.md][INFER]. Scene images for the variants are not yet confirmed to exist off-board; the Object panels were dumped with both camera views from the sim init states (g345b), so Spatial-variant scenes are renderable the same way but this must be verified before Proposal 3 [OBS:context/latest_results.md][INFER].
- **Not my scope.** C-0036 (apparent errors caused by a record/scoring mismatch) is owned by thread T03; I will *consume* its result (so I do not count a record artifact as a genuine selector error) but will not re-run its reconstruction [OBS:STATE.yaml].
- **Reader-identity confound (applies to Proposals 1 and 3).** C-0029 asks about "an independent human reader" [OBS:knowledge/claims.jsonl]. In this loop the automatable reader is a strong language model, not a human. I therefore state the quantity being measured precisely: *text-only identifiability by a strong, un-budget-constrained reader*. This is the decision-relevant quantity, and the epistemics are asymmetric: because such a reader is far stronger and less constrained than the deployable 12M-budget selectors, a reader **failure** to uniquely recover a command is strong evidence the text is insufficient (no text-only method will reach eligibility on that item), whereas a reader **success** shows the information is present in the text (an upper bound on what a better text method could do — not a guarantee it fits the board budget) [INFER]. The gold-standard human-reader confirmation is a cheap PI checkpoint reserved for items that sit near the decision boundary.

No proposal here re-proposes a graveyard item: G-0001–G-0014 concern the flow solver, deadline scheduling, feature-exchange (HEF), destination probes and the Object/slot line, none of which is the text-identifiability question [OBS:knowledge/graveyard.jsonl].

---

## Proposal 1 (top) — Blinded reader identifiability panel on the 360 held-out paraphrases (text only)

**1. Target.** C-0029 (is the intended command recoverable from text alone) directly; partitions the evidence space for C-0031/C-0035 (ambiguity) vs C-0032/C-0033/C-0034 (text-recoverable, selector-limited).

**2. What is measured.** Give each of R ≥ 3 independent, mutually blinded readers the paraphrase plus all 10 candidate commands in randomized order, and ask each to (a) mark every candidate *compatible* with the paraphrase, allowing "none," (b) give one forced best choice, and (c) quote the phrase that justifies the judgment. Readers are blinded to the task id, the benchmark key, the selector output, the robot outcome, and each other. Readers are made diverse to avoid a single model's idiosyncrasy: distinct model families and one chain-of-thought vs one direct-answer prompt. Primary diagnostic metric: **U_text**, the fraction of items on which all R readers independently mark *exactly the keyed command* as their sole compatible choice (unanimous unique recovery), reported three ways — overall, on the ~75 bge-base error items (top-1 ≠ key, i.e. ≈0.21×360), and on bge-base-correct items [INFER]. Secondary: reader–reader agreement (Fleiss' κ on the compatible-set labels), key-in-set rate (key ∈ a reader's compatible set), forced-choice top-1 accuracy (directly comparable to E-0018's 0.79), and the rate of items where ≥ 2 commands are unanimously compatible (the ambiguity candidates that feed Proposal 3). Cluster all CIs by base task.

**3. Predicted outcome under each competing hypothesis** (signatures on the *selector-error* items; several rows can hold on different items):

| Hypothesis | U_text on selector-error items | ≥2 unanimously-compatible rate | Reader κ |
|---|---|---|---|
| C-0031 scene-dependent reference | low | high | low–moderate (readers split on different scene guesses) |
| C-0035 omitted distinguishing detail | low | high (readers name a valid referent for each) | low |
| C-0032 embedding scoring loss | high | low | high |
| C-0033 object-description sensitivity | high | low | high |
| C-0034 relational-role confusion | high | low | high (readers track roles the selector swaps) |

The rows are not all identical, so the test discriminates: it cleanly separates the ambiguity family (C-0031/C-0035, low U_text) from the selector-limited family (C-0032/C-0033/C-0034, high U_text). It does **not** by itself separate members *within* each family — that is what Proposals 2 and 3 are for [INFER].

**4. Smallest setup.** The 360 held-out paraphrases and their stored 10-candidate sets; no training, no board, no new rollouts. Readers run as off-board inference. Keep the 30-cell board panel untouched so it remains a clean deployment test.

**5. Known-answer sanity check.** Positive control: inject the 30 E-0017 canonical commands, which are by construction the uniquely correct command for their scene; readers must return U_text ≈ 1.0 on these or the protocol is broken [OBS:context/latest_results.md]. Negative control: inject synthetic items built by deleting the distinguishing relation word from a paraphrase so that two candidate commands become genuinely compatible; every reader must mark ≥ 2 compatible. Passing both shows the "mark-all-compatible" instrument detects uniqueness *and* ambiguity rather than always defaulting to one.

**6. Estimated cost.** ≤ 2 GPU-h if readers are local models on GS11 (360 items × 3 readers × ~1–2k tokens), or ≈ 0 GPU-h with a small API spend from the $150 cap ($62.55 used); 0 board-hours [INFER]. Well under the CHARTER ≤ 12 GPU-h/experiment cap [OBS:CHARTER.md].

**7. Ledger / stage consequences.**
- High U_text on error items (e.g. ≥ ~0.80): C-0029 updates toward "text-recoverable; the deployable selector is the bottleneck," C-0031 and C-0035 are weakened toward *park* (ambiguity is a minor explanation), and the thread advances to confirm the selector mechanism via Proposal 2 (S3→S4 route toward a stronger text method, or a clean hand-off to the main thread's already-queued policy-side paraphrase training). 
- Low U_text on a material fraction (e.g. ≤ ~0.50): benchmark ambiguity is a real component, C-0031/C-0035 stay live, and Proposal 3 is triggered on the flagged items. This would re-interpret the whole Language-family board gap (BCall 22 vs TurboVLA 29 of 30 in E-0006) as partly a benchmark artifact rather than a model deficiency — a high-significance result that other threads must hear about [OBS:context/latest_results.md][INFER].
The claim can only move to supported/refuted through the synthesis + audit path, not by this design alone [OBS:process/PROCESS.md].

---

## Proposal 2 — Fixed-embedding re-score and saved-prediction error-pattern triage (≈ 0 GPU-h)

**1. Target.** C-0032 (frozen embeddings retain a command distinction the similarity ranking loses), C-0033 (object-description sensitivity), C-0034 (relational-role confusion). Cross-references but does not re-run C-0036 (T03).

**2. What is measured.** Two reuse-only analyses on the existing E-0018 outputs. (a) *Fixed-embedding re-score:* holding the saved bge-base / all-MiniLM / gte-Qwen2 embeddings and the 10 candidates per item fixed, evaluate a small set of pre-registered alternative readouts (e.g. per-task mean-centred cosine, and a leave-task-out logistic readout fit on 240-train / scored on 120-test) against the original top-1 cosine rule; metric is held-out exact-command accuracy and the paired per-item recovery of error items, with 0.95 reported only as a *descriptive* eligibility marker, not the target. (b) *Error-pattern triage:* on the saved wrong predictions, measure the inverse-choice rate (how often the selector picks the command with target and landmark roles swapped) and the choice-repetition rate under role reversal, and tabulate recurring object-phrase substitutions. Both run on CPU.

**3. Predicted outcome under each competing hypothesis** (on text-recoverable error items, i.e. high-U_text items from Proposal 1):

| Hypothesis | Re-score recovers error items? | Inverse-choice rate elevated? | Recovery concentrates on object-phrase edits? |
|---|---|---|---|
| C-0032 scoring loss | yes (distinction is in the embedding) | not specifically | no (recovery is score-rule-wide) |
| C-0033 description sensitivity | partial/no | no | yes |
| C-0034 role confusion | no | yes | no |
| C-0031/C-0035 ambiguity | no | no | no (nothing to recover) |

Rows differ, so the test discriminates the three selector-limited mechanisms and also acts as a check that none of them explains the ambiguity items (all-"no" row), which is the expected signature there [INFER].

**4. Smallest setup.** The saved E-0018 embeddings/predictions (recompute in minutes if any are missing) and `rt_gate/analysis/p_canon.py`; nothing else.

**5. Known-answer sanity check.** Plant a synthetic embedding set in which the key is separable by the alternative readout but not by top-1 cosine (inject a controlled per-task offset) and confirm the pipeline reports recovery; confirm random-label items score ≈ chance (1/10 = 0.10); for the triage, plant known role-reversed pairs and confirm the inverse-choice detector flags them.

**6. Estimated cost.** < 0.1 GPU-h (CPU + at most a few minutes of GPU re-encoding); 0 board-hours [INFER].

**7. Ledger / stage consequences.** A pre-registered non-positive held-out re-score gain *refutes* C-0032 as a route (per its own falsifier); a material recovery supports a low-compute scoring direction for a later stage. An elevated, systematic inverse-choice rate supports C-0034; recovery concentrated on object-phrase edits supports C-0033. Because this proposal is almost free, it is worth running in parallel with Proposal 1 regardless of Proposal 1's result; its interpretation is only *valid on the text-recoverable items Proposal 1 identifies*, so it reads Proposal 1's labels rather than standing alone [INFER].

---

## Proposal 3 — Image-assisted reader arm on the text-ambiguous subset (depends on Proposal 1)

**1. Target.** C-0031 (the scene resolves an otherwise-ambiguous reference) vs C-0035 (the item stays ambiguous even when the relevant objects and landmarks are visible).

**2. What is measured.** On the items Proposal 1 flagged as text-ambiguous (non-unanimous or ≥ 2 unanimously-compatible), render the matching scene and give fresh, independently blinded readers the paraphrase, the 10 candidates, *and* a clear image of that scene. Same instrument as Proposal 1 (mark-all-compatible + forced best + justifying fact). Primary metric: the change in unanimous unique recovery, U_image − U_text, on the same items, plus, for items that remain multi-compatible, whether readers can state a valid referent for each surviving interpretation. Readers must also name the resolving scene fact when the image flips an item to unique.

**3. Predicted outcome under each competing hypothesis:**

| Hypothesis | U_image − U_text on flagged items | Residual ambiguity with a clear image |
|---|---|---|
| C-0031 scene resolves reference | large positive (image makes the key unique) | near zero |
| C-0035 omitted detail | ≈ 0 | persistent; readers give a valid referent for ≥ 2 commands |
| C-0032/C-0033/C-0034 | n/a (these items were text-recoverable, excluded by construction) | — |

C-0031 and C-0035 make opposite predictions about whether the image removes the ambiguity, so the test discriminates them. Items where the image is unclear or the object is occluded are reported as inconclusive, not as evidence for either side [INFER].

**4. Smallest setup.** Only the flagged subset (expected ≤ 120 items), the sim renderer used for the g345b dumps (both camera views), and a vision-capable reader. Runs after Proposal 1; a one-step image-availability verification precedes it.

**5. Known-answer sanity check.** Positive control: items Proposal 1 already resolved uniquely from text must stay unique when the (consistent) image is added — the image should not *break* a clear text item. Planted control: a synthetic item whose text is ambiguous but whose rendered scene contains only one candidate referent must flip to unanimous unique with the image. This confirms the image arm can both preserve and resolve.

**6. Estimated cost.** ≤ 3 GPU-h total (render ≤ 120 items × 2 views, seconds each, plus a vision-reader pass); 0 board-hours [INFER]; under the CHARTER cap [OBS:CHARTER.md]. Gated on the image-availability check returning true.

**7. Ledger / stage consequences.** A large positive U_image − U_text with named resolving facts moves C-0031 toward support (pending audit) and implies any deployable fix must use the scene, not text canonicalization — redirecting the thread away from text-only selectors. Persistent ambiguity with valid dual referents moves C-0035 toward support and means those benchmark items are genuinely underdetermined and should be reported/excluded rather than "fixed," which again re-scopes the Language-family gap narrative for the main thread [INFER].

---

## Why the top proposal beats the others

Proposal 1 is first because it is the only one whose result is a *precondition* for correctly interpreting the other two, and it is itself near-zero cost. Proposal 2's mechanism tables (C-0032/C-0033/C-0034) are only meaningful on items that are text-recoverable in the first place — applying a "scoring-rule-loss" or "role-confusion" label to an item that no reader can resolve from text would be a category error — so Proposal 2 must read Proposal 1's per-item labels to be valid [INFER]. Proposal 3 only exists for the subset Proposal 1 flags as ambiguous and cannot be scoped without it. Proposal 1 also attacks the thread's actual open question (C-0029) head-on: it converts a single aggregate accuracy (0.79 vs the 0.95 bar) into a per-item partition that tells the project whether the Language gap is a benchmark artifact (stop building text selectors; the board gap vs TurboVLA is partly not our model's fault) or a fixable text-method problem (continue), which is the highest-stakes fork in this thread [OBS:context/latest_results.md][INFER]. Its cost per unit information is excellent — ≤ 2 GPU-h and no board time, versus the one scarce serialized resource (a single Pi) that it deliberately avoids [OBS:CHARTER.md]. Its one genuine weakness, that a strong-model reader is not literally a human, is bounded by the asymmetric epistemics above (reader failure ⇒ text-insufficient is the robust direction) and by a reserved, cheap human-reader PI checkpoint for boundary items, rather than being left implicit.

If forced to run only the free analysis, Proposal 2 should still be launched immediately alongside Proposal 1 because it costs essentially nothing and its results are simply held until Proposal 1's labels arrive.

## Parking lot / cross-thread note

If Proposal 1 or 3 shows the Language gap is substantially benchmark ambiguity, that recontextualizes E-0006's board result (BCall −2.9 to +8.6 vs TurboVLA overall, with the Language family BCall 22 vs 29) and the main thread's "stronger text encoder closes the gap" reading — the main thread should be told before it commits further to the policy-side paraphrase-training recipe on items that may be unresolvable [OBS:context/latest_results.md][INFER]. T03's C-0036 record-mismatch result must be subtracted from the selector-error set before Proposals 1–2 attribute those errors to any text mechanism [OBS:STATE.yaml].