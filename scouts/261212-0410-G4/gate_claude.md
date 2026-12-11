The gate rejects K1 and sends it back for repair. Its class is **moderate**: the question is worth answering, but it does not pass as written, for two reasons.

**The case against K1**

1. **The deployment contrast offers a false choice.** In both arms the predicate labels come free from the simulator's BDDL `:goal` conjuncts on every frame, so they cost no teacher queries. The 30k-query budget only decides *where the teacher labels come from*: the student's own states (R) or the teacher's states (S). Completion supervision is a separate, free choice. So S_in − R mixes two changes, the label states and the completion input. It cannot say where to spend teacher queries. The design also never tries the recipe the frontier points to, DAgger plus the completion input (call it R_in). Frontier A2 names on-policy correction as the strongest rival account, so the method test should be R_in − R. If S_in beats R, the cause could just as well be teacher-state labels. That fits the frontier's Princeton row (teacher rollouts 51.8→63.9 at equal data), and the mechanism plays no part in it.

2. **The cause contrast cannot be decided on the board at this budget.** This follows from arithmetic, not missing data:
   - The CI built from a t₉ interval over 10 task clusters excludes 0 only if the between-task SD of the paired difference is below d × √10 / 2.262. That is 11.2 points for d = 8 and 8.4 points for d = 6.
   - With 20 episodes per task per arm and success p ≈ 0.75, sampling noise alone gives a per-task SD of about 13.7 points if the two arms' outcomes on the same initial state are uncorrelated. Even with a correlation of 0.5 it is about 9.7 points, and that is before any real differences between tasks.
   - So "S_in − S_aux ≥ +6 with CI > 0" almost cannot happen, and the mechanism WIN, which needs it, will almost never fire. "S_in − R ≥ +8 with CI > 0" works only with high correlation and almost no task differences.
   - Every board outcome therefore ends the same way: deploy the higher point estimate, with the cause unresolved (`cannot-fail`).

3. **The +8 prediction has no measured basis.** Dropping the handover diagnostic also removed the only evidence that completion confusion causes the 18.1-point LIBERO-10 gap. No existing record shows how many failures happen after the first goal predicate is already satisfied.

**What already holds up**

- K1 meets G-0014's `revive_if`. The flip test is the required check that the head actually reads its input.
- Novelty is open. ProgVLA (§2.2) uses its progress outputs only as "detached … multiplicative weights on the imitation loss". Its Table 2 ablates the progress objectives (Long 85.1 vs 88.6) but never feeds progress as a policy input. SeqVLA and GTI condition large policies (π0 / π0.5 / GR00T) on completion signals, not a ≤20M student. The question itself is therefore not settled.

**Repair:**
- Make it a 2×2 design: label source (R or S) × completion routing (input or auxiliary only), adding R_in.
- Run the cause contrast in simulation, where enough episodes per task are possible to resolve 6 points.
- Use the board for one comparison only: R_in against R (or the best sim arm against R) at matched latency.
- Report, from existing sim rollouts of the deployed student, the share of LIBERO-10 failures that happen after the first goal predicate is met. Use that as the basis for the effect size.

```gate
gate:
- {id: "K1", verdict: REJECT, class: moderate, pattern: "cannot-fail", parent: "", missing: "", searched: "2026-12-12; reused searches.jsonl 2026-12-12 'VLA distillation large teacher compact student pi0.5 edge' (FastOPD, VLA-AD); web: 'ProgVLA progress objective VLA LIBERO-Long arXiv 2605.28231', 'subtask completion predicate input to action head small policy distillation VLA long-horizon 2026' (extended)", nearest: "arXiv:2605.28231 ProgVLA §2.2 'scalar predictions are detached and used as multiplicative weights on the imitation loss', Table 2 Long 85.1 w/o progress vs 88.6, no input-routing ablation; arXiv:2509.14138 SeqVLA (completion head beside π0); arXiv:2611.23926 GTI (completion visual target conditions π0.5/GR00T); internal G-0014 (graveyard, aux readout inert, revive_if = action path demonstrably reads the supervised variable), frontier A2 rank 1 FastOPD + rival 'DAgger-like correction'", shown: "Progress/stage information as an auxiliary loss gives about +3.5 Long in a 0.1B VLA. Large policies already take completion/subtask signals as inputs. Internally, a privileged auxiliary readout in this student was decodable but unused in closed loop.", open: "Whether routing a predicted order-free predicate vector into a ≤20M flow head beats auxiliary-only predicate supervision at the same labels, and whether it adds to DAgger-style correction (R_in vs R) at matched board latency", reason: "(1) False choice. Predicate labels come free from BDDL on any rollout, teacher's or student's, so 'spend queries on completion vs corrections' is not a real trade-off. S_in − R mixes label source with completion routing, and a win can come from teacher-state labels alone (frontier A2 rank 3: teacher rollouts 51.8→63.9 at equal data) with no completion mechanism. The frontier-strongest recipe plus the mechanism, DAgger + completion input (R_in), is never tested. (2) Undecidable on the board. With a t9 interval, CI>0 needs a between-task SD below 11.2 for d=8 and below 8.4 for d=6. With 20 episodes/task/arm at p≈0.75, sampling noise alone gives a per-task paired SD of ≈13.7 points (≈9.7 even at within-state correlation 0.5). So the mechanism WIN (S_in − S_aux ≥ 6, CI>0) almost never fires, and every outcome ends in 'deploy the point estimate, cause unresolved'. (3) No record shows that completion confusion makes up ≥8 of the 18.1-point Long gap; the dropped handover diagnostic was the only link.", contribution: "If routed input beats auxiliary-only at the same labels and also adds to DAgger: small distilled VLA students need stage/completion state delivered to the action head, not only as an auxiliary loss (as in ProgVLA). If not, predicate supervision acts only through encoder features, and the auxiliary form is enough.", repair: "(a) Make it a 2×2 design: label source {student states R, teacher states S} × completion {input, auxiliary only}, adding R_in. Drop the 'teacher-query budget' framing. (b) Run the cause contrasts (input − auxiliary within each label source, and the interaction) in simulation, with enough initial states/episodes per task to resolve 6 points under the 10-cluster t-interval; state that n. (c) Spend the board only on the best-sim recipe vs R (or R_in vs R) at matched latency, with a precision condition that the binomial floor can meet. (d) Base the predicted effect size on a measured share: in existing sim rollouts of the deployed student on LIBERO-10, the fraction of failures that occur after ≥1 goal predicate is satisfied (revisit, undo or stall)."}
```

