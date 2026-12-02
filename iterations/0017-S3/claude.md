# Stage S3 — Competing hypotheses for the closed-loop name-steering decay (and, secondarily, per-cell board/sim disagreement)

## Summary (plain)
The previous decision put five claims in focus. Four of them — C-0013, C-0015, C-0016, C-0017 — are competing explanations for **one** phenomenon, so I treat that phenomenon as the primary target and build the competing-hypothesis set around it. The phenomenon is: when the Object head is trained with the motor-retaining decorrelated mixture, it switches its *reset-frame plan* toward the named object strongly (plan-switch ≈ 0.83–0.86 of fresh frames, 3 seeds, vs ≈ 0.00–0.14 for the slot-consistent control), and it even wins the *first* closed-loop window (toward-named 32% vs 10–14% for controls; paired first-lift switch 21% vs 2%), **but** name steering then decays across later approach windows (toward-named ≈ 56/50/39/24% across windows) and no start that begins pointing at the trained slot ever recovers to the named object (0/162), while standard placement drops from 50/50 (frozen BCall) to 37/50. [OBS:E-0004] [OBS:E-0010] [OBS:prev/synthesis.md] The open question is **why steering is present at reset/first-window and gone by late approach.** I give six mechanistically distinct hypotheses (one "boring"), their discriminating predictions, and a single cheapest discriminator. The fifth focus claim, C-0028 (do board and float-sim disagree *reproducibly* per cell), is a separate measurement question; I give a compact three-hypothesis set for it at the end. I am moderately confident the primary discriminator is cheap and decisive; I am not confident which mechanism dominates — that is exactly what the probe is for.

Throughout: "toward-named" = next executable command directed at the instructed object rather than the trained-slot occupant; "replan"/"window" = a decision at which newly executable actions are emitted (the runner uses 8-action chunks with 2-step asynchronous delay, so most steps execute queued actions and do not replan) [OBS:prev/synthesis.md]; "crossed cell" = name and slot deliberately decorrelated so a slot-only learner is wrong. The deployed baseline is frozen BCall (12M int8 encoder + flow head). "nominal/standard placement" = success when the name matches its trained slot.

---

## Target
Primary: the decay of name steering during closed-loop approach (the observation behind C-0005 and C-0018, parent problem C-0002). Secondary: C-0028 (per-cell board/sim reproducibility, parent C-0001). I do **not** re-open any graveyard entry; note that G-0014 (auxiliary target-position supervision left behaviour unchanged although the readout became name-dependent) is used below as *evidence*, not revived as a solution. [OBS:knowledge/graveyard.jsonl]

"Mechanistically distinct" here means a different causal variable controls the fade: incoming motion (H1), slot geometry (H2), the action-path gating of an identity that is still represented (H3), the training-coverage of the visited state (H4), the open-loop execution schedule (H5), or no grounding mechanism at all — variance/attrition/motor loss (H6).

---

## H1 — Recent motion substitutes for the name (= C-0013)
1. **Mechanism.** Once the gripper is moving, the next command is dominated by where the arm is already heading (observation-history / motion momentum), and the prompt is effectively ignored during pre-close replanning. Steering survives at reset (no motion yet) and fades as motion accumulates. [INFER]
2. **Unique prediction.** At *matched current geometry*, two physically valid but opposing incoming histories push the next command toward their own incoming directions under **both** prompts — i.e. command ∝ incoming-motion cosine, and name-swap redirection Δ → 0 as |incoming motion| grows. No other hypothesis predicts that an engineered history reversal overrides the name while slot distance, coverage and decode are held fixed.
3. **Falsifier.** Name-swap command reversals persist comparably across opposing valid histories, including when incoming motion conflicts with the prompt. [matches C-0013.falsified_by]
4. **Existing evidence.** First-window steering (32%) exists before much motion has accumulated, then decays (22/19/24%) as the episode proceeds — consistent but not specific. [OBS:E-0004]
5. **Prior plausibility: medium.** Reset plans already switch strongly (0.83–0.86), so motion cannot be the *only* gate, but a growing momentum term fits the monotone fade.
6. **Solution space if true.** Supervision/conditioning that decouples the command from recent motion history.

