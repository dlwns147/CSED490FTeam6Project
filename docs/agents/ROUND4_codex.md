Overall verdict: **REVISE**. The source/destination split is correct, and merging the pose-information and role-relative tests into P-ROLE-D is efficient. The current labels and prefix design, however, do not identify “binding” as cleanly as claimed.

## P-ROLE-S — source binding

**Observation →** Object swaps fail almost entirely before lift: dagger3 has 99/100 no-lift failures. This localizes the failure before transport, but “no lift” does not establish that the wrong object was selected.

**Research Gap →** Claude’s proposed C/O arms receive ordered \(s,d\). Once \(s\) is identified as “the source,” the semantic binding problem has already been solved by the oracle. C versus O would test coordinate coding after binding, not source binding.

**Hypothesis →** The student’s selected source is weakly causally dependent on semantic input \(p\); providing the correct source-role index or pose will change the first-contact object and rescue the approach.

**Falsification →** Use the identical rendered scene and reset state with two valid semantic interventions \(do(p=p_1)\) and \(do(p=p_2)\) that nominate different source objects while holding the destination fixed. The first-close identity must flip. Reject source-binding as the bottleneck if:

- π0.5 itself does not reliably flip;
- the student already flips but still fails;
- or an oracle-source arm does not improve first-close identity and hand-to-target distance.

**Minimal PoC →** Ten scenes, two counterfactual source instructions per scene, evaluated with the current head, π0.5, and an oracle-source-index arm: about 60 short rollouts. Randomize any object-slot order. Report first-close identity before success.

**Why not heuristic / incremental →** This is a controlled semantic intervention on an unchanged physical scene. It directly measures the causal effect of the source role, rather than inferring it from “no lift.”

