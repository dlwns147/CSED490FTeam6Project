I now have everything needed to write the cross-review. Here is my Phase B review of the candidate's Stage S1 (Diagnose) answer for thread T03, which focuses on C-0036 (Record mismatches inflate command-selection errors).

---

## Cross-Review — Thread T03, Stage S1

**Summary.** The candidate proposes a single experiment: reconstruct the historical item-level records from the off-board command-selection evaluation (referred to as E-0018 in context/latest_results.md) to determine whether any selector choice was stored or scored incorrectly. The proposal is factually grounded, correctly scoped to C-0036, and sets the GPU cost at zero — the right answer for a pure data audit. No citations are made to external papers, so there is no fabrication risk. The main weaknesses are structural: the required opening summary is missing, only one experiment is proposed where up to three are permitted, and one selector is unnamed.

---

### 1. Fatal flaws

None. The mechanism being targeted is correct. C-0036 (record mismatches inflate command-selection errors) claims that at least one apparent error arises from a mismatch between the stored command, candidate identifier, or score — not from the selector's capability. The direct and cheapest test of that claim is to decode each historical choice from the original output and compare it to the benchmark source. The candidate identifies this correctly.

There is no wrong mechanism, no missing closest work (the hypothesis does not involve a novel method), and no trivial alternative explanation that is ignored. The proposal does not propose a solution; it stays within the diagnostic scope the stage requires.

---

### 2. Evidence problems

None. The candidate makes no citations to external papers; every factual claim is tagged `[OBS:context/latest_results.md]` or `[INFER]`. The figure "bge-base recovered the intended command on 79% of 360 held-out LIBERO-Plus Spatial paraphrases" is consistent with C-0029 (observed status, same evidence reference), so no misattribution is present.

The only potential concern is "four reported selectors": C-0029 names three (bge-base, a 7B chooser, all-MiniLM). The fourth is implied by context/latest_results.md, which the candidate correctly cites. This is not a fabrication, but it is an unexplained reference — see Section 5 below.

---

### 3. Fixable weaknesses

**W1 — Missing opening summary.** The stage and project rules require every answer to open with 2–4 plain sentences stating what was looked at, what was concluded, and how certain the author is. The candidate opens instead with background about E-0018's aggregate result, then moves into the proposal. A reader arriving cold does not know immediately that the answer recommends one zero-cost audit rather than a GPU experiment.

**W2 — Only one experiment proposed.** The stage instructions permit up to three ranked proposals. While C-0036 has only one primary discriminative test, a second proposal targeting the scenario where the audit cannot reconstruct some items (incomplete coverage) would add value. For example: a minimal item-level re-run of one selector on a 20-item stratified sample using the same benchmark revision would verify whether the current archived records are reproducible without full re-execution. This costs roughly 0 GPU-hours and directly handles the "some choices cannot be independently reconstructed" branch of the competitor table, which the candidate currently sends back to S1 without further narrowing. The absence of a second proposal is not a fatal flaw because the stage says "up to 3," but it weakens the coverage.

**W3 — Fourth selector unnamed.** C-0029 names three selectors. The candidate refers to "four reported selectors" without identifying the fourth. Even a note that the fourth is named in context/latest_results.md would make the proposal self-contained for a reader who has not read that file.

**W4 — "Why the top proposal beats the others" does not name alternatives.** The section correctly argues that aggregate replay and a fresh model run are inferior. It does not name what else was considered (e.g., per-item human spot-check, cross-selector consistency analysis, re-running one selector on a sample). Naming and dismissing two specific alternatives in one sentence each would make the choice explicit rather than implicit.

---

### 4. Unique value

**UV1 — Zero-GPU-cost framing is correctly identified.** This is not obvious: one might reach for a fresh selector run to check consistency. The candidate correctly recognises that C-0036 is about whether the *historical* record is faithful, so a fresh run cannot establish what the original run chose. This distinction is well-argued and survives into synthesis.

**UV2 — Four-way competing-hypothesis table.** The table distinguishes four outcomes: (a) at least one reported failure decodes to the source command (supporting C-0036); (b) all choices reproduce faithfully, F=R=0 (refuting C-0036); (c) discrepancies exist but do not change any item score; (d) incomplete coverage. This decomposition is richer than a binary pass/fail and correctly identifies that case (c) — defects that don't flip a score — should be recorded separately from case (a). That distinction matters for the parent thread T02, which uses the verified error rows for the human-readability study.

**UV3 — Known-answer sanity check design.** The check requires two synthetic items (one correct, one incorrect), a shuffle while preserving identifiers, verification that both scores reproduce, then a swap of the two reference identifiers, with the audit required to recover exactly one flip in each direction. This catches both a silent total-miss (audit fails to find any flip) and a one-sided bias (audit flips only one direction). Removing one raw output must mark that item unresolved — this directly tests the coverage-reporting logic. The check is non-trivial and appropriate.

**UV4 — Board-panel items flagged for separate tracking.** Keeping the 30 board-panel items separate during the reconstruction matters because those items determine the 95% board-eligibility threshold. The candidate notes this explicitly; it should survive into synthesis.

---

### 5. Clarity

**CL1 — Missing opening summary** (also W1 above): the first paragraph does not give a reader arriving cold a bottom-line answer.

**CL2 — "four reported selectors"**: named without listing all four. See W3 above.

**CL3 — "constrained chooser"**: this term appears in step 2 and probably refers to the 7B LLM selector named in C-0029. It is inferable but not defined inline. One parenthetical would resolve it.

**CL4 — Formula presentation**: the net correction formula is typeset as `\(F\)`, `\(R\)`, and `100(F-R)/360` — raw LaTeX. This renders correctly in some systems but not all. Defining F and R as plain English with subscripts or a small inline table would be more robust.

None of these is fatal, but CL1 and CL2 would mislead an outsider reading the proposal without the broader thread context.

---

```verdict
fatal: []
fabrication_suspected: []
unique_value: ["zero-GPU reconstruction correctly identified as the decisive test for C-0036 — a fresh selector run cannot establish what the original run chose", "four-way competing-hypothesis table distinguishes score-changing mismatches from score-preserving defects and from incomplete coverage", "known-answer sanity check with controlled synthetic flips tests both total-miss and one-sided bias in the audit logic", "board-panel items (30 cells) flagged for separate tracking against the 95% eligibility threshold"]
```