## H2 — Slot-proximity geometry pulls commands back to the trained slot (= C-0015)
1. **Mechanism.** The head has learned a strong approach-basin toward the usual slot; as the gripper nears that slot its attraction grows and overrides the prompt, independent of motion or coverage. [INFER]
2. **Unique prediction.** Holding phase and history fixed, slotward reversion increases with *slot proximity* and decreases with named-vs-slot *bearing separation*; name-swap Δ shrinks as the gripper approaches the slot, with **no** dependence on incoming-motion cosine or expert-bank distance once slot distance is matched.
3. **Falsifier.** Adequately precise phase-matched comparisons show no dependence on either slot distance or bearing separation. [matches C-0015.falsified_by]
4. **Existing evidence.** 0/162 slotward-starting episodes ever recover to the named object (C-0005) — a strong, if indirect, slot-attraction signature. [OBS:E-0004]
5. **Prior plausibility: medium-high.** The trained slot is the dominant mode of the supervision; the 0/162 result is hard to explain otherwise.
6. **Solution space if true.** Supervision that counteracts the slot-approach basin specifically near the slot.

## H3 — Identity is still represented but weakly commands the action path (= C-0016)
1. **Mechanism.** The requested identity stays decodable from a prompt-conditioned representation from reset through approach, but the action readout weights it weakly relative to visual/state features, so behaviour barely moves even though the information is present. [INFER]
2. **Unique prediction.** A qualified prompt-conditioned readout retains requested identity at **every** window (no decode decay), while behavioural name-swap Δ is small but **nonzero and roughly flat** in magnitude — i.e. position-/motion-/coverage-independent, unlike H1/H2/H4 which all predict Δ modulated by a specific regressor.
3. **Falsifier.** Requested identity reliably *disappears* from the qualified readout during approach, or changing the name strongly redirects commands through the failed approach. [matches C-0016.falsified_by]
4. **Existing evidence.** G-0014: auxiliary target-position supervision made the hidden-state readout name-dependent yet left closed-loop behaviour unchanged (closed-loop switch increment +0.02 [−0.03, +0.08]), which is direct evidence that representation can be present while the action path ignores it. [OBS:knowledge/graveyard.jsonl]
5. **Prior plausibility: medium-high.** G-0014 is the single most on-point piece of evidence in the ledger.
6. **Solution space if true.** Supervision/conditioning that strengthens the prompt's gating on the action path (not the representation).

## H4 — Steering collapses in approach states poorly covered by expert trajectories (= C-0014, being tested by E-0022)
1. **Mechanism.** Decorrelated (ρ=0) expert supervision only redirects on states near expert examples; as the student drifts into self-visited approach states far from the expert bank, the redirection has no support and decays. [INFER]
2. **Unique prediction.** Name-swap Δ decreases monotonically with nearest-neighbour feature distance to the expert bank; held-out *expert* approaches switch strongly while *matched learner* approaches (far from the bank) switch weakly — a source × distance signature no other hypothesis makes.
3. **Falsifier.** Held-out expert approaches show the same weak steering, or matched learner states show no coverage gradient at adequate precision. [matches C-0014.falsified_by]
4. **Existing evidence.** Expert-only fine-tuning collapsed motor competence (nominal 0.32/0.16 vs 1.00; C-0007, G-0005), weakly consistent with expert labels not transferring to learner states; E-0022 is prereg'd to test this at ≤1 GPU-h. [OBS:E-0007] [OBS:experiment/prereg.md]
5. **Prior plausibility: medium.** Mechanistically motivated and already under test; not yet observed.
6. **Solution space if true.** On-policy (DAgger-style) relabeling that covers learner-visited approach states (cf. C-0023).

## H5 — The decay is a product of open-loop chunked execution, not loss of per-decision sensitivity (NEW — would be C-0045)
1. **Mechanism.** With 8-action chunks and 2-step async delay, most steps execute *queued* actions; only a few are true replans. The gripper commits to early (slotward) motion open-loop, and the per-window "toward-named" fraction falls simply because later windows contain fewer prompt-sensitive decisions and more committed-motion steps — per-decision sensitivity may be unchanged. [INFER]
2. **Unique prediction.** When the toward-named fraction is recomputed **per eligible replan** (excluding frozen queued-prefix steps), the 56/50/39/24% decay flattens; and per-decision name-swap Δ is statistically constant across window index once eligibility is normalized. No mechanistic hypothesis (H1–H4) predicts that the *raw* decay is an eligibility/accounting artifact.
3. **Falsifier.** After per-eligible-replan normalization the decay persists with per-decision Δ itself falling across windows — the fade is in the decisions, not the schedule.
4. **Existing evidence.** The runner's 8-action chunk + 2-step async-delay schedule is documented; "window eligibility changes across approach" is already flagged. [OBS:prev/synthesis.md] [OBS:E-0010]
5. **Prior plausibility: medium.** First-window steering is real, so the fade is not *purely* scheduling, but part of the measured decay is plausibly a replan-count confound.
6. **Solution space if true.** Changes to replanning frequency / open-loop commitment during approach (and a reminder that any steering metric must be eligibility-normalized before it means anything).

