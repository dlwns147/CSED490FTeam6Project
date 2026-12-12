## K1

- title: Training-free recipes (raw frozen BCall, training-span-projected BCall) against the paraphrase-trained head E-0029: a sim screen, then a paired board contest at a fixed margin
- root_question: On commands both heads were trained to execute and with wording neither saw in training, does any training-free recipe meet the promoted paraphrase head's board success within 3 pp at the same fresh-text cost? The recipes are raw frozen BCall and BCall with the fresh instruction embedding projected onto the span of the trained instruction embeddings. If one does, which is the cheapest that qualifies?
- contribution:
  - If a training-free recipe qualifies, paraphrase collection and retraining can be omitted for familiar commands. Deployers get a head that stays frozen and needs at most one fixed matrix on the cached embedding.
  - If projection is needed, the field learns that the head's paraphrase loss is an input-geometry problem. If raw BCall already qualifies, the E-0017 damage was not decisive, and the paraphrase-training effort can be retired for these commands.
  - If neither qualifies, frozen-head recipes (raw or projected) are retired as substitutes for E-0029 on these commands and held-out wordings.
- source_type: bridge (our observations x lit-lit disagreement)
- source:
  - arXiv:2611.24076: synonyms keep the object choice while completion drops to 67.6%. It is the only published precedent for an input-side repair of completion. Without it, projection has no precedent.
  - arXiv:2603.28301: planning-level failures dominate. It supplies the eligible tasks and the held-out wording types, including the object-synonym type. It changes the strata, not the design.
  - arXiv:2608.02497 (GSR/ParaVLA): the nearest published canonical-training-only route. It uses frozen T5 token states and a learned projection, so its text path is heavier. It is a reference, not an arm. I have read it only through secondary coverage.
  - E-0029 (promoted): the comparator, 187/210 vs 172/210, p95 latency 88 vs 123 ms.
  - E-0017: canonical 30/30 vs raw 24/30 on board, Spatial only. It sets the expected damage. If it were removed, the screen would first have to show that damage exists on Goal.
  - E-0018: the best canonicalizer reached 0.79 mapping accuracy. It is why hard snapping is not the method.
  - G4b5 K1 screen: the board precision figures used below.
- first_pass: Stage-2 K1 was recast as a method contest in repair 1. This repair addresses re-gate 1: a sim tie can no longer adopt anything, raw BCall is an eligible recipe, and the board comparison decides.
- thesis: T-2, language robustness without an off-board language model
- hypothesis:
  - Mechanism M1, the one I kept. The head was fit to a few dozen instruction embeddings, so the part of a paraphrase embedding outside that span is out-of-distribution input. A ridge projection onto the span removes it and leaves the in-span part, which carries the choice of task. Prediction: projection recovers at least 50% of the canonical-minus-raw gap and lands within 3 pp of E-0029 on the sim screen.
  - Mechanism M2, the one I rejected: snap to the nearest trained instruction embedding. It is E-0018's canonicalizer in embedding space (best accuracy 0.79 against the 0.95 needed), and it fails wherever the nearest instruction is wrong. Projection keeps a soft, continuous in-span component.
  - Cost design: the projection is a fixed matrix multiply on the cached embedding. The text encoder stays off-board for every arm (Q-Pi28), so its cost cancels. The recipes differ only in the projection.
- rival:
  - The strongest eligible recipe is E-0029 (paraphrase-trained head, same 12M head and 9.5M encoder).
  - Raw frozen BCall is a first-class arm. Projection is selected only if it earns the replacement over raw BCall.
  - Cause rival, secondary: the selector account. Under it projection still helps only where the object choice is wrong. The decision rule below does not depend on the cause, so the selector account cannot satisfy the WIN while the causal claim remains secondary.
