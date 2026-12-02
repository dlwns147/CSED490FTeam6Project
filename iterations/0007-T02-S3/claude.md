# Stage S3 — Competing hypotheses for C-0029 (is the paraphrase command identifiable from text alone?)

## Summary
I looked at why every off-board text canonicalizer tested in E-0018 failed to map held-out LIBERO-Plus Spatial paraphrases back to the benchmark's intended command at the ≥0.95 rate needed for board eligibility (best: bge-base 0.79, a Qwen2.5-7B constrained chooser 0.72, all-MiniLM 0.63, gte-Qwen2-7B 0.38) [OBS:context/latest_results.md]. C-0029's own framing is that this conflates two causes — whether the command is *recoverable from text at all* and whether *these selectors can recover it* — so my job here is to split that into mechanistically distinct, testable causes. I propose five hypotheses that place the bottleneck at five different loci (the task/data, the encoder, the decision rule, the lexicon, and the measurement), and I conclude that one ~0-GPU-hour measurement — a blinded text-only human reader test with an image follow-up — resolves the single most important fork. Confidence: the hypotheses are well separated and cheaply discriminable; which one dominates is genuinely open.

**Target (restated so it stands alone):** C-0029 is the observation that on LIBERO-Plus Spatial "Language" variants, where the benchmark rewrites the object's name into a definite description ("dark rounded container on the cooking appliance") while the ten candidate canonical commands differ only in their spatial relation, no text-only canonicalizer reached 0.95 exact-command accuracy [OBS:context/latest_results.md]. A separate result that frames this: given its *own* canonical command the deployed 12M head already solves 30/30 fresh Language cells (vs 24/30 on raw paraphrases), so the residual Language-family gap is instruction *canonicalization*, not perception or control — but the deployable MiniLM retrieval arm failed (23/30, 1/8 correct on its wrong retrievals) [OBS:context/latest_results.md]. The hypotheses below all try to explain *why text-only canonicalization is stuck below 0.95*.

I do **not** propose architecture or method changes below; the "solution space" lines name a class of fix, not a design.

---

## Hypotheses (proposed candidate claims C-0031 … C-0035)

### H1 — ID-FLOOR: text-only under-determination (locus: the task/data)
1. **Mechanism.** The paraphrase's definite description does not uniquely pick out one of the ten candidate objects/relations without the scene; the intended command is only recoverable by resolving the referring expression against the specific image. Any text-only method — including a careful human — is therefore capped below the bar; text-only evaluation changes the task. [SPEC]
2. **Unique prediction.** Adding the scene image to a reader (human or model) raises accuracy to ≈ceiling while the identical text-only input stays <0.95 — a *large* image lift. No other hypothesis predicts that the image is required. [INFER]
3. **Falsified by.** A blinded reader (text + glossary + the ten candidates, no image) reaching ≈ceiling label agreement would show the image is not needed and refute H1.
4. **Existing evidence.** For: the perturbation replaces names with scene-dependent definite descriptions [OBS:context/latest_results.md]; a 7B chooser also failing (0.72) is consistent with "not resolvable from text" [OBS:context/latest_results.md]. Against: LIBERO scenes contain few objects, so many descriptions are likely still uniquely resolvable from text [INFER]; no reader test has been run.
5. **Prior plausibility: med** — definite descriptions *can* be scene-dependent, but the small object set means many paraphrases are probably text-resolvable.
6. **Solution space if true.** Rules out text-only selectors entirely and moves the whole line to image-conditioned canonicalization or paraphrase-robust end-to-end grounding.

### H2 — REF-RESOLVE: relational/compositional reasoning gap in the selectors (locus: the encoder)
1. **Mechanism.** The command *is* identifiable from text, but recovering it requires composing "which object does this description denote → which spatial relation does the command assert," which similarity-embedding and constrained-choice selectors do not represent; they key on surface lexical overlap. [INFER]
2. **Unique prediction.** A reasoning-capable *text-only* reader (prompted to reason step-by-step, no image, no dictionary) reaches ≈ceiling while embedding/chooser selectors stay at 0.6–0.8 — the accuracy tracks reasoning capability *within* text-only methods. [INFER]
3. **Falsified by.** A strong reasoning reader doing no better than the embedding selectors on text alone, or a plain dictionary substitution (H4) already closing the gap, would refute H2.
4. **Existing evidence.** For: even a 7B instruction-tuned model, which plainly knows the vocabulary, reached only 0.72, pointing past vocabulary toward composition [OBS:context/latest_results.md]. Against: that 7B was run as a *constrained chooser*, a format that can understate reasoning ability [OBS:context/latest_results.md].
5. **Prior plausibility: med-high** — relational composition over near-identical candidates is exactly where constrained selectors tend to fail, and the 7B result is hard to explain otherwise.
6. **Solution space if true.** Licenses a reasoning-capable off-board canonicalizer class (not a similarity selector) and makes its on-board latency/accuracy budget the next question.

