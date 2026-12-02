I now have verified closest-work citations and a complete read of the evidence. Writing the S5 adversarial review.

---

# Stage S5 — Adversarial review (idea killer), iteration 3

**Scope.** Four focus solution candidates `C-0019`, `C-0020`, `C-0021`, `C-0023` (all `kind: solution`, `hypothesized`), plus a brief pass on the fifth hypothesized solution `C-0022` [OBS:knowledge/claims.jsonl]. Objective is to kill, not to polish.

**Citations located and verified this session** (fetched abstract pages): DANN/gradient-reversal `[FACT:arXiv:1505.07818]`, IRM `[FACT:arXiv:1907.02893]`, test-time policy composition GPC `[FACT:arXiv:2510.01068]`, decoupled "what/how" hierarchical imitation `[FACT:arXiv:1911.09676]`. Re-used from the ledger (`verified:true`): DAgger `[FACT:arXiv:1011.0686]`, Causal Confusion `[FACT:arXiv:1905.11979]`, Group DRO `[FACT:arXiv:1911.08731]`, JTT `[FACT:arXiv:2107.09044]`, Copycat `[FACT:arXiv:2010.14876]` [OBS:knowledge/literature/refs.jsonl].

---

## 0. Portfolio-level flaws that apply to all five candidates

**F0-A — the entire portfolio rests on an UNAUDITED experiment (precondition, blocks S6).** [OBS:experiment/] `experiment/` contains `prereg.lock` and `results/` but **no `audit.json`**. C-0019, C-0020, C-0022 parent directly on **C-0018**, whose own `evidence` is a *log* ref to `gate2_p_mix.txt` and whose status is `observed`, not `supported` [OBS:knowledge/claims.jsonl]. Per PROCESS the ledger rule requires an audited experiment (`audit.json.pass==true`) before any claim is `supported`, and S6 is guarded by `review_passed` [OBS:process/PROCESS.md §2,§4]. [INFER] Therefore the "two separable deficits M1/M2" reading that *motivates* C-0019 and C-0022, the +0.19 closed-loop gain, and the 0.82→0.15 decay curve are all **unaudited interpretations of one 8k-update, single-seed run** (seed 0) [OBS:experiment/prereg.md]. This was already escalated and auto-resolved without confirmation [OBS:STATE.yaml resolved_human]. **No candidate may lock a PoC prereg until E-0010 is audited.** Not fatal to the ideas, but fatal to advancing any of them now.

**F0-B — reproducibility/confound exposure of the premise.** [OBS:knowledge/claims.jsonl C-0010] A reset-index drift harness bug was fixed *the same day* as E-0010; multi-episode per-reset pairings before the fix are "approximate." [OBS:experiment/results/gate1_p_reach.txt] The plan probe reports **"start-state mismatches (>1 mm) 370"** against 272 matched expert frames, and E-0010 is a single seed. [INFER] The M1/M2 decomposition is a reading of one seed on freshly-patched harness code; a seed-variance / harness confounder is live until the audit closes it. This is exactly a **"seed variance / evaluation artifact"** confounder the stage asks me to name.

**F0-C — the binding problem is closed-loop; most candidates optimise an already-solved sub-problem.** [OBS:context/latest_results.md][OBS:knowledge/claims.jsonl C-0003] The **plan-level reset switch is already solved**: ρ=0 + decision-frame dose gives C_plan **0.847/0.813** (crossed-cell H 0.95/0.93), 3-seed robust in E-0009. The unsolved failures are strictly closed-loop: **M1** later-replan reversion (share 0.82→0.56→0.50→0.39→0.24→0.15) and **M2** motor cost (nominal-A **0.74** vs BCall 1.00, commanded |d| 362–403 mm vs BCall 181) [OBS:experiment/results/gate2_p_mix.txt][OBS:experiment/results/gate2_trajectories.txt]. [INFER] Candidates whose primary metric is plan-level C_plan (C-0021) or a single-replan plan switch (C-0023), and the isolator (C-0022), **cannot by their own success criteria reach the board-promotion gate** (C≥0.60, nominal retained) [OBS:experiment/prereg.md Gate 2]. Only C-0019 targets the deployable closed-loop object, and even it (see below) predicts a delta far short of that gate.