- estimand: the paired success difference (recipe − E-0029) on the shared commands with held-out wording, for each recipe. For projection against raw BCall, the paired difference as well.
- poc:
  - Step 0, no GPU. Count the eligible (command × held-out wording × scene) units in the intersection of commands both heads were trained to execute and wordings absent from E-0029's training paraphrases. Using the G4b5 discordance rate (28–35%) and the cluster count, compute the paired halfwidth the sim screen and the board can each reach. If the eligible count is under about 400 episodes in at least 10 task clusters, add LIBERO-Para Goal units. This count was not available to me.
  - Stage 1, sim screen, about 8–12 GPU-h within the cap. Arms:
    - A0 canonical (damage reference)
    - A1 raw BCall on held-out wording
    - A2 projected BCall
    - A5 E-0029 on held-out wording
    - Strata: object-synonym wording is reported on its own, since it is the largest published loss, and every recipe must pass in that stratum as well as in the pooled data.
    - A recipe passes the screen if the lower 95% bound of (recipe − A5) is at least −3 pp. A tie passes the screen but does not adopt anything.
  - Stage 2, board. Any recipe that passes the screen goes to a paired board comparison with E-0029 on the same cells. Fixed-sequence order: raw BCall first. If raw BCall qualifies, it is chosen. Projection is tested against E-0029 next, and against raw BCall as well. Projection is chosen only if it qualifies against E-0029 and either raw BCall fails or projection beats raw BCall with the lower bound above 0.
  - Cost budget (measured on the board for fresh text): the added projection latency at the p95 decision latency and the energy per decision must stay within E-0029's p95 (88 ms) plus 5 ms and its energy plus 5%. Energy per decision is not yet measured anywhere in the project, so it must be established first. That is a missing feasibility fact.
  - Board feasibility, stated plainly. G4b5 measured about 87 s per episode and 28–35% discordant cells. On those figures a paired board halfwidth of about ±9 pp is the best case at about 160 cells per arm in 12 board-h, and a ±3 pp bound needs roughly (9/3)² ≈ 9× the cells, about 100 board-h. A −3 pp board noninferiority bound is therefore unreachable inside the 12 board-h cap. The PI must ask the user for the hours before stage 2, and only if some recipe passes the sim screen. If the user refuses, stage 2 can certify only a margin of about −9 pp, and the result is reported as inconclusive against −3 pp.
- win_kill:
  - A recipe qualifies on the board if the lower 95% bound of its paired difference to E-0029 is at least −3 pp and it meets the cost budget.
  - Outcomes:
    - Neither recipe passes the sim screen: E-0029 stays; frozen-head recipes are retired as substitutes on these commands and wordings. No board hours are used.
    - Raw BCall qualifies on the board: raw BCall is selected, and projection is not needed. The paraphrase collection effort is unnecessary for these commands.
    - Projection qualifies and raw BCall does not (or projection beats raw BCall with the lower bound above 0): projection replaces E-0029 for familiar commands.
    - Both fail the board bound with intervals narrower than ±6 pp: E-0029 stays. A wider interval is inconclusive and is called so.
  - Counterexample test on this rule. The strongest case for the rival is the selector account with an easy wording set, so that raw BCall passes trivially. Then raw BCall is selected, which is a true statement about those wordings, and the object-synonym stratum plus the A0−A1 damage check guard against it. If A0−A1 is under 15 pp on the eligible units, the damage is too small and the result is a feasibility finding, not a recipe verdict. A second case, projection fixing only wrong-task selections, still selects projection. That is the intended deployment decision, since the cause is secondary. No surviving case makes the rule select a recipe that loses to E-0029 by more than 3 pp.
  - Scope: familiar commands and held-out wordings only. Nothing here applies to new tasks.

```repair
repair:
- {id: "K1", answers: ["Rule adopts projection after a precise sim tie while the board only confirms ≥15 pp effects -> a sim tie never adopts; every recipe that passes the sim screen, ties included, goes to a paired board comparison with E-0029 on the same cells at the −3 pp lower bound", "Projection is selected even when raw frozen BCall meets the same success and cost criteria -> raw BCall is an eligible arm, tested first in a fixed sequence; projection is chosen only if raw BCall fails or projection beats raw BCall with the lower bound above 0", "Specify a latency and energy budget from fresh text on the Pi -> p95 within E-0029's 88 ms + 5 ms and energy within +5%, projection overhead counted, text encoder off-board for all arms; energy per decision flagged as unmeasured and a prerequisite", "Use the shared-command and held-out-wording intersection to assess attainable paired precision -> Step 0 counts eligible units and computes the reachable sim and board halfwidth before any compute", "Keep canonical-to-raw damage secondary -> A0−A1 only gates feasibility (<15 pp means too little damage) and is not part of the WIN"], changed: "The contest now has three recipes (raw BCall, projected BCall, E-0029) and a two-stage decision: sim noninferiority screen, then a paired board comparison at −3 pp. Raw BCall is selected first when it qualifies. Cost budget is explicit. The board bound is stated as infeasible within 12 board-h (about 100 board-h needed from G4b5 figures), so the user's approval is a stated condition and is requested only if the sim screen passes.", dropped: ""}
```

```searches
searches:
- none new: this repair adds no new component or comparator beyond the gate's cited records, and I ran no search. arXiv:2608.02497 is still read only through secondary coverage.
```

**Not verified:**
- The eligible unit count and the achievable precision on those units. Step 0 produces both.
- The board-hour estimate, which extrapolates the G4b5 LIBERO-10 screen to Language cells, where the discordance rate may differ.
- The cost of the projection step and the board energy per decision.
- The GPU-hour estimate.
- The paper content of arXiv:2608.02497.
