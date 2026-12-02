I now have everything I need to write the cross-review. Let me compose it.

---

## Cross-review: candidate.md (S1 Diagnose, Thread T02 — Is the paraphrase command identifiable from text alone)

**Summary.** The candidate reviewed the queue-dependency problem with E-0026, proposed a blinded human text panel (proposal 1) as a prerequisite experiment targeting C-0029, and a matched image-comparison panel (proposal 2) contingent on proposal 1 results. Both proposals are technically sound and correctly address the focus claims (C-0029, C-0031, C-0035). No fatal flaws were found. The candidate's main fixable weaknesses are minor: bge-base is not introduced on first use, and the bootstrap draw count is unspecified. The dependency ordering (text before image) is correctly justified and the control-item design is well-thought-out.

---

### 1. Fatal flaws

None.

The candidate correctly identifies that E-0026 (the currently locked image-assisted panel) depends on E-0024 for Item-MK eligibility labels, while E-0024 targets C-0027/C-0037/C-0038/C-0040 (the robot-init family) and will produce no such labels — a structural queue inconsistency independently confirmed in STATE.yaml and experiment/prereg.md. The two proposals below the queue note constitute a principled replacement that resolves this problem: proposal 1 produces the Item-MK labels; proposal 2 uses them.

The choice of human readers (not model readers) for proposal 1 is consistent with C-0029's explicit scope: "whether an independent *human* reader can recover the benchmark's intended command." The candidate correctly notes that E-0026 uses model readers (describing it as "the locked image-assisted model-reader study"), then proposes human readers for the new text panel. This is not contradictory; it is a correction in line with the claim's scope.

The competing-hypothesis tables are correctly constructed. For proposal 1, all three rows predict distinguishable observations and each leads to a different ledger consequence. The experiment would not be worthless under any branch.

---

### 2. Evidence problems

None. All referenced facts are traceable in the bundle:

- bge-base 79% exact-command accuracy on 360 items, associated with E-0018 (the off-board selector comparison): consistent with C-0029's statement ("bge-base 0.79") and context/latest_results.md. [OBS:knowledge/claims.jsonl] [OBS:context/latest_results.md]
- 95% board-eligibility threshold: stated in C-0029. [OBS:knowledge/claims.jsonl]
- E-0024 as a robot starting-pose study targeting C-0027/C-0037/C-0038/C-0040: confirmed in STATE.yaml. [OBS:STATE.yaml]
- "The supplied records establish a two-camera dump for an Object experiment only": correct — g345b is the Object-study camera dump; Spatial image availability is unconfirmed in context/latest_results.md. [OBS:context/latest_results.md]
- No citations to external papers; all claims tagged [OBS] or [INFER]. No fabrication risk.

---

### 3. Fixable weaknesses

**W1 — bge-base not introduced on first use.** The candidate begins the body of proposal 1 with "E-0018 (the off-board selector comparison) reported 79% exact-command accuracy for bge-base." A reader without the knowledge bundle does not know what bge-base is; it should be introduced as "bge-base (a sentence-embedding retrieval model)." Similarly, "10 canonical command strings" and "360 off-panel variants" are numbers that come from C-0029 and E-0018 context — a brief parenthetical derivation on first use would make the document self-contained.

**W2 — Bootstrap draw count unspecified in proposal 1.** The candidate specifies "95% interval resampling whole base tasks" for the panel-wide estimate but does not give the draw count. The preregistered E-0026 uses 10k draws (seed 20261202). Using the same convention would ensure reproducibility.

**W3 — Only two proposals offered.** The stage instructions permit up to three; the candidate offers two. A third low-cost proposal targeting C-0032 (similarity scoring misses encoded command distinctions) or C-0033/C-0034 (lexical and relational-role errors) could be designed at near-zero GPU cost (re-running bge-base scores under alternative aggregation on the existing 360 items) and would discriminate additional hypothesized mechanisms in the same human-reader data. The absence is not a flaw — the instructions say "up to" — but it leaves information gain on the table.

