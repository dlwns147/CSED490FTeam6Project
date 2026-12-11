## K2

- **title:** "In a small distilled student, does the position error come from what the instruction names or from the object it sees? And which training remedy fixes it at equal board cost: plain re-layout or equivariant counterfactual training?"

- **root_question:** "A ≤20M student distilled from π0.5 starts from the same commanded pre-grasp state. Does its close point follow the training position it learned for the named object, and reverse when that assignment is reversed in training? Is the pull carried by the noun, which is the account in 'When Instructions Retrieve Trajectories', or by the object's appearance? And which zero-inference-cost training remedy wins on board completion for swapped-position cells: plain re-layout of the demonstrations, or Equivariant Counterfactual Training (ECT) on the same re-laid-out data?"

- **contribution:** "If the hypothesis wins: the small student's close point is pulled toward the named object's learned training position, and the pull reverses when that assignment is reversed in training. It follows the object the student sees, not the noun. ECT's instruction-pairing loss adds nothing over re-layout with the same data, so small-model distillers can skip it and spend the budget on re-layout. If the noun carries the pull and ECT beats plain re-layout, the instruction-retrieval account carries over to ≤20M students, and ECT is the remedy for them. In both cases the board comparison picks the training recipe to deploy."

- **source_type:** "bridge (our observation x a paper's account)"

- **source:** |
    1. **Observation E-0004/E-0010.** 32-82% of first windows head toward the named object, the named object is lifted far less often, and 0/162 starts toward the training position recover. This is the phenomenon; without it there is no question.
    2. **arXiv:2609.39971 'When Instructions Retrieve Trajectories'** (abstract). "Instructions cue familiar trajectory families, and visual feedback adjusts their execution." ECT raised π0.5's LIBERO-PRO position-swap success from 36% to 59%. This is the noun-pathway rival, and ECT is the strongest grounding-side training remedy that fits our architecture. Without it, the comparator would fall back to null-instruction guidance, which the gate called a strawman.
    3. **arXiv:2611.32206 'Seeing Is Not Reaching' §§4.1-4.2** (Eqs. 2-4). PSG needs the image tokens to read the name tokens inside a shared prefix, plus a separately cuttable direct instruction→action path. It costs three action-expert evaluations per Euler step. This tells us PSG has no faithful counterpart in a student whose vision encoder never sees the instruction, so the grounding arm is ECT and the conclusion is limited accordingly. It also motivates the text-embedding probe below as the analogue of PSG's direct cut. Without it, the choice of grounding comparator would be unjustified.
    4. **arXiv:2612.03777 'Where Should VLA Policies Take Over?' §6.3.** Commanded handoffs with arrival criteria of ≤1 cm and ≤5°, settled. π0.5's grasp rate spreads from 41.19% to 11.59% across arrival poses. This supplies the handoff protocol and the arrival-geometry rival. Without it, the evaluation states would again depend on each policy's own reaches.
    5. **arXiv:2611.23517 RageVLA.** Object-centric phases are moved with the object, re-simulated, and kept only if they succeed. This is the re-layout generator used by both training arms and by the reversed-assignment student. Without it there would be no tested data recipe.

- **first_pass:** "K2, repair round 2. New since round 2:
    - The training assignment is reversed, at identical physical handoffs.
    - Evaluation cells are displaced positions where every direction is defined, so exact swaps are no longer used.
    - A text-embedding substitution separates the noun pathway from the seen-object pathway.
    - The grounding comparator changed from null-instruction guidance to ECT, which needs no extra inference passes. PSG is excluded with its reason stated.
    - The board comparison now decides deployment on its own."

- **thesis:** "serves T-1 (instruction grounding on the board)"