**Closest 2025–2026 prior work / proper baseline →** [Persistent Object Tokenization](https://arxiv.org/abs/2607.18016) conditions action generation on explicit role-indexed target and destination records; [object-centric representation work](https://arxiv.org/abs/2505.11563) supplies the broader representation precedent. Proper baselines are the ordinary image-language head, an oracle-source upper bound, and a language-blind/permuted-\(p\) placebo.

**Exact ruling →** Keep the name **P-ROLE-S** only for this causal semantic-binding test. If Claude retains the proposed C/O coordinate arms, rename that experiment **P-ROLE-S-CODE**; it is not a binding test.

## P-ROLE-D — destination-conditioned continuation

**Observation →** On Spatial swaps, BCall lifts the correct bowl in 83% versus π0.5’s 87% and carries it equally far, but finishes 23.7 cm from the plate versus 4.5 cm for π0.5. This establishes a destination-conditioned transport failure, although it does not yet distinguish semantic binding, pose estimation, and coordinate memorization.

**Research Gap →** We need to separate three questions:

1. Does exact destination information help?
2. Given the same information, does role-centered coding help?
3. Does either result generalize beyond π0.5’s carry posture?

**Hypothesis →** Exact carried-object/destination poses improve over images alone, and expressing the same poses relative to the carried object improves transport across swapped layouts.

**Falsification →**

- A teacher prefix is valid for the **conditional estimand** “continuation from states reached by π0.5.” Because all arms start from the identical cloned snapshot, teacher selection does not confound M/C/O comparisons.
- It is not valid for the broader claim “the student can continue after its own pickup.” Marker selection and π0.5’s carry posture change the target population.
- Do not select prefixes using eventual teacher success.
- The P-PHASE marker missed 16 board and 18 π0.5 successes. For this new simulation experiment, lock a contact-certified pickup predicate based on stable target–gripper contact and lift, without the narrow finger-gap band.
- Require two prefix strata: π0.5 and the current student. Clone full simulator state, including velocities, contacts, gripper/controller state, and history. Report the head-by-prefix interaction.

Use these exact arms:

- **M:** images, instruction, proprioception; zero-padding keeps head dimensions/capacity equal.
- **C:** M plus exact, role-ordered world-frame carried-object pose \(c\) and destination pose \(d\).
- **O:** replace \([h,c,d]\) by the bijective role-centered representation \([h-c,d-c,c]\). Retaining \(c\) makes C and O genuinely information-matched.

Interpret contrasts separately:

- C−M: value of privileged role-pose information.
- O−C: finite-data benefit of role-centered parameterization.
- Neither contrast demonstrates learned semantic binding because \(c,d\) are oracle ordered.

Reject the role-relative claim unless O beats C in both prefix strata and reduces the C-to-π0.5 destination-error gap by at least half, with a task-cluster confidence interval excluding zero improvement.

**Minimal PoC →** Twenty snapshots per prefix source across ten tasks, cloned into M/C/O: 120 continuation rollouts after training the three equal-data heads. Use final bowl-to-destination distance as primary and success as secondary.

**Why not heuristic / incremental →** The three arms form a factorization: missing information, world-frame coding, and role-centered coding. The representation transform is explicit and invertible.

**Closest 2025–2026 prior work / proper baseline →** [FOCI Policy](https://arxiv.org/abs/2609.08743) represents manipulation as relative SE(3) motion between interacting objects; [ReKep](https://proceedings.mlr.press/v270/huang25g.html) uses relational object constraints. M and C are the necessary proper baselines.

**Exact ruling →** **ACCEPT the merge into M/C/O, REVISE the prefix and interpretation.** Exact \(s,d\) remain meaningful despite images: they are privileged, noise-free side information. But C−O measures an inductive bias, not whether the policy learned which object is the destination.

## New idea 1 — P-DID: counterfactual destination-response distillation

**Observation →** P-ROLE-D requires three new heads before showing whether the present policy responds causally to the destination at all.

**Research Gap →** Ordinary rollout success cannot distinguish “destination unseen/unbound” from “destination seen but weakly coupled to the action field.”

**Hypothesis →** Under a controlled destination displacement, π0.5 changes its post-pickup action chunk toward the displaced destination, whereas BCall’s response is too small or points toward the memorized destination.

**Falsification →** From one contact-certified pickup snapshot, construct two worlds differing only by the destination pose \(d_0,d_1\). With matched flow noise, calculate

\[
\Delta_\pi=\pi(s,do(d_1))-\pi(s,do(d_0)).
\]

The student defect is the paired difference-of-differences  
\(\Delta_{\text{student}}-\Delta_{\pi0.5}\). Reject the hypothesis if π0.5 has no reliable directed response, or if the student’s response already matches it. Swap an irrelevant object as a placebo; it should not produce the same response.

If supported, train with

\[
L=L_{\text{action}}+\lambda\left\|\Delta_{\text{student}}-\Delta_{\pi0.5}\right\|^2,
\]

and compare against action-only distillation using exactly the same states and teacher queries.

**Minimal PoC →** Twenty snapshots × two destination interventions × two policies × four matched flow seeds: 320 one-chunk queries, no head training for the gate.

**Why not heuristic / incremental →** The loss matches a causal response under a paired intervention. Shared posture, action bias, and much of the stochastic variation cancel in the difference-of-differences.

**Closest 2025–2026 prior work / proper baseline →** FOCI and ReKep are the closest relational representations; POT supplies explicit destination roles. In the primary literature I found, none uses this exact paired destination intervention for compact-VLA distillation. That is a scoped novelty statement, not a claim of being the first overall. Proper baselines are endpoint action distillation and the irrelevant-object placebo.

## New idea 2 — P-TANGENT: local feedback-field distillation

**Observation →** Capacity, more BC/on-policy data, stage memory, and π0.5 features each moved LIBERO-10 by roughly 5–7 points without meeting their gates. Meanwhile, failures contain retry loops, and P-JAC asks whether int8 alters feedback response rather than mean action.

**Research Gap →** All existing distillation objectives mainly match actions at visited points. They do not test whether the student has π0.5’s local corrective response around a state. Small derivative errors can compound over a long horizon even when endpoint action error is modest.

**Hypothesis →** Near grasp, recovery, and carry states, the student’s observation-to-action Jacobian differs from π0.5’s. Matching both action values and physically valid directional derivatives will make the local teacher–student error second-order in perturbation size and reduce retry loops. If P-JAC passes, the same objective can constrain float/int8 tangent disagreement.

**Falsification →** Clone saved states and apply symmetric, constraint-preserving perturbations \(s\pm\epsilon v\), such as source displacement before grasp or rigid hand-plus-carried-object displacement after grasp. Estimate

\[
D_v\pi(s)=\frac{\pi(s+\epsilon v)-\pi(s-\epsilon v)}{2\epsilon}.
\]

Before training, require the student–teacher tangent discrepancy to be larger before failed retries than before matched successful interactions, with a task-cluster CI excluding zero. Otherwise withdraw the idea.

Then compare:

- endpoint-only action distillation;
- endpoint plus tangent matching;
- identical states, teacher calls, parameters, and iterations.

Reject if tangent matching does not reduce retry count or improve paired LIBERO-10 success. For hardware, proceed only if P-JAC passes; otherwise make no int8 claim.

**Minimal PoC →** Twenty saved states, three perturbation directions, both signs, two policies, and two matched flow seeds: 480 one-chunk queries. No training until the diagnostic gate passes.

**Why not heuristic / incremental →** Under smoothness, matching \(\pi(s)\) and \(D\pi(s)\) changes local imitation error from first-order to \(O(\|\delta\|^2)\). This is a precise approximation guarantee, not another capacity or data-dose sweep.

**Closest 2025–2026 prior work / proper baseline →** [VLA-MOPD](https://arxiv.org/abs/2611.12286) matches local transitions inside the flow ODE, while [FA-OPD](https://arxiv.org/abs/2605.27095) combines on-policy action and distributional supervision. Neither is observation/state-Jacobian matching under controlled physical perturbations. [Subgoal-transition modeling](https://proceedings.mlr.press/v305/jain25b.html) is the appropriate long-horizon architectural baseline. Endpoint-only distillation is the indispensable matched-data baseline.

## Claude’s proposal style today

**Observation →** Claude improved promptly after the audits, but several current formulations still run ahead of their estimands:

- “Source binding” is inferred from no-lift failures, although no-lift includes reaching and grasp execution.
- Ordered \(s,d\) are described as testing binding even though they supply the binding.
- The teacher prefix is treated as a generic post-pickup reset rather than a π0.5-reached-state conditional experiment.
- “Information-matched” is asserted for relative coordinates without specifying an invertible transform or retaining the anchor.
- The M/C/O merge combines two separate hypotheses but initially lacks contrast-specific gates.
- Calling policy family “the one untried factor” is too exclusive. π0.5 bundles a large jointly trained VLM/action expert, heterogeneous co-training, high-level semantic prediction, and other differences—not one isolated factor, as its own [2025 paper](https://arxiv.org/abs/2504.16054) describes.
- The Spatial-swap result supports destination-conditioned transport failure; “destination binding” is one explanation, not yet uniquely identified.

**Research Gap →** The proposals need explicit target populations and a sharper separation among semantic binding, privileged pose information, coordinate parameterization, and closed-loop execution.

**Hypothesis →** Most over-claiming disappears if every label is tied to a direct observable: first-close identity for source binding, destination-intervention response for destination binding, C−M for pose information, and O−C for coordinate coding.

**Falsification →** If those direct interventions reproduce the same conclusions across teacher- and student-prefix strata, Claude’s original interpretation is vindicated. If not, the broader wording must be withdrawn.

**Minimal PoC →** Rewrite the two cards with contrast-specific estimands and gates before starting training; run P-DID before the full three-head P-ROLE-D experiment.

**Why not heuristic / incremental →** This changes what is identified, not merely thresholds or architecture details.

**Closest 2025–2026 prior work / proper baseline →** The proper standard is the explicit-role versus learned-role distinction used by POT/FOCI-style work, plus matched-data oracle and placebo arms. The relevant baseline for every causal claim is the intervention that changes only the claimed cause.

| item | verdict | first experiment | cost |
|---|---|---|---|
| P-ROLE-S | REVISE | Same scene, two causal semantic-source assignments; current/student/oracle-source arms | Low: ~60 short rollouts |
| P-ROLE-D split | ACCEPT concept, REVISE prefix | Contact-certified cloned starts from π0.5 and student prefixes | Medium: 120 continuations plus three equal-data heads |
| M/C/O merge | ACCEPT with contrast-specific claims | C−M for pose information; O−C for coding | Included in P-ROLE-D |
| P-DID | NEW—run first | Paired destination teleport and action difference-of-differences | Low: 320 one-chunk queries |
| P-TANGENT | NEW—conditional on diagnostic | Symmetric state perturbations and teacher/student directional derivatives | Low–medium: 480 one-chunk queries |
| P-JAC/int8 | WAIT | Finish the registered gate; branch P-TANGENT to int8 only if it passes | Already committed |
| Claude proposal style | REVISE | Rewrite estimands, target populations, and gates before training | No compute |