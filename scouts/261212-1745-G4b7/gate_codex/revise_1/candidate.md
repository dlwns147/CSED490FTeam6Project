## K1

- title: Frozen-head training-span projection vs the paraphrase-trained head: a matched-cost contest on held-out wording
- root_question: Can a training-free input transform (projecting a fresh instruction embedding onto the span of the trained instruction embeddings) let the frozen BCall head match the paraphrase-trained head (E-0029) on held-out paraphrases, at the same on-board cost?
- contribution: If projection matches the promoted head, paraphrase data collection and retraining can be dropped for commands the head already knows. The recipe is one matrix multiply on the cached off-board embedding, and the head and encoder stay unchanged. If projection loses by more than 3 pp, that option is retired for pooled-embedding heads on these tasks, and E-0029 stays the T-2 recipe.
- source_type: bridge (our observations x lit-lit disagreement)
- source:
  - arXiv:2611.24076: synonyms keep the object choice but completion drops to 67.6%. Without it the projection idea has no published precedent.
  - arXiv:2603.28301: 79.5–95.5% of failures are planning-level. It supplies the selector account and the eligible tasks. It changes the rival, not the design.
  - E-0017: canonical 30/30 vs raw 24/30 on board. It sets the damage size on Spatial only.
  - E-0029: it is now the comparator and baseline. Its post-lift counts pool seven families, so I no longer use them as evidence for the mechanism.
  - arXiv:2608.02497 (GSR/ParaVLA): a frozen T5 with a projection, learned on canonical tasks. It is the closest published learned alternative, and it needs a heavier text path.
- first_pass: This is stage-2 K1 with the question changed. The primary contrast is now a method contest (projected frozen BCall vs the promoted head). The cause split is secondary.
- thesis: T-2, language robustness without an off-board LM
- hypothesis:
  - Mechanism M1 (kept): the head handles the in-span part of a paraphrase embedding correctly, and the off-span residual is out-of-distribution input.
  - Prediction: projecting recovers at least 50% of the canonical-minus-raw gap, and closes to within 3 pp of E-0029.
  - Rival mechanism M2 (a method I considered and rejected): train a small adapter to map any embedding onto the training prototypes. It adds training, and it risks learning the tested wordings, which E-0029's 29/30 score cannot rule out either. It is weaker because it needs paraphrase data, which is the cost the contest tries to remove.
- rival:
  - Strongest eligible recipe: the E-0029 head, trained on paraphrases (same 12M head and 9.5M int8 encoder, p95 latency 88 ms).
  - Cause rival: a learned destination selector, so that projection fixes only wrong-task cases. Under that rival projection can still tie E-0029 on shared-bottle tasks. That is why causal reading is secondary and not part of WIN.
- estimand: the paired success difference (projected frozen BCall − E-0029 head) on held-out-wording paraphrases of commands both heads were trained to execute. The one-sided lower confidence bound is tested against −3 pp.
- poc:
  - Units: the LIBERO-Para / LIBERO-Plus Language episodes whose canonical task both heads execute. Wording is held out from E-0029's training paraphrases. I have not verified the eligible count. The PI must count it first. If the count is under about 400 episodes across at least 10 task clusters, run LIBERO-Para Goal as well.
  - Arms:
    - A0 canonical, as the damage reference.
    - A1 raw paraphrase on BCall.
    - A2 projected paraphrase on BCall (primary).
    - A5 the E-0029 head on raw paraphrase (primary comparator).
    - A6 A2 stacked on A5, as a follow-up.
  - Cost:
    - Count fresh-instruction encoding and projection in the Pi latency and energy figures.
    - The projection is a fixed matrix over a cached embedding, so I expect it to be negligible. I have not measured it.
  - Precision, with the G4b5 figure of about ±9 pp at 210 cells:
    - A tie at that precision cannot show equivalence, so the adoption rule below uses the lower bound.
    - Sim only. The board confirms only if the sim effect is ≥15 pp, or for latency and energy.
  - Secondary scorer:
    - Score the pursued task including the destination (the full pursued task), and not only the first lifted object.
    - Report failure phase on the paired rescues only, in the Language cells.
  - GPU-hours: about 8–12 for 5 arms. This is an unverified estimate and sits within the 12 GPU-h cap.
- win_kill:
  - The contest has three possible outcomes:
    - Adopt projection: the lower 95% confidence bound of (A2 − A5) is at least −3 pp, with the clustered interval at the achieved size. If the interval is wider than ±6 pp, the result is inconclusive. I do not count it as adoption.
    - Keep E-0029: the upper bound of (A2 − A5) is below −3 pp. Training-span projection is retired as a substitute on these paraphrases and commands.
    - A2 − A1 ≥ 0.5×(A0 − A1) with the interval excluding 0 is a secondary read only. It supports the off-span cause but does not change the adoption decision.
  - Counterexample test: the selector rival can fire adoption if the paraphrases are mostly wrong-task cases that projection happens to repair. That is not a failure here. It still means a training-free recipe beats paraphrase training. What it does not show is the cause, and that is why the cause is secondary.
  - Remaining weak point: the eligible commands may all be seen in training by both heads. Adoption then holds only for commands both heads execute, not for new tasks. I state this scope in the claim.
  - If A0 − A1 is under 15 pp on these units, the damage is too small. That is a feasibility result, and the gap goes back to the PI.


Old id: K1 (judged in your gate; same id).
Diff: (1) The WIN is a method contest: projected frozen BCall (A2) vs the promoted paraphrase-trained head (A5) on commands both heads execute, with held-out wording; cause is secondary -> answers the learned-selector rival. (2) Adoption needs the lower confidence bound of A2 - A5 >= -3 pp; an interval wider than +-6 pp is inconclusive -> answers the precision objection. (3) Damage measured on eligible Para/Plus Language units; fresh-instruction encoding and projection counted in Pi latency and energy -> answers the Goal-gap and cost objections.