**F0-D — none re-proposes a graveyard item; C-0019/C-0023 legitimately meet a revive_if.** [OBS:knowledge/graveyard.jsonl] G-0005 (P-CONF-2 expert-only fine-tuning) was killed for motor collapse with `revive_if: "a motor-retaining recipe makes the same contrast interpretable"`. C-0019 and C-0023 are exactly motor-retaining recipes (motor from frozen BCall), so revisiting the expert-only contrast through them is permitted. Good — flagging it so it is not later mistaken for a graveyard violation.

---

## C-0019 — direction/motor factorization (`source: both`, ranked #1)

*Supervise planar heading from the ρ=0 expert over the whole pre-close phase; take the motor profile (speed/mag, z, yaw, gripper) from frozen BCall on the same state.*

**1. Closest existing work.** `[FACT:arXiv:1911.09676]` (Third-Person Visual Imitation Learning via Decoupled Hierarchical Controller) is the direct conceptual precedent: it explicitly "decouples *what to achieve* from *how to perform it*," with a high-level goal/direction module and a separately-trainable low-level controller. C-0019 is the degenerate, hand-wired instance of that decoupling.

**2. Mathematical equivalence.** [INFER] C-0019 is a **two-teacher, per-channel behavioural-cloning objective**: the 2-D planar-heading channel is distilled from the ρ=0 expert, the remaining action channels from frozen BCall, on a shared state. That is `[FACT:arXiv:1911.09676]` with (i) a fixed channel split instead of a learned latent subgoal and (ii) both levels supervised rather than a learned inverse model. It is *not* novel machinery; its only new content is the empirical claim that this specific channel split is the right cut. FIXABLE (it is a mechanism test, not a method-novelty claim), but the CHARTER's "no incremental tweaks" bar [OBS:CHARTER.md §3] makes the significance thin.

**3. Trivial baselines.** The **post-clipping, per-step planar-speed-matched, direction-preserving control** is the right trivial baseline and is already built into the falsifier [OBS:knowledge/claims.jsonl C-0019]. Good — if slowing/clipping the reach alone recovers placement *and* switching, the factorization earns nothing.

**4. Confounders.**
- **(FATAL-adjacent) M1 is a closed-loop coverage phenomenon, not a supervision gap — and the factorization is a training-distribution fix.** [OBS:experiment/results/gate2_p_mix.txt] The P-MIX paired table shows **"no slotward start ever recovered to the named object (0/162); named starts are lost to the slot mid-approach."** [INFER] Supervising heading "across the whole pre-close phase" on *expert-covered* states does nothing if, at test time, the student visits approach states the expert bank never covers (C-0014). Whether M1 is coverage- or supervision-driven is **explicitly unresolved** [OBS:knowledge/claims.jsonl C-0014, C-0006], and C-0020/C-0023 exist to disambiguate it. Running C-0019 *before* that disambiguation risks fixing only M2 and declaring the heading channel "retained" when closed-loop reversion persists.
- **(FIXABLE but serious) channel non-independence.** [OBS:knowledge/claims.jsonl C-0020 notes] Rotating the heading while importing BCall's magnitude places the gripper differently at close and changes the next observation — direction and "BCall's motor on the same state" are **not** independent in closed loop. BCall's magnitude was fit for BCall's direction; along the named direction it can overshoot/undershoot. So prediction 3 ("removes ≥half the excess displacement *while retaining the C_plan gate*") couples two quantities that the geometry decouples; it may remove displacement yet miss the object.
- **(FIXABLE, power) the falsifier is underpowered at the stated cell.** [OBS:prev/decision.yaml] Codex's standing unresolved concern — "the pooled switching contrast cannot falsify the stated 1A named-first-lift prediction" — is correct. Prediction 1 is **cell-specific (1A unconditional named lifts)**; at n=50 per arm per cell [OBS:experiment/results/gate2_p_mix.txt], a +10-point effect with a lower bound > 0 against a speed-matched control is near the noise floor. The PoC must pre-commit to the per-cell unconditional metric *and* justify n, or the falsifier cannot resolve.

