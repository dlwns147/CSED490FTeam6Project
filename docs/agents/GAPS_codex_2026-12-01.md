The dominant story is not “the distilled policy is too small.” Targeted training lets the Pi policy approach the simulator on several perturbations. The harder failures are structural: role binding, coordinate-frame entanglement, stale closed-loop control, and hardware transformations that preserve average predictions but not corrective feedback.

I checked work published or posted through 1 December 2026. Novelty claims below are therefore “no close equivalent found,” not guarantees.

# IDEA-codex-1: A role-equivariant switching flow head

Gap (with evidence: group, arm and numbers): Position/task recomposition is essentially unsolved even when ordinary object variation is handled. In g265, `d3Ob_hswap` and `swOb_hswap` are 0/100, almost entirely failures without lift (99/100); corresponding procedural swaps are 0–2%. Grounding, TSA, counterfactual-BC, and swap-training variants in g269–g279 remain at 0–2%. Yet g267 reaches 92–94% on object perturbations. The 3B teacher also gets only 7–17% on object hswap in g273–g274. Thus this is not merely compression loss.

Hypothesis (mechanism): The instruction retrieves a familiar, workspace-anchored trajectory family; vision performs local correction but does not rebind “source,” “destination,” and “actuator” roles after their positions are permuted. The no-lift failures are consistent with incorrect source-role binding.

Why not heuristic / incremental: Replace the monolithic base-frame head with an exact structural constraint. A latent switching model marginalizes manipulation phase; within each phase, actions are predicted in the active semantic role’s local SE(3) frame and transformed analytically into the robot frame. Permuting object instances then provably permutes role bindings without relearning the motor primitive. No hard phase thresholds or added augmentation recipe is required.

