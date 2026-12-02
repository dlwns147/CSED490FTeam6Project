Now I have all the material I need. Let me perform the faithfulness check.

---

## Phase C' — Synthesis Faithfulness Check

**Summary.** I checked `synthesis.md` against `candidates/A.md`, `candidates/B.md`, `reviews/review_of_A.md`, `reviews/review_of_B.md`, and the shared ledger. The synthesis faithfully captures the substantive content of both candidates, correctly handles both fatal flaws flagged by review_of_B, produces valid machine-readable blocks with correctly sequential IDs, and writes a brief that meets all required standards. I found no dropped items without stated reasons, no distortions, and no fabricated citations. One minor imprecision in the Dropped section's characterization of B's H5 is noted; it does not rise to a validity problem. I recommend approval.

---

### 1. Dropped items

**Primary target (C-0013/15/16/17) — all five of B's hypotheses are accounted for:**

- H1 (C-0013, motion substitution), H2 (C-0015, slot proximity), H3 (C-0016, identity weak), H4 (C-0014, coverage), H6 (C-0017, boring/variance) — all present in the convergent table or explicitly noted as active competitors. C-0014 is correctly handled as "not in focus, owned by E-0022" in Shortlist item 5 and in the Divergent section.

- **B's H5 (open-loop chunked-execution accounting artifact)** is not given a claim ID and is dropped. The synthesis's stated reason in the Dropped section is: "The review found no basis for a growing queued fraction." This accurately reflects review_of_B, which says "A fixed schedule of eight actions per decision and two control steps of delay gives no reason by itself for later complete windows to contain a larger share of queued actions." The core check H5 motivated (index and eligibility normalization) is explicitly preserved: "Keep the index and eligibility checks." The reason given is legitimate; this is not a faithfulness failure, but I note that the synthesis's phrasing slightly telescopes the argument — B's H5 does not claim the fraction *grows*, it claims the *decay* is an artifact of the fixed structure, and the refutation requires the extra step "therefore no growing share, therefore H5 cannot explain the decay." A fuller statement would be: "H5 requires a growing queued share across later complete windows to explain the per-window decay; the review found no basis for such growth under a fixed 8-action chunk schedule." The synthesis would be clearer for this, but this is a presentational imprecision, not an item dropped without reason.

**Secondary target (C-0028) — all three mechanisms covered:**
B1/B2/B3 from A, and B's unnamed trio, map one-to-one onto C-0045/C-0046/C-0047. ✓

**A's discrimination table:** The synthesis does not reproduce A's full 7-column table, but all seven columns are addressed: the convergent hypothesis table covers opposing-history (M3), geometry (M2), identity decode (M5), multi-seed (M7), and board-repeat (M5-fresh); the Divergent section addresses the E-0022 mismatch (M4). The absence of an explicit reproduction of A's table is not a faithfulness violation — the synthesis reorganizes; it does not omit. ✓

**A's variance identity** (D_BF − ½(D_BB+D_FF) = (p_B−p_F)²): faithfully reproduced in Section 2 with the full derivation, cell-level-first averaging instruction, the caveats on independence and serial correlation from both reviews, and the selection-null orientation note from review_of_B. ✓

**Review_of_A unique values:** all three (variance identity, E-0022 code mismatch, schedule↔implementation crossover) appear in Section 2. ✓

**Review_of_B unique values:** all three (opposing-history counterfactual, index/eligibility separation, concordant-cell controls) appear in Sections 1, 2, and 5. ✓

---

### 2. Distorted, strengthened, or misattributed items

**E-0010 unaudited status:** consistently flagged as "unaudited" throughout the synthesis body, the brief, and the research-md. ✓

**G-0014 scope:** The synthesis correctly presents G-0014 (auxiliary target-position supervision, +0.02 [−0.03, +0.08] closed-loop switch increment) as *precedent for the dissociation* (representation present, action unchanged) rather than reviving it as a solution. The graveyard entry's revival condition ("a target-conditioned architecture whose action path demonstrably reads the supervised variable") is not stated as met. ✓

**E-0004 "audited" label:** review_of_A flagged that A labels E-0004 as "audited" without audit confirmation. The synthesis Section 4 Dropped includes: "Unverified audit and hardware attributions. The supplied ledger records supported calibration and mixed-supervision claims, but the underlying audit files for those historical runs are absent here." The synthesis does not propagate the unverified "audited" qualifier anywhere in the claims block or body. ✓

**C-0016/C-0017 priors:** A and B both say "medium" for C-0016 (identity) and "medium" for C-0017 (seeds); the synthesis convergent table says "Medium to medium-high prior across the proposals." This slight upward blend comes from B's "medium-high" for H2 and H3 being partially imported — but the synthesis applies "medium to medium-high" to C-0015 and C-0016 based on B's text, while review_of_B's falsifier and the unaudited evidence base are still accurately described. This is not a strengthening that changes what the evidence says. ✓

**Fatal flaws from review_of_B:** Both are addressed in Section 4 (Dropped):
- "One continuous steering-decay curve and a causal reading of headings" → dropped with explicit attribution to "a fatal attribution error" found by the cross-review. ✓
- "A decisive all-window regression at a guaranteed replay cost" → dropped: "the review found both causal identification and availability of late records unsupported." ✓

No fatal flaws are ignored. ✓

