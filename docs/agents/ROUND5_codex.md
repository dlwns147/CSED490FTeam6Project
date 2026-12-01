Bottom line: P-JAC and P-ROLE-S reached their registered stopping conditions, but both warrant weaker scientific wording than the queue currently uses. Q-Pi37 is a sound descriptive result, although “destination-binding failure” should remain behavioral rather than mechanistic. Q-Pi38’s comparison is useful, but its decision rules are too asymmetric to confirm several predictions. By the end of the supplied log, P-DID and P-ROLE-S are no longer running: P-DID is refuted in the teacher-prefix stratum and non-informative in the student-prefix stratum; P-ROLE-S is teacher-bounded/non-informative.

## 1. Audit

### P-JAC

**Observation.** The registered gate fails decisively: \(ρ(e_J,\text{loss})=-0.70\), the nominally stable LR head has the largest \(e_J\), and \(e_A\) also fails. More importantly, the motivating interaction—mixed-head sensitivity relative to LR—was never established: DiD −13 [−28,+1].

**Research Gap.** Does this reject a feedback-Jacobian mechanism, or only this diagnostic?

**Hypothesis.** Heads whose int8 feature perturbations distort feedback response should have larger \(e_J\) and larger paired hardware loss.

**Falsification.** The pre-registered predictor is falsified as a selector for a feedback-calibrated compile. However, “the feedback-Jacobian explanation is rejected” is too strong because:

- \(e_J\) is a temporal secant along a changing trajectory, not a Jacobian perturbation at fixed image and robot state.
- The five “loss” labels are not homogeneous: some are HEF-in-loop versus float, some board versus simulation, and BCVP is measured under a different camera condition; LR is clipped to zero.
- Five noisy, partly censored points cannot adjudicate the general mechanism.

The correct verdict is: **diagnostic gate failed; no compile; head-selective int8 sensitivity and its proposed explanation are both unshown—not globally ruled out.**

**Minimal PoC.** Already complete: 1,224 paired decisions. Any renewed quantization study needs same-cell float-versus-HEF rollouts for every head under one condition, followed by the interaction test before searching for an internal predictor.

**Why not heuristic/incremental.** This preserves the registered stopping rule; it does not rescue the mechanism with another metric after seeing the result.