Closest prior work and proper baseline: [Equivariant Counterfactual Training](https://arxiv.org/abs/2609.39971) is the closest data-level method and raises π0.5 position-swap success from 36% to 59%. [ReGuide](https://arxiv.org/abs/2609.38616) geometrically moves a frozen policy into familiar configurations; [WeaveVLA](https://arxiv.org/abs/2611.31126) supplies learned relational 3D tokens. Proper baselines are ECT with the same demonstrations and ReGuide using the same object poses. The plausible novelty is exact phase-conditioned role equivariance in a tiny action head—not “more swap augmentation.”

Minimal PoC: Freeze the 9.5M encoder. Use simulator object poses to remove perception as a confound and fit only the switching role-local head on existing demonstrations, capped at one GPU-hour. Run 40 paired hswap initial states for frozen-head versus role-head, plus 10 paired nominal states: 100 episodes total, identical initial states and flow noise.

Pre-registered rule: Pass only if hswap improves by at least 30 percentage points, paired McNemar \(p<0.05\), and the role head loses no more than one of the ten paired nominal successes.

If it passes / fails, what changes: A pass justifies building a lightweight object-pose front end and comparing against ECT/ReGuide at scale. A failure says the procedural primitive itself is not portable between roles; stop investing in binding modules and distill phase-specific skills instead.

Cost and risks: Under one GPU-hour. Oracle poses make this a mechanism test, not a deployable result. Ambiguous language roles and phases involving two objects simultaneously are the main modeling risks.

# IDEA-codex-2: Self-identifying camera gauge with camera-frame actions

Gap (with evidence: group, arm and numbers): A 30° camera change causes catastrophic drops: g255 `d3cam0` 94% to `d3cam30` 15%; g253 distilled LIBERO-10 89% to 6%, while π0.5 falls from 95% to 59%. Paired-view variants help but leave a large residual: g272 BCVP is 95% nominal and 68% shifted; on the Pi, g280 is 66%. Under the compound camera-plus-random condition, BCVP is only 50% and its Pi run 48% (g292, g294).

Hypothesis (mechanism): RGB features and base-frame actions contain an unobserved camera-coordinate gauge. Cross-view consistency teaches empirical invariance, but the policy still has to infer a geometric transformation indirectly, especially under simultaneous scene changes.

Why not heuristic / incremental: Predict the end-effector twist in camera coordinates. During normal startup motion, estimate only the camera-to-base rotation by maximum-likelihood fitting of observed arm keypoint motion to known forward kinematics; apply the exact adjoint transformation to obtain base-frame actions. For delta control, camera translation cancels. This is system identification plus coordinate covariance, not another visual augmentation.

Closest prior work and proper baseline: [OC-VLA](https://arxiv.org/abs/2508.13103) uses supplied extrinsics; [CamVLA](https://arxiv.org/abs/2607.05396) jointly regresses camera-frame action and hand–eye pose; [Cross-View Action Consistency](https://arxiv.org/abs/2608.06965) regularizes paired action flows and reports 87.2% on LIBERO-Plus camera perturbations. The proper local baseline is BCVP/Cross-View Action Consistency, not the 15% vanilla checkpoint. The distinction is online identification from known robot self-motion rather than learned pose inference from scene appearance.

Minimal PoC: Freeze the encoder and refit only the CPU head with action labels transformed into camera coordinates, under one GPU-hour. Initially use simulator arm keypoints while withholding the true camera pose. Evaluate BCVP versus the new head on 40 paired camera-30° plus random-belt states and 10 nominal pairs: 100 episodes.

Pre-registered rule: At least +15 points over BCVP on the compound condition, paired McNemar \(p<0.05\), median rotation error below 5°, and no more than one additional nominal failure.

If it passes / fails, what changes: A pass motivates a tiny arm-keypoint branch on the Hailo encoder. A failure means viewpoint brittleness is mainly semantic visibility/occlusion rather than the action-coordinate gauge; prioritize multi-view representation learning instead.

Cost and risks: Under one GPU-hour. Arm occlusion, poor keypoint observability, and unsafe startup excitation are the main risks. This is a crowded area, so the self-motion identification component must be central for a credible novelty claim.

# IDEA-codex-3: Risk-certified anytime flow control

Gap (with evidence: group, arm and numbers): Edge latency changes closed-loop behavior, not just speed. In g310, otherwise similar turbo random-belt runs fall from 69.5% at `d=0` to 61.0% at `d=25`; median steps rise from 116 to 396 and post-lift failures from 53 to 74. g302 versus g304 shows the same step inflation, although `dauto` makes that comparison non-causal. Fixed `nfe=4` and fixed request cadence therefore appear poorly matched to Pi latency.

Hypothesis (mechanism): The system spends the same CPU work on routine and fragile states. Extra solver work delays the observation on which the next chunk is conditioned; during transport and placement, the value of fresh feedback can exceed the value of a more accurately integrated stale flow.

Why not heuristic / incremental: Use nested 1/2/4-NFE solutions as an embedded error estimator. Calibrate a conformal upper bound on cumulative action deviation as a function of solver disagreement and queue age. At each request, select the smallest NFE and largest executable prefix satisfying a fixed risk level. This jointly optimizes solver depth and replanning horizon under the measured Pi service time.

Closest prior work and proper baseline: [RTC](https://arxiv.org/abs/2506.07339) inpaints around committed actions; [A2C2](https://arxiv.org/abs/2509.23224) adds per-step corrections; [REMAC](https://arxiv.org/abs/2601.20130) trains for masked asynchronous chunks. [D3P](https://arxiv.org/abs/2508.06804) adaptively allocates denoising steps, while [AC²-VLA](https://arxiv.org/abs/2601.19634) routes backbone compute. The proper baselines are fixed-NFE asynchronous execution and RTC, with a compute-matched D3P-style scheduler. I found no work jointly certifying NFE and executable prefix against an on-device deadline.

Minimal PoC: No training. Calibrate on existing traces, then run 50 matched starting states twice on the board—fixed NFE4 versus certified anytime control—for 100 episodes. Record task success, post-lift failures, per-call latency, stalls, energy, and temperature.

Pre-registered rule: The lower bound of the paired success difference must exceed −5 points, median CPU-head time must fall by at least 30%, and post-lift failures must not increase. Report both wall-clock completion time and environment steps.

If it passes / fails, what changes: A pass makes scheduling part of the policy deployment contract. A failure implies NFE disagreement is not a useful uncertainty signal; use future-state conditioning or A2C2 rather than adaptive stopping.

Cost and risks: One approximately 100-episode board run. Conformal coverage can fail under distribution shift, and nearby NFE solutions can agree on the same wrong action mode.

# IDEA-codex-4: Preserve the feedback Jacobian during INT8 calibration

Gap (with evidence: group, arm and numbers): Hardware degradation is checkpoint- and phase-dependent. `hyb_pro8` is 57% in g289 versus 48% on the NPU path in g299 and 46% as `pihyb` in g291. QAT gives 52% off-NPU but only 46% on-NPU in g306. Likewise `mix_pro8` is 58% versus 50% on Pi. These losses mostly become post-lift failures: hyb rises from 33 to 46 and mix from 36 to 46. Conversely, `lrN` reaches 63% versus 59% off-NPU and BCVP is 68% versus 66% on Pi. There is no universal “INT8 tax.”

Hypothesis (mechanism): Average action matching can survive quantization while the local response \(\partial\pi/\partial o\) changes. The compiled policy can still approach and grasp, but its corrective feedback gain during transport or placement is weakened or destabilized.

Why not heuristic / incremental: Calibrate the Hailo-compatible INT8 scales to preserve finite-difference feedback:

\[
[\pi_q(o+\delta)-\pi_q(o)]\approx[\pi_{fp}(o+\delta)-\pi_{fp}(o)].
\]

Optimize the upper-tail error over physically paired nearby observations, subject to the fixed W8A8 hardware layout. This targets incremental closed-loop stability rather than logits, features, or mean single-step action error.

Closest prior work and proper baseline: [SQIL](https://arxiv.org/abs/2505.15304) weights mission-critical states; [QVLA](https://arxiv.org/abs/2602.03782) uses action-space channel sensitivity; [QuantVLA](https://arxiv.org/abs/2602.20309) calibrates scale drift; very recent [LoopQ](https://arxiv.org/abs/2611.30178) calibrates on states visited by the quantized policy. Proper baselines are standard Hailo QAT, SQIL/QVLA restricted to the identical compiler-legal W8A8 layout, and LoopQ. The proposed distinction is preserving the observation-to-action feedback Jacobian, not merely calibrating visited states or action outputs.

Minimal PoC: Use existing sequential and controlled-perturbation trace pairs to select INT8 calibration scales—no backbone retraining. Compile one candidate, then execute 50 identical pro8 starting states with standard QAT and the feedback-calibrated model: 100 board episodes.

Pre-registered rule: At least +10 success points with paired McNemar \(p<0.05\), at least 30% lower held-out feedback-Jacobian error, and unchanged p95 latency.

If it passes / fails, what changes: A pass makes local response preservation the quantization objective. A failure weakens the quantization explanation for the Pi gap; timing or hidden checkpoint/runtime differences become the leading causes.

Cost and risks: One board run plus offline calibration. The compiler may not expose enough scale freedom, and arbitrary image perturbations are not valid local state transitions—use actual adjacent frames or simulator-controlled state changes.

## Experimental-design issues to fix first

The raw results support strong hypotheses but not several causal claims:

- `sp`, `remote`, `turbo`, and `pi` often differ simultaneously in `E`, `d`, synchronous/asynchronous mode, NFE, and `dauto`. Teacher–student and board–sim comparisons need the same execution protocol.
- `--policy pi` does not record the checkpoint identity. Names such as `pihyb` imply a pairing but do not prove identical weights and preprocessing.
- Many LIBERO-Plus arms have 15 tasks × one episode, not 15 repetitions of one task; n=5 board arms are especially uncertain. Treat task as a random effect and report hierarchical intervals.
- Reusing seed 5000 is useful for pairing, but the aggregate destroys episode identities. Preserve per-episode initial state and flow noise so paired tests are possible.
- Some nominally comparable arms use different task IDs. In g273, the first counterfactual comparison even uses task 0 versus task 1; g274 is the defensible comparison.
- Several job lines omit an explicit suite, and g303 has no job metadata. Those results should not support headline claims.
- Median steps appears to include timeout episodes; report success-conditioned completion steps separately.
- A Pi deployment paper needs measured encoder/head latency distributions, energy, throttling, temperature, NPU utilization, and missed deadlines. Configured `d` is not a substitute.
- LIBERO-PRO and LIBERO-Plus were created precisely because nominal LIBERO scores can conceal memorization and perturbation brittleness. The present results agree with those warnings, but most factors are still tested singly rather than factorially. [LIBERO-PRO](https://arxiv.org/abs/2510.03827), [LIBERO-Plus](https://arxiv.org/abs/2510.13626).

My priority order would be IDEA-1 for scientific value, IDEA-3 for immediate Pi deployment value, IDEA-4 for hardware co-design, then IDEA-2 because viewpoint robustness is important but already the most crowded of these areas.