```searches
searches:
- {query: "ProgVLA progress objective VLA LIBERO-Long arXiv 2605.28231", where: "web, arXiv HTML", found: ["arXiv:2605.28231 ProgVLA", "arXiv:2603.27670 ProgressVLA"], conclusion: "ProgVLA's progress heads act only as an auxiliary loss and detached loss weights; there is no progress-as-input ablation; Long 85.1→88.6", date: "2026-12-12", batch: "scouts/261212-0410-G4", by: "claude-gate"}
- {query: "subtask completion predicate input to action head small policy distillation VLA long-horizon 2026", where: "web (extended)", found: ["arXiv:2509.14138 SeqVLA", "arXiv:2611.23926 GTI", "arXiv:2609.20791 StageGuard", "arXiv:2609.36352 StructRL", "arXiv:2608.16172 SparkVLA"], conclusion: "Completion conditioning exists for large policies (π0, π0.5, GR00T); no ≤20M student routes a predicate vector into the action head with an input-vs-auxiliary contrast", date: "2026-12-12", batch: "scouts/261212-0410-G4", by: "claude-gate"}
refs:
- {id: "arXiv:2605.28231", title: "ProgVLA: Progress-Aware Robot Manipulation Skill Learning", url: "https://arxiv.org/html/2605.28231", verified: true, checked_at: "2026-12-12"}
- {id: "arXiv:2611.23926", title: "GTI: Grounding Task Intent Throughout Long-Horizon VLA Manipulation", url: "https://arxiv.org/abs/2611.23926", verified: true, checked_at: "2026-12-12"}
- {id: "arXiv:2509.14138", title: "SeqVLA: Sequential Task Execution for Long-Horizon Manipulation with Completion-Aware VLA", url: "https://arxiv.org/pdf/2509.14138", verified: false, checked_at: "2026-12-12"}
papers:
- {id: "arXiv:2605.28231", title: "ProgVLA", date: "2026-05", result: "0.1B (109M) VLA, LIBERO avg 91.1; Long 88.6 vs 85.1 without progress objectives", assumption: "progress heads share context tokens; outputs detached and used as loss weights, not as inputs", endpoint: "LIBERO success", open: "progress/completion as an action-path input never ablated; single seed, ±1–2 pt variance"}
- {id: "arXiv:2611.23926", title: "GTI", date: "2026-11", result: "phase-specific visual targets (contact, local completion) condition π0.5 / GR00T", assumption: "large policies; generated visual targets", endpoint: "RoboCasa365, VLA-Arena Horizon-Long, real PiPER", open: "abstract only read; no small-student or input-vs-auxiliary test found"}
```

Sources:
- [ProgVLA, arXiv:2605.28231 (HTML)](https://arxiv.org/html/2605.28231)
- [ProgVLA PDF](https://arxiv.org/pdf/2605.28231v1)
- [GTI, arXiv:2611.23926](https://arxiv.org/abs/2611.23926)
- [SeqVLA, arXiv:2509.14138](https://arxiv.org/pdf/2509.14138)
- [StageGuard, arXiv:2609.20791](https://arxiv.org/abs/2609.20791)
- [StructRL, arXiv:2609.36352](https://arxiv.org/html/2609.36352v1)
- [SparkVLA, arXiv:2608.16172](https://arxiv.org/html/2608.16172v1)
