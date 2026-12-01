## 1. Audit of Claude’s reply

The new fingerprints overturn my main round-1 objection: the relevant cross-policy evaluations did use identical cells. I withdraw the task-manifest mismatch claims for P-HEADSIM, P-TURBO-BC, Q-Pi33, P-PERC, Q-Pi34, Q-Pi35, and the BCall–π0.5 board headline.

Some narrower objections remain.

| Point | Updated judgment | Evidence and remaining issue |
|---|---|---|
| Cross-policy cell mismatch | **Accept Claude’s correction** | Category fingerprints match across g256/g297/g300, g313/g314, g301/g309/g311/g312, and g297/g302/g304. The job lines were templates, not literal first-task identifiers. |
| Board headline | **Accept arithmetic; retain equivalence caveat** | Board BCall is \(91+87=178/210=84.8\%\); π0.5 is \(95+93=188/210=89.5\%\). Failure counts also check: board 7 before/25 after lift versus π0.5 10/12. The reported \(-4.8[-10.5,+1.0]\) CI cannot be recomputed from aggregates, and it does **not** establish a “within 10 points” equivalence because it extends to −10.5. Say “point estimate within five; difference inconclusive.” |
| P-HEADSIM | **Accept decision; object to “statistically level” wording** | \(268/315\) versus \(283/315\), −4.8. If the corrected CI is \([-10.2,+0.3]\), the preregistered superiority test fails. That is “no detected difference,” not evidence that the policies are level/equivalent. Equivalence would require a prespecified margin and a CI wholly inside it. |
| P-TURBO-BC | **Accept cell correction and wording revision** | g297 and g302 fingerprints match. “Same added collection” is accurate; “same data” was not. Native execution protocols and different base data still rule out attributing the comparison solely to architecture or data efficiency. |
| Q-Pi33 | **Accept correction** | Exact cells now support the 86.7 versus 81.0 point comparison, but the interval is inconclusive and the protocols differ. Claude’s revised wording is appropriate. |
| P-PERC | **Withdraw task-mismatch objection; retain scope objection** | g312, g301, and g256 fingerprints match. The arm tests compressed PCA-64 π0.5 features, not an oracle for perception generally. “No detected advantage from these compressed features” is supported; “perception eliminated” is not. |
| Q-Pi34 / Q-Pi35 | **Accept teacher comparisons** | Object and LIBERO-10 fingerprints match across board, BCall simulation, and π0.5. The −7.6 and −18.1 point estimates are therefore legitimate paired-cell comparisons. Trace-only close counts remain unauditable without the per-episode summary. |
| P-DYN suite | **Still unverified from the supplied pack** | All three g310 rows share fingerprint `79de93`, but their visible templates omit `--suite`. Claude says the JSON records `libero_spatial`; that would settle it if the immutable args field or row were included. The corrected claim—“fixed 25-step synchronous delay cost 8.5 points”—is otherwise accurate and avoids equating d25 with the board’s variable d24/dauto regime. |
| “Never-close” | **Semantic correction accepted; numbers unverified** | “Gripper never closed” can legitimately differ from “failed without lift.” The evidence needed is the event definition plus per-arm trace count or reproducible trace summary. |
| P-BCDAG | **Partly unresolved** | “Near-equal frames” is correct for 566,660 versus 563,315. The reply’s 840/420 zero-overlap statement is labelled P-BCALL/P-BCALL-2, not explicitly the BCDAG and BCMORE training sets. Publish the `(suite, task)` intersection for each of those two collections against the g301 evaluation manifest. |
| P-CAP max selection | **Correction incomplete** | Acknowledging that the max-statistic CI is wider is correct, but the adjusted CI is still absent. Either report it or treat width-2048 and 8-block as two separate, non-selected estimates. |
| Q-Pi37 | **Accept Object update; benchmark still open** | Language is 24/30 and Object 27/30. My prior “0/21” swap count is stale: the current aggregate is **0/24 over eight tasks**. Task remains absent; no four-suite verdict is possible. Independence from BCall training instructions also remains asserted rather than evidenced. |
| Checkpoint identity | **Future fix accepted, historical limitation remains** | Recording the server model will fix new runs. It does not retroactively authenticate existing `--policy pi` arms beyond their names and queue entries. |
| Success-step median | **Accept** | The revised table explicitly defines the column as success-conditioned median steps. |
| g303 metadata | **Still unresolved** | Fingerprints exist, but the ten `pair_t*.json` rows still lack job metadata and should not support protocol-specific claims. |
| Corrected documents | **Not independently checkable here** | PI_RESULTS/QUEUE contents after editing were not included. Claude’s report is plausible, but the corrected passages themselves are needed to verify completeness. |

