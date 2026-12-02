I now have everything I need. Here is my Phase C' faithfulness check and independent vote.

---

## Synthesis faithfulness check — iteration 17, stage S3, main thread

**Overview.** The synthesis under review covers five focus claims from the previous decision (C-0013, C-0015, C-0016, C-0017, C-0028) with two targets: why a name-directed Object reach decays during approach, and whether board–float Spatial disagreements are reproducible per cell. I checked faithfulness against candidates A and B, their cross-reviews, the knowledge ledger, `STATE.yaml`, and the running experiment preregistrations.

---

### 1. Dropped items without a stated reason

**C-0015 and C-0016 are silently dropped from focus.** Both claims are in the current focus set [C-0013, C-0015, C-0016, C-0017, C-0028]. The synthesis vote sets the new focus to [C-0028, C-0045, C-0046, C-0047] and lists `split: [C-0013, C-0017]` and `park: []`. C-0015 (slot-proximity attracts commands back to the usual slot) and C-0016 (requested target remains represented but weakly influences action) appear in neither the new focus, the split, the park list, nor the kill list. The engine would lose track of two active hypotheses without explanation.

This is internally inconsistent with the synthesis body, which states: "Motion and geometry belong together in a shared opposing-history comparison." If the opposing-history experiment that tests C-0013 simultaneously discriminates C-0015 — as the synthesis correctly argues — then C-0015 must either be parked (pending E-0020 / the C-0013 split thread's result) or included in the same split thread as C-0013. The synthesis does neither. C-0016 (decoder probe, different experiment) also needs an explicit disposition.

No other dropped items were found. Both candidates discuss C-0014 (expert coverage), and the synthesis explicitly treats it in Section 2 divergent as a competing explanation being tested by E-0022 — not silently omitted. The two fatals flagged by review_of_B ("combined steering trajectory" and "decisive, nearly free regression") are explicitly dropped in Section 4 with reasons. Review_of_A's issues are addressed: the unsupported "audited" qualifier on E-0004 is handled via the dropped-items caveat, and C-0014's omission in A is corrected.

### 2. Distortion or misattribution

No items distorted or strengthened. All five new claims (C-0045 through C-0049) are status `hypothesized` with no evidence, appropriate for a new S3 output. G-0014 is cited as "precedent only, with no graveyard revival" — correctly scoped and not revived. The 2 pp / −3 to +8 interval for G-0014's closed-loop switch increment is correctly stated in both the C-0016 table row and the research-md. The `source: "both"` attribution for C-0045/C-0046/C-0047 is accurate: A's B1/B2/B3 and B's B1/B2/B3 correspond to run variation, timing, and computation respectively. C-0048 and C-0049 are correctly attributed `source: "B"`.

### 3. Conflicts resolved by argument

The synthesis handles all four conflicts in Section 3 by identifying concrete, zero-cost resolving actions (record inspection, historical runtime lookup, tabulation of common support, interval-width calculation). None is argued away. ✓

### 4. Fatal flaws from reviews

Both fatals from review_of_B are explicitly addressed in Section 4 (Dropped): (a) the combined steering trajectory is dropped with the reason "Review identified a fatal attribution error"; (b) the decisive regression is dropped with "Review identified a fatal identification and feasibility error." Review_of_A reported no fatal flaws. ✓

### 5. Machine-readable blocks

**Claims-jsonl.** IDs are sequential from C-0045: 45, 46, 47, 48, 49 — correct given `next_free_claim_id: C-0045`. No `supported` or `refuted` assignments; all are `hypothesized` with `evidence: []`. Each claim has a complete `statement`, `predictions`, and `falsified_by` in full sentences. ✓

**Vote block syntax.** Valid YAML, all required fields present. The validity problem identified under item 1 above (missing disposition for C-0015 and C-0016) is a content issue in the vote, not a syntax issue.

**No prereg block** in an S3 synthesis — not required. ✓

**Threads block.** Present but not a specified output for S3. The IDs it references (C-0002, C-0003, C-0021, C-0024, C-0014, C-0023, C-0027, C-0037, C-0029, C-0031) are all existing claims; no fabrication. The block appears informational rather than actionable by the engine, so it is not a validity issue, but it is extraneous to the stage specification.

### 6. Readability for an outsider

The synthesis body is written for a reader unfamiliar with the project. First-use IDs are explained: "E-0001 (the Spatial board calibration)," "G-0014 (retired auxiliary target-position supervision)," "E-0010 (one corrected-history training fit, unaudited)," and "ExpertP, the privileged simulator controller." The three evidence rows at the top of Section 1 clearly separate different experiments and denominators — directly addressing the fatal from review_of_B. The (p_B − p_F)² formula is preceded by prose definitions of D_BF, D_BB, D_FF. Numbers carry units and denominators. The binary distinction "one model" / "the other model" appears only where needed. No unexplained abbreviations in body text (LIBERO is a public benchmark name, acceptable for an ML audience).

**Brief block.** No evidence tags, no JSON/YAML, no A/B labels. Sections present (what changed, questions, result, support, falsifiers, disagreements, next step). Support is qualified: "reasoning only." Written in English (human_language: en). Passes. ✓

**Research-md block.** Established results are reported from "this synthesis used the historical overview and ledger for their audit classifications" — properly caveated. No graveyarded items listed as alive (Section "Tried and dropped" enumerates them). C-0024, C-0028, C-0027, C-0029 and their sub-hypotheses are presented as "hypothesized" or "open." ✓

### 7. Research overview integrity

No "established" claim in the overview is backed only by an unaudited experiment; the caveats on E-0010 (unaudited) and the indirect E-0006 ("reportedly") are present. The graveyard is properly reflected in "Tried and dropped." ✓

---

**Verdict.**

```verdict
approved: false
issues:
  - "C-0015 (slot-proximity attracts commands back to the usual slot) and C-0016 (requested target remains represented but weakly influences action) are both in the current focus but have no disposition in the vote — absent from focus, split, park, and kill. The synthesis body states that C-0013 and C-0015 'belong together in a shared opposing-history comparison,' which implies C-0015 must either be added to the split alongside C-0013 or explicitly parked. C-0016 (decoder probe, different experiment) likewise requires an explicit disposition. As written, the engine loses track of two active hypotheses."
```

---

## Independent vote — Phase D

The inbox for the main thread is empty (no results to analyze). Three main-thread experiments are running: E-0020 (moving-state name-swap replay, targeting C-0025), E-0021 (teacher/TurboVLA comparison, targeting C-0026/C-0002), E-0022 (expert-coverage comparison, targeting C-0014/C-0023). Queue has six slots free and four experiments already running or queued across threads.

The five focus claims now have mechanistic hypotheses (this S3 output). C-0013 and C-0015 share the same discriminating measurement (opposing incoming histories at matched geometry); C-0017 (seed inflation) needs independent training fits, a different experiment; C-0016 (decoder probe) needs a third experiment type. C-0028 (Spatial reproducibility) has three testable sub-hypotheses (C-0045/C-0046/C-0047) but no preregistered experiment. Fresh Spatial repeats are a direct board measurement, no training required, and address the "is there a real deployment gap at all" question before spending GPU time on crossover designs.

The correct disposition for C-0015 is to park it pending E-0020 results: E-0020's first-and-last-eligible-decision design will show whether name-swap commands change as the gripper approaches the slot, which partially addresses C-0015 (the same opposing-history experiment that tests C-0013 also discriminates C-0015 — they belong in the same thread). C-0016 should also be parked pending E-0022 (which reconciled with its locked horizon may show weak steering on expert vs. learner states, informing the representation hypothesis).

```vote
next: S1
focus: [C-0028, C-0045, C-0046, C-0047]
reason: "Preregister fresh within-system and cross-system repeats on pinned Spatial scenes to test whether board–float disagreements (C-0028: 28 of 210 cells disagreed once per system) exceed within-system variation (C-0045) before designing the timing or inference crossovers (C-0046, C-0047); split motion-substitution (C-0013) and seed-inflation (C-0017) to their own S1 design threads; park slot-proximity (C-0015) and weak-action-influence (C-0016) pending E-0020 and E-0022 results."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: [C-0015, C-0016]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: [C-0013, C-0017]
priority: normal
escalate: false
escalate_reason: ""
```