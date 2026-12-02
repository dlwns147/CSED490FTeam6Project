I have a complete picture of the project and the target. This is Stage S3 (a "think" stage): I generate competing hypotheses for the focus claims **C‑0005 / C‑0006** and output Markdown to stdout (no file writes, no doc). Here is my S3 deliverable.

---

# S3 — Competing hypotheses for the transient name‑redirection (C‑0005 / C‑0006)

## Target (restated)

**Phenomenon to explain [OBS:E-0004].** The decorrelated (ρ=0 / "UNP") Object head makes a *name‑directed* choice at the reset frame — crossed‑cell first‑window heading toward the named object 0.32 vs. 0.10–0.14 for the ρ=1 and frozen‑BCall controls, plan‑probe crossed‑cell H≈0.39 [OBS:E-0004, E-0005] — but this **does not survive the closed loop**: later windows fall to 0.22/0.19/0.24, **no slotward start ever recovers to the named object (0/162 across arms)**, named starts are lost to the slot mid‑approach (15/32), and the net closed‑loop benefit **C_UNP − C_ρ1 = +0.02 [0, +0.05]** with motor competence retained (nominal 50/50) [OBS:E-0004].

C‑0006 is *one* candidate mechanism ("BCall's own slot‑consistent pre‑close supervision re‑teaches the slot in the selection phase"). P‑PHASE gate 1 already supports it **at the plan level** — removing that supervision lifted the layout‑1 plan‑switch rate 0.10→0.46 at identical expert dose [OBS:E-0005] — but the closed‑loop gate 2 (g361) is unresolved. Below I treat the decay itself as the target and give six mechanistically distinct explanations, one of which is C‑0006.

**Graveyard check.** None of G‑0001…G‑0013 is re‑proposed; no `revive_if` is invoked. (G‑0005 is expert‑only fine‑tuning, which all arms here already avoid by mixing/phase‑partitioning.)

---

## Hypotheses

### H1 — Phase‑imbalanced supervision re‑teaches the slot *(= C‑0006; provisional C‑0011)*
1. **Mechanism.** Mid‑approach frames carry almost all their loss from BCall's own slot‑consistent pool (demos + original DAgger, ρ≈1); the decorrelated stream is ≈12.5% of draws and ≈1.56% at frame 0 [OBS:E-0004, round‑23 arithmetic]. The name briefly wins at the early‑weighted reset frame, then every subsequent replan is pulled back because the gradient that shaped those states said "go to the slot." A worst‑group / forgetting problem [FACT:arXiv:1911.08731][FACT:arXiv:2402.02868].
2. **Unique prediction.** Removing the slot‑consistent pre‑close supervision (open‑loop phase‑partition, no new data) is **sufficient** to make the name survive closed loop: C_UNP − C_ρ1 rises materially with motor retained. No other hypothesis predicts an *open‑loop data re‑routing alone* fixes the closed loop.
3. **Falsifier.** P‑PHASE gate 2: C_UNP − C_ρ1 upper bound < 0.10 with nominal competence retained [OBS:E-0005 rule].
4. **Evidence.** For: gate‑1 plan switch 0.10→0.46 at equal dose [OBS:E-0005]; dose‑graded plan effect across P‑CONF‑2/P‑MIX/expert‑only [OBS:E-0004]. Against/unresolved: gate 2 not yet in; the fix also made the approach expert‑styled (382–430 mm vs BCall 181) [OBS:E-0005], a possible new failure channel.
5. **Prior plausibility: med‑high** — directly supported at the plan level; the closed‑loop step is exactly what is untested.
6. **Opens:** a *data‑routing* solution space (which phase supplies which loss), no architecture change.

