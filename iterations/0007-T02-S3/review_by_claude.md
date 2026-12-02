I have everything I need. No external paper citations appear in either candidate, so I can't need literature verification — both rely solely on `context/latest_results.md` plus reasoning. I've cross-checked every number against the source. Here is my review.

---

# Blind review — Stage S3 competing hypotheses for C-0029

## Summary
Both candidates answer the same target — C-0029, the problem that the LIBERO-Plus Spatial "Language" gap conflates two causes: whether the benchmark's intended command is *recoverable from a paraphrase using only text* (identifiability), and whether the *tested off-board canonicalizers* can select it (none reached the 0.95 board-eligibility bar: bge-base 0.79, a Qwen2.5-7B constrained chooser 0.72, all-MiniLM 0.63, gte-Qwen2-7B 0.38). Both produce five mechanistically distinct hypotheses, include a "boring" artifact hypothesis, build a discrimination table, and — correctly and in agreement — name a **blinded, zero-GPU-hour human reader test** as the single highest-discrimination measurement, which is exactly what C-0029's own prediction calls for. I found **no fatal flaws and no fabricated or misattributed evidence in either**; every FACT/OBS number in both traces to the results bundle, and neither reached for the unverified papers (ReGuide/DynaGuide) that the project's escalation log flagged. The two differ mainly in coverage versus protocol rigor, and the decision is close.