**5. Mechanism check.** The "what vs how separable" story follows *only if* M2 is a pure speed artifact (supported by its ρ-independence: ρ=1 arm also lost 0.74 [OBS:experiment/results/gate2_p_mix.txt]) *and* M1 is supervision- rather than coverage-driven (unresolved). One leg stands; one does not.

**6. Significance.** [INFER] A clean pass of C-0019's own predictions (+10 pts 1A, half the displacement removed) still leaves closed-loop C around 0.28 (1A conversion today 10/40 ≈ 0.25 [OBS:experiment/results/gate2_trajectories.txt]) — **far below the board gate of 0.60** [OBS:experiment/prereg.md]. So C-0019 is a mechanism experiment, not a path to CHARTER success by itself.

**Issues:** M1-coverage dependence (FATAL-adjacent, mitigated by ordering), channel non-independence in prediction 3 (FIXABLE), falsifier power (FIXABLE), thin novelty (FIXABLE/significance).
**Cheapest experiment that could invalidate the entire idea:** the **inference-only coverage probe (C-0020)** plus the **phase-uniform isolator (C-0022)** within the E-0010 regime, ≈3–3.5 GPU-h — if M1 reversion survives when heading is supervised/held on every replan (i.e. it is coverage, not supervision), the training-side factorization is refuted before a single factorized head is trained.
**Verdict: REVISE.** Keep as the #1, but (a) gate behind E-0010's audit (F0-A); (b) run the C-0020/C-0022 coverage pre-checks *first*; (c) drop the heading↔placement coupling in prediction 3; (d) pre-register the per-cell unconditional metric with a power justification.

---

## C-0020 — inference-only compositional steering (`source: claude`)

*Compose frozen BCall's motor chunk with the ρ=0 head's named planar heading, no training.*