**W4 — Human reader availability is flagged but not resolved.** Proposal 1's cost estimate is "0 GPU-hours, 0 board-hours and at most 180 human item judgments," and "Human availability is unverified" appears parenthetically. The candidate could strengthen this by explicitly stating a fallback: if human readers are unavailable within a specified window, substitute model readers (which then tests a different question — model-reader recoverability — and should update a different claim). Without a fallback, the proposal is blocked on an external dependency with no defined resolution.

**W5 — Proposal 2 image-availability gap acknowledged but not resolved.** The candidate correctly notes that Spatial images are unavailable in the confirmed records ("returns unresolved cases to S1"). But the proposal does not bound the probability of falling back: if fewer than ten qualifying items have renderable images, the entire proposal 2 halts. A brief screening step (before the full proposal 2 effort) — checking image availability for the top 20 expected Item-MK items from proposal 1 — could prevent running proposal 1 only to find proposal 2 is immediately gated.

---

### 4. Unique value

**UV1 — Queue-issue diagnosis is precise and correct.** The candidate independently restates the dependency mismatch between E-0026 and E-0024 with explicit evidence tags and the structural reason (E-0024 is a T01 robot-init experiment producing no ambiguity labels). This should survive into the synthesis verbatim. Prior iterations identified the same issue (STATE.yaml pending_human entry and decision.yaml), but the candidate's restatement here is cleaner and self-contained.

**UV2 — Forced-choice plus elimination citation is a principled design detail.** Requiring each reader to (a) lock a best guess first, (b) then mark all compatible commands, and (c) cite the specific phrase that eliminates the closest alternative is a well-calibrated protocol. It separately measures forced-choice accuracy (which inflates apparent identifiability) and genuine textual uniqueness. The locked E-0026 does not explicitly include this citation requirement, making proposal 1 a more evidence-rich design.

**UV3 — Control items test both directions simultaneously.** The candidate requires each reader to pass both a "clear" control (four items with one explicit answer) and an "ambiguous" control (four items with two answers after deliberate removal of the distinguishing relation) before data are admitted. This checks that the protocol can elicit ambiguity responses even when the interface simultaneously asks for a forced guess — a subtle confound that could cause under-reporting of multi-compatible verdicts.

**UV4 — Dependency ordering is correctly argued.** "Starting with images would spend the scarcer visual-review effort before establishing whether the wording left that rival plausible" is a correct and terse argument for why proposal 1 must precede proposal 2. This priority argument should carry directly into the synthesis.

---

### 5. Clarity

**CL1** — "bge-base" and "E-0018" are used without definition at first occurrence (addressed in W1 above).

**CL2** — In proposal 1, the sentence "flag any unsampled nonempty stratum as a coverage gap" is clear to a practitioner but could benefit from saying what stratum structure is used (by base task, bge-base error/correct, or both).

**CL3** — In proposal 2, "Use 10 to 20 qualifying items. If more than 20 qualify, sample across base tasks using seed 20261202." — it is not stated whether this 10-20 bound is on items before or after the scene-availability check. The proposal adds "If fewer than ten clear matches exist, report coverage and return to S1," which handles the lower end, but the upper bound sampling step should come after quality verification, not before. This ordering should be made explicit.

**CL4** — "balanced readers across conditions over items, with each reader seeing each item once" is correct but the phrasing is terse. For six readers and two conditions on each item, the balance means reader 1-3 see condition A and 4-6 see condition B, with reader-to-condition assignment balanced across items. A brief clarification would help a reviewer auditing the balance.

---

```verdict
fatal: []
fabrication_suspected: []
unique_value:
  - "Queue-issue diagnosis: E-0026 depends on E-0024 (robot-init) for Item-MK labels it will never produce; stated with evidence and correct structurally"
  - "Text-panel protocol requires each reader to cite the eliminating phrase, separating genuine textual uniqueness from forced-choice accuracy"
  - "Control design tests both clear and ambiguous directions simultaneously, guarding against under-reporting of multi-compatible verdicts"
  - "Dependency ordering argument (text before image) is correct and should carry into synthesis verbatim"
```