## H6 — Boring: variance + survivorship attrition + generic motor-competence loss (folds C-0017; no name-specific mechanism)
1. **Mechanism.** The apparent decay and the reset advantage are not a grounding mechanism at all: (a) a single training seed inflates the reset switch and its start-to-lift association (C-0017); (b) early successful named lifts terminate and leave later windows enriched for hard residual episodes (survivorship); (c) the mixture degraded the controller (placement 37/50 vs 50/50; nominal 0.74 vs 1.00), so late-approach commands regress toward the dominant training mode (the slot) as a generic competence artifact present under **both** names. [INFER]
2. **Unique prediction.** (a) Independent P-MIX re-fits across seeds shrink the reset switch advantage toward the matched control and weaken the within-cell start-to-lift association; (b) restricting the window pool to episodes eligible at **all** windows (no attrition) shrinks the decay; (c) the slotward regression appears **equally under both prompts** and tracks a motor-coherence loss (overshoot/placement) — i.e. there is no name-*specific* reversal component. H1–H5 all predict a name-specific, regressor-modulated effect that survives these controls.
3. **Falsifier.** Independent fits reproduce the reset advantage with tight intervals, the decay survives the all-windows-eligible restriction, and name-swap produces a reproducible name-specific redirection beyond any motor-competence term. [matches C-0017.falsified_by]
4. **Existing evidence.** Single-seed, unaudited E-0010 (C-0018 notes); placement dropped to 37/50 and 0.74 (real motor degradation); expert-only fine-tuning already showed motor collapse (C-0007). [OBS:E-0010] [OBS:prev/synthesis.md] [OBS:E-0007]
5. **Prior plausibility: medium.** Must be excluded first; one seed and untested attrition are genuine threats, and placement loss is documented.
6. **Solution space if true.** None at the grounding level — effort redirects to measurement hygiene (multi-seed, eligibility- and survivorship-corrected) and a motor-retaining recipe before any intervention.

---

## Discrimination table (primary target)
Columns are candidate measurements; cells are each hypothesis's predicted outcome. All measurements except M4 reuse the **saved E-0010 trajectories and restored states** (≈0 rollout GPU-h); M4 is the prereg'd E-0022 (~1 GPU-h); M7 needs new training seeds (higher cost). Board time is zero for all.

| Measurement → | **M1** Name-swap Δ vs **incoming-motion cosine** (restored states, all held fixed) | **M2** Name-swap Δ vs **slot distance / bearing sep** | **M3** Opposing valid-history counterfactual at matched geometry | **M4** Held-out **expert vs learner** switch (E-0022) | **M5** Prompt-conditioned **identity decode** across windows + action-vs-decode | **M6** Decay after **per-eligible-replan + all-windows** normalization | **M7** Multi-seed P-MIX re-fit + motor coherence |
|---|---|---|---|---|---|---|---|
| **H1 motion** | Δ↓ strongly with motion cosine | flat in slot dist | command follows incoming dir under both names | no source effect | decode flat; behaviour tracks motion | decay persists (per-decision) | reset advantage holds |
| **H2 slot-prox** | flat in motion | Δ↓ with slot proximity, ↓ with smaller bearing sep | unchanged by history | no source effect | decode flat; behaviour tracks geometry | decay persists | reset advantage holds |
| **H3 weak-gate** | flat | flat | unchanged | no source effect | **decode stays high, behaviour stays weak-flat** | decay persists, Δ small-flat | reset advantage holds |
| **H4 coverage** | flat (once dist matched) | flat (once dist matched) | unchanged | **expert≫learner; Δ↓ with bank distance** | decode may fade off-support | decay persists | reset advantage holds |
| **H5 chunk** | per-decision flat | per-decision flat | unchanged | no source effect | decode flat | **decay flattens after normalization** | reset advantage holds |
| **H6 boring** | **no name-specific Δ** | no name-specific Δ | no name-specific effect | no source effect | decode ~absent/flat; motor loss equal both names | **decay shrinks under all-windows pool** | **reset advantage shrinks across seeds** |

Reading the table: M1/M2/M3 separate H1 vs H2 by *which regressor* zeroes the redirection; M4 is the only column that lights up for H4; M5 is the only column that distinguishes H3 (decode-high/behaviour-weak) from H6 (decode-absent); M6 is the only column that fingers H5; M7 is decisive only for the variance half of H6.

## Single measurement with the highest discriminative power per GPU-hour
**The factual-command-matched counterfactual name-swap, scored at every eligible pre-close replan on the saved E-0010 trajectories, with the per-replan redirection Δ regressed jointly on incoming-motion cosine, slot distance, bearing separation and expert-bank distance, and the per-window fraction recomputed both per-eligible-replan and on the all-windows-eligible pool** — i.e. the C-0025 probe run across windows rather than at the first replan only. [OBS:knowledge/claims.jsonl] [INFER]

