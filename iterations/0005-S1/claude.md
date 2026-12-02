I have read the charter, directives, state, the full ledger/graveyard/literature, the previous S2 synthesis and its vote, the context logs, and every E-0010 artifact, and I verified the load-bearing numbers against the raw files (e.g. the hmu/UNP head's 82→32 named-start→named-lift counts and the 0.847/0.813 reset gate vs. 0.21 closed-loop switch). I also confirmed the two trained checkpoints exist and that the gate-2 rollouts were run with `--trace 1` (per-decision JSON in `g363/`, reset dumps in `g363d/`), which decides whether the cheap replays below are near-zero cost. Here are the proposals.

---

# Stage S1 — Diagnose: experiment proposals (iteration 5, thread `main`, focus C-0025 / C-0026)

**Summary.** The sharp, cheap question is a fork, not a mystery: the decorrelated grounding head (`hmu`/UNP in E-0010) steers toward the *named* object on 82/100 crossed trials at the reset frame but converts only 32 into a named lift, and its per-window "toward-named" share falls 0.82→0.15 across the approach [OBS:experiment/results/gate2_trajectories.txt]. Either the name **stops controlling the command** once the robot is moving (a selection failure, which then splits into motion-substitution / slot-proximity / coverage / representation-present sub-mechanisms — claims C-0013/C-0014/C-0015/C-0016), or the name **keeps controlling** it and the failure is downstream in grasp execution (C-0012, with a near-zero-margin overcount C-0011). My top proposal (D1) resolves that fork and names the sub-mechanism at essentially zero GPU cost from data we already saved; D2 measures whether larger/teacher models share the failure (the proper-baseline question, C-0026); D3 tests whether the name-faithful training signal even exists where the student actually goes (the coverage premise behind C-0014 and the C-0023 relabeling idea). None are methods or fixes — all three only measure. I did not fetch any paper this session; the one paper referenced (arXiv:2611.32206) is cited as ledger-verified, not re-fetched.

All three stay under the CHARTER per-experiment caps (≤ 12 GPU-h sim, ≤ 12 board-h) and inside `gpu_h_remaining: 500`.

---

## D1 — Does the name still steer the command after motion starts, and which mechanism gates it? (top)

**Observation → gap → hypothesis → falsification.** The UNP head's reset-frame plan follows the name (float C_plan 0.847 / 0.813, crossed-cell H 0.949 / 0.930 on init 35–49) [OBS:experiment/results/gate1_p_reach.txt] and this survives the int8 NPU on the board (HEF C_plan 0.84 / 0.81) [OBS:context/latest_results.md], yet closed-loop named lifts collapse (switch score C = 0.21 vs 0.02 for the slot-consistent head; nominal placement 0.74 vs frozen BCall 1.00) [OBS:experiment/results/gate2_p_mix.txt]. The gap (named by C-0024): a reset-plan pass does not convert to a named lift, and we have never isolated *where* control is lost. Hypotheses: the name loses control of the command mid-approach (C-0013 motion-substitution / C-0014 coverage / C-0015 slot-proximity / C-0016 identity-present-but-weak-on-action) versus the name still controls the command and the loss is in grasp execution (C-0012 / C-0011). Falsifier for the central question C-0025: indistinguishable next commands under both names across qualified eligible replans (factual command reproduced, scored from the pose where the new decision can first act, eligibility and near-zero-motion reported) [OBS:knowledge/claims.jsonl C-0025].

**1. Target.** Open question C-0025 (focus); discriminates the hypothesized mechanism claims C-0013, C-0014, C-0015, C-0016, and the conversion claims C-0012, C-0011; directly informs all four grounding-fix directions (C-0019/C-0020/C-0021/C-0023).

**2. What is measured** (all on the saved `g363` traces + the three existing checkpoints; no new rollouts in the primary):
- **(a) Held-state two-prompt command reversal.** At each crossed-cell (xinst `0,B` / `1,A`) eligible replan — the first chunk dispatched after the 8-action reset chunk, and each subsequent pre-close chunk — hold both camera views, proprioceptive history, the queued-action buffer and the sampled flow noise fixed; first reproduce the recorded factual chunk (no-op replay target, see sanity); then recompute the chunk under the swapped object name only. Metric: net commanded xy over the next 8 actions after clipping/OSC scaling (P-REACH's `d`), unit vectors u_A, u_B from the gripper to the two object centres, redirection margin m = cos(d, u_named) − cos(d, u_other), scored from the pose where the new chunk first executes (async d=2). "Reversal" = the command moves toward whichever object is named, on the same state.
- **(b) When control dies, within the same episodes.** m and the reversal rate as a function of chunk index (reset → first eligible replan → … → last pre-close), reported with N and eligibility per index and near-zero-motion exclusions (|d| ≥ 2 mm) — this fixes the confound the prior synthesis flagged, that the *set* of eligible episodes changes across windows [OBS:prev/synthesis.md].
- **(c) Zero-rollout mechanism regression.** Per-step toward-named margin regressed on: slot distance, cos(incoming motion, slot direction), coverage proxy (distance of the current 64-d agentview student feature to its nearest g354 expert-bank neighbour, the unit P-USE used), and time/chunk index. Report standardized coefficients with task-clustered bootstrap intervals.
- **(d) Representation vs action (for C-0016).** A frozen linear identity decoder on the shared hidden state at the same replans (P-USE's core-cell readout), to separate "identity present in the representation" from "identity drives the command."

**3. Predicted outcome under each hypothesis** (rows = observables; "small/large" = command-level effect):

| Observable | Execution-bound: name steers (C-0012/C-0011) | Motion-substitution (C-0013) | Slot-proximity (C-0015) | Coverage (C-0014) | Identity-present, weak action (C-0016) |
|---|---|---|---|---|---|
| Two-prompt reversal at first eligible replan | **large** (command flips with name) | small | small | small, but only on learner-far states | small |
| Reversal vs chunk index (same episodes) | stays high across approach | falls as motion toward slot accrues | falls as gripper nears the slot | falls as state leaves the expert manifold | low throughout |
| Dominant regressor of toward-named margin | name dummy dominates | incoming-motion·slot cosine | slot distance | coverage-proxy distance | — |
| Identity decoder accuracy at replans | high | — | — | — | **high while command stays flat** |

Rows differ across columns, so the test discriminates; it is not worthless. Execution-bound vs C-0016 are separated by (a) (command flips vs not) with (d) controlling for representation; the three name-blind sub-mechanisms are separated by the dominant regressor in (c) and the shape in (b).

**4. Smallest setup.** Reuse the E-0010 gate-2 artifacts already on disk: checkpoints `t2_obj_hmix_unp.pt` (UNP), `t2_obj_hmix_r1.pt` (ρ=1 control), `t2_obj_dagger3bcall.pt` (frozen BCall) [OBS:experiment/results/checkpoint_md5.txt], and the 100 crossed-cell trace files per head in `g363/` written with `--trace 1` (init 60–64, seed 9500) [OBS:experiment/results/g363.jobs]. The primary is forward passes over saved states — no environment stepping. A tiny re-roll is needed only if the traces did not persist the per-decision flow-noise seed and queued buffer (the P-REACH harness already reproduces commands to `no-op replay max diff 0.0`, so the reproduction path exists) [OBS:experiment/results/gate1_p_reach.txt].

**5. Known-answer sanity check.** (i) Factual reproduction: the un-swapped forward pass must reproduce each logged chunk to ≈ 0 (the `no-op replay max diff 0.0` standard) [OBS:experiment/results/gate1_p_reach.txt]. (ii) Reset-frame anchor: the identical two-prompt machinery applied at the reset chunk must recover the head's established reset control (C_plan ≈ 0.85 / 0.81, crossed-cell H ≈ 0.95 / 0.93) [OBS:experiment/results/gate1_p_reach.txt] — if it does not detect name control where we *know* it exists, the assay is broken and the mid-approach reading is void [INFER]. (iii) ExpertP positive control: the privileged expert's commands must flip under the name swap (it is name-faithful by construction, fidelity 400/400) [OBS:context/selection_line_queue.md].

**6. Estimated cost.** ≈ 0.3–0.5 GPU-h if the saved trace inputs suffice; ≤ ~3 GPU-h if the 100 crossed episodes per head must be re-rolled with full per-decision logging [INFER]. Well under the 12 GPU-h cap; no board time.

**7. Ledger / next stage.**
- If the command flips at mid-approach replans → C-0025 answered "the name still steers after motion starts"; C-0013/C-0014/C-0015/C-0016 weakened (the name-blind family loses), C-0012 (grasp-execution) promoted and C-0011 tested on the near-zero-margin subset; the four grounding fixes are reframed (selection is adequate; the problem is conversion). Next: S2/S3 to design a grasp/conversion diagnostic.
- If commands are indistinguishable under both names → C-0025 answered "name-blind during approach"; the dominant regressor in (c) moves exactly one of C-0013 / C-0014 / C-0015 toward `supported` (pending audit) and the others toward refuted, and (d) adjudicates C-0016; this routes the grounding directions (C-0014→C-0023, C-0015→C-0021, C-0013→a history/copycat angle). Next: S2 prioritize or S6 prereg of the implicated direction.

**Theory note.** The quantity at stake is whether I(next command ; name | state) stays positive as the approach proceeds, or whether it is concentrated at the reset frame where the name is the *only* cue — consistent with the established two-factor reset result (name use needs decorrelation ρ=0 **and** decision-frame dose) and with copycat/keyframe accounts in which arm motion and history supply a shortcut that displaces the instruction after the first frames [OBS:context/selection_line_queue.md][FACT:arXiv:2010.14876 (ledger-verified, not re-fetched)].

---

## D2 — Do the π0.5 teacher and the 216M TurboVLA share the crossed-cell name-following failure? (proper baseline)

**Observation → gap → hypothesis → falsification.** On crossed cells our 12M head and frozen BCall mostly reach the trained-slot occupant, not the named object (frozen BCall named placement 0.10 / 0.00 in the two crossed cells vs 1.00 / 0.60 nominal) [OBS:experiment/results/gate2_p_mix.txt][OBS:knowledge/claims.jsonl C-0002]. Gap: the π0.5 teacher and the 216M BC-adapted TurboVLA have never been scored for named-first-lift / named-placement on these exact crossed Object cells, so the failure cannot yet be attributed to the teacher/benchmark, to model capacity, or to our recipe (C-0026). Hypotheses: shared-shortcut (teacher and 216M also fail named-placement while keeping standard placement) vs head-specific (teacher or 216M follows the name there). Falsifier: the measurement resolves it — but a weak teacher result must **not** be read as a ceiling on the student, which also receives an independent privileged decorrelated expert (ExpertP) and whose three systems are differently trained [OBS:knowledge/claims.jsonl C-0026].

**1. Target.** Open question C-0026 (focus); background problem C-0002.

**2. What is measured.** On the exact P-XINST crossed cells (same task/reset/name keys as `g363`), named first lift and named placement on crossed cells (`0,B`, `1,A`), with standard placement on nominal cells (`0,A`, `1,B`) as a separate control, for: π0.5 teacher (sim, remote, native E5, zero delay) and 216M BC-adapted TurboVLA (the `g304` onnxruntime deployment path). Beyond accuracy: the first-lift object distribution (named / slot / other / none) and, for TurboVLA, the no-lift-vs-after-lift split (its Q-Pi40 board profile was no-lift-heavy: 21/44) and measured Pi delay if a board leg is run [OBS:context/latest_results.md]. Compared against BCall (`hmu`/frozen) already scored on the same cells.

**3. Predicted outcome under each hypothesis:**

| Measurement on the crossed cells | Shared-shortcut | Head-specific |
|---|---|---|
| π0.5 teacher named placement | low (slot-following) | high |
| 216M TurboVLA named placement | low | high (or ≫ 12M) |
| All systems, standard placement | high | high |

The two hypotheses predict opposite teacher/216M crossed results while agreeing on the standard-placement control, so it discriminates.

**4. Smallest setup.** Zero training. Reuse the pinned P-XINST reset keys and the frozen `g304` TurboVLA / π0.5 remote paths already used for Q-Pi40 and the teacher reference `g360` [OBS:context/latest_results.md]. Score in **sim first** (answers the attribution question cheaply and protects the single-Pi bottleneck); a board TurboVLA leg is warranted only if the sim result is the interesting "follows the name" case.

**5. Known-answer sanity check.** On nominal cells each system must reach its known standard competence — π0.5 near its 89.5-level headline, TurboVLA near its Q-Pi40 family profile (e.g. Object-suite standard success), BCall 1.00 nominal [OBS:CHARTER.md][OBS:context/latest_results.md][OBS:experiment/results/gate2_p_mix.txt] — confirming the harness and scorer before reading the crossed cells. Verify the crossed-scene starts are identical to `g363` (feature max diff ≈ 0), the paired-replay check used throughout this project [OBS:context/latest_results.md].

**6. Estimated cost.** ≈ 4–6 GPU-h sim (≈ 200 teacher + 200 TurboVLA episodes) [INFER]; optional board TurboVLA leg ≈ 4.4–8.9 board-h at ~160 s/episode [OBS:context/latest_results.md] — both under caps; the board leg is sequential on the one Pi.

**7. Ledger / next stage.**
- Shared-shortcut → C-0026 `observed`: the crossed-cell failure is not cured by capacity or by the teacher, raising the significance of recipe-side grounding (C-0019/C-0021/C-0023) and of ExpertP as the only name-faithful source; connects to the same-teacher/benchmark prior arXiv:2611.32206 [FACT:arXiv:2611.32206 (ledger-verified, not re-fetched)]. Next: S2.
- Head-specific → C-0026 `observed`: opens a capacity/teacher-signal angle and reframes C-0002. Next: S2.

**Theory note.** This is an attribution measurement, not a ceiling: because the student is trained with an independent privileged decorrelated expert (not the teacher's behaviour), a teacher that fails here lower-bounds nothing about an in-budget student — the ledger records this explicitly and it is the clause most likely to be misread [OBS:knowledge/claims.jsonl C-0026].

---

## D3 — Does the name-faithful supervision signal exist where the student actually goes? (coverage premise)

**Observation → gap → hypothesis → falsification.** ExpertP labels are name-faithful on its own bank (400/400) [OBS:context/selection_line_queue.md] and the student follows the name at reset but reverts to the slot mid-approach (window share 0.82→0.15) [OBS:experiment/results/gate2_trajectories.txt]. Gap: we do not know whether the name-faithful signal even exists on the approach states the student *visits* — the premise of C-0014 (coverage) and of the C-0023 learner-state-relabeling idea. Hypotheses: coverage-deficit (ExpertP goes slotward / name-blind on learner-visited approach states; those states are far from the bank in feature space) vs label-present (ExpertP stays name-directed there; coverage is adequate). Falsifier: if ExpertP stays name-directed on matched learner states with the same precision as on its own, C-0014 is weakened and the learner-state-relabeling motivation (C-0023) is undercut.

**1. Target.** Hypothesis C-0014; questions C-0020 (first half: does the decorrelated donor supply prompt-directed headings on common states) and C-0023's premise.

**2. What is measured** (near-zero rollout, on the saved `g363`/`g363d` learner states): (a) ExpertP's two-prompt reach direction at the student's crossed-cell eligible pre-close replan states (privileged full-state obs from the sim dumps) — does it flip with the name? report ExpertP crossed-cell H on learner states vs on its own bank; (b) coverage proxy — distance of each learner approach state's 64-d agentview feature to its nearest g354 expert-bank neighbour, learner vs held-out expert; (c) the interaction — ExpertP name-direction as a function of that distance.

**3. Predicted outcome under each hypothesis:**

| Observable | Coverage-deficit (C-0014) | Label-present |
|---|---|---|
| ExpertP crossed-cell H on learner approach states | low (slotward / name-blind) | high (≈ its 0.96–1.00 on-bank) |
| Learner-state nearest-expert distance | large (out of support) | small (in support) |
| ExpertP name-direction vs coverage distance | declines with distance | flat |

Opposite ExpertP-on-learner-state outcomes, so it discriminates.

**4. Smallest setup.** Reuse the `g363`/`g363d` learner states and the g354 ExpertP bank; query the privileged expert at saved states. Only if the privileged observation was not dumped do we re-step the sim to the saved states to read it (≤ 1 GPU-h) [INFER].

**5. Known-answer sanity check.** ExpertP queried on its **own** bank states must reproduce 400/400 named fidelity (crossed-cell H ≈ 0.96–1.00, matching the P-REACH expert control 1.00 / 0.96) [OBS:experiment/results/gate1_p_reach.txt][OBS:context/selection_line_queue.md], and the coverage-proxy self-distance on bank states must be ≈ 0 — both confirm the query and feature-distance harness before reading learner states.

**6. Estimated cost.** ≈ 0.3–0.5 GPU-h (saved-state queries); ≤ ~1 GPU-h if privileged obs must be re-read from the sim [INFER]. No board time.

**7. Ledger / next stage.**
- Coverage-deficit → C-0014 toward `supported` (pending audit); strongly motivates C-0023 (relabel where the student actually goes) and answers C-0020's first half negatively on learner states. Next: S6 prereg of C-0023.
- Label-present → C-0014 weakened, C-0023 premise undercut (deprioritize); points the failure to C-0013 / C-0015 or an optimization/dose cause. Next: S2.

**Theory note.** This is the distribution-shift / DAgger support question: imitation degrades off the expert's visited support, so the relevant quantity is whether the learner's approach-state distribution lies inside the expert bank's support where the name-direction label is defined [FACT:arXiv:1011.0686 (ledger-verified, not re-fetched)].

---

## Why the top proposal beats the others

D1 is both the cheapest and the one every other decision hangs on. It runs on data already on disk (the `g363` traces and the three checkpoints are present and were logged with `--trace 1`), so its marginal cost is ≈ 0.3–0.5 GPU-h — an order of magnitude below D2's ≈ 4–6 GPU-h sim (plus scarce single-Pi board time) and comparable to D3, while answering a strictly higher-leverage question [OBS:experiment/results/g363.jobs][OBS:experiment/results/checkpoint_md5.txt]. It resolves the one fork — selection vs execution — that reframes the whole program and that the ledger flagged as unresolved in C-0024: if the name still steers mid-approach, then the coverage premise (D3) and the teacher/capacity attribution (D2) are secondary to a grasp/conversion diagnostic; if it is name-blind, D1's own regression already names the sub-mechanism and tells D3 and D2 exactly what to look for [INFER]. D2 yields attribution, not mechanism, and burns the single-Pi bottleneck; D3 is cheap but only *matters* in the name-blind branch that D1 establishes. So D1 has the highest probability of returning decision-relevant information, the lowest cost, and it gates the value of the other two — the definition of highest information gain per GPU-hour, and the right thing to run first [INFER].

**Parking lot (out of this thread's scope, noted not pursued).** Robot-init init-shift concentration (C-0027, thread T01), paraphrase identifiability (C-0029, thread T02), per-cell board/sim repeatability (C-0028), and the 2-step belt-delay localization (C-0030) are live diagnostics owned elsewhere or off the grounding thread; D1's result does not depend on them.