**Closest work / proper baseline.** [FoldQuantVLA](https://arxiv.org/abs/2609.24433) evaluates both held-out action fidelity and task success under matched low-bit configurations; [LoopQ](https://arxiv.org/abs/2611.30178) explicitly treats closed-loop distribution drift. The proper baseline here is paired float/HEF success on identical cells and execution paths—not correlation against heterogeneous historical losses.

---

### Q-Pi37 final

**Observation.**

- Language: 80.0 versus dagger2 46.7, +33.3 [+6.7,+60]—supported.
- Appearance: 90.0 versus 86.7, +3.3 [−6.7,+13.3]—predicted gain not supported.
- Swap: 0 versus 0; π0.5 46.7.
- New task: every evaluated LIBERO-trained policy scored 0. The board head first-closed on the familiar trained bowl in 23/30 episodes and never on the newly named bowl.
- On swap, the board head lifted the target bowl 83% of the time but ended 23.7 cm from the moved plate, versus π0.5’s 4.5 cm.

**Research Gap.** What do the zero scores diagnose: source selection, destination tracking, primitive execution, or out-of-support tasks?

**Hypothesis.** BCall should transfer its paraphrase exposure, but not solve swaps or unseen tasks.

**Falsification.** The registered suite-level verdicts are correct. Two interpretations need tightening:

- `0 [0,0]` is the paired empirical difference for these 30 cells, not evidence of equivalence or a general zero effect.
- The swap trace establishes a **destination-side behavioral error**—correct pickup followed by wrong placement. It does not establish failed semantic binding. P-DID subsequently found no significant student–teacher response difference at pickup.
- First-closing on the familiar bowl supports layout/task anchoring, but does not by itself show execution of the complete trained task.

**Minimal PoC.** Complete: 120 board episodes, with matched simulation cells.

**Why not heuristic/incremental.** The decomposed object/destination readouts expose what binary success hides; they are measurements, not corrective controllers.

**Closest work / proper baseline.** [LIBERO-PRO](https://arxiv.org/abs/2510.03827) was designed specifically to expose memorized object/layout/task associations. The newer benchmark audit warns that fixed LIBERO scores can reflect shortcut solvability and creeping benchmark overfitting rather than general manipulation capability ([Jiang et al., 2026](https://arxiv.org/abs/2606.04233)). π0.5 on identical cells is the proper behavioral baseline.

---

### Q-Pi38 pre-registration

**Observation.** The completed Object paraphrase arm is 96.7 versus dagger2 96.7: 0 [−10,+10]. Its “gain” is neither demonstrated nor formally refuted because the registered refutation rule is merely “CI upper bound < +5.”

**Research Gap.** Does BCall transfer on Object/LIBERO-10 PRO, and are their swap failures source- or destination-side?

**Hypothesis.** Language improves, appearance remains near ceiling, swaps remain ≤5%, with Object failing before pickup and LIBERO-10 after pickup where destinations move.

**Falsification audit.**

1. **The language rule cannot confirm the prediction.** A null estimate with a wide CI counts as “not refuted.” For the already observed Object result, report exactly that—never “supported.” For the still-unobserved LIBERO-10 language arm, a secondary rule could be locked now: support only if the lower CI bound exceeds +5; otherwise not supported. It must not replace the original primary rule.
2. “Appearance near ceiling” and “swap ≤5%” have no registered acceptance rules. They can only receive descriptive verdicts.
3. Board BCall versus simulation dagger2 mixes recipe and execution platform. It evaluates the complete deployed system, not the isolated BCall recipe. The proper recipe baseline is board BCall versus board dagger2 on the same cells; at minimum, include simulation BCall to estimate platform interaction.
4. “Semantic pickup” needs an exact locked contact/lift definition. The conservative P-PHASE-SEM marker is unsuitable as the sole measure because it missed 16–18 successful pickups.
5. The LIBERO-10 destination-side prediction needs a pre-listed set of tasks whose destination actually moves and a numerical threshold.
6. Recording `PI_HEAD` is progress, but filename is not artifact identity; record SHA-256 for the head, HEF, and instruction table.

**Minimal PoC.** Keep the planned 180 episodes. Do not reinterpret the completed Object language arm post hoc.

**Why not heuristic/incremental.** These changes repair estimands and decision rules; they do not change the policy after observing failures.

**Closest work / proper baseline.** LIBERO-PRO itself is the closest benchmark. Its paper’s core warning is that standard LIBERO success can survive corrupted instructions and familiar layouts while collapsing under controlled swaps and new tasks ([paper](https://arxiv.org/abs/2510.03827)).

---

### P-ROLE-S and the first-close readout

**Observation.** π0.5 named-object hit rate is only 0.30, below the registered 0.60 informativeness gate; the student is 0.20, with difference −0.10 [−0.25,0]. Therefore the registered verdict is **teacher-bounded/non-informative**.

**Research Gap.** Does “nearest object at the first gripper close” measure the policy’s selected source?

**Hypothesis.** A policy following the changed instruction should commit its first grasp to the named alternative object.

**Falsification.** **No: nearest object at first close is not a valid sole source-selection readout.** A close command may be empty, exploratory, between objects, or nearest to one object’s centre while contacting another object’s geometry. Original-instruction accuracy of 1.0 is a useful sanity check but does not validate the proxy under counterfactual instructions.

Use a locked committed-grasp readout instead:

- Earliest three-step window with closed command;
- finger gap consistent with holding something;
- finger/object geom contact on at least two steps;
- exactly one movable object contacted; otherwise ambiguous;
- also report the first object lifted ≥1 cm for three steps.
- Episodes without a committed grasp count as misses in the unconditional named-object rate, not as missing data.

This does not change the registered non-informative verdict, because π0.5 already failed the teacher gate. It does invalidate the stronger claim that both policies “mostly” select from layout: the original target was only a plurality—40–45%, not a majority—and the measurement is provisional.

The conclusion “source binding cannot be distilled from π0.5” is also too broad. What is shown is narrower: **under these counterfactual prompts and this readout, π0.5 did not provide a reliable behavioral source-binding target.**

**Minimal PoC.** Re-score the existing traces with contact-certified grasp and lift identity; no new rollouts unless contact traces were not retained.

**Why not heuristic/incremental.** This repairs construct validity without altering the policy.

**Closest work / proper baseline.** [LIBERO-CF](https://arxiv.org/abs/2602.17659) uses alternative feasible instructions in unchanged scenes and explicitly measures counterfactual language following. [Robust Skills, Brittle Grounding](https://arxiv.org/abs/2602.24143) similarly separates primitive execution from instruction-conditioned object selection. Those are better baselines than environment success under an intentionally mismatched instruction.

## 2. Two new directions

### Direction 1 — P-DID-CARRY: closed-loop destination coupling late in transport

**Observation.** Spatial swap failure is placement-side behaviorally, yet P-DID found no significant student–teacher difference in the first eight actions at pickup. π0.5’s advantage may emerge only when the destination becomes locally relevant.

**Research Gap.** At what point does teacher–student destination coupling diverge, if at all? Without locating that phase, a response-matching loss has no justified target.

**Hypothesis.** Near the destination, moving only the plate will redirect π0.5’s carried bowl more than the student’s; the two policies will remain insensitive to an equally displaced non-role object.

**Falsification.**

- Cells: Spatial tasks 0–9, two snapshots per task in each of two prefix strata—π0.5-driven and student-driven; 40 intended snapshots.
- Locked snapshot: first contact-certified carried state after pickup where the bowl has moved ≥8 cm from its pickup location and horizontal bowl–plate distance first falls to ≤12 cm.
- Require at least 15 valid snapshots per stratum; otherwise that stratum is non-informative.
- Clone three worlds:
  - `d0`: unchanged;
  - `d1`: plate moved exactly 8 cm perpendicular to the current bowl→plate direction, with seeded sign and an in-bounds validity check;
  - `pl`: farthest non-role movable object moved by the same vector.
- Run each policy closed-loop for exactly 40 simulator steps from every clone, using common flow-noise streams across worlds.
- Primary response, in metres:
  \[
  R=(p^{d1}_{bowl,40}-p^{d0}_{bowl,40})\cdot u.
  \]
  Define \(R_{pl}\) analogously.
- Task-cluster bootstrap, 20k draws, seed 20261201.
- Informative only if π0.5 has \(R>0\) with CI lower bound >0 and \(|R_{pl}|<R/3\) in each stratum.
- **Supported** if student − π0.5 has CI upper bound <−0.01 m in both strata.
- **Refuted** if informative and each student − π0.5 CI lies wholly within [−0.01,+0.01] m.
- Otherwise inconclusive; no response-matching training.

**Minimal PoC.** No training: 40 cloned snapshots, roughly 19,200 policy-steps with two common stochastic streams. This is the cheapest decisive experiment because it tests the proposed deficit directly.

**Why not heuristic/incremental.** It introduces no phase switch, oracle controller, or loss. The semantic event and intervention are fixed before evaluation.

**Closest work / proper baseline.** [FOCI](https://arxiv.org/abs/2609.08743) models short object–object interaction phases in relative \(SE(3)\); [Persistent Object Tokenization](https://arxiv.org/abs/2607.18016) maintains role-indexed object state through contact and occlusion. [DTU-Bench](https://arxiv.org/abs/2611.34538) shows that VLA responses to task changes depend strongly on execution stage. None substitutes for the paired physical destination intervention here. Proper baselines are π0.5, unchanged-world clones, and the placebo-object intervention.

---

### Direction 2 — Q-1STEP-PI: fixed one-step flow as a board-level Pareto test

**Observation.** On BCall Spatial, NFE1 and NFE4 differ by at most a few points across tested delays, while the privileged adaptive scheduler failed. The CPU head consumes about 30 ms of a roughly 75 ms loop.

**Research Gap.** Does the apparent straight flow survive the real Pi execution path, and does removing three Euler evaluations cross the board’s 50 ms scheduling boundary without losing success?

**Hypothesis.** Fixed NFE1 is success-noninferior to NFE4 and materially reduces board compute and two-step decisions.

**Falsification.**

**Stage 0—cheapest timing gate**

- Replay 2,048 fixed Q-Pi38 observations on the real Pi, interleaving NFE1/NFE4 with identical start noise.
- Proceed only if median policy-compute time falls by ≥15 ms and the fraction exceeding 50 ms falls by ≥15 percentage points.
- Otherwise close the direction without rollouts.

**Stage 1—paired board HIL**

- Frozen BCall LIBERO-10 checkpoint; record SHA-256.
- 105 LIBERO-Plus LIBERO-10 tasks at a fresh init state, one episode per task per arm, paired seeds and cell fingerprints.
- Arms: fixed NFE1 and fixed NFE4 only; no adaptive selection.
- Task-cluster bootstrap, 20k draws.
- **Deployable Pareto result** only if:
  - NFE1 − NFE4 success CI lower bound >−5 points;
  - median compute reduction ≥15 ms;
  - >50 ms decision share falls ≥15 points.
- **Refuted** if the success CI upper bound is below −5 or the timing gate fails.
- Otherwise inconclusive; retain NFE4.
- If NFE1 shows a significant success gain of ≥5 points, then—and only then—run a predeclared NFE1 arm with inserted delay matched to NFE4 to test whether latency mediates the gain.

**Minimal PoC.** The 2,048-frame board replay takes minutes. Only a passing timing gate authorizes 210 board episodes.

**Why not heuristic/incremental.** This is a fixed numerical policy with a non-inferiority and timing estimand, not adaptive NFE, a sweep, or a state-dependent selector.

**Closest work / proper baseline.** [One-Step Flow Policy](https://arxiv.org/abs/2603.12480) uses self-distillation for single-step visuomotor generation; [HybridFlow](https://arxiv.org/abs/2602.13718) uses two steps to balance precision and latency. The proper baseline here is the same checkpoint at NFE4 on identical board cells—not another trained architecture.

## 3. Biggest validity threat to the board headlines

**Observation.** The 84.8 Spatial, 81.0 Object, and 62.9 LIBERO-10 runs have `ckpt: ''` in their board JSONs. Artifact identity is reconstructed from arm names and queue prose, while Pi head files and server logs were later removed. Their close agreement with simulation makes a gross loading error unlikely, but it does not make the BCall attribution auditable.

**Research Gap.** Were those three scores produced by the exact claimed head, HEF encoder, and instruction table?

**Hypothesis.** The intended immutable artifact bundle reproduces a deterministic deployment fingerprint and the headline behavior.

**Falsification.** At Pi-server startup, record:

- SHA-256 of head, HEF, instruction table, and configuration;
- repository commit;
- full inference arguments and RNG scheme;
- action-output hashes on 16 immutable golden observations × two fixed flow seeds per suite.

Any mismatch against the registered BCall bundle exposes incorrect artifact attribution immediately. For the historical claims, replay archived first observations and compare recorded first-action hashes. If images/actions were not retained, that retrospective proof is impossible; rerun a 30-episode sentinel—ten fixed tasks per suite—with the manifest.

**Minimal PoC.** Golden-vector fingerprinting is under 100 forward passes and takes minutes. A retrospective sentinel is 30 board episodes.

**Why not heuristic/incremental.** This is provenance control, not another accuracy experiment. It protects the causal claim “the BCall recipe produced these board scores.”

**Closest work / proper baseline.** The 2026 manipulation-benchmark audit identifies creeping overfitting and data-source dependence as major threats to interpreting fixed benchmark scores ([paper](https://arxiv.org/abs/2606.04233)); artifact identity is an even more basic prerequisite. Fresh-init evaluation is the next scientific-validity check, but model hashing is the cheapest check that can expose a wrong-board-artifact claim.

| item | verdict | first experiment | cost |
|---|---|---|---|
| P-JAC | Gate failed; diagnostic rejected, mechanism not globally ruled out; int8-selectivity premise withdrawn | None unless homogeneous same-cell float/HEF losses are collected | Complete: 1,224 offline decisions |
| Q-Pi37 | Language supported; appearance not supported; swap/task descriptive zeros; destination-side behavior, not proven binding | No rerun; retain decomposed traces and scoped wording | Complete: 120 board episodes |
| Q-Pi38 | Useful but under-specified; Object language gain not supported and not formally refuted | Finish registered arms; lock only secondary rules for still-unseen data | 180 planned board episodes, ~5–6 h |
| P-ROLE-S | Teacher-bounded/non-informative; nearest-at-close is not a valid sole selection readout | Re-score contact-certified grasp and lift identity | Existing traces; minutes |
| P-DID-CARRY | New, highest-value causal diagnostic | Forty near-destination cloned snapshots | ~19,200 policy-steps; no training |
| Q-1STEP-PI | New board efficiency/Pareto test | 2,048-frame NFE1/NFE4 replay | Minutes; if passed, 210 board episodes |
| Board claim provenance | Largest audit threat to BCall attribution | Immutable artifact hashes plus golden-output fingerprint | <100 forwards; optionally 30 sentinel episodes |