Why it dominates per GPU-hour:
- It reuses already-saved rollouts and restored states, so cost is ≈0.3–1 GPU-h and **0 board-hours**; it needs no new training. [OBS:prev/synthesis.md]
- A single joint regression of one quantity (name-swap Δ) on four pre-specified regressors discriminates H1 vs H2 vs H4 in one pass (which coefficient carries the fade), separates H3 (Δ small but regressor-flat and nonzero) from the mechanistic three, and — because the same pass yields the eligibility- and survivorship-normalized decay — it simultaneously tests H5 and the attrition half of H6 for free.
- It directly answers whether the name still controls the command on a *moving, held-fixed* state, which neither the reset-plan panel nor the first-lift panel measures. [OBS:prev/synthesis.md]

What it does **not** settle, and the cheap follow-ups: it cannot alone separate H3 from H6's motor-competence term (add M5, a prompt-conditioned decode + action comparison on the same states, ≈0 extra rollout), and it cannot settle the seed-variance half of H6 (needs M7, independent P-MIX re-fits — the only costly item, deferrable). Known-answer guards from the prereg carry over: identical reference → zero distance, synthetic opposed chunks must switch, duplicated chunks must not, and bearing separation ≥15°. [OBS:experiment/prereg.md]

Caveat on identifiability: incoming motion, slot distance and expert-bank distance are correlated along a real approach, so an observational regression can leave a unique mechanism open; matched-variation subsets or the engineered opposing-history counterfactual (M3) are what convert association into attribution. [INFER] This is a diagnostic probe only — it proposes no architecture or method change.

---

## Secondary target — C-0028: do board and float-sim disagree *reproducibly* per cell?
Observation: on 210 Spatial cells, mean board−sim = −1.0 points [−5.7, +3.8], yet 28 cells disagreed on their single run each (13 board-only, 15 sim-only). [OBS:context/selection_line_queue.md] Three mechanistically distinct explanations:

- **B1 (boring) — sampling noise.** The disagreements are within-system run-to-run variance. *Unique prediction:* on repeats, discordant cells reverse direction as often as board-vs-board and sim-vs-sim repeats disagree; no directional stability. *Falsifier:* repeats recur in the original direction more often than within-system reversal.
- **B2 — deterministic timing/latency difference.** The board's longer, jittery per-decision delay changes closed-loop behaviour on timing-sensitive cells. *Unique prediction:* board-only failures recur in the same direction, concentrate on cells most sensitive to delay, and correlate with measured board head-time; a timing-matched (delay-injected) sim arm reproduces them. *Falsifier:* recurrence is uncorrelated with delay and a timing-matched sim does not reproduce.
- **B3 — int8/numeric execution divergence.** The 8-bit encoder diverges from float on specific inputs. *Unique prediction:* board-only failures recur, are independent of timing, and concentrate on inputs that maximize quantization error (low-contrast / OOD visuals); an int8-in-sim arm reproduces them while a timing-matched float-on-board does not. *Falsifier:* int8-in-sim does not reproduce and failures do not track input conditions.

**Discrimination (compact):** recurrence-on-repeat separates B1 from {B2,B3}; a timing-matched arm separates B2 from B3.

**Best measurement per GPU-hour for C-0028:** a small board-bounded repeat study — 3–5 repeats on the 28 discordant cells plus a matched concordant control set, board and sim, comparing recurrence direction against within-system reversal. This is the cheapest decisive test of B1 (the boring baseline), and the one arm that must come first because B2/B3 are only worth isolating if the disagreements are stable. Because the Pi runs one job at a time and installs are forbidden, keep the cell count to the 28 discordant + a matched control and interleave board/sim to bound total board-hours. [OBS:CHARTER.md] [INFER]

---

## Note to the PI (non-blocking)
The focus list bundled two unrelated phenomena — the Object-head name-steering decay (C-0013/15/16/17) and the Spatial board/sim reproducibility question (C-0028). I handled the first in full and gave C-0028 a compact set; if you want C-0028 pursued at depth it should be its own thread (it is adjacent to T01's Robot-init board line, not to the instruction-grounding line). No parking-lot items; everything above is in CHARTER scope. The strongest recommendation is cheap and board-free: run the across-windows C-0025 counterfactual on the saved E-0010 trajectories before any new experiment, because if H6 holds (single-seed variance / survivorship / motor-competence loss) the whole decay may not be a grounding effect at all. [INFER]