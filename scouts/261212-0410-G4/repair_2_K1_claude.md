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
