# Re-gate of K1 on the value split (no author revision)

**Verdict changes from REJECT/incremental to PARK/moderate.** I withdraw my round-1 value reason and keep the feasibility condition, which both gates now share.

## 1. Does the deciding result settle the question?

The cited result is arXiv:2611.32245 §II, Fig. 2a: hiding displaced residue gained 1.7 pp, while world reset gained 10.0 pp. Its setting differs from K1 on every axis that matters:
- **Policy:** frozen π0.5, not a 12M distilled student.
- **Tasks:** 64 ordered LIBERO-Goal pairs whose targets don't overlap, re-homed between skills. K1 uses native Plus LIBERO-10 tasks where the first placement must stay true.
- **Endpoint:** handoff success, not full-task success with every final condition still holding.
- **Comparator:** nothing credits an oracle with every failure that could involve contact.

arXiv:2610.10810 §V changes the scene's appearance and its physics together. Neither paper is a duplicate, so this is not `repair: settled`. That is the same reading as my round-1 `open:` field and as Codex's `shown:` field.

## 2. My round-1 objections, re-judged

**(a) "No decision changes … neither … placement-pose invariance training nor geometric handoff repair exists for our head."**
- Status: **present earlier, first corrected now.**
- Handoff/execution repair is already named in the records as the next LIBERO-10 lever if K2 is killed. Re-homing (2611.32245) and scene restoration (2610.10810) are published practices the project track could transfer. So which method family the next LIBERO-10 training effort targets is a live allocation decision.
- K1 compares an upper bound on collision repair (H, which it can never exceed) with an upper bound on visual correction (V). That is a comparison of how much each family could possibly recover, and it is a legitimate input to that allocation.
- Codex's derivation holds: a remedy that only prevents contacts cannot turn a contact-free failure into a success, so H bounds it cell by cell.
- This reverses my REJECT on value. Because neither oracle can run on the board and no method is tested, I rate it **moderate, not strong**: a win redirects effort but doesn't establish that invariance training will capture the headroom.

**(b) "The KILL (UB<+5) fires whenever c is large, even if appearance effects on contact-free cells are real."**
- Status: **still open, but no longer decisive.**
- The win/kill text limits the KILL to "that particular superiority claim on the measured panel". For the allocation decision, a large number of collision-exposed failures should favour collision repair anyway. The KILL therefore informs the decision it names, but it doesn't retire visual mechanisms in general. The claim must keep that limit.

**(c) "Canonical-vs-matched contrast … cluster-bootstrap lower bound > 0 needs essentially every cluster to favour the canonical edit."**
- Status: **still open, and folded into the census below.**
- Codex's bound is correct: ((10−k)/10)^10.
  - At k = 3 it is 0.7^10 = 0.0282, above 0.025, so no positive lower bound is possible even with no losses.
  - At k = 4 it is 0.6^10 = 0.00605, below the two-contrast Bonferroni 0.0125, so a positive bound is possible.
- The favourable discordances must therefore span **at least 4 tasks**, and that applies to **both** contrasts.

## 3. Codex's objections

- **Contact logging.** It must exclude intrinsically necessary support contacts and include indirect paths. I agree. Over-counting C_i only makes Δ more conservative, so it can't create a false WIN, but it can manufacture a false KILL. This is a design requirement for the census, not a value issue.
- **Missing in packet.** Task-level contact records and the cost of a replay snapshot are not in the packet.

## 4. New objections from this re-gate

None. No new component was added, so no new search was needed; I reuse 2026-12-13 searches.jsonl lines 297–302 and Codex's live extension.

## 5. The one objection that still blocks

**Exposure and feasibility.** The question is whether the existing C traces contain at least 6 contact-free, editable failures after a completed placement, spread across at least 4 tasks, and whether the full replay schedule (at most 3 continuations per eligible cell plus regeneration, with identical-render replay verified) fits within 12 GPU-hours and 4 wall-clock hours.

```gate
gate:
- {id: "K1", verdict: PARK, class: moderate, pattern: "", parent: "", missing: "Fact: number f of contact-free, editable C failures after a stable completed placement, and how many tasks they span, plus measured cost per continuation. Cheapest measurement: census of the 105 existing E-0032 C trajectories (contact logging excludes necessary static support and includes indirect paths), then the capped 8-cell replay pilot only where traces are insufficient. If f<6, or the favourable cells span <=3 of 10 task clusters (0.7^10=0.028>0.025, so no positive lower bound is possible even with zero losses), or the charged schedule exceeds 12 GPU-h / 4 h: REJECT on this panel (superiority unattainable). If f>=6 across >=4 tasks (0.6^10=0.006<0.0125 Bonferroni) and the schedule fits: run the full three-arm continuation screen.", searched: "2026-12-13 reused searches.jsonl:297 'robot manipulation learned policy reversible subgoals, handoff capability regions, and successor clearance on LIBERO', :298 'BOSS observation-space shift at long-horizon skill seams and scene restoration', :301, :302; Codex live extension 'LIBERO completed subgoal pose visual canonicalization residual object contact-only manipulation after:2026-12-12'; no new component in this re-gate, no new search", nearest: "arXiv:2611.32245v2 §II Fig. 2a (frozen pi0.5, 640 re-homed LIBERO-Goal handoffs on 64 pairs with disjoint targets: view reset +1.7 pp, world reset +10.0 pp); arXiv:2610.10810 §V (BOSS-44 7.6->26.5%, changes appearance and physics together); internal E-0032 hold (C 63/105), C-0054 hypothesized", shown: "For frozen pi0.5 on re-homed pairs with disjoint targets, physical state dominates appearance; restoration helps but leaves visual and physical causes confounded", open: "On native Plus LIBERO-10 with the first placement required to stay true, does predicate-preserving visual canonicalization exceed a collision-only oracle credited with every contact-exposed failure by >=5 pp for the 12M student, and beat a matched noncanonical edit", reason: "Value split resolved in favour of an open decision: the deciding result differs in policy, tasks, endpoint and comparator, so it does not settle K1. My round-1 claim that no decision changes is withdrawn: handoff/execution repair is already the named next LIBERO-10 lever, and K1 compares the headroom of the two candidate method families, which the max() oracle bounds cell by cell. Class is moderate, not strong: both arms are non-deployable oracles and no method is tested, so a win reprioritises effort but does not show invariance training captures the gain. Still open but not decisive: the KILL retires only the superiority claim over the conservative oracle, not visual mechanisms in general. Blocking: exposure and cost, which need data.", contribution: "If it wins: for a compact whole-task student, the visual state of correctly completed work limits long-horizon success by >=5 pp beyond everything collision-only repair could recover, so placement-pose invariance should be developed before geometric handoff repair. If it loses: on this panel collision-only repair has at least as much headroom, and the next LIBERO-10 lever stays geometric/handoff.", repair: "Run the census and pilot. Keep the primary claim limited to superiority over contact-prevention-only repair. Contact logging must exclude necessary static support contacts and include indirect causal paths, with ambiguous cases logged separately so their effect on Δ can be reported.", accept_if: "Re-gate after the census shows f>=6 contact-free editable failures spanning >=4 task clusters for both contrasts, identical-render replay reproduces the native continuation, and the fully charged schedule fits 12 GPU-h and 4 wall-clock hours."}
```

```searches
searches: []
refs: []
papers: []
```