### H3 — MARGIN: low inter-candidate margin / decision-rule failure (locus: the matching step)
1. **Mechanism.** The ten candidate commands share their object vocabulary and differ only in the spatial relation, so the discriminative signal between candidates is a tiny, near-collinear direction in embedding space; the signal is present in both the paraphrase and the embedding, but cosine-argmax over the confusable set is swamped by nuisance lexical variation. [INFER]
2. **Unique prediction.** On the *same frozen selector embeddings*, a calibrated or learned decision rule (or restricting candidates to the subset instantiated in the scene) recovers accuracy toward ≥0.95 — the signal was there all along. No other hypothesis predicts recovery without a new encoder, dictionary, or image. [INFER]
3. **Falsified by.** No material accuracy gain from any decision rule on the frozen embeddings would show the signal is genuinely absent from them (favoring H2).
4. **Existing evidence.** For: E-0018's own reading — "the ten commands differ only in the spatial relation, so similarity confuses relations" [OBS:context/latest_results.md]; the ordering bge 0.79 > MiniLM 0.63 is consistent with a margin/representation-quality axis [INFER]. Against: no decision-rule probe has been run, so recovery is untested.
5. **Prior plausibility: high** — minimal-pair collapse under cosine similarity is a standard, directly-implicated failure mode here.
6. **Solution space if true.** Opens a cheap fix class — a calibrated decision rule or per-scene candidate restriction on existing embeddings — with no new model.

### H4 — GLOSSARY: missing description→name vocabulary (locus: the lexicon)
1. **Mechanism.** The selectors fail because they lack the deterministic mapping from the benchmark's descriptions ("dark rounded container on the cooking appliance") to canonical object names ("black bowl on the stove"); once that substitution is supplied, a plain relation match succeeds. The bottleneck is a dictionary, not reasoning or the image. [INFER]
2. **Unique prediction.** A deterministic description→canonical-name substitution followed by plain matching reaches ≥0.95, and the residual errors are *object-name* errors (wrong object), not relation-swaps. [INFER]
3. **Falsified by.** Dictionary substitution failing to close the gap, or errors being dominated by relation-swaps rather than object errors, would refute H4.
4. **Existing evidence.** For: E-0017 confirmed vocabulary matters downstream — the head solves 30/30 with canonical names vs 24/30 raw [OBS:context/latest_results.md]. Against: a 7B LLM that knows this vocabulary still failed at 0.72, arguing vocabulary is not the canonicalizer's bottleneck [OBS:context/latest_results.md].
5. **Prior plausibility: low-med** — plausible for the frozen CLIP-RN50 table and tiny embedders, but the 7B failure weakens it for the canonicalizer specifically.
6. **Solution space if true.** Reduces the deployable fix to building/maintaining a benchmark object glossary — no learned canonicalizer needed.

### H5 — ARTIFACT (boring): evaluation noise, label ambiguity, small panels, misconfiguration (locus: the measurement)
1. **Mechanism.** The apparent sub-0.95 gap is partly inflated by small panels (wide CIs), benchmark ground-truth labels that are themselves ambiguous or wrong on some paraphrases, and selector misconfiguration (e.g., the gte-Qwen run that crashed once and was rerun), rather than by any real identifiability or capability deficit. [SPEC]
2. **Unique prediction.** Blinded readers given the *image* still disagree with the benchmark label on a measurable fraction (label noise), and corrected re-scoring on the larger held-out set moves the best selector's estimate materially toward 0.95; per-method rankings are unstable to re-runs. No other hypothesis predicts a label ceiling below ~1. [INFER]
3. **Falsified by.** Readers-with-image agreeing with the labels ≈fully, and the best selector's corrected, larger-n estimate staying well below 0.95, would refute H5.
4. **Existing evidence.** For: bge-base's interval is wide (0.79 [0.66, 0.90]) and gte-Qwen required a rerun after a script bug [OBS:context/latest_results.md]; panels are small (30 board cells, 360 off-panel). Against: the best selector's CI upper bound (0.90) is already below 0.95, so sampling variance alone cannot reach the bar [OBS:context/latest_results.md].
5. **Prior plausibility: low-med** — some artifact contribution is likely, but it cannot be the whole 0.63–0.79 story.
6. **Solution space if true.** No research intervention — the fix is a corrected, larger, label-audited evaluation.

