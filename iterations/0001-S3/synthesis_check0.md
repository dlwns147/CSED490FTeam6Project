I've now read all inputs: the charter/process/directives/state, both candidates (A.md, B.md), both reviews (R1.md, R2.md), the synthesis, the full knowledge ledger (claims, graveyard, refs, schema), the E-0005 prereg + lock, and the selection-line source log. Here is my Phase C' faithfulness check of the synthesis.

# Phase C' — Synthesis faithfulness check (S3, iter 1; synthesizer = Codex, checker = Claude)

## 1. Dropped items — all have stated reasons
Every hypothesis from both candidates is accounted for, so no silent drops [OBS:synthesis.md]:

| Candidate hypothesis | Where it landed |
|---|---|
| A.H1 / B.H1 slot-consistent pre-close supervision | §1 convergent; `update` C‑0006 (not re-added — avoids R1's double-count flaw) |
| A.H3 copycat / B.H2 motion-history | §1 convergent → C‑0013 (`source:both`) |
| A.H2 off-support / B.H5 coverage | §1 convergent → C‑0014 (`source:both`) |
| A.H4 visual-geometry attractor | §2 divergent → C‑0015 |
| A.H5 weak language-path gain | §2 divergent → C‑0016 |
| A.H6 artifact (seed/variance/drift) | split: seed part → C‑0017; reset-drift part → §4 Dropped with reason ("P-MIX used pinned resets after the fix") |
| B.H3 capture-fails-after-selection | §2 divergent → C‑0012 |
| B.H4 heading-margin overcount | §2 divergent → C‑0011 |

A's measurements all reappear: M_g2→conflict row 1 + shortlist; M_hist→conflict row 3; M_dec→conflict row 5; M_dag→conflict row 3 + shortlist #5; M_seed→C‑0017 + shortlist #8; M_rev folded into the stratified comparison [OBS:synthesis.md]. B's reset+replan replay and the 0B/1A framing both survive [OBS:synthesis.md §1, §3]. The only genuine drop — A's literature anchors (copycat/DAgger/Group‑DRO/forgetting) — is in §4 with a stated, rule-consistent reason ("not fetched this session"); the mechanisms themselves are all retained and the papers already sit verified in `refs.jsonl` [OBS:knowledge/literature/refs.jsonl]. [INFER] Compliant with criterion 1.

## 2. No distortion / strengthening / misattribution
- No status inflation: all seven new claims are `hypothesized`; C‑0006 stays `hypothesized` (not promoted — correct, since E‑0005 gate 1 missed the absolute gate and gate 2 is unresolved) [OBS:knowledge/claims.jsonl, C-0006][OBS:context/selection_line_queue.md]. No SPEC→FACT.
- SPEC/INFER tags preserved on every speculative mechanism [OBS:synthesis.md §2].
- Numbers verified against source: 32 vs 10/14 first-window, 22/19/24 later; +0.02 [0,+0.05]; the 0B 22→7/6/6/3 and 1A 10→0/5/3/2 table; 0/162; 0.10→0.46; 382–430 mm — all match the P-MIX trajectory/outcome tables and the P-PHASE gate‑1 line [OBS:context/selection_line_queue.md].
- Attribution is *tightened*, not distorted: A's loose catch-all `E-0004` for the P‑DOSE reset-switch fact is correctly re-anchored to `E-0003` (= P‑DOSE 3‑seed) [OBS:knowledge/claims.jsonl, C-0003]; capture/approach-magnitude correctly pinned to `E-0005` [OBS:context/selection_line_queue.md]. The internally inconsistent "15/32" is replaced by the detailed 20/32 (11 slot + 9 other) with the inconsistency flagged [OBS:synthesis.md §4]. [INFER] Compliant.

## 3. Conflicts → resolving actions
All five §3 rows carry a concrete "cheapest resolving action and cost," not argument: read the queued gate + retention/endpoint tables (~0 add'l GPU‑h); paired A/B replay at reset + first eligible replan after frame 7 (inference-only if records suffice); recorded-state availability + stratified prompt-response; held-out-expert vs geometry-matched reversal; tensor-provenance inspection for the decoder [OBS:synthesis.md §3]. [INFER] Compliant.

## 4. Review-flagged fatal flaws — none ignored
R1 reported no fatal flaws/fabrication for either [OBS:reviews/R1.md]. R2's two fatal flaws against A are both honored, not overridden by R2's B-preference [OBS:reviews/R2.md]:
- **Gate 2 can't isolate label source** → §3 row 1 + §4 bullet 2; C‑0006 is ranked #1 only as a registered endpoint readout, explicitly *not* as A's "decisive fork" [OBS:synthesis.md §3,§5].
- **Image-only latent can't decode the requested name** → §4 bullet 3; the surviving hypothesis C‑0016 is reformulated to require "a qualified downstream *prompt-conditioned* readout," removing the invalid assay [OBS:synthesis.md C-0016]. No fabrication was alleged and none is carried. [INFER] Compliant.

## 5. Machine-readable block
- Valid JSONL: 1 `update` + 7 `add`, each parses (apostrophes in strings are legal; no embedded double quotes) [OBS:synthesis.md].
- IDs sequential from the given next free id: C‑0011…C‑0017; no collision with the C‑0001…C‑0010 ledger; A.H1 correctly routed to an `update` of existing C‑0006 rather than a duplicate [OBS:knowledge/claims.jsonl].
- No `supported`/`refuted` asserted (all `hypothesized`), so the evidence-strength rule isn't triggered; evidence refs (E‑0003/4/5/7) all exist in the ledger [OBS:knowledge/SCHEMA.md][OBS:knowledge/claims.jsonl].
- Graveyard clean: no G‑0001…G‑0013 item re-proposed. C‑0016 is a *mechanism hypothesis*, distinct from the killed P‑USE/HEF decoder *method* (G‑0004) and reformulated away from it; S3 forbids designing a solution, so no `revive_if` is owed [OBS:knowledge/graveyard.jsonl].
- Prereg completeness (criterion 5's S1/S6 clause) is N/A: S3 is a hypothesis stage; the block is correctly `claims-jsonl` only, no prereg emitted [OBS:process/PROCESS.md §2]. [INFER] Compliant.

## Verdict
No faithfulness or validity defect found. Nothing substantive dropped without reason; no distortion, strengthening, or misattribution (attributions are in fact corrected); all conflicts converted to costed actions; both of R2's fatal flaws addressed; the knowledge block is valid, sequentially-id'd, status-correct, and graveyard-clean. Non-blocking observations only (not grounds for rejection, per "reject only for real faithfulness/validity problems"): R1's CAST (arXiv:2508.13446) flag for S4/S5 is not carried forward, and A's theoretical-literature labels are dropped though their mechanisms survive — both defensible at S3.

```verdict
approved: true
issues: []
```