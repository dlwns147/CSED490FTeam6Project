# Revised candidates after repair round 2 (last round; ids unchanged)


## K1

This is the last round. The gate's round-2 objections need four changes:
- **Deployment decided by the board result alone.** The board S − R result picks the recipe to deploy in either direction. No handover or flip result can stop it or override it.
- **The input's causal share isolated.** A third arm gets the same action labels and the same predicate supervision of the encoder as S but does not feed the completion estimate to the head. This separates the forced input from shared encoder learning.
- **The handover diagnostic dropped.** The rival can explain its outcome too, and it was what made early stopping possible. The flip test stays as a sim-only check that the head reads its input.
- **Feasibility stated honestly.** The precision condition is stated for the real paired contrast, and the plan fits the 12 GPU-h cap, with a timing check first and a stated fallback.

- title: "For a ≤20M distilled student on long-horizon tasks, does a fixed teacher-query budget buy more board success as completion supervision or as teacher corrections at the student's own states, and how much of a completion win needs the completion input itself?"

- root_question: "At equal teacher queries, sim rollouts and board cost, which recipe gives a student distilled from π0.5 more LIBERO-10 board success: teacher action labels at its own visited robot states (R, DAgger-style), or predicate-completion supervision delivered as a forced head input (S_in)? Of any S_in advantage, how much survives when the same predicate supervision trains the encoder but the head never receives the completion estimate (S_aux)?"

- contribution: "Either way, the board comparison tells edge-VLA distillers where to spend a fixed teacher-query budget. If S_in > R and S_in > S_aux: the head's use of a completion input is a transfer lever for small students that DAgger-style correction does not supply. Stage-supervision methods for small policies should route completion into the action path, not train it only as an auxiliary loss (as ProgVLA does). If S_in ≈ S_aux > R: the gain comes from predicate-supervised encoder features, and the auxiliary form is enough. If R wins: spend teacher queries on recovery states."

- source_type: "bridge (our observation x a paper's account)"

- source:
  - **(1) Our README / PI_RESULTS line.** The board student trails π0.5 by 4.7 (Spatial), 7.6 (Object) and 18.1 (LIBERO-10). Without it there is no board phenomenon or endpoint.
  - **(2) arXiv:2610.02832 FastOPD, Alg. 1 steps 3–5.** The teacher is queried at student denoising states while robot observations come from the dataset; Long is 59.6 vs a teacher at 94.8. Without it there is no shared transfer base, and no reason that correction at robot states is an open comparator.
  - **(3) arXiv:2605.28231 ProgVLA, Table 2 / App. B.4.** Progress objectives at training time alone move Long from 85.1 to 88.6. Without it there is no S_aux control, and no published size for the shared-encoder-learning rival.
  - **(4) Internal E-0014 / G-0014.** A privileged auxiliary readout was not used in closed loop (+0.02 [−0.03, +0.08]). Without it the forced input loses its reason, and S_aux loses its predicted weakness.
  - **(5) MAP-VLA arXiv:2511.09516 §IV-E and NS-VLA arXiv:2603.09542 App. A.1.** These set the novelty boundary: stage information in large policies through prompts or a parsed, ordered plan. Without them the novelty claim would be unchecked; they change neither the arms nor the test.

- first_pass: "K1, repair 2 (final round). Changes:
  - Board S_in − R now decides deployment unconditionally.
  - Added S_aux, which has the same action-label distribution and encoder supervision as S_in, to isolate the input's contribution.
  - Dropped the handover gate: the rival explains its result, it could stop the deployment comparison, and book-in-caddy has no eligible boundary.
  - The flip test is kept as a sim-only check that the head reads its input.
  - The precision condition is now stated for the paired S − R contrast.
  - One training round is fine-tuned from the deployed checkpoint to fit the 12 GPU-h cap."

- thesis: "new: what limits a distilled student's long-horizon ability, and where transfer supervision should be spent (frontier Goal A2, 'what no method does yet')"