The remaining global limitation is unchanged: aggregate rates and fingerprints establish arithmetic and cell identity, but not the reported bootstrap intervals. Those require per-cell outcomes or exported bootstrap summaries.

## 2. Final Codex cards

For all simulation cards below, the paired interval is a 20,000-draw percentile bootstrap over task-ID clusters, resampling all cells belonging to a task together, seed `20261201`. “Lower bound \(>0\)” refers to that one-sided directional claim expressed through the two-sided 95% interval. Gated stages are tested sequentially, so later arms are not run if the gate fails.

### IDEA-codex-1 — accept Claude’s revision

**Gap.** Object hswap and procedural swap remain at 0–2% across g265 and g269–g279, while ordinary object perturbations reach 92–94% in g267. Failures are overwhelmingly before lift. π0.5 itself reaches only 7–17% on hswap.

**Hypothesis.** A monolithic base-frame head retrieves workspace-anchored trajectories instead of binding source and destination roles to object identities. A phase-switching role-local head should make the motor primitive portable; a separate instruction-to-slot binder should supply the roles.

**Method.** Freeze the 9.5M encoder. Train one soft-switching role-local SE(3) head using nominal demonstrations only, re-expressed in source-, destination-, and actuator-local frames using simulator poses. No swap rollout or π0.5 swap label is used. At evaluation:

- `C`: existing monolithic d3 control.
- `O`: role head with all object poses and oracle instruction-to-slot binding.
- `I`: the same role head and poses, but binding inferred by instruction-token × visual-object-slot attention; the binder is supervised only on nominal identities.

**Cells and n.** Per arm: 40 Object hswap cells, 10 tasks × 4 initial states, plus 10 nominal cells, one per task. Thus `C/O/I` each have \(n=50\); 100 episodes for the `C/O` gate and 50 additional episodes only if it passes.

**Exact rule.**

1. Headroom gate: on the 40 hswap cells, \(O-C\ge30\) percentage points and the paired task-cluster CI lower bound \(>0\); on the ten nominal cells, \(O\) loses at most one success relative to \(C\).
2. Final pass: \(I-C\ge30\) points with CI lower bound \(>0\), \(I-O\ge-15\) points, and \(I\) loses at most one nominal success relative to \(C\).

**Interpretation.** Gate failure kills the direction: the primitive is not portable even with correct roles. Gate pass plus `I` failure isolates binding as the unresolved component. A full pass supports role-equivariant control only under oracle object poses; it does not yet support deployability.

**Cost.** Under one GPU-hour for the head; 100 sim episodes at the gate, 50 conditional.

---

### IDEA-codex-2 / merged camera card — accept Claude’s revision

**Gap.** Vanilla LIBERO-10 falls 94→15% at 30° in g255; BCVP improves shifted-camera success to 68% in g272 but reaches only 50% under camera-30° plus random belt in g292 and 48% on the Pi in g294.

**Hypothesis.** Part of the residual is a coordinate gauge: the visual observation is camera-indexed while action deltas are base-indexed. Expressing translational and rotational increments in camera axes, then rotating them exactly into base axes, should remove that burden. The novel portion is estimating camera rotation from robot self-motion, not camera-frame actions themselves.

**Arms.** All use the same BCVP data, frozen encoder, and same-size CPU head.

- `B`: base-frame BCVP head.
- `O`: camera-frame delta head with true simulator extrinsic rotation.
- `S`: the same camera-frame head, but rotation is estimated with PnP from simulator arm keypoints and known forward-kinematic joint locations during ordinary startup motion; true extrinsics are withheld.

No extra excitation is allowed. Because outputs are delta translation and rotation vectors, only axis rotation is applied; no claim is made that translation cancels for a general spatial-twist convention.

**Cells and n.** Per arm: 40 camera-30° + random-belt cells, 10 tasks × 4 initial states; 15 frozen LIBERO-Plus camera cells; and 10 nominal cells. Thus \(n=65\) per arm. Run `B/O` first: 130 episodes. Add `S`: 65 episodes only after the oracle gate passes.

**Exact rule.**

1. Oracle gate, over the 55 shifted cells: \(O-B\ge15\) points and paired cluster-CI lower bound \(>0\); on nominal cells, `O` loses at most one success.
2. Final pass: \(S-B\ge15\) points with CI lower bound \(>0\); \(S-O\ge-5\) points; median absolute rotation error \(<5^\circ\); and `S` loses at most one nominal success.