---

### 3. Conflicts resolved by argument

The four conflicts in Section 3 are each resolved by **proposing a cheap resolving action** (inspect one late record per layout, tabulate regressor overlap, qualify a decoder, run a crossover), not by one candidate's argument being cited as settling the question. ✓

---

### 4. Machine-readable blocks

**claims-jsonl:**
- IDs C-0045, C-0046, C-0047 — sequentially from `next_free_claim_id: C-0045`. ✓
- All have `status: "hypothesized"`, not `supported`/`refuted`. ✓
- `parents` point to existing claims (C-0028). ✓
- `predictions` and `falsified_by` are specific, concrete, and stand alone without reference to other files. ✓
- `source: "both"` on all three — appropriate since both candidates proposed these explanations. ✓

**threads block:** All referenced claim and solution IDs (C-0002, C-0003, C-0021, C-0024, C-0014, C-0023, C-0027, C-0037, C-0029, C-0031) exist in the ledger. ✓

**Queue admission:** No new prereg experiments are added in this synthesis (the vote moves to S1 to design them); no queue admission check needed here. ✓

**vote block syntax:** All required fields present, `calibration_passed: null` correct for a non-S0 stage, `split` contains two existing hypothesis IDs (C-0016, C-0017), `escalate_reason` describes the E-0022 issue in human language. ✓

---

### 5. Readability for outsiders

**Synthesis body:** Every ID introduced with a description at first use (e.g., "C-0028 (whether board–simulation disagreements recur)", "E-0001 (Spatial board calibration)", "C-0045 (run variation explains Spatial disagreements)"). Support levels tagged in body text with [OBS], [INFER], [SPEC]. The two targets (Object name-steering decay vs. Spatial per-cell repeatability) are stated as distinct in Section 1 opening sentence. ✓

**Brief:**
- No evidence tags, no JSON/YAML, no A/B candidate labels. ✓
- No claim IDs used; therefore the "ID gets a description" rule is not triggered. ✓
- Support strength stated in words: "The repeat comparison follows from probability theory," "The motion and proximity mechanisms are reasoning only," "An earlier single-seed simulation reported." ✓
- "We don't know yet" with cheapest check: "Check historical episode runtimes and one late record per layout at zero new rollout cost." ✓
- Written in English. ✓
- Covers what changed, the open question, the proposed next step, the support basis, what would falsify, and the disagreement — all required content is present. ✓

**Research-md:**
- Correctly partitions claims into "established" (experiment-backed supported/refuted: C-0001, C-0003, C-0004, C-0005, C-0007, C-0009) and "Current hypotheses" (C-0024, C-0013, C-0015, C-0016, C-0017, C-0014, C-0028, C-0029, C-0027). ✓
- Correctly identifies C-0024 as coming from "unaudited" E-0010. ✓
- Notes "the underlying historical audit files were unavailable for independent inspection this iteration" — appropriate epistemic hedge. ✓
- "Tried and dropped" section covers all graveyard entries (G-0001 through G-0014): expert-only tuning, 1-step solving, deadline conditioning, delay compensation, camera-frame gauge, int8 Jacobian, destination probes, tangent response, style-matched expert, destination feed-forward, identity selection, PI-closed hybrid execution, LUPI auxiliary supervision. ✓
- "BCall" defined at first use: "BCall uses a 9.5-million-parameter 8-bit vision encoder on the Hailo-8L and a 12-million-parameter action head on a Raspberry Pi 5." ✓
- No hypothesis is presented as established without an experiment. ✓

---

### 6. Verdict

No fatal faithfulness or validity problems found.

```verdict
approved: true
issues: []
```

---

## Independent Vote

The synthesis is now approved, adding C-0045/46/47 and carrying forward C-0013, C-0015, C-0028 in focus with C-0016 and C-0017 split. Three experiments are running (E-0020, E-0021, E-0022) targeting overlapping questions; their results are not yet in the inbox. The queue has 6 open slots. The cheapest gap right now is designing two experiments: (a) the opposing-history matched-geometry name-swap for C-0013/C-0015 (reuses saved E-0010 rollouts, near-zero board-hours), and (b) stratified fresh board-and-sim repeats on the 28 discordant Spatial cells for C-0028/C-0045–47 (the only new board time needed). C-0016 (decoder study) and C-0017 (multi-seed re-fits) each need different experiment resources and can proceed independently in split threads. E-0022's scoring mismatch (first action only, no incoming-direction matching) should be flagged to the execution audit before its results are interpreted as evidence for or against C-0014.

```vote
next: S1
focus: [C-0013, C-0015, C-0028, C-0045, C-0046, C-0047]
reason: "Design (1) the opposing-history name-swap experiment to separate recent-motion steering (C-0013) from slot-proximity attraction (C-0015) using saved E-0010 rollouts, and (2) stratified fresh board-and-simulation repeats on the 28 discordant Spatial cells to test whether per-cell deployment disagreements (C-0028) are stable or run variation."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0016, C-0017]
priority: normal
escalate: true
escalate_reason: "E-0022 (expert-versus-learner approach coverage, running) scores only the first executable action but the preregistration requires the net newly executable pre-close chunk, and matches on bearing separation alone but the preregistration also requires incoming-direction matching. Please flag these differences for the execution audit before the coverage result is used as evidence for or against C-0014."
```