**1. Closest existing work.** `[FACT:arXiv:2510.01068]` (GPC — training-free **test-time composition** of multiple pre-trained diffusion/flow policies via convex combination) is the general method of which C-0020 is a special case. The 2025–26 test-time-steering literature is crowded (search this session also surfaced PriGo, VLS, RoboIRS, "Inference-time Policy Steering via Vision and Touch," and a "ReGuide" at a **different id** than the ledger's — see provenance note). I cite only GPC as a `[FACT]` (abstract fetched and confirmed); the others are search-surfaced titles I did not individually verify, so I do not put their ids forward.

**2. Mathematical equivalence.** [INFER] C-0020 is a **degenerate per-channel composition**: weight 1 on the ρ=0 head for planar direction, weight 1 on BCall for magnitude — a hard-selection special case of GPC's convex score combination `[FACT:arXiv:2510.01068]`, applied to a 12M flow head. As a *method* it is not novel.

**3. Trivial baselines.** BCall alone and the ρ=0 head alone are the baselines; the composition's only claim over them is transfer onto BCall-driven states.

**4. Confounders.** [INFER] **(FATAL to the solution framing)** the composed controller runs in a state distribution (BCall magnitude × ρ=0 direction) that **neither head was trained on**, so the probe measures behaviour under a third, novel distribution, not "does the reset name signal transfer." "Frozen BCall motor" is a misnomer the moment the direction is rotated [OBS:knowledge/claims.jsonl C-0020 notes]. And **two-head Pi latency is unmeasured** — running BCall + ρ=0 head roughly doubles head time (~31→~62 ms), likely breaching the control tick on a CHARTER whose primary evidence is board-measured and timing-constrained [OBS:CHARTER.md §1,§7][OBS:context/selection_line_queue.md Q-1STEP timing].

**5. Mechanism check.** The probe is interpretable *as a coverage diagnostic* (C-0014) but its own prediction defines "success" as the **coverage-limited decay** — i.e. a *null for deployability*. It cannot, by construction, yield a deployable policy.

**6. Significance.** As a diagnostic: genuine and cheap (~3 GPU-h). As a `kind: solution`: ~nil — a known method whose success criterion forecasts failure and whose latency likely disqualifies it on the board.

**Issues:** mislabeled as a novel solution (FATAL to its *solution* status), novel-distribution confound (FATAL to the transfer interpretation), unmeasured 2-head latency (FATAL to deployability).
**Cheapest experiment that could invalidate the entire idea:** run the composition for ~3 GPU-h on the existing checkpoints; if composed C ≈ BCall with the named-heading share decaying like P-MIX, the *solution* reading is dead on arrival (only the coverage diagnostic survives).
**Verdict: REVISE → reclassify `kind: solution` → `kind: question` (coverage diagnostic for C-0014); cite GPC `[FACT:arXiv:2510.01068]` so it is never re-proposed as a novel steering method.** Keep it only as the cheap go/no-go feeding C-0019. KILL its standalone-solution status.

---

## C-0021 — slot-position invariance penalty (`source: claude`)

*Gradient-reversal slot-position adversary (weight β) or slot-occupant position jitter, so the pre-close heading representation cannot read the trained slot's absolute position.*

**1. Closest existing work.** `[FACT:arXiv:1505.07818]` (Domain-Adversarial Training / **gradient-reversal layer**) and `[FACT:arXiv:1907.02893]` (IRM — learn a representation that discards the spurious correlate across environments). The pathology is `[FACT:arXiv:1905.11979]` (Causal Confusion). The trivial-baseline family is `[FACT:arXiv:1911.08731]` (Group DRO) / `[FACT:arXiv:2107.09044]` (JTT), already recorded [OBS:knowledge/literature/matrix.csv].

**2. Mathematical equivalence.** [INFER] "Gradient-reversal slot-position adversary with weight β" **is DANN** `[FACT:arXiv:1505.07818]` with the adversary's label = slot position; the jitter variant is standard invariance-by-augmentation; IRM `[FACT:arXiv:1907.02893]` is the same goal via a gradient penalty. C-0021 is a textbook invariance method, not new machinery. **FATAL on novelty under the CHARTER's "no incremental" bar** [OBS:CHARTER.md §3] unless it buys something the existing ρ=0+dose lever does not.

**3. Trivial baselines.** The β-matched **reweighting** baseline (Group DRO/JTT) and, decisively, **plain ρ=0+dose**, which already attains C_plan 0.85 [OBS:knowledge/claims.jsonl C-0003]. The falsifier guards the reweighting null; it does **not** guard the "no headroom vs ρ=0+dose" problem.

**4. Confounders.** **(FATAL) wrong target / no headroom.** The slot cue bites at the plan level, and the plan level is already solved by ρ=0+dose; C-0021's primary metric ("C_plan exceeds plain ρ=0") has little room above 0.85 and touches **neither M1 nor M2** [OBS:context/latest_results.md]. **(FATAL) dual-use position cue.** [INFER] Reaching *any* object requires its absolute position; the slot shortcut rides on the same positional substrate. A penalty that makes the heading representation unable to read the trained slot's absolute position plausibly destroys the ability to localise the **named** object too → the "name-blind constant heading / nominal-placement collapse" outcome the falsifier itself lists [OBS:knowledge/claims.jsonl C-0021]. The penalty is structurally at risk of being self-defeating. **(FIXABLE) β tuning confound** — a "win" at some β needs a β-matched effective-dose control.

**5. Mechanism check.** The causal story (slot rule rides on readable absolute slot position; remove readability → name must be used) **competes with the already-supported story** (decorrelation+dose already removes behavioural slot reliance). The data say nothing is missing at the plan level; the invariance adds a knob where the lever already exists.

**6. Significance.** Low. A known method on an already-solved sub-problem, not touching the binding closed-loop failures, under a cautionary flat-dose precedent (P-CONF) [OBS:context/selection_line_queue.md].

**Issues:** DANN/IRM reduction (FATAL-novelty), no headroom + wrong target (FATAL), dual-use collapse risk (FATAL), β confound (FIXABLE).
**Cheapest experiment that could invalidate the entire idea:** at matched crossed-cell weight, fit one invariance head and compare plan-level C_plan against **matched-dose ρ=0 reweighting** (≈1 GPU-h for the contrast on the existing panel); a null — or a name-blind constant heading — kills it for the tested penalty, which combined with the no-headroom/dual-use argument kills the standalone line.
**Verdict: KILL as a standalone solution.** The logic is not self-contradictory (a null is weakly informative), but it is a known method aimed at a solved sub-problem with a structural self-defeat mode and no path to the board gate. Retain at most as an **optional invariance regulariser inside C-0019**, triggered only if C-0019's speed-matched control reveals *residual* slot leakage in the heading channel. (One-sided kill recommendation; both votes must name it to graveyard it, per PROCESS §4.)

---

## C-0023 — on-policy corrective-heading relabeling (`source: codex`)

*One DAgger round of student trajectories; relabel the first eligible pre-close replan with the ρ=0 expert's named heading (motor from frozen BCall); tests the coverage hypothesis C-0014.*

**1. Closest existing work.** `[FACT:arXiv:1011.0686]` (DAgger — Ross et al.) is the exact method. C-0023 is DAgger restricted to relabeling the heading channel at one replan, with a frozen-BCall motor anchor.

**2. Mathematical equivalence.** [INFER] C-0023 = **C-0019's two-teacher objective applied to on-policy (student-visited) states** via one DAgger round. The only content beyond C-0019 is the on-policy state source used to probe coverage (C-0014). Strong overlap with C-0019; its novelty over DAgger is nil.

**3. Trivial baselines / controls.** Already rigorously specified: same-student-state slot-label control, dose-matched phase/geometry-matched expert-state control, and **failed exact restoration excluded as invalid** [OBS:knowledge/claims.jsonl C-0023]. Good design hygiene.

**4. Confounders.** **(FATAL-adjacent) expert validity on learner states — DAgger's core requirement.** `[FACT:arXiv:1011.0686]` needs a competent expert on learner-visited states. The relabels use the privileged/unstyled ExpertP, which has a **known imitation gap** (round-21 Warrington/Weihs discussion) and long slow trajectories [OBS:context/selection_line_queue.md P-CONF-2]. [INFER] At off-distribution crossed student states its named heading may be *wrong*; then the coverage test is relabeling with garbage and cannot distinguish coverage from a bad teacher. **(FIXABLE) single-replan scope** — relabeling only "the first eligible pre-close replan" leaves full M1 reversion untested; success is a narrow plan-level metric, far from the board gate (F0-C). **(FIXABLE, cost)** ≈7–11 GPU-h [OBS:prev/synthesis.md §5], the most expensive candidate, for a diagnostic.

**5. Mechanism check.** The hypothesis it tests (decorrelated supervision fails because the student visits expert-uncovered states, C-0014) is a legitimate competing cause and this directly discriminates it — *provided* the expert is valid on those states (unverified).

**6. Significance.** It is "apply DAgger," the textbook covariate-shift fix — low novelty — but a legitimate, discriminating coverage diagnostic. Its own success metric still does not reach CHARTER success.

**Issues:** DAgger reduction / low novelty (significance), expert-on-student-state fidelity unverified (FATAL-adjacent), single-replan scope (FIXABLE), high cost (FIXABLE).
**Cheapest experiment that could invalidate the entire idea:** **before any collection**, score ExpertP's named-heading fidelity on a sample of already-recorded student-visited crossed approach states (inference-only, ~0–1 GPU-h); if the expert cannot reliably name-direct there, the relabels are invalid and C-0023 is refuted as a coverage test without spending the 7–11 GPU-h.
**Verdict: REVISE / defer.** Run the cheaper C-0020 coverage probe and the ExpertP-fidelity pre-check first; only then spend on C-0023, and widen it beyond a single replan. Not a kill — it is the most rigorous coverage test — but it must not jump the queue ahead of the ~3 GPU-h probes that can preempt it.

---

## C-0022 — phase-uniform schedule isolator (`source: claude`; not in focus)

[INFER] By its own prediction it holds nominal at 0.74 (**M2 left broken by design**) [OBS:knowledge/claims.jsonl C-0022] — so it is a **diagnostic, not a deployable solution**; it should be `kind: question`, not `kind: solution`. The synthesis already folds it into C-0019 as a cheap pre-check [OBS:prev/synthesis.md §5]. **Verdict: fold into C-0019 (reclassify); do not carry as an independent solution.**

---

## Summary table

| Claim | Closest work (verified) | Core fatal/near-fatal issue | Cheapest kill-shot | Verdict |
|---|---|---|---|---|
| **C-0019** | `arXiv:1911.09676` | M1 may be closed-loop coverage, not supervision; falsifier underpowered at 1A n=50 | C-0020+C-0022 coverage pre-checks (~3.5 GPU-h) | **REVISE** (proceed only after E-0010 audit + coverage pre-check) |
| **C-0020** | `arXiv:2510.01068` (GPC) | known test-time composition; novel-distribution confound; 2-head latency unmeasured | the ~3 GPU-h probe itself | **REVISE** → reclassify to coverage diagnostic; KILL as standalone solution |
| **C-0021** | `arXiv:1505.07818`, `arXiv:1907.02893` | DANN/IRM reduction; no headroom (plan level solved); dual-use position collapse | β-matched vs ρ=0-reweighting contrast (~1 GPU-h) | **KILL** standalone (keep only as optional C-0019 regulariser) |
| **C-0022** | reweighting-schedule ablation | diagnostic, M2 broken by design | — | **Fold into C-0019; reclassify** |
| **C-0023** | `arXiv:1011.0686` (DAgger) | expert validity on student states unverified; single-replan; costliest | ExpertP heading-fidelity check on recorded student states (~0–1 GPU-h) | **REVISE / defer** behind C-0020 |

**`review_passed` recommendation: FALSE.** Two unresolved fatal-level flaws remain: **F0-A** (whole portfolio advances on an unaudited E-0010) and **C-0021** (fatal as a standalone). Per PROCESS §4/§5 this should route back to the earlier stage (audit E-0010 / fix the premise) before any S6 prereg lock [OBS:process/PROCESS.md].

**Ordering that maximises information gain per GPU-h** [OBS:directives.md]: (1) **audit E-0010** (0 GPU-h, unblocks everything); (2) the **ExpertP-fidelity + C-0020/C-0022 coverage pre-checks** (~3.5 GPU-h) — these can preempt both C-0019 and C-0023; (3) **C-0019** only if the pre-checks say M1 is supervision- (not coverage-) driven; (4) drop **C-0021** standalone; defer **C-0023** unless the cheaper probes leave coverage genuinely unresolved.

---

### Provenance notes
- [OBS:prev/synthesis.md][OBS:knowledge/literature/refs.jsonl] The ledger's **ReGuide (`arXiv:2609.38616`)** and **DynaGuide (`arXiv:2506.13922`)** remain unverified and were correctly withheld last iteration. A real same-titled "ReGuide: From Test-Time Guidance to Self-Improving Diffusion Policies" surfaced in search under a **different id** than the ledger's; I did not fetch it, so I assert nothing about its id — the withholding should stand until a primary-source fetch confirms it. [SPEC] The ledger id is likely a transcription/fabrication error.
- No new refs block is emitted (this is S5, a think stage). The four papers I fetched this session (`arXiv:1505.07818`, `arXiv:1907.02893`, `arXiv:2510.01068`, `arXiv:1911.09676`) are offered for the next synthesis to add after its own verification pass.

### Parking lot (out of scope)
- A board-timing feasibility study of any **two-head / test-time-composition** controller (C-0020 family) belongs with the deployment write-up, not the grounding line — flagged because the CHARTER's primary evidence is board-measured under a control-tick deadline [OBS:CHARTER.md §1,§7].

Sources for the literature located this session: [Domain-Adversarial Training of Neural Networks](https://arxiv.org/abs/1505.07818), [Invariant Risk Minimization](https://arxiv.org/abs/1907.02893), [Compose Your Policies! (GPC)](https://arxiv.org/abs/2510.01068), [Third-Person Visual Imitation Learning via Decoupled Hierarchical Controller](https://arxiv.org/abs/1911.09676).