- **hypothesis:** |
    **Mechanism kept (seen-object grasp memory).** In teacher rollouts on fixed LIBERO layouts, the named object's visual identity plus the robot state predicts its grasp pose. The student learns "where X is usually grasped", not "where X is now". Predictions:
    - **(P1) Reversal.** Student B is fine-tuned on re-laid-out demonstrations in which each task's target object swaps training positions with one distractor. From identical handoffs, B's close-point offset along the line from P_A to P_B (X's training positions in the deployed student A and in B) exceeds A's by ≥1.5 cm. A pull toward wherever anything is usually grasped predicts no flip, because the set of positions is unchanged and only the occupants swap.
    - **(P2) Seen object, not noun.** Only X is near the handoff, and Y is removed from the scene. The head is given the text embedding for "pick up Y". The offset still points toward X's training position: β_seen ≥1.5 cm and β_noun ≤0.5 cm.
    - **(P3) Remedy.** ECT on the same re-laid-out data gains ≤3 points over plain re-layout on board completion, because the error does not run through the instruction.

    **Second mechanism, kept as the rival rather than the hypothesis: noun-cued trajectory retrieval (2609.39971).** It explains large π0.5 failures, but our first windows head toward the named object 32-82% of the time. That fits a noun that selects the target correctly while something else sets the close point. The probe still tests the noun account directly.

    **Rejected intervention: null-instruction or PSG guidance.** With no instruction-to-vision pathway in our student, PSG has nothing to amplify. Null-instruction guidance mixes effects of opposite sign (PSG §4.1) and doubles head cost. So it is a weaker and costlier comparator than ECT.

- **rival:** |
    - **R-noun (2609.39971).** The pull follows the noun. In P2, β_noun ≥1.5 cm toward Y's training position, and β_seen ≈ 0. ECT beats plain re-layout on board completion by ≥8 points, because its pairing loss breaks the instruction→trajectory cue that plain re-layout only weakens.
    - **R-geometry (2612.03777).** The offset follows the approach direction. P1 shows no flip, because A and B share the handoff state, and β_app dominates.
    - **R-generic.** A prior for wherever anything is usually grasped. P1 shows no flip, because the set of positions is unchanged.

- **estimand:** "Primary diagnostic: the reversal flip Δ = mean over tasks of [B − A close-point offset projected on the unit vector from P_A to P_B], in cm, at identical handoffs, with a task-cluster bootstrap. Deployment: board named-object completion, ECT minus re-layout and each minus deployed, in points, with a paired task-cluster bootstrap (20k draws, seed 20261201)."

- **poc:** |
    **Step 0, feasibility (≤0.5 GPU-h, one task).** Check four facts:
    - Our LIBERO build accepts commanded handoffs and object removal.
    - The head accepts a substituted text embedding.
    - Whether the Hailo encoder sees the instruction. If it does, a grounding pathway exists and PSG Eq. 4 becomes implementable, so it is added as a third arm with its two extra head passes timed on the board.
    - Pilot the per-task SD of the A-vs-B flip.

    **Experiment 1, diagnostic (≈5-6 GPU-h, 0 board-hours).**
    - **Student B.** Head and encoder fine-tuned on deterministic re-laid-out demonstrations, with each target swapped with one distractor, re-simulated, and kept only on success. About 4 GPU-h.
    - **Cells.** 10 LIBERO-Object tasks × 3 displaced positions per named object. Each position is ≥6 cm from every training position. The directions to P_A, P_B, the approach and the absent Y's training position are pairwise ≥60° apart, which fixes the undefined-direction problem of exact swaps.
    - **Runs.** Two approach directions and 5 rollouts per cell give 300 episodes for each of A and B, plus 300 P2 episodes for A.
    - **Scorer (automatic, from simulator poses).** Gripper-centre offset at first close, in the object frame, minus each student's offset at its own training position. Also re-targeting (>6 cm toward another object), and official completion.
    - **Precision.** 10 task clusters. If the per-task SD of the flip is ≤1.5 cm, SE ≈ 0.5 cm, so a 1.5 cm flip sits at about 3 SE. Step 0 measures this SD. If it is >2.5 cm, the diagnostic is reported as underpowered and only the board decision stands.
    - **Optional.** Running π0.5 at the same handoffs costs about 2 GPU-h and is needed only for a claim specific to small students.

    **Experiment 2, deployment (runs whatever Experiment 1 finds; ≤12 GPU-h).**
    - **Arms**, all with the same 12M head and the same board latency:
      - (a) the deployed student;
      - (c) plain RageVLA-style random re-layout;
      - (e) ECT, using the identical re-laid-out data paired into counterfactual partners, plus the ECT loss.
    - **Matching.** (c) and (e) share the data, the training steps and the inference cost. They differ only in ECT's pairing loss.
    - **Cost.** About 5 GPU-h per retrain plus about 2 GPU-h of sim screening.
    - **Board endpoint.** Named-object completion from standard starts on LIBERO-PRO Object position-swap cells, 10 tasks × 10 initial states per arm. Also retention on the 210 LIBERO-Plus Spatial cells for (c) and (e); (a) is already measured at 84.8.
    - **Board hours.** That is 300 + 420 episodes. Whether this fits 12 board-hours depends on the per-episode time from the earlier 210-cell runs, which I could not check. If it does not fit, the PI should ask the user rather than cut the retention check.

- **win_kill:** |
    **Deployment (Experiment 2), decided by the board alone, whatever the diagnostic shows.**
    - Deploy the arm that beats the others by ≥8 points on swap-cell completion with the CI lower bound >0 and Spatial retention ≥ −3 points.
    - If (c) and (e) are within 8 points of each other, deploy (c): same cost, one fewer loss term.
    - If neither beats (a), neither remedy is deployed.

    **Explanation (Experiment 1), reported only as far as it is supported.**
    - **WIN (seen-object grasp memory):** flip Δ ≥1.5 cm with CI >0; β_seen ≥1.5 cm and β_noun ≤0.5 cm in P2; re-targeting <10%; and β_app < Δ.
    - **KILL as R-noun:** β_noun ≥1.5 cm with CI >0. If ECT also wins on the board, the instruction-retrieval account carries over to ≤20M students.
    - **KILL as geometry or generic prior:** Δ CI includes 0 while β_app dominates, or no flip.
    - **Mixed:** the board winner is deployed with no mechanism claim.
    - The 1.5 cm threshold is about a third of a LIBERO-Object item's width. The 8-point threshold is the smallest effect 10 task clusters resolve if the per-task paired SD is ≤11 points (t₉ half-width ≈ 2.26·SD/√10). Step 0 and the sim screen estimate that SD before the board run.

    **Counterexample test (the rival is true and WIN still fires?).**
    - **R-noun true.** Feeding "Y" with Y absent shifts the close toward Y's training position (β_noun > 0), and WIN requires β_noun ≤0.5. If the noun's effect only works when Y is visible, then β_seen > 0 can only come from seeing X, which is the hypothesis, not the rival.
    - **Arrival geometry true.** A and B share the handoff state, so their difference cancels geometry.
    - **Generic prior true.** Reversal leaves the set of positions unchanged, so there is no flip.
    - **Board result driven by data volume rather than mechanism.** (c) and (e) share the data, and the deployment rule does not rely on the diagnostic.
    - **Remaining limit.** The conclusion about grounding remedies covers ECT, and PSG only if Step 0 finds a grounding pathway. It does not cover every grounding method.

```repair
repair:
- {id: "K2", answers: ["r1: approach undershoot from the old-position side -> identical commanded handoffs shared by A and B; the reversal difference cancels arrival geometry; β_app reported", "r1: per-policy reach conditioning -> no reach conditioning; evaluation states commanded and shared", "r1: lift vs completion -> official completion is the endpoint for both experiments", "r1: no denominator / precision assumed -> designed counts (300 per student plus 300 probe; 300 board swap episodes); Step 0 measures per-task SD; explicit underpowered rule", "r1: late re-targeting unproven -> re-targeting scored directly; the absent-Y probe removes any target to pursue", "r1/r2: association, not mechanism; cross the learned assignment -> student B with each target's training position reversed, compared with A from identical physical handoffs (P1)", "r2: u_other undefined at exact swaps -> exact swaps dropped; displaced positions ≥6 cm from every training position with directions pairwise ≥60° apart; generic prior tested by the flip instead of a regressor", "r2: a noun-to-location shortcut produces the whole result -> text-embedding substitution with Y absent separates β_noun from β_seen (the analogue of PSG's direct cut for an architecture whose vision does not read the instruction)", "r2: null-instruction guidance is not PSG; strawman comparator -> PSG shown to need an instruction-reading image pathway our student lacks (verified in Step 0; PSG added as an arm if present); grounding arm is ECT (2609.39971), the strongest grounding-side training remedy, at matched data, steps and inference cost; conclusion limited to it", "r2: board should decide the remedy independently -> the Experiment 2 deployment rule uses only board completion and retention, and runs whatever Experiment 1 finds", "cap -> Experiment 1 ≈5-6 GPU-h, Experiment 2 ≤12 GPU-h; board hours depend on the measured episode time, and the PI asks the user if over 12 h"], changed: "test: noun-to-training-position reversal at identical handoffs on displaced cells, plus a noun-vs-seen-object text-embedding probe; method comparison: plain re-layout vs ECT on the same data at equal board latency, deciding deployment independently of the mechanism", dropped: ""}
```

```searches
searches:
- {query: "\"Counterfactual Instruction Grounding\" VLA NeurIPS 2026 contrastive loss method", where: "web / NeurIPS / arXiv", hits: ["NeurIPS2026-152584 Counterfactual Instruction Grounding for VLA Models", "arXiv:2602.17659 When Vision Overrides Language (CAG)", "arXiv:2508.13446 CAST", "arXiv:2608.21740 CounterAlign", "arXiv:2609.39971 When Instructions Retrieve Trajectories"], open: "no grounding-side training method tested on a ≤20M student or against plain re-layout at matched data"}
- {query: "PSG pathway requirements (fetched arXiv:2611.32206 §§4.1-4.2)", where: "arXiv html", hits: ["arXiv:2611.32206"], open: "PSG tested only on π0.5; needs image tokens reading name tokens; 3 action-expert evaluations per Euler step; wall-clock latency not reported"}
refs:
- {id: "arXiv:2609.39971", title: "When Instructions Retrieve Trajectories: Diagnosing and Mitigating Generalization Failures in VLA Models", url: "https://arxiv.org/abs/2609.39971", checked: "2026-12-12"}
- {id: "NeurIPS2026-152584", title: "Counterfactual Instruction Grounding for Vision-Language-Action Models", url: "https://neurips.cc/virtual/2026/poster/152584", checked: "2026-12-12"}
- {id: "arXiv:2508.13446", title: "CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models", url: "https://arxiv.org/html/2508.13446v1", checked: "2026-12-12"}
- {id: "arXiv:2608.21740", title: "CounterAlign: Counterfactual Supervision for Vision-Language-Action Models", url: "https://arxiv.org/pdf/2608.21740", checked: "2026-12-12"}
papers:
- {id: "arXiv:2609.39971", title: "When Instructions Retrieve Trajectories", date: "2026-09", result: "instructions cue familiar trajectory families; ECT (counterfactual demos + equivariant loss) raises π0.5 LIBERO-PRO position-swap 36→59%, real UR5e unseen positions 8→88%", assumption: "the failure is instruction-cued retrieval; visual feedback only adjusts execution", endpoint: "task success", open: "instruction- vs appearance-driven retrieval not separated; no small models; compute not reported", contradicts: "LIBERO-Plus 'models ignore language'"}
- {id: "arXiv:2611.32206", title: "Seeing Is Not Reaching (method detail)", date: "2026-11", result: "PSG ṽ = v[A↛ℓ] + a·v_g with a=5, b=1; direct cut alone raised reaches 29→64/200; Eq. 3 (null-instruction guidance) mixes effects of opposite sign", assumption: "shared prefix where image tokens read name tokens", endpoint: "reach %, completion %", open: "other architectures; latency", contradicts: ""}
- {id: "NeurIPS2026-152584", title: "Counterfactual Instruction Grounding", date: "2026", result: "contrastive objective picking the commanded instruction among counterfactuals (energy-based for flow models); LIBERO-Plus 86.3, RoboCasa 71.3", assumption: "continuation-stage objective on fine-tuned models", endpoint: "success", open: "no paper text or code found; base model unverified", contradicts: ""}
```

**What I could not verify:**
- Whether our Hailo encoder sees the instruction. This decides whether PSG can be added faithfully; Step 0 checks it.
- ECT's exact loss and its compute cost. I read only the abstract, and an arm (e) built from it may differ from the authors' version.
- CIG's formulation (no full text found).
- The board time per episode, which decides whether Experiment 2 fits 12 board-hours.
- The per-task SD of the flip (the 1.5 cm figure is an assumption; Step 0 pilots it).

Also: in the previous turn I replied "No response requested." to `repair_2_K1/PROMPT.md` and did not do that repair. I can still write it if you want; K1 is also marked as its last repair round.

Sources:
- [When Instructions Retrieve Trajectories (arXiv:2609.39971)](https://arxiv.org/abs/2609.39971)
- [Seeing Is Not Reaching (arXiv:2611.32206)](https://arxiv.org/html/2611.32206)
- [Where Should VLA Policies Take Over? (arXiv:2612.03777)](https://arxiv.org/html/2612.03777)
- [RageVLA (arXiv:2611.23517)](https://arxiv.org/html/2611.23517)
- [Counterfactual Instruction Grounding (NeurIPS 2026)](https://neurips.cc/virtual/2026/poster/152584)
- [When Vision Overrides Language (arXiv:2602.17659)](https://arxiv.org/html/2602.17659)
- [CAST (arXiv:2508.13446)](https://arxiv.org/html/2508.13446v1)
- [CounterAlign (arXiv:2608.21740)](https://arxiv.org/pdf/2608.21740)
