I've read the charter, directives, state, the full claims ledger, graveyard, literature, the shared context (including the full `latest_results.md` and `selection_line_queue.md` history), the previous synthesis/decision, the process rulebook, and both candidates. Here is my blind review.

---

# Phase B review — Stage S1 (Diagnose), thread T02 (C-0029): "Is the paraphrase command identifiable from text alone?"

## Orientation (what both were asked to do)

Both candidates design off-board diagnostics for C-0029 (the problem that the LIBERO-Plus Spatial "Language" gap conflates two causes: whether an independent **human** reader can recover the intended command from a held-out paraphrase using only the text model's inputs, versus whether cheap off-board selectors can) [OBS:knowledge/claims.jsonl]. The bundle facts they build on: with its own training command the frozen 12M head solved 30/30 fresh Language cells, 24/30 with the raw paraphrase, and only 1/8 of MiniLM's wrong retrievals succeeded (E-0017); no off-board selector cleared the 0.95 board bar (bge-base 0.79, a 7B chooser 0.72, all-MiniLM 0.63, gte-Qwen2 0.38) on 360 held-out paraphrases (E-0018) [OBS:context/latest_results.md]. Focus claims are C-0029, C-0031 (a scene image resolves an ambiguous reference) and C-0035 (the paraphrase stays ambiguous even with the scene visible); the sibling selector-limited hypotheses are C-0032 (frozen embeddings retain a distinction the ranking loses), C-0033 (object-wording sensitivity) and C-0034 (relational-role confusion); C-0036 (record mismatch) was split off to thread T03 [OBS:STATE.yaml].

Both share essentially the **same top proposal**: a blinded reader panel on the 360 paraphrases where each reader marks every compatible command, then gives one forced best choice, and the primary metric is unanimous unique recovery of the keyed command. Both correctly keep a glossary *out* of that primary pass and leave the 30-cell board panel untouched — the two points the previous iteration's conflict table flagged [OBS:prev/synthesis.md]. So the review turns on everything around that shared core.

---

## Candidate A

**1. Fatal flaws.** None that invalidate its main conclusion (that the blinded text-reader panel is the highest-value next diagnostic, followed by a scene-image test). Zero fatal flaws is my honest finding here.

**2. Evidence problems.** The quoted numbers are faithful: E-0017's 30/30 and 24/30, E-0018's 0.79 on 360 paraphrases, and the 0.95 bar all match the bundle [OBS:context/latest_results.md]. A cites no external papers, so there is nothing fabricated or misattributed. The one real validity gap is interpretive rather than numeric: A's Proposal-1 table promises to "record that item under C-0029 as a **human-recoverable** selector error," but A never establishes that its "three independent readers" are human. C-0029 is explicitly about "an independent human reader" [OBS:knowledge/claims.jsonl]; in an autonomous loop where only Claude runs jobs and the PI intervenes rarely (directives; CHARTER §9), 1,080 fresh human judgments are not obviously on hand, so the readers are most plausibly language models. If they are, "human-recoverable" is an unsupported ledger label and the repeated "zero GPU-hours" cost is also wrong (model inference is not free). A flags "reader availability and time per judgment are unknown" but never resolves it, so both its headline interpretation and its cost rest on an undefined reader.

**3. Fixable weaknesses.**
- Pin down the reader. If it is a model, restate the measured quantity (model-reader identifiability, not human), give a bounded cost, and reserve cheap human spot-checks for boundary items.
- A offers only two proposals and omits the ~0-GPU re-scoring of the already-computed E-0018 embeddings. Both models' previous votes and the last synthesis explicitly queued that re-score as a near-free test of C-0032, and it would also triage C-0033/C-0034 from the saved wrong predictions [OBS:prev/decision.yaml][OBS:prev/synthesis.md]. As written, A leaves the three selector-limited hypotheses with no experiment at all.
- Replace the strict "0 GPU-hours" with a bounded estimate.

**4. Unique value (should survive synthesis).** A's image experiment is **better controlled** than B's on one specific, important point: A assigns *three fresh readers to text-only and three to text+image on the same items*, so the image effect is measured against a fresh-reader baseline. This controls the confound the previous synthesis named — that a subset selected for initial disagreement tends to converge on a second reading regardless of any image [OBS:prev/synthesis.md]. A's planted "striped bowl" control (one scene with only the left bowl striped, one with both striped; expected compatible sets differ) is a concrete check that the instrument both resolves and preserves ambiguity. Routing unanimous wrong-but-justified answers to T03/C-0036 is correct.

**5. Clarity.** Generally clear and it glosses its IDs (C-0029/C-0031/C-0035/C-0036). The one place an outsider stalls is exactly the load-bearing one: who the readers are, which determines whether "human-recoverable" and "0 GPU-h" mean anything.

---

## Candidate B

**1. Fatal flaws.** None.

**2. Evidence problems.** Numbers are faithful and often more precisely sourced than A's: the 390→240/120/30 split with seed 20261202, the four selector accuracies with their CIs, E-0017, and E-0006's Language 22 vs 29 all match the bundle [OBS:context/latest_results.md], and B correctly quotes C-0029's "human reader" wording [OBS:knowledge/claims.jsonl]. No external citations, so nothing fabricated. One minor slip: B says "$62.55 used," whereas STATE records usd_used 64.45 (and the prior decision 59.43) [OBS:STATE.yaml] — a small stale figure that does not affect any design, not a fabrication.

**3. Fixable weaknesses.**
- The clearest flaw: B's image arm (Proposal 3) compares fresh image-readers' U_image against the **Proposal-1 text readers'** U_text on a subset deliberately selected for initial non-unanimity, with **no fresh text-only control arm**. So U_image − U_text conflates the genuine image effect with any fresh-reader regression-to-unanimity on that selected subset — the exact confound A controls for. B should graft A's paired fresh-text-only arm into this test.
- "Distinct model families" readers may not be available in this loop; B should state the fallback if only one or two model families are reachable.

**4. Unique value (should survive synthesis).**
- Proposal 2 — re-scoring the already-computed E-0018 embeddings with pre-registered alternative readouts (holding embeddings and the 10 candidates fixed) and triaging the saved wrong predictions for inverse-relation picks and recurring object-phrase substitutions — tests C-0032/C-0033/C-0034 at <0.1 GPU-h and can run in parallel with the reader panel. This is the highest-ROI item in either candidate and the one the previous iteration explicitly wanted queued; A lacks it entirely.
- B is the only candidate that confronts the crux of C-0029 — that the automatable reader is a model, not a human. It names the measured quantity ("text-only identifiability by a strong, un-budget-constrained reader"), argues the asymmetric epistemics (a reader *failure* is strong evidence the text is insufficient, so no cheap selector can succeed there; a reader *success* is only an upper bound), and reserves a cheap human PI checkpoint for boundary items [INFER]. This is the right way to keep the experiment decision-relevant despite the proxy.
- The cross-thread note is correct and useful: if the Language gap is substantially benchmark ambiguity, that recontextualizes E-0006 (BCall 22 vs TurboVLA 29 on the Language family) and the main thread's "a stronger text encoder closes the gap" plan, so main should hear it before committing further to policy-side paraphrase training [OBS:context/latest_results.md].
- The dependency structure (P1 partitions items → P2 is only valid on text-recoverable items → P3 only on ambiguous items) is coherent and makes the per-item labels do real work.

**5. Clarity.** Strong summary-first structure with defined jargon (U_text, Fleiss' κ, U_image). The opening "I now have what I need. Writing my S1…" is process narration that should be dropped from a standalone document; otherwise an outsider can follow it.

---

## Head-to-head

The two share the same top proposal, so the tie-breaker is the surrounding package. B is more useful for the next step on the two factors that matter most: it resolves the human-vs-model reader question that is the whole point of C-0029 (A leaves it undefined and even overclaims "human-recoverable"), and it adds the ~0-GPU embedding re-score/error-triage that covers C-0032/C-0033/C-0034 and that the last iteration already wanted queued. A's one genuine edge — a properly fresh-text-controlled image arm — is a fixable detail B should adopt. Net: prefer B, with A's image-arm control folded in.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```