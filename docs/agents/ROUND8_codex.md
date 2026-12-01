Bottom line: P-TANGENT-R is closed, Q-Pi38 is complete, P-XINST has no verdict yet, and Q-1STEP-PI stage 1 is the strongest evidence-backed use of the next 18 hours. I would not start tangent training or a new teacher-distillation branch.

## 1. Audit

### P-TANGENT-R

The gate failed literally and training must remain closed:

- Teacher reliability and cross-scale consistency passed.
- The decisive term did not: \(q_\text{failed}-q_\text{lifted}\) included zero at both 0.5 cm and 1 cm.
- Therefore there is no evidence that teacher–student response mismatch specifically explains failed grasps.

Two wording corrections:

- The reported ratios are 132/3324 = **4.0%** and 128/1713 = **7.5% response power**. In amplitude, that is approximately **20% and 27%** of π0.5—not “4–7% as responsive.”
- “Regardless of outcome” is too strong. The correct claim is: **response power is low in both outcome groups, with no detected failed-versus-lifted excess**. The wide \(q\)-difference intervals do not establish outcome equivalence.

Thus: diagnostic gate failed; tangent training closed. The global low-gain observation survives, but not as a demonstrated cause of retries.

### Q-Pi38

Complete and internally coherent:

| Suite | Board BCall | Sim BCall | Dagger2 | π0.5 |
|---|---:|---:|---:|---:|
| Object lan | 96.7 | 96.7 | 96.7 | 100 |
| Object appearance | 90.0 | 90.0 | 86.7 | 96.7 |
| Object swap | 0 | 0 | 0 | 13.3 |
| L10 lan | 83.3 | 80.0 | 100 | 83.3 |
| L10 appearance | 56.7 | 50.0 | 36.7 | 63.3 |
| L10 swap | 0 | 0 | 0 | 6.7 |

Conclusions:

- There is **no detected board penalty** relative to sim BCall on these cells: 88/90 Object and 81/90 L10 cell agreement. Do not strengthen this to equivalence or “int8 has no effect.”
- The language claim is mixed: Object is ceiling-bound and uninformative; L10 directly refutes a general BCall paraphrase advantage.
- Object and L10 swaps fail behaviorally at target selection/lifting, unlike Spatial’s correct-pickup/wrong-placement phenotype.
- π0.5 provides only weak swap headroom, so further ordinary teacher distillation is poorly motivated.

### Q-1STEP-PI

Stage 0 passed exactly as preregistered:

- Delay estimator: 49.9 → 33.3 ms.
- Decisions above 50 ms: 45.9% → 0%.
- Head: 34.1 → 17.6 ms.

Caveat: the 0% claim applies to the `dauto` quantity, not end-to-end wall time; NFE1 round-trip latency remains 61.7 ms. Stage 1 must therefore report actual action age and selected delay during rollouts.

Before stage 1 begins:

- Resolve and record the exact HEF hash on both machines; stage 0’s HEF provenance was incomplete.
- Randomize or alternate NFE1/NFE4 order within task to prevent temporal board drift.
- Do not modify the success rule.

No success or non-inferiority conclusion exists until stage 1.

### P-XINST

Still running; no interim verdict. The raw block contains only 35/40 BCall episodes and no dagger2 arms yet. Moreover, aggregate environment success is not the preregistered named-object lift rate \(H\) or switch rate \(C\). Wait for all 80 episodes and the contact-certified lift analysis.

## 2. IDEA-claude-4: REVISE

### Observation

The student has only 4.0–7.5% of π0.5’s local response power, but that deficit does not separate failed from lifted attempts, and the deployed policies still obtain 57–85% success.

### Research Gap

We do not know whether centimetre-scale spatial information is:

1. absent from the dense encoder representation;
2. destroyed by the 7×7 interface;
3. retained but unused downstream.

Raw feature norms or teacher-response ratios cannot distinguish these.

### Hypothesis

Task-object displacement is represented before the policy head, but may be lost at a particular interface or ignored by the downstream policy.

### Falsification: replacement rule

Change the proposed rule as follows:

1. **Make 4 cm the primary intervention.** Keep 1 cm only as a secondary transfer-function measurement. Use the active BDDL role object, not the nearest object.

2. **Add a behavioral-relevance gate first.** On 60 fresh paired cells, compare nominal episodes with one seeded, physically valid 4 cm task-object shift. Continue only if shifted success falls by at least 10 points and the paired CI upper bound is below zero. Otherwise conclude: “low local response is not an actionable bottleneck under this assay.”

3. **Measure information, not feature magnitude.** On separate nominal training frames, fit identical leave-task-out linear object-position decoders at:

   - \(E\): dense encoder map before pooling;
   - \(P_f\): float 7×7 interface;
   - \(P_q\): Hailo 7×7 interface.

   For ±4 cm pairs define normalized equivariance gain

   \[
   g_L=\frac{(\hat p_L^+-\hat p_L^-)\cdot u}{0.08}.
   \]

   “Usable” means CI lower bound \(>0.5\); “absent” means CI upper bound \(<0.25\).

