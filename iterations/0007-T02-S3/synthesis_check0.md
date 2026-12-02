I've read the charter, directives, state, the two candidates, both reviews, the synthesis, and verified every number against `context/latest_results.md`, the claims ledger, and the graveyard. The machine-readable blocks I validated mechanically. Here is the faithfulness check.

---

# Phase C' — Synthesis faithfulness check (Stage S3, C-0029)

## Summary
I checked whether the synthesis faithfully represents candidates A and B and reviews R1/R2 — not whether I would have decided differently. The synthesis is a faithful, well-grounded merge: it keeps every substantive hypothesis and measurement from both candidates, attributes `source` correctly, turns all three conflicts into concrete resolving actions, and explicitly handles both fatal flaws R2 raised against A. The ledger block is syntactically valid with IDs sequential from C-0031 and no `supported`/`refuted` without evidence; the research overview grounds every "established" item in an audited experiment and lists all killed ideas. I found no fabrication, no dropped-without-reason item, and no SPEC→FACT strengthening. The one soft spot (the brief's "What changed" topic sentence) does not, read in context, overstate what the body supports. **I approve.**

---

## 1. Dropped without a stated reason? — No.
Every substantive item from A and B survives, and where an item was altered the synthesis states why:
- **A's decision-rule locus** (H3 "MARGIN": signal present in the frozen embeddings, cosine-argmax mis-decides) → `C-0032` plus the Divergent row proposing a prespecified alternative score on the same embeddings. This was A's unique contribution per both reviews; it is retained.
- **A's zero-cost re-analysis of saved E-0018 outputs** (error-type split) → Divergent row "Inspect saved selector outputs for recurring candidate substitutions … costs approximately zero GPU-hours."
- **A's reasoning-reader and dictionary probes** (C2, C5) → folded into C-0034's "stronger text reasoner is a secondary comparison" and C-0033's second prediction (glossary substitution + plain matching reaching 95%).
- **A's artifact completeness** (label noise, sampling variance, misconfiguration) → distributed across C-0036, C-0035, and the Divergent "retain sampling variability and selector configuration as audit checks."
- **B's rigorous reader protocol** (three readers, full blinding, compatible-set incl. "none", forced-best-choice, cluster-by-base-task, no glossary) → section 1 verbatim in substance.
- **B's scene-resolvable vs genuinely-ambiguous split** → `C-0031` vs `C-0035`, the split A had collapsed into one hypothesis (R1 flagged this as B's edge; it is preserved).
- **B's forced-guess confound and the 240/120 split** → both in section 1.

## 2. Distorted, strengthened, or misattributed? — No.
- `source` tags are correct: `C-0032` is "A" (decision-rule locus, A-only); `C-0035` is "B" (omitted-detail, B-only, since A collapsed it into H1); the four shared mechanisms are "both."
- No evidence tag was strengthened. The convergent facts carry `[OBS:…]`; all six new claims are `status: hypothesized` with empty evidence — nothing is presented as supported.
- A rated H3's prior "high"; R1 argued "med" is better calibrated. The synthesis sets `C-0032` to **Medium** — this is responding to a review, not distorting A.
- A's claim that the 360-item held-out set is a "small panel (wide CIs)" — which R1 flagged as wrong (360 is not small) — is correctly refuted in the Dropped section ("Its width cannot be attributed to a small panel from this record"), not silently copied.

## 3. Conflicts resolved by action, not argument? — Yes, all three.
Each row in section 3 names a cheapest resolving action with cost: (a) glossary dispute → "measure unaided recovery first, then test the glossary separately"; (b) image-disagreement-as-label-noise → "compare fresh blinded image readers with fresh blinded text-only readers on the **same** items"; (c) high-prior-on-weak-score → "held-out scoring probe at fixed embeddings … with valid role-reversal pairs." None is settled by assertion.

## 4. Fatal flaw / fabrication flagged by a review and ignored? — No.
R1 raised no fatal flaws. R2 raised two against A, and both are explicitly carried into the Dropped section: the glossary condition cannot establish recoverability from the original inputs ("Invalid primary inference"), and persistent image-assisted disagreement cannot establish label noise ("Invalid artifact verdict"). No review alleged fabrication; I independently confirmed every number (79/72/63/38%, 30/24/23 of 30, 1/8, 66–90% interval, 360 items, 240/120/30 split, 1,080 = 360×3) traces to `context/latest_results.md`, and neither candidate reached for the unverified ReGuide/DynaGuide papers.

## 5. Machine-readable blocks — valid.
- `claims-jsonl`: 6 lines, all valid JSON, IDs **C-0031…C-0036 sequential** from the given `next_free_claim_id` C-0031, all `hypothesized` with `evidence: []` and `parents:["C-0029"]`; no `supported`/`refuted` without evidence.
- `threads`: valid YAML; entries reference existing claim IDs (C-0002→C-0003/C-0021, C-0024→C-0014/C-0023, C-0027→null/null, C-0029→C-0031/null).
- This is S3, so no preregistration is expected (item 5c, queue admission, does not apply).

## 6. Readability — adequate for an outsider.
The body and ledger entries stand alone: E-0017/E-0018 are described ("board comparison of three instruction forms"; "off-board selection among ten canonical commands"), the 95% bar is explained as board-eligibility, and each new claim's `statement`/`predictions`/`falsified_by` are full sentences without bare back-references. **Brief:** in `human_language` (en), carries no IDs, evidence tags, JSON, or A/B labels ("both models"/"one model"), and is honest in every section — "Result. We don't know yet," "rest on reasoning only." The one soft spot is the topic sentence "What changed. We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible," where the body in fact only *proposes* the test that would distinguish these cases (C-0035's prior is explicitly "Low. No supplied example demonstrates two interpretations valid in a clear scene"). Read in isolation the sentence is a touch strong, but the brief immediately states "We don't know yet" and frames both cases as future tests, so a PI reading the whole brief is not misled into thinking a measurement exists. I treat this as phrasing, not a substantive overstatement, and do not reject on it.

## 7. Research overview — grounded.
Every "established" item has an audited experiment: C-0001/E-0001, C-0003/E-0002+E-0003 (and it deliberately cites the audited 41–54% vs 0–6% figures, keeping the provenance-flagged E-0009 "0.83–0.86 fixed" numbers out of the established section), E-0004 (+2 points), E-0007 (16–32% vs 100%). All six C-0031…C-0036 appear as hypotheses with "predicts," never as known. E-0010 is marked "single-seed … lacks a passing audit" and E-0009 "unresolved provenance." The "Tried and dropped" paragraph accounts for all fourteen graveyard entries (G-0001…G-0014) rather than silently omitting any. No direction is killed and no graveyard item is re-proposed.

---

The synthesis closely follows R1's recommended graft (B's reader protocol onto A's multi-locus structure with H3/C3/C4 retained) while absorbing R2's two corrections. It is faithful on every checked dimension.

```verdict
approved: true
issues: []
```