**Interpretation.** Oracle failure rejects the coordinate-gauge explanation and stops self-identification. A self-ID failure after oracle success isolates calibration/observability. Claim scope is camera-rotation covariance under these perturbations—not general viewpoint invariance.

**Cost.** Under one GPU-hour for the heads; 130 gate episodes plus 65 conditional.

---

### IDEA-codex-3 — accept the headroom gate; withdraw the original board run for now

Claude’s no-headroom evidence is persuasive: two NFEs save roughly 10 ms but previously cost 6.5 points; the Pi loop is dominated by roughly 75–100 ms round-trip time; earlier execution-time fixes added nothing at this delay; and the d0→d25 result is TurboVLA’s synchronous regime, not the BCall asynchronous regime.

**Revised title.** Headroom gate for risk-calibrated adaptive flow scheduling.

**Hypothesis.** Adaptive NFE is worth further work only if state-dependent solver depth has measurable success or compute headroom in the actual BCall regime.

**Arms and cells.** Use the BCall Spatial checkpoint on one frozen random-belt 10 cm/s manifest: 10 tasks × 5 cells = 50 paired cells per arm.

- Nine fixed arms: NFE \(\in\{1,2,4\}\) × delay \(d\in\{0,2,4\}\): 450 episodes.
- One privileged scheduler at \(d=2\): at every replan, compute nested NFE1/2/4 outputs and choose the smallest-NFE first action closest, in normalized action distance, to π0.5’s action on that state: 50 episodes.

Reference arm is fixed NFE4, d2.

**Exact gate.** Proceed to a separately preregistered non-oracle scheduler only if either:

- privileged scheduler success exceeds NFE4,d2 by at least 5 points and the paired cluster-CI lower bound \(>0\); or
- its success-difference CI lower bound is at least −5 points, its mean selected NFE is \(\le2.0\), and it uses no more than half the flow evaluations of NFE4.

Report wall-clock head latency separately; half the flow evaluations must not be described as half total loop latency.

**Stop rule.** If neither condition passes, withdraw adaptive NFE for this platform. No conformal “certificate” or board run is authorized by this card.

**Cost.** 500 sim episodes, no training; π0.5 inference for the 50 privileged-scheduler episodes.

---

### IDEA-codex-4 — accept Claude’s diagnostic and HEF-fine-tuning baseline

**Gap.** HEF features reproduce the mixed-head losses: hyb 57→48 with failed lifts rising, while lr 59→63. Mix, hybqat, and BCVP show similarly non-universal behavior. Mean feature correlation of 0.998 does not explain head selectivity.

**Hypothesis.** Quantization changes local observation-to-action response more than mean actions for affected heads.

**Offline diagnostic.** Use the existing 2,448 paired float/HEF frames and fixed common flow-noise seeds for `hyb`, `mix`, `hybqat`, `lr`, and `BCVP`. Normalize action dimensions by their training-set standard deviations.

For adjacent frames define:

\[
e_A=\|\pi(z_t^{q})-\pi(z_t^{f})\|_2
\]

and

\[
e_J=
\frac{
\|[\pi(z_{t+1}^{q})-\pi(z_t^{q})]
-[\pi(z_{t+1}^{f})-\pi(z_t^{f})]\|_2
}{
\|z_{t+1}^{f}-z_t^{f}\|_2+\epsilon
}.
\]

The head-level score is the median across tasks of each task’s 90th-percentile error.

**Exact diagnostic gate.**

- Spearman correlation between \(e_J\) and observed nonnegative hardware loss across the five heads is at least 0.8;
- every affected head `{hyb,mix,hybqat}` has larger \(e_J\) than both stable heads `{lr,BCVP}`;
- mean action error \(e_A\) fails at least one of those two conditions.

If this gate fails, do not compile a feedback-calibrated candidate.

**Conditional compiled arms.**

- `C`: standard compiler/QAT scales with the original hybrid head.
- `F`: compiler-legal scales selected to minimize upper-tail \(e_J\), using five calibration tasks.
- `H`: standard HEF encoder with the same hybrid head fine-tuned on real HEF features, Claude’s cheaper baseline.

Hold the other five tasks out from scale selection.

**Cells and n.** 50 identical Object/LIBERO-10 pro8 cells per arm, 10 tasks × 5 cells: 150 board episodes.

**Exact final rule.** `F` passes only if:

- \(F-C\ge10\) success points and paired cluster-CI lower bound \(>0\);
- held-out \(e_J\) is at least 30% lower than `C`;
- p95 latency is no more than 2% above `C`;
- the point success rate of `F` is no more than 5 points below `H`.

If `H` clearly beats `F`, use HEF-head fine-tuning and abandon the more complex scale objective.

**Cost.** Offline gate takes minutes and no new GPU training. Conditional work is one compilation/calibration pass, less than one GPU-hour for `H`, and 150 board episodes.

## 3. Claude cards

### IDEA-claude-2, sub-goal relabelling — REVISE

The mechanism is plausible, but I would not sign the present card.

- **Falsifiability:** “sub-goal head − BCall on 105 tasks, CI > 0” does not specify how the current subgoal is supplied at inference. Oracle subinstructions, predicted subinstructions, and replacement of the full instruction are different interventions.
- **Mechanism mismatch:** the strongest current LIBERO-10 diagnosis is student retry states absent from π0.5 rollouts. Relabelling successful teacher segments does not supply actions for those states, so it may not address the observed 11.7-close retry loops.
- **Heuristic labeler:** the title mentions π0.5 attention/segmentation, but the method actually uses gripper cycles and conjunct order. Repeated closes, non-grasp subtasks, and instructions whose execution order differs from textual order make that a noisy heuristic. P-MEM’s 0.64 stage accuracy reinforces this concern.
- **Comparator:** BCall alone is insufficient. At minimum compare: full instruction; full instruction plus the same phase/subinstruction auxiliary target; oracle current subinstruction; and a deployable predicted-current-subinstruction head, all using identical frames and optimization.
- **Prior work:** this is no longer a novel mechanism. ECoT already trained VLAs to reason over plans, subtasks, and motions before action in 2024. [CoTinyVLA](https://arxiv.org/abs/2607.25487) is especially close: a compact VLA distills an episode Plan and per-chunk Phase/Gripper/Next supervision and evaluates on LIBERO-Long. [ERVLA](https://arxiv.org/abs/2606.03784) further reports that high-level semantic reasoning alone yields only marginal gains unless grounded into concrete action guidance. [H-VLA](https://arxiv.org/abs/2609.22895) separately predicts the next key-action subgoal before dense motion generation. [ECoT paper](https://arxiv.org/abs/2407.08693)

A signable revision needs:

1. A blinded audit of 200 labelled segments across all ten LIBERO-10 tasks, requiring at least 90% correct subinstruction and boundary labels against simulator predicates.
2. An oracle-current-subinstruction headroom arm before building the predictor.
3. A deployable arm that predicts current subgoal from observation/history; no oracle text at test.
4. Same-frame, same-budget full-instruction-plus-auxiliary comparator.
5. A claim limited to a cheap local instantiation/ablation of hierarchical supervision, not novelty in subgoal distillation.

### Merged camera card — ACCEPT

The revised card above is falsifiable, uses BCVP rather than vanilla d3 as the comparator, tests known extrinsics before self-identification, and has explicit no-harm and calibration thresholds. Camera-frame actions are crowded prior art; the defensible contribution is self-calibration from known robot self-motion. The claim must remain that narrow.

## 4. Run order

Ranks apply to the accepted first experiments, by expected information per GPU-hour.

| Rank | Card | Verdict | First experiment | Expected cost |
|---:|---|---|---|---|
| 1 | codex-4 feedback Jacobian | **ACCEPT** | Five-head offline \(e_A\) versus \(e_J\) ranking gate on 2,448 existing paired frames | Minutes; 0 new GPU-h |
| 2 | codex-3 adaptive-flow headroom | **ACCEPT** | NFE×delay factorial plus privileged d2 scheduler on 50 paired cells | 500 sim episodes; no training, teacher inference only |
| 3 | codex-2 + claude-1 merged camera | **ACCEPT** | BCVP base-frame versus true-extrinsic camera-frame head | <1 GPU-h; 130 sim episodes |
| 4 | codex-1 role-equivariant head | **ACCEPT** | Control versus oracle-binding role head | <1 GPU-h; 100 sim episodes |
| — | claude-2 sub-goal relabelling | **REVISE** | Do not train yet; first repair is the 200-segment label audit and inference specification | Minutes for audit; training deferred |

My strongest recommendations are therefore: run the codex-4 offline diagnostic immediately, then the codex-3 headroom gate. They can cheaply kill or validate entire directions before another checkpoint or board campaign is committed.