4. **Diagnosis:**

   - \(E\) absent → encoder-limited.
   - \(E\) usable, \(P_f\) absent → 7×7 interface-limited.
   - \(P_f\) usable, \(P_q\) absent → compile/quantization loss.
   - \(P_q\) usable but 16-step hand tracking gain has CI upper bound \(<0.25\), with the behavioral gate passed → **downstream-use bottleneck**.

5. Do not label the last case “head architecture” without an equal-data head retraining ablation. It could be the loss, data distribution, or optimization.

6. Any intermediate pattern is **unresolved**, not assigned to the closest component. No training is authorized solely because student/teacher response power differs.

### Minimal PoC

Sixty paired sim episodes, feature extraction from the three interfaces, and the same frames passed once through the real Hailo encoder. No policy training.

### Is 1 cm response power meaningful?

Only as a diagnostic calibration. It is not a valid optimization target by itself: a successful chunked policy may deliberately have a deadband inside grasp tolerance, and π0.5’s larger response is not normative when π0.5 itself fails. It becomes meaningful only when linked to an actionable-scale success degradation.

### Why this is not heuristic or merely incremental

It is a causal information-flow audit with an explicit behavioral prerequisite. It distinguishes “information absent,” “information discarded,” and “information unused” rather than rewarding arbitrary sensitivity.

The closest recent work is [AtVLA](https://arxiv.org/abs/2608.02197), which uses linear probes to identify spatial information lost in pooled/global representations and selectively re-encodes task-relevant regions at higher resolution. [Object-Centric Representations Improve Policy Generalization](https://arxiv.org/abs/2505.11563) is the appropriate dense/global/object-centric representation baseline.

## 3. Best direction for the next 18 hours: threshold-aware one-step deployment

This is not the most novel option; it is the most promising one given the evidence.

### Observation

Fixed NFE1 is close to NFE4 in sim, while the real-board timing test removes a discrete delay transition for 45.9% of decisions and saves 16.6 ms in the metric used by the deployed controller.

### Research Gap

It remains unknown whether this numerical approximation is a genuine Pareto improvement in the embedded closed loop. Existing one-step studies largely report accelerator inference speed or large VLAs, not the interaction between solver depth and quantized 50 ms delay states on a Pi-class system.

### Hypothesis

For the deployed BCall L10 policy, reduced observation-to-action age compensates for—or exceeds—the loss from using a single Euler step, producing non-inferior success with lower latency.

### Falsification

Use the already queued Q-1STEP-PI stage 1 unchanged:

- 105 LIBERO-Plus L10 tasks, fresh init state 2.
- Same checkpoint and HEF, paired NFE1 versus NFE4.
- Task-paired bootstrap.
- Deployable Pareto point only if:

  \[
  \mathrm{CI}_{low}(\mathrm{success}_{NFE1}-\mathrm{success}_{NFE4})>-5
  \]

  and the stage-0 timing benefit reproduces in rollout logs.

- Refuted if the CI upper bound is below −5.
- Otherwise inconclusive: keep NFE4 and do not rescue the result through category subgroups.

Retries and episode steps remain descriptive secondary outcomes.

### Minimal PoC

The queued 210 board episodes. No training and no teacher queries.

### Why not heuristic or incremental

NFE1 is the endpoint of the same learned flow, not an arbitrary shortcut, and the paired experiment changes no weights or observations. On this hardware it changes the controller’s discrete delay regime, making it a closed-loop systems hypothesis rather than a micro-optimization. It should nevertheless be reported honestly as a deployment result, not a new learning algorithm.

The closest baselines are [When One Step Is Enough](https://arxiv.org/abs/2610.30735), which finds that one-step Euler often matches multi-step inference across six flow VLAs; [One-Step Flow Policy](https://arxiv.org/abs/2603.12480), which uses self-distillation when native one-step inference is inadequate; and [HybridFlow](https://arxiv.org/abs/2602.13718), a two-evaluation speed–precision compromise. The direct baseline here is stronger: the identical deployed checkpoint at NFE4 on identical cells. [SmolVLA](https://arxiv.org/abs/2506.01844) is the closest affordable-hardware/async deployment comparison.

## 4. Decision table

| Item | Verdict | First experiment | Cost |
|---|---|---|---|
| P-TANGENT-R | Gate failed; training closed. Low global power is descriptive, not failure-causal | None | 0 |
| Q-Pi38 | Complete; no detected board penalty, mixed lan result, Object/L10 swap selection failure | P-XINST for causal language grounding | Already sunk: 180 board episodes |
| Q-1STEP stage 0 | Pass for timing only | Stage 1 paired rollouts | 210 board episodes, roughly 4–6 board-hours |
| P-XINST | Running; no interim verdict | Finish all four cells/head and compute certified \(H,C\) | About 45 episodes remain |
| IDEA-claude-4 | Revise | Behavior-gated dense→7×7→HEF→downstream audit | 120 sim episodes plus cheap board feature calls |
| Selected direction | Proceed: threshold-aware fixed NFE1 | Queued Q-1STEP stage 1 | Same 210 board episodes |