- hypothesis:
  - **Mechanism.** The completion cue (e.g., whether the soup can is already in the basket) gets imitation gradient on only the ~2–5% of frames near a boundary. Even when the encoder can decode it, the small flow head does not condition on it, as G-0014 showed with an auxiliary readout the head ignored. Feeding the predicted order-free predicate vector ĉ ∈ {0,1}^k into the head forces that conditioning. DAgger labels add action targets but do not change which features the head conditions on.
  - **Predictions (board, LIBERO-10, paired).**
    - (a) S_in − R ≥ +8.
    - (b) S_in − S_aux ≥ +6, with S_aux − R small (ProgVLA's +3.5 scale).
    - (c) In sim, flipping ĉ at mid-task states switches the approached object in ≥30% of cases for S_in.
  - **Second intervention, weaker, kept as the control.** Auxiliary-only predicate supervision (S_aux, ProgVLA-style). It is weaker by the mechanism, because G-0014 shows an auxiliary readout can be decodable yet unused in closed loop. It is kept because it is exactly the rival's route to an S win.
  - **Dropped (earlier round).** A proprioceptive grasp-event counter. It miscounts after drops and cannot tell which object of an order-free pair was placed.

- rival:
  - **Account.** Compounding error at student-visited states, plus shared encoder learning: dense predicate labels improve visual features and recovery whether or not the head receives ĉ (FastOPD's open point; ProgVLA).
  - **Predictions on the same units.**
    - R ≥ S_in, or S_in > R with S_in ≈ S_aux: the gain comes through the encoder, not the input.
    - The flip test can pass, since the head reads the input, while S_in − S_aux ≈ 0: the input is read but does not contribute in ordinary rollouts.

- estimand: "Primary, for deployment: board LIBERO-10 success S_in − R, in points. Secondary, for the cause: board S_in − S_aux, in points, at the same action-label distribution and the same encoder predicate supervision. Both are paired by task and initial state, with task-cluster bootstrap (20k draws, seed 20261201)."

- poc:
  - **Units.** The 10 LIBERO-10 tasks (clusters) × 20 initial states from the board comparison. Predicate labels are the BDDL `:goal` conjuncts, order-free and free from sim on every frame. Single-predicate tasks (book-in-caddy) get ĉ of length 1 and stay in the board population; no handover eligibility is needed.
  - **Step 0 (feasibility facts, ≈0.5 GPU-h).** Time one fine-tuning epoch of the deployed head plus encoder from its checkpoint, and π0.5 query throughput on a 3090.
  - **Step 1 (common base and data, ≈3 GPU-h).**
    - One round of 300 student rollouts (sim), with Q = 30k π0.5 chunk queries at student-visited states for R.
    - 300 new π0.5 rollouts, with Q = 30k queries at teacher-visited states for S_in and S_aux.
    - All arms share the FastOPD-style teacher-velocity loss on dataset observations.
  - **Step 2 (three fine-tunes from the deployed checkpoint, ≈6 GPU-h).**
    - **R:** DAgger labels; no predicate loss.
    - **S_in:** teacher-state labels, predicate loss on a 2-layer completion head, and ĉ (predicted, not true) as the head's input.
    - **S_aux:** identical to S_in except that ĉ is not routed to the head. The predicate head and its loss are the same, so the parameter count matches within the input projection.
    - Predicate labels for S_in and S_aux come from the same rollouts. Each encoder is requantised and the Hailo model recompiled on the host. Board latency is measured per arm; the added MLP is ≈0.1M parameters.
  - **Step 3 (sim screen and flip, ≈1.5 GPU-h).** 200 episodes per arm. Per-task S_in − R gives the between-task SD for the precision check. The flip test runs at 100 mid-task states.
  - **Step 4 (board).** 3 arms × 200 episodes = 600 episodes, ≈10.5 board-hours (cap 12).
  - **Total.** ≈11 GPU-h by my estimates. If Step 0 timing puts a fine-tune above 2 GPU-h, the total exceeds 12 and the PI asks the user (expected ≤16 GPU-h).
  - **Precision condition (actual paired contrast).** With 10 clusters, a t₉ interval excludes 0 for an observed effect of 8 only if the between-task SD of S_in − R is < 11.2 points. The sim screen estimates that SD before the board run is spent. If the SD is above 11.2, the board run still goes ahead (deployment needs only the point estimate), but the result is pre-labelled as unable to resolve 8 points, and no causal claim is made from it.

- win_kill:
  - **Deployment (unconditional).** The arm with the higher board point estimate is deployed and the teacher-query budget goes to its recipe. The decision is claimed as resolved only if the CI excludes 0. Handover or flip results never override it.
  - **WIN for the mechanism.** All of: S_in − R ≥ +8 (CI > 0); S_in − S_aux ≥ +6 (CI > 0); flip switch rate ≥ 0.30.
    - Basis: ProgVLA's auxiliary gain is +3.5, so a 6-point margin over S_aux exceeds what shared encoder learning has been shown to give.
    - What it changes: completion must be delivered to the head as an input, and small-student distillation recipes should spend queries on predicate supervision.
  - **Encoder route.** S_in − R ≥ +8 but S_in − S_aux CI includes 0. Deploy S_in or S_aux (whichever has lower latency) and claim only that predicate supervision of the encoder beats DAgger at this budget; no input-use claim.
  - **KILL for the mechanism.** R − S_in ≥ +8 (CI > 0). Queries go to recovery states. The completion account is retired for this student.
  - **Inconclusive.** |S_in − R| < 8: deploy on the point estimate and report the comparison as unresolved at 10 clusters.
  - **Counterexample test (rival true, can mechanism-WIN fire?).**
    - *Drift is the main deficit and predicate labels improve encoder features and recovery.* S_aux gets the same improvement, so S_in − S_aux ≈ 0 and the WIN does not fire.
    - *The head reads ĉ but ĉ contributes nothing in ordinary rollouts.* The flip passes but S_in − S_aux fails, so the WIN does not fire.
    - *Extra capacity or regularisation from the predicate head.* S_aux has the same head and loss.
    - *Different action-label distribution.* S_in and S_aux share theirs, so the label distribution cannot produce S_in − S_aux.
    - **Remaining case.** Student drift (e.g., an object dropped from the basket) creates states where ĉ tells the head to regrasp. Here S_in wins through the head's use of completion at drift-induced states. That is still the claimed lever (completion delivered to the head), so the claim is worded as head use of completion, not 'no drift'.
    - No case survives in which the rival's mechanism alone fires all three conditions.


### Diff vs revise_1
```repair
repair:
- {id: "K1", answers: ["dense predicate labels can improve encoder features and recovery so drift coexists with all WIN conditions -> added S_aux (same action labels, same predicate loss and head, ĉ not routed); mechanism WIN requires S_in − S_aux ≥ +6 with CI > 0", "the flip shows the head reads ĉ but not its contribution to ordinary success -> the S_in − S_aux board contrast is the contribution estimand; the flip is kept only as a sim check of input use (the G-0014 revival condition)", "the early stop suppresses the deployment comparison -> handover gate removed; the board runs regardless", "KILL could send queries to R after an 8-point S win -> deployment follows the board point estimate in either direction; KILL only on R − S_in ≥ +8", "equal queries do not establish cause since arms change label distribution and predicate supervision -> cause read only from S_in vs S_aux, which share both; S_in vs R is framed as recipe allocation only", "book-in-caddy has zero eligible handovers; 20×10 handovers impossible -> handovers dropped; single-predicate tasks enter with k = 1 ĉ and no eligibility rule", "Step 0 measured the wrong SD; required paired SD < 11.2 -> the sim screen estimates the between-task SD of S_in − R; the < 11.2 condition is stated and pre-labelled if unmet", "LIBERO-90 changes the population -> removed; population fixed to the 10 LIBERO-10 tasks", "17–18 GPU-h exceeds cap -> one round of fine-tunes from the deployed checkpoint, Q = 30k, ≈11 GPU-h; Step-0 timing decides whether to ask the user (≤16 GPU-h)"], changed: "test: third arm S_aux isolates the forced input from shared encoder learning; deployment decision unconditional on the board; handover gate dropped; precision condition on the actual paired contrast; budget fitted to the cap with a fallback", dropped: ""}
```

```searches
searches: []
refs: []
papers: []
```

I ran no new searches this round. The repair adds no new component; S_aux is the ProgVLA-style control the gate already cited.

**What I could not verify:**
- the predicate count per LIBERO-10 task beyond book-in-caddy (by task name I read 9 of 10 as two-predicate; no part of the design now depends on this);
- fine-tuning time of the deployed head and π0.5 query throughput on a 3090 (Step 0 measures both);
- the board latency of the added ≈0.1M MLP (measured per arm).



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


### Diff vs revise_1
```repair
repair:
- {id: "K2", answers: ["r1: approach undershoot from the old-position side -> identical commanded handoffs shared by A and B; the reversal difference cancels arrival geometry; β_app reported", "r1: per-policy reach conditioning -> no reach conditioning; evaluation states commanded and shared", "r1: lift vs completion -> official completion is the endpoint for both experiments", "r1: no denominator / precision assumed -> designed counts (300 per student plus 300 probe; 300 board swap episodes); Step 0 measures per-task SD; explicit underpowered rule", "r1: late re-targeting unproven -> re-targeting scored directly; the absent-Y probe removes any target to pursue", "r1/r2: association, not mechanism; cross the learned assignment -> student B with each target's training position reversed, compared with A from identical physical handoffs (P1)", "r2: u_other undefined at exact swaps -> exact swaps dropped; displaced positions ≥6 cm from every training position with directions pairwise ≥60° apart; generic prior tested by the flip instead of a regressor", "r2: a noun-to-location shortcut produces the whole result -> text-embedding substitution with Y absent separates β_noun from β_seen (the analogue of PSG's direct cut for an architecture whose vision does not read the instruction)", "r2: null-instruction guidance is not PSG; strawman comparator -> PSG shown to need an instruction-reading image pathway our student lacks (verified in Step 0; PSG added as an arm if present); grounding arm is ECT (2609.39971), the strongest grounding-side training remedy, at matched data, steps and inference cost; conclusion limited to it", "r2: board should decide the remedy independently -> the Experiment 2 deployment rule uses only board completion and retention, and runs whatever Experiment 1 finds", "cap -> Experiment 1 ≈5-6 GPU-h, Experiment 2 ≤12 GPU-h; board hours depend on the measured episode time, and the PI asks the user if over 12 h"], changed: "test: noun-to-training-position reversal at identical handoffs on displaced cells, plus a noun-vs-seen-object text-embedding probe; method comparison: plain re-layout vs ECT on the same data at equal board latency, deciding deployment independently of the mechanism", dropped: ""}
```

```searches
searches:
- {query: "\"Counterfactual Instruction Grounding\" VLA NeurIPS 2026 contrastive loss method", where: "web / NeurIPS / arXiv", hits: ["NeurIPS2026-152584 Counterfactual Instruction Grounding for VLA Models", 
