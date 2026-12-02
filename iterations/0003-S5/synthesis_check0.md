I've now verified the synthesis against all five inputs (A, B, R1, R2) and the underlying data/ledger. Every quantitative claim reproduces exactly from the raw files, the machine-readable block is valid, and the review-flagged flaws are all handled. Here is my Phase C′ faithfulness check.

---

# Phase C′ — Synthesis faithfulness check (iteration 3, S5)

**Role.** This is iteration 3 (odd → Codex synthesized `synthesis.md`; I check faithfulness, per PROCESS §3.C). I check whether the synthesis faithfully preserves A/B/R1/R2 and whether its blocks are valid — not whether I would have decided differently. [OBS:process/PROCESS.md]

## 1. Dropped items (A/B) without a stated reason — none found
Every substantive candidate item is carried forward or explicitly dropped with a reason in §4:
- **A** — F0-A audit concern (→ §3 conflict 1 + §4, rescoped per R1 to the S8 gate); F0-B 370-mismatch (→ §4, dropped: belongs to the expert positive-control panel, which qualified); F0-D graveyard G-0005 (→ §2 + §4 "Automatic revival of G-0005"); hierarchical-controller / GPC / DANN / IRM closest-work (→ §2 divergent); two-head latency (→ §1 C-0020 row, hard exclusion dropped in §4, measurement need retained); `review_passed:false` + cost-ordered plan (→ §5). [OBS:candidates/A.md][OBS:synthesis.md]
- **B** — sampler provenance catch (→ §2 "B · Sampler provenance"); 82→32/14/9/27 decomposition (→ §2); Δ₁ₐ and difference-in-differences estimands (→ §2 + §3); "factual-command replay first" (→ §5 #1); the C-0020 dual-reading catch (→ C-0020 `falsified_by`: "Rollout failure alone cannot identify a coverage deficit"). [OBS:candidates/B.md]
- All of R2's "must-survive" items are present. The only B critique not surfaced verbatim is R1's note that B's literature search was self-limited — but A's verified closest-work citations are retained precisely to fill that gap, so nothing substantive is lost. [OBS:reviews/R2.md][OBS:reviews/R1.md]

## 2. Distortion / strengthening / misattribution — none found
I re-derived every number the synthesis carries against the raw files; all are exact:
- C_plan 0.847/0.813, C_UNP 0.21 vs ρ1 0.02, **+0.19 [0.10,0.29]**, missed 0.60 gate, both arms 0.74 nominal-A vs BCall 1.00 [OBS:experiment/results/gate1_p_reach.txt][OBS:experiment/results/gate2_p_mix.txt].
- 82 named starts → **32/14/9/27** (0B 42→22/4/4/12; 1A 40→10/10/5/15) and shares **0.82/0.56/0.50/0.39/0.24/0.15** [OBS:experiment/results/gate2_trajectories.txt].
- The §4 corrections match the data: **0/162 is E-0004** (C-0005), E-0010 is **0/188** across arms, 1A is **10/40 conditional vs 10/50 unconditional** [OBS:knowledge/claims.jsonl][OBS:experiment/results/gate2_trajectories.txt].
No `[SPEC]`→`[FACT]` promotion. The provenance point is reported at the correct strength — "the comment alone establishes no protocol deviation" — matching `g363.sh` (comment describes phase-partition; command omits `--phase_src`) and the log (group weighting only, no phase draw counts), not strengthened into a confirmed deviation [OBS:experiment/results/g363.sh][OBS:experiment/results/train_logs_excerpt.txt]. Claim parentages in §3 are correct and even incorporate R2's catch that C-0023 also parents on C-0018 [OBS:knowledge/claims.jsonl].

## 3. Conflicts resolved by argument instead of action — none
All seven rows in §3 carry an explicit cheapest resolving action **and** a cost (0 GPU-h inspections; ~3–3.5 / ~3 / ~1 / 7–11 GPU-h fits), including the citation-provenance dispute ("inspect A's fetch record separately… 0 GPU-h"). [OBS:synthesis.md]

## 4. Review-flagged fatal flaws / fabrications ignored — none
R1's three fatal flaws against A are all in §4 Dropped: portfolio-wide S6 audit gate (misreading of the guard), "C-0020/C-0022 failure cannot falsify C-0019" (different interventions), and the invalid convex-composition reduction + timing-based deployment exclusion (the (1,0)/(0,2)→(0,1)-outside-the-segment argument; 31.2 ms is one head on LIBERO-10, 62 ms is conjecture). R1's fabrication suspicion ("four session-local fetches") is handled as an open provenance conflict with a resolving action, correctly not asserting any paper is fictitious. R2 reported no fatal flaw or fabrication. [OBS:reviews/R1.md][OBS:reviews/R2.md]

## 5. Machine-readable block validity — valid
- `claims-jsonl` parses as valid JSON: six `update` ops on existing C-0018…C-0023.
- No `supported`/`refuted` status anywhere (statuses are observed/hypothesized/open), so the evidence rule is not violated; no evidence arrays were fabricated. [OBS:knowledge/SCHEMA.md]
- No new claim ids are created, so "sequential from C-0024" is trivially satisfied.
- S5 is a think stage (not S1/S6) → no prereg block required, and none emitted; no `refs`/`matrix` blocks either, which is correct since no citation was newly verified this session. Fence tag is exactly `claims-jsonl`.
- Reclassifying C-0020 and C-0022 to `kind: question` is faithful (A explicitly recommends reclassifying both; B treats both as diagnostic/dose-control). Keeping C-0021 as a `hypothesized` solution with its *structural guarantee* dropped and only a penalty-specific empirical claim retained is faithful to both A (one-sided kill, retain as regulariser) and B (kill the guarantee, keep the empirical question); not graveyarding it now is correct, since graveyarding requires both votes at the decide phase (PROCESS §4). [OBS:candidates/A.md][OBS:candidates/B.md][OBS:process/PROCESS.md]

## Non-blocking observation (not grounds for rejection)
The rewritten `notes` on C-0021 drops the explicit Group DRO/JTT trivial-baseline ids (`arXiv:1911.08731` / `arXiv:2107.09044`) and the P-CONF flat-dose guard that were in the prior ledger note. This is a condensation, not a distortion: those refs remain in `refs.jsonl`/`matrix.csv`, and the matched-dose reweighting comparison is preserved in §3 conflict 4. Per the rubric ("reject only for real faithfulness or validity problems, not for style") this does not block approval. [OBS:knowledge/literature/refs.jsonl][OBS:knowledge/literature/matrix.csv]

**Conclusion.** The synthesis faithfully preserves both candidates and both reviews, introduces no distortion or unsupported status change, resolves every conflict with a costed action, and emits a syntactically valid, evidence-rule-compliant block.

```verdict
approved: true
issues: []
```