### H2 — Off‑support covariate shift / compounding error *(provisional C‑0012)*
1. **Mechanism.** A name‑directed start takes the gripper into states the student's imperfect rollout visits but that *no* training trajectory covers (the expert bank is open‑loop demos from fixed resets, init 20–29). Off that manifold the policy reverts to its nearest in‑distribution behaviour — the slot approach. Classic DAgger gap: train‑time one‑step error compounds at test time [FACT:arXiv:1011.0686].
2. **Unique prediction.** Open‑loop data (even phase‑partitioned, H1's fix) is **insufficient**; only on‑policy relabeling of the *student's own* name‑directed approach states restores closed‑loop name use. Reversion onset scales with trajectory *divergence from the expert manifold*, growing super‑linearly in steps — not with slot proximity per se.
3. **Falsifier.** A dose‑matched on‑policy (DAgger) name‑directed relabel fails to raise closed‑loop C beyond the open‑loop phase‑partition; or reversion onset is independent of measured divergence.
4. **Evidence.** For: "named starts lost to the slot mid‑approach (15/32), 0/162 slotward recovery" [OBS:E-0004] is a textbook compounding‑divergence signature; the expert bank is open‑loop only [OBS:E-0005]. Against: gate‑1 plan already moves, so reset‑frame support exists.
5. **Prior plausibility: med‑high** — the 0/162 + mid‑approach‑loss pattern is the single most diagnostic datum and it points at coverage, not label content.
6. **Opens:** an *on‑policy data‑collection* space (student‑state relabeling), distinct from H1's routing.

### H3 — Inference‑time copycat / self‑motion history cue *(provisional C‑0013)*
1. **Mechanism.** The head conditions on observation+action history (reset‑padded at t=0). Once the arm moves, recent proprioception/motion becomes a near‑sufficient predictor of the next chunk and swamps the weak text signal; the name only matters at the reset frame where history is uninformative. A copycat shortcut [FACT:arXiv:2010.14876].
2. **Unique prediction.** An **"amnesiac" rollout** — same checkpoint, same data, but history/proprioception re‑padded to the current frame at every step — sustains name use markedly deeper into the approach. No training‑side hypothesis predicts a pure inference‑time history ablation helps.
3. **Falsifier.** Amnesiac replay does not extend name persistence; reversion timing uncorrelated with accumulated motion/history length.
4. **Evidence.** For: the P‑NCON/P‑DOSE reading already attributes plain‑sampler name‑blindness to "arm motion and history reveal the target (a copycat‑style cue)" [OBS:E-0004]; copycat is an established BC‑from‑history failure [FACT:arXiv:2010.14876]. Against: not yet isolated by intervention.
5. **Prior plausibility: med** — a known mechanism that the project has already invoked verbally but never tested by intervention.
6. **Opens:** a *history‑conditioning* diagnostic/solution space (what the head is allowed to see), no policy‑class change.

### H4 — Growing visual location‑prior attractor *(provisional C‑0014)*
1. **Mechanism.** BCall was trained with the target almost always at the slot; the learned action field has a basin at the slot location whose "pull" grows as the slot occupant fills more of the view near it. The name adds a roughly constant bias that tips a *symmetric* reset decision but is overwhelmed by the growing asymmetric visual evidence during approach. A spatial instantiation of shortcut‑over‑grounding [FACT:arXiv:2611.32206][FACT:arXiv:1905.11979].
2. **Unique prediction.** Reversion probability is governed by **geometry**: monotone in gripper→slot proximity and decreasing in named/slot angular separation, holding data and history fixed. Placing the named object far from the trained slot sustains the name‑directed reach.
3. **Falsifier.** Reversion rate independent of gripper‑slot distance and of angular separation; a head started near the named object still reverts.
4. **Evidence.** For: "the swapped layout L1, where BCall's slot prior is strongest, moves least" [OBS:E-0004]. Against: P‑PHASE gate‑1 shows L1 *can* reach 0.46 at the plan level [OBS:E-0005], so the slot basin is not insurmountable at reset — weakening a pure geometric‑attractor account.
5. **Prior plausibility: med‑low** — one supporting datum, one against; geometry is correlated with elapsed steps so correlational tests are confounded.
6. **Opens:** a *geometry‑stratified curriculum/analysis* space (where in the scene the name must win).

### H5 — Weak frozen language‑pathway gain *(provisional C‑0015)*
1. **Mechanism.** Encoder, text table and normalisation are frozen in every recipe [OBS:E-0005 prereg]; the name enters through a thin cross‑attention whose projection onto the action is small and roughly constant. That gain can tip a near‑balanced reset decision but cannot overcome the accumulating slot evidence mid‑approach. The deficit is *utilization*, not presence or coverage.
2. **Unique prediction.** A linear decoder finds the instructed identity present in the student's 64‑d latent with ~**constant magnitude** from reset through mid‑approach, while its projection onto the commanded action stays small throughout — information present, under‑used, with no mid‑approach *loss* of identity.
3. **Falsifier.** Identity decodability collapses mid‑approach (→ H2/H3, not H5), or the action projection is large at reset (→ gain is adequate, decay is elsewhere).
4. **Evidence.** For: all four recipes freeze the language path [OBS:E-0005]. Against: P‑DOSE reaches C_plan≈0.5 at reset with the same frozen path [OBS:E-0004], so capacity is non‑zero — argues gain limits *persistence*, not *presence*.
5. **Prior plausibility: med‑low** — the frozen path is real but demonstrably not zero‑capacity.
6. **Opens:** a *representation‑probe / language‑gain* space (is the signal there but unused).

### H6 — **Boring:** evaluation / variance / seed artifact *(provisional C‑0016)*
1. **Mechanism.** The reset‑frame "redirection then decay" is partly a noisy‑metric + single‑seed + historical‑harness‑bug artifact: the plan probe has wide CIs (crossed‑cell H 0.39, C_plan [0.13,0.62]), gate‑1 heads are single‑seed, and reset‑index drift corrupted earlier per‑reset pairings [OBS:C-0010]. The true closed‑loop effect is ≈0 (C_UNP−C_ρ1=+0.02 [0,+0.05]) with nothing real to "decay."
2. **Unique prediction.** The effect does not replicate: additional training seeds shrink reset‑frame C_plan toward the control, and the within‑episode plan‑hit→named‑lift association is at chance.
3. **Falsifier.** The reset‑frame redirection and its within‑episode predictiveness survive replication with tight CIs.
4. **Evidence.** **Against (already):** P‑DOSE replicated the reset‑frame effect across 3 seeds [OBS:E-0004]; the P‑MIX paired table shows plan start *does* predict lift (named‑start→named 7/22 vs slotward 0/28) [OBS:E-0004] — so it is not pure noise. For: wide CIs; prior reset‑drift bug [OBS:C-0010].
5. **Prior plausibility: low** — partly pre‑refuted, but the mandatory boring control; its cheap seed‑replication is still worth closing.
6. **Opens:** nothing new — it would retire the line, which is itself high‑value.

---

## Discrimination table

Rows = hypotheses; columns = candidate measurements; cells = predicted outcome. Measurements: **M_g2** = P‑PHASE gate‑2 closed‑loop C_UNP−C_ρ1 (g361, *already running, ≈0 marginal GPU‑h*); **M_rev** = per‑step reversion‑point analysis on g361d dumps, correlating reversion with history length / slot‑distance / trajectory‑divergence (≈0 GPU‑h); **M_hist** = "amnesiac" history‑ablation sim replay of the existing heads (inference‑only, low GPU‑h); **M_dec** = linear identity decoder on the student latent at reset vs. mid‑approach frames (≈0 GPU‑h); **M_dag** = dose‑matched on‑policy name‑directed relabel pilot (moderate GPU‑h); **M_seed** = extra training seeds + within‑episode plan‑hit→named‑lift association (low‑moderate GPU‑h).

| | M_g2 (closed‑loop, free) | M_rev (dump corr., free) | M_hist (amnesiac replay) | M_dec (latent probe, free) | M_dag (on‑policy pilot) | M_seed (replication) |
|---|---|---|---|---|---|---|
| **H1 phase/data** | **C rises ≥0.15, LB>0, motor kept** | reversions *removed*, not step‑locked | unchanged | identity present; action proj. grows | open‑loop already suffices | robust; hit→lift holds |
| **H2 off‑support** | plan↑ but **C≈0 (UB<0.10)** | tracks *divergence* from expert manifold | unchanged | identity **degrades** off‑support | **on‑policy succeeds** where open‑loop fails | robust; hit→early‑heading only |
| **H3 copycat** | C≈0 | tracks *history/motion length* | **name sustained** | swamped once history grows | partial (adds history diversity) | robust |
| **H4 geometry** | C≈0; swapped layout worst | tracks *slot proximity / angular sep.* | unchanged | slot features dominate near slot | helps only near‑slot coverage | robust; geometry predicts reversion |
| **H5 weak gain** | modest/none | ~constant hazard per step | unchanged | **identity constant, proj. small throughout** | little help | robust |
| **H6 artifact** | C≈0, wide CI, no decay | no structure beyond noise | no change | decodability ≤ chance | no reliable gain | **shrinks; hit→lift at chance** |

## Single measurement with the highest discriminative power per GPU‑hour

**P‑PHASE gate‑2 closed‑loop readout + its paired g361d reversion dumps (M_g2, ≈0 marginal GPU‑h — already queued).** It is (i) essentially free, (ii) *interventional* — it removes exactly the slot‑consistent pre‑close supervision that H1/C‑0006 blames — and (iii) splits the leading hypothesis cleanly: H1 is the only hypothesis predicting that an open‑loop data re‑routing converts the gate‑1 plan gain (already observed, 0.10→0.46 [OBS:E-0005]) into a closed‑loop gain; H2/H3/H4/H5 all predict the plan gain fails to survive, and H6 predicts ≈0 throughout. One free result therefore resolves the most consequential fork — *cheap open‑loop fix (H1) vs. coverage/history/geometry/capacity work (H2–H5)*.

Because M_g2 does not separate H2–H5 from each other, the cheapest **new** follow‑ups, in order, are: **M_hist** (amnesiac replay, inference‑only) to isolate H3 by intervention; **M_dec** (≈free latent probe) to split H5 (identity present‑but‑unused) from H2 (identity lost off‑support); and only if H1 fails and H2 is implicated, the costlier **M_dag** on‑policy pilot. M_rev's geometry/history/divergence correlations are free but confounded by elapsed steps, so they rank as corroboration rather than decisive separators.

---

### Notes to synthesis
- No files written, no claims ledger modified (S3 think stage); provisional IDs C‑0011…C‑0016 are proposals for the engine to apply at synthesis if accepted. H1 = the existing C‑0006 under test (E‑0005).
- The deepest scientific tension is **H1 vs H2**: open‑loop label content vs. on‑policy coverage. Gate 2's outcome (not assumed here) is the pivot.
- All architecture/method suggestions are confined to the one‑line "opens" fields per the stage rule; no solution is designed.

**Refs (from the project's verified ledger `knowledge/literature/refs.jsonl`, `verified:true`; not re‑fetched this session):** arXiv:1011.0686 *A Reduction of Imitation Learning and Structured Prediction to No‑Regret Online Learning*; arXiv:2010.14876 *Fighting Copycat Agents in Behavioral Cloning from Observation Histories*; arXiv:1905.11979 *Causal Confusion in Imitation Learning*; arXiv:2611.32206 *Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in VLAs*; arXiv:1911.08731 *Distributionally Robust Neural Networks for Group Shifts*; arXiv:2402.02868 *Fine‑tuning RL Models is Secretly a Forgetting Mitigation Problem*. I did not add any citation outside this ledger; I made no claims from "unverified recollection."