---

## Discrimination table

Columns are candidate measurements (defined below); cells are the predicted outcome each hypothesis makes.

- **C1** = Blinded text-only reader (paraphrase + 10 candidates + object glossary, no image): reader–label agreement, plus the +image follow-up on the same items.
- **C2** = Strong reasoning reader, **text-only**, vs the embedding/chooser selectors: does a reasoner beat them without an image?
- **C3** = Error-type split of the *existing* E-0018 selector outputs: relation-swap vs object-name error vs label-disagreement.
- **C4** = Learned/calibrated decision rule (or per-scene candidate restriction) on the **frozen** selector embeddings: accuracy recovery.
- **C5** = Deterministic description→canonical-name dictionary + plain match: accuracy recovery.

| Hypothesis | C1 reader (text-only → +image) | C2 reasoner vs embeddings (text-only) | C3 dominant error type | C4 decision rule on frozen emb. | C5 dictionary substitution |
|---|---|---|---|---|---|
| **H1 ID-FLOOR** | <0.95 text-only; **+image closes to ≈1** | reasoner also <0.95 (no gain w/o image) | scene-resolvable referent ambiguity | no recovery | partial at best |
| **H2 REF-RESOLVE** | **≥0.95 text-only**; +image adds little | **reasoner ≫ embeddings**, no image | relational/compositional misreads | little/none | partial (relation still fails) |
| **H3 MARGIN** | ≥0.95 text-only; +image adds little | reasoner high, embeddings low | **relation-swaps** (right object, wrong relation) | **large recovery toward ≥0.95** | little |
| **H4 GLOSSARY** | ≥0.95 text-only (given glossary); +image adds little | reasoner high, embeddings low | **object-name errors** (unresolved description) | little | **large recovery toward ≥0.95** |
| **H5 ARTIFACT** | <1 **even with image** on a measurable fraction | gap shrinks under corrected scoring, ranking unstable | label-disagreement / ambiguous items | inconsistent small | inconsistent small |

Reading the table: **C1 splits the primary fork** (H1 "fundamental, needs image" vs H2/H3/H4 "model-side, text suffices") and simultaneously flags H5 (a reader–label gap that *persists with the image* = label noise). Within the "text suffices" branch, **C4 separates H3 from H2** (recovery on frozen embeddings ⇒ H3), and **C3/C5 separate H3 from H4** (relation-swaps + dictionary-does-not-help ⇒ H3; object errors + dictionary-helps ⇒ H4). C2 alone does not separate H2 from H3.

---

## Single measurement with the highest discriminative power per GPU-hour

**C1 — the blinded text-only reader test, with the image as a within-reader follow-up on the same items.** It costs ≈0 GPU-hours (it is human annotation over paraphrases, candidate commands, and a glossary that the E-0018 360-variant held-out set already contains), and it resolves the most scientifically significant and highest-prior split in one shot:

- If blinded readers reach ≈ceiling label agreement from text alone, the gap is **not** fundamental (H1 out) and localizes to the canonicalizers (H2/H3/H4) — which turns C-0029 from "text-only evaluation may change the task" into "fix the selector," a different and much cheaper research line.
- If they cannot from text but the **image** closes it, H1 is supported and text-only selectors are ruled out as a deployable fix.
- If they disagree with the labels **even with the image**, that fraction is benchmark-label noise (H5), lowering the true 0.95-relevant ceiling for a mundane reason.

The only non-compute cost is recruiting genuinely independent readers (a model reader reintroduces the capability confound C1 is meant to remove, so it can serve only as a sanity proxy, not the primary). Its natural ≈0-GPU-hour companion is **C3**: re-analyzing the already-saved E-0018 selector outputs for relation-swap vs object-name error share, which pre-splits H3 from H4 before any selector work is commissioned. Together C1 + C3 cost essentially no GPU time and narrow five hypotheses to at most two.

I am leaving the C4/C2/C5 measurements (which do cost some compute) for the S4 preregistration of whichever branch C1+C3 leave open, rather than designing them here.