The full evidence bundle for this target is a single file, `context/latest_results.md` (the PI's results log for E-0017 and E-0018), so I verified both candidates against it line by line.

---

## Candidate A

**Fatal flaws.** None. A's main conclusion — that one ≈0-GPU-hour blinded reader test (with an image follow-up) resolves the primary fork between "text is fundamentally insufficient" and "the selectors are at fault" — is sound and matches the target claim's stated prediction.

**Evidence problems.** No fabrication. One attribution imprecision worth flagging: A treats "0.79 [0.66, 0.90]" as the held-out estimate *and its confidence interval*, then argues in H5 that because the upper bound 0.90 is below 0.95, sampling variance alone cannot reach the bar. The interval width of ±0.12 is far wider than a 95% interval on n=360 would be (~±0.04); it is most consistent either with the 30-cell board panel or with the base-task-clustered interval. A does not say which, and in calling the artifacts "small panels (wide CIs)" it labels the 360-item held-out set "small," which it is not. The conclusion A draws survives regardless (any plausible interval still tops out below 0.95), so this is a minor evidence-handling slip, not a flaw. Notably, A misses the cleaner explanation — that the interval is wide because uncertainty is clustered by base task — which Candidate B states explicitly.

**Fixable weaknesses.**
1. **The glossary confound in the headline measurement.** A's primary measurement C1 is "paraphrase + 10 candidates + object glossary, no image." But C-0029 asks whether a reader can recover the command *"using only the information available to the text model,"* and the text models (bge, MiniLM) are not given a description→name glossary. Handing readers a glossary therefore measures a different quantity than C-0029 poses, and it partially pre-solves H4 (the "missing vocabulary" hypothesis) inside the identifiability test. A's intent is defensible — neutralize vocabulary so the reader test isolates *deeper* under-determination — but the synthesis should run the reader test *without* the glossary first (to answer C-0029 as written) and add the glossary only as a separate H4 probe.
2. **H3's prior rated "high" is slightly optimistic.** H3 (MARGIN) says the discriminating signal is present in the frozen embeddings and only the cosine-argmax decision rule fails. The one piece of positive evidence A cites — the ranking bge 0.79 > MiniLM 0.63 — is weak, and the 7B *chooser* failing at 0.72 (which is not a cosine-argmax rule) points more toward composition (H2) than toward a decision-rule fix. "med" would be better calibrated; the mechanism itself remains valuable and testable.
3. **Minor internal tension in H3:** its unique prediction says recovery happens "without a new encoder, dictionary, or image," yet one of its offered interventions is per-scene candidate restriction, which uses the scene/image.

**Unique value (must survive synthesis).**
- **The five-loci framing (task / encoder / decision-rule / lexicon / measurement)** is a clean, explicit mechanistic separation that directly satisfies the stage's "different causal mechanisms" requirement.
- **H3 MARGIN plus its measurement C4 — a calibrated/learned decision rule on the *frozen* E-0018 embeddings.** This is a genuinely distinct locus (signal present but mis-decided) that Candidate B does not have at all, and C4 cleanly separates H3 from H2 (recovery ⇒ signal was there; no recovery ⇒ the encoder never represented it). If H3 holds, it points to a near-free fix with no new model — exactly the high-information-gain-per-cost direction the charter values.
- **C3 — re-analyzing the *already-saved* E-0018 selector outputs for relation-swap vs object-name error share.** This is pure zero-cost information gain from data already on disk, and it pre-splits H3 from H4 before any new experiment is commissioned. B has no equivalent.
- A's artifact hypothesis (H5) is **more complete** than B's: it covers label ambiguity, small-panel variance, and misconfiguration, whereas B's boring hypothesis covers only a scoring/answer-key bug.

**Clarity.** Generally strong; every ID is introduced and the "reading the table" paragraph explains which measurement splits which fork. It is long (the common rules note length is not a virtue). The phrase "a glossary that the E-0018 360-variant held-out set already contains" is unclear — it is not established that such a glossary exists in the dataset.

---

## Candidate B

**Fatal flaws.** None. B's conclusion — measure the fraction of held-out paraphrases for which independent blinded readers identify the benchmark command as the *only* compatible choice — is correct and faithful to C-0029.

**Evidence problems.** No fabrication, and B is the more careful of the two about evidence strength. It correctly down-weights the "5 of 8 simulation-reproducible Language failures are lexical paraphrases" replay to "indirect support" because those were policy failures on a selected subset, not selector measurements; and it correctly notes the one selector crash-and-rerun "provides no direct evidence" of a wrong identifier. These are exactly the right epistemic moves.

**Fixable weaknesses.**
1. **Missing the decision-rule locus.** B has no analogue of A's H3 (signal present in the embeddings, decision rule fails). B's "Lexical mismatch at the selector" is adjacent but frames the failure as descriptive wording changing the ranking, not as "recoverable by a better decision rule on the same frozen embeddings." B therefore overlooks the cheapest potential fix class and the cheap frozen-embedding recovery test. The synthesis should import it.
2. **No re-analysis of existing saved outputs.** B's measurement columns all require new human annotation or new engineering (controlled wording pairs, source-key tracing). It does not propose A's near-free C3 error-type split of the data already produced by E-0018.
3. B's two text-under-determination hypotheses ("Scene-dependent reference" and "Loss of distinguishing detail") share the same text-only prediction (readers keep multiple candidates) and are separated only by the image follow-up; this is handled in the discrimination table but makes them less independent at the text-only stage.

**Unique value (must survive synthesis).**
- **A more rigorous and more faithful headline reader protocol.** B specifies three readers per item; blinding to task identifiers, benchmark keys, model choices, outcomes, and each other; randomized candidate order; recording the *compatible set including "none"*, a forced best choice, and the justifying phrase; and scoring **reader–reader agreement**, **unique agreement with the key**, and **inclusion of the key among several compatible choices** separately — with uncertainty **clustered by base task**. This directly implements C-0029's "score reader-reader agreement and benchmark-label compatibility separately," and unlike A's version it gives readers no glossary, so it matches "only the information available to the text model."
- **The forced-guess confound is named explicitly:** "A forced correct guess on an ambiguous item otherwise looks identical to a uniquely justified answer." This is the central methodological reason to record the compatible set, and it is the single most important design insight in either candidate's measurement.
- **The finer scene split:** B separates "Scene-dependent reference" (the image *resolves* the ambiguity) from "Loss of distinguishing detail" (the image *does not* resolve it — genuine under-determination). A collapses both into one H1. This finer split maps directly onto C-0029's distinction between "localizes to the models" and "text-only evaluation changes the task."
- **B respects the existing 240-train / 120-test / 30-board split** recorded in the results log and tells the report to retain it — showing it read the context closely. A does not mention this.

**Clarity.** Clear and concise; all required per-hypothesis fields (mechanism, distinguishing prediction, falsifier, evidence+prior, what-opens) are present in the table, with priors labeled Medium/Low and a reason. The compact table format is slightly terse in the "distinguishing prediction" cells but remains full sentences and outsider-readable.

---

## Head-to-head

This is close; both are correct, well-evidenced, and converge on the right measurement, so the decision is about salvageable value for the synthesis.

- **Hypothesis coverage (the stage's primary deliverable): A is broader.** A adds a genuinely distinct and consequential locus — the decision-rule hypothesis H3, with the cheap frozen-embedding recovery test C4 — and the zero-cost re-analysis C3 of data already produced by E-0018. Both are unique to A and both maximize information-gain-per-cost, which is the charter's explicit value criterion. A's artifact hypothesis is also more complete.
- **The top measurement (the stage's other deliverable): B is better.** B's reader protocol is more rigorous and more faithful to C-0029 (no glossary confound, explicit blinding, compatible-set + "none", the forced-guess confound, cluster-by-base-task, the 240/120 split), and its scene-resolvable vs genuinely-ambiguous split is finer than A's.

I prefer **A by a small margin**, because its extra distinct mechanism (H3) and its zero-cost analysis of already-saved outputs (C3) give the synthesis strictly more high-value, low-cost content that B lacks, and A still delivers an adequate reader test. But A's headline measurement is weaker than B's: the synthesis must adopt B's reader protocol (no-glossary default, blinding, compatible-set + "none", forced-guess handling, base-task clustering, 240/120 split) and B's scene-resolvable/genuinely-ambiguous split, grafted onto A's five-loci structure with H3/C3/C4 retained. If the project weighted protocol fidelity over breadth this would be a tie.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```