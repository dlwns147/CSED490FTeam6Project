# K1 re-gate under the new value rule: class raised to moderate, verdict stays REJECT on the test design

In the previous turn I wrote "No response requested." instead of the revise_2 re-gate of K2, so that gate was not delivered. I can produce it next if you want; it is not part of this re-gate.

## 1. My earlier value veto does not meet the new rule

My revise_1 reason was that K1 is decision-free: arXiv:2612.03777 already uses selectors built for each downstream policy, and a KILL against uniform choice does not license reusing a teacher's selector.

The other gate names a prospective decision: "whether adverse transfer disqualifies this prospective supervision-selection strategy" (regate_1, `open`). Its supporting evidence is that the published policy-specific scorer, the killed takeover intervention (G-0016) and E-0032's recovery training "do not settle this contrast".

Under the new rule I must cite evidence that settles this intervention, and I cannot:
- arXiv:2612.03777 (I read §5.4, §6.1 and Table 1 in revise_1) trains a separate scorer for each policy. It "reports no experiment in which a scorer or region learned for one policy is applied to another."
- No record I opened tests a teacher-selected state against a uniformly chosen state with the same frozen student finishing both.
- A WIN would disqualify teacher-success selection for a distilled student. That is a prospective choice, which the new rule counts as a decision.
- My asymmetry point still holds: a KILL against uniform choice does not license the teacher's selector, because a student-specific selector could still beat it. But that limits only one outcome; the WIN side still changes the choice.

So the value split goes to the other gate: **class is moderate**. The 2612.03777 passage I cited is not a shown duplicate of this intervention.

## 2. The design objection keeps its own verdict

**Provenance and population mismatch: still open.**
- My round-1 reason: "Candidate states are one teacher-approach and one student-approach per cell. Covariate shift … gives D>0 and meets WIN."
- The unchanged clause that carries it: the proof-of-concept uses "two prespecified approach rollouts, one per policy".

Under the operational framing, the other gate replies that own-state familiarity "cannot make the teacher selector harmless while satisfying WIN". That is true only on mixed pairs. The decision it names concerns teacher-success selection of supervision. There, every candidate state comes from teacher rollouts (or from one shared source), so where a state came from is the same for both candidates.

Counterexample that reverses the named decision:
- Suppose on pairs of two teacher approaches both policies share their ordering, so D≤0 and the selector is harmless or helpful.
- On the registered mixed pairs, the teacher is more likely to finish from its own approach and the dagger-trained student from its own. That gives D>0 and WIN fires.
- The selector would then be disqualified for a population where it is not harmful.

So WIN can occur while the named decision should go the other way. By the verdict order that is REJECT with repair, not PARK.

**Precision for KILL: still open, and both gates agree.** At q=.25 and D=0 the half-width is about 4.8 pp at 105 cells and 8.5 pp at 33. Ruling out 5 pp needs at least 97 independent cells before clustering on about 9–10 tasks. Fewer than 105 cells are eligible once tasks whose first operation is not a placement are removed. These figures are projections. Fixing the design does not remove this; it becomes the census fact the preregistration must report.

**Single objection that would still block if the others were fixed:** provenance. The candidate pairs must come from the population the decision applies to.

## 3. Answers to the other gate's points

| Other gate's point | My answer |
|---|---|
| "Own-state familiarity … cannot make the teacher selector harmless while satisfying WIN" | Correct on mixed pairs only. It misses the population the decision applies to (§2 counterexample). |
| "No current board practice uses this selector, limiting the contribution to prospective supervision allocation" | Agreed. That is why the class is moderate and not strong. |
| Precision and runtime are "missing in packet" | Agreed. This was the PARK fact; it is now secondary to the design repair. |
| "Do not infer an intrinsic geometric preference or a particular representation from a reversal" | Agreed. My repair goes further: draw both candidates from the same source, so the reversal is not a provenance effect. |

```gate
gate:
- {id: "K1", verdict: REJECT, class: moderate, pattern: "strawman-rival", parent: "", missing: "", searched: "2026-12-13; no new operation; reused this conversation's fetch of arXiv:2612.03777v1 §5.4/§6.1/Table 1 and searches.jsonl 2026-12-12/13 handoff queries; the other gate's 2026-12-13 handoff queries", nearest: "arXiv:2612.03777 §5.4/§6.1: per-policy scorer and per-policy historical-best points; Table 1 full-task 86.2/55.0/37.0 vs 86.8/56.2/33.2; no cross-policy selector tested. Internal G-0016 (killed takeover), E-0032 C-0054 (HOLD), batch 15 K1", shown: "Handoff quality depends on the downstream controller, and selectors are built per policy. No record tests a teacher-success selector against uniform choice with the same student finishing both.", open: "Whether teacher continuation success, used to choose among candidate approach states, lowers a distilled student's first-placement success versus uniform choice on candidate pairs where both states share a source, i.e. the population where that selection would be used.", reason: "Value: under the rule, no cited result settles this intervention, and the other gate's prospective decision (disqualify teacher-success selection for supervision) is changed by a WIN, so moderate (my earlier decision-free veto withdrawn). Design, still open: candidates are 'two prespecified approach rollouts, one per policy', so own-state familiarity gives D>0 and WIN on mixed pairs even when teacher and student share their ordering on teacher-only pairs (D<=0). WIN would then disqualify a selector that is harmless where it would be used. That reverses the named decision, so REJECT with repair. Precision for KILL also open (both gates): about 97 independent cells needed at q=.25 before clustering vs fewer than 105 eligible, about 9-10 task clusters (projection).", contribution: "Shows whether a teacher's continuation success is a harmful criterion for choosing approach or handoff states for its distilled student, which settles whether teacher outcomes may select such supervision without validation on the student.", repair: "Draw both candidate states of every pair from one source: two independent teacher approach rollouts (the population of teacher-success supervision selection) or a policy-independent prefix source. Keep D, the frozen student, the first-placement endpoint and the task-cluster interval. Report the 33-cell census (eligible pairs, q by task, restoration fidelity, total GPU-h) before the full panel.", accept_if: "", design: "decision: whether teacher continuation success may be used to choose among approach or handoff states for a distilled ~12M student (prospective supervision selection); rival: state provenance (own-state familiarity, DAgger covariate shift) and shared ordering with unequal competence; estimand: D = -0.5 E[(T_A-T_B)(S_A-S_B)] on pairs whose two pre-contact states come from the same source (independent teacher approach prefixes), independent teacher and student continuation draws; contrast: teacher-selected vs uniformly selected state, frozen t2_l10_dagger3bcall continuation, first stable placement, paired task-cluster 95% interval vs +5 pp, all within 12 GPU-h, with the 33-cell census first."}
```

```searches
searches: []
refs: []
papers: []
```
