Bottom line: P-DID-LONG is non-informative and CDRF was correctly withheld. The LIBERO-10 paraphrase reversal is real in simulation, but “dagger2 ignores language” is still a hypothesis, not a result. P-TANGENT passed its registered statistic, yet its estimator is too confounded by teacher sampling noise and object identity to justify training now.

## 1. Audit

### P-DID-LONG

**Observation:** Only 26/40 snapshots were geometry-valid, leaving 13 per stratum. The student arm is invalid because its delay hold opened the gripper. More importantly, π0.5 achieved only 38%/62% in unchanged d0 and 23% in d1.

**Research gap:** Does 23% d1 success measure re-aiming, or continuation validity and baseline completion? Since d0 itself often fails, d1 success is not a re-aim rate.

**Hypothesis:** π0.5 provides a teachable late-carry destination response.

**Falsification:** The registered requirements—\(n\ge15\), both d0 rates ≥70%, π0.5 d1 ≥50%, valid placebo—were not met. The hypothesis therefore was not tested.

**Minimal PoC:** Already completed; no rerun is warranted under the current destination program.

**Verdict:** Non-informative. Not evidence that π0.5 “re-aims only 23%.” It is valid to close the late-destination intervention line operationally, and CDRF was correctly not run. It is not valid to close the broader destination explanation: the observed Spatial-swap placement gap could still be established earlier in the carry or at initial transport planning.

**Why not heuristic / incremental:** Fixing only the student gripper bug cannot repair the failed teacher gate. Extending the horizon or relaxing the 50% threshold after seeing the result would change the estimand.

**Closest 2025–2026 work/baseline:** FOCI, Persistent Object Tokenization, DTU-Bench; experimentally, the proper baselines are d0 and placebo, not raw d1 success.

---

### Q-Pi38 LIBERO-10 paraphrases

**Observation:** Board BCall is 83.3 versus sim dagger2 100, −16.7 [−36.7, 0]. The clean same-platform contrast is sim BCall 80 versus sim dagger2 100, −20 [−40, −3.3]. Board and sim BCall are close, so hardware is not the explanation.

**Research gap:** A paraphrase benchmark keeps the intended behavior fixed. Both a language-understanding policy and a policy that ignores language should be invariant to the paraphrase.

**Hypothesis:** Dagger2 scores 100 because it follows the familiar layout/task prior rather than the sentence.

**Falsification:** Existing lan data cannot falsify this: every paraphrase requests essentially the same layout-associated behavior. P-ROLE-S raises the anchoring concern, but it used another suite, another policy comparison, and a provisional nearest-close readout.

**Minimal PoC:** The crossed instruction/layout test below.

**Verdict:** The reversal is established in simulation; the board result is consistent but is not a board head-to-head because dagger2 ran in sim. Claude’s benchmark-level reading is right—paraphrase robustness does not identify language understanding. The policy-specific claim that dagger2 ignores language is unproven.

**Why not heuristic / incremental:** More paraphrases of the same intended task make the identification problem worse: invariance remains rewarded whether it comes from semantics or ignoring text.

**Closest 2025–2026 work/baseline:** LIBERO-PRO lan is the closest benchmark; P-ROLE-S is the closest causal instruction intervention. Dagger2, BCall, π0.5, and a deterministic layout-choice policy are the relevant baselines.

---

### P-TANGENT diagnostic

**Observation:** The registered statistic passed: +9.34 [+4.2, +14.9]. But teacher response magnitude is larger specifically at failed attempts, where teacher sample spread is also larger. The student uses common random numbers across ± perturbations; the teacher does not. The displaced object is merely nearest to the hand.

**Research gap:** Is the result a true student–teacher Jacobian mismatch, or heteroscedastic Monte Carlo error plus semantic object mismatch?

**Hypothesis:** The student’s expected action response to the task object is especially wrong at failed grasp states.

**Falsification:** The current estimator does not cleanly test this. With estimated derivatives,

\[
E\|\hat D_S-\hat D_T\|^2
=
\|D_S-D_T\|^2+
\operatorname{tr}(\Sigma_S+\Sigma_T).
\]

Central differencing divides the noise by \(0.02\), and four independent teacher samples per world leave a large variance term. Because teacher variance is larger at failed states, \(\delta_{\text{failed}}-\delta_{\text{lifted}}\) is biased in exactly the observed direction. The norm, cosine, and projection gain are all affected; a noisy teacher direction lowers cosine and projection mechanically.

Separately, “nearest object” can be a distractor or wrong-stage object. The failure group then contains semantic selection errors and responses to objects that are not the active task object.

**Minimal PoC:** P-TANGENT-R below.

**Verdict:** Sound as an exploratory sensitivity probe, not as a confirmatory authorization for training. The 4× response-magnitude gap may be real, but the supplied numbers do not separate teacher response from teacher sampling noise. Do not train yet.

**Why not heuristic / incremental:** Simply increasing the tangent-loss weight would optimize the most noise-sensitive statistic. Using all frames would add cost while diluting the grasp-local hypothesis.

**Closest 2025–2026 work/baseline:** VLA-MOPD and FA-OPD match flow/action behavior, not observation-space physical tangents. The essential empirical baseline is endpoint BC on the identical paired counterfactual states.

## 2. Required corrected gate: P-TANGENT-R

**Observation:** The original signal is potentially valuable but underidentified.

**Research gap:** Estimate the expected-policy tangent with a noise-unbiased discrepancy and the actual task object.

**Hypothesis:** Even after removing sampling noise and object ambiguity, failed attempts have a larger student–teacher tangent discrepancy.

**Falsification:**

- Select 32 of the 47 tasks having both outcomes by a locked task-id hash.
- Per task, select one failed and one lifted event, matched as closely as possible in episode progress and hand–object distance: 64 events total.
- Perturb the BDDL-resolved active task object—not the nearest object—by ±0.5 cm and ±1 cm in x/y.
- Use eight teacher samples per world. Split them 4/4 into independent estimates \(A,B\); do the same for student samples, using common noise only within each ± pair.
- Use the cross-fitted statistic

\[
q=(\hat D_S^A-\hat D_T^A)^\top
  (\hat D_S^B-\hat D_T^B),
\]

whose expectation is the squared mean-response discrepancy without the additive sampling-variance term.
- Proceed only if, at both perturbation sizes:

  1. teacher split-half response inner product is positive with CI lower bound \(>0\) in both outcome groups;
  2. teacher directions across the two perturbation sizes have aggregate cosine \(>0.5\);
  3. paired task-level \(q_{\rm failed}-q_{\rm lifted}\) has CI lower bound \(>0\).

Otherwise P-TANGENT closes without training.

**Minimal PoC:** 64 events × 2 sizes × 4 worlds × 8 teacher samples = **4,096 teacher calls**, approximately 38% of g329’s query load.

**Why not heuristic / incremental:** This directly repairs both identified biases while preserving the original hypothesis and perturbation.

**Closest prior/baseline:** Same as P-TANGENT; the cross-fitted estimator is the necessary statistical control.

## 3. Conditional P-TANGENT training stage

Run this only if P-TANGENT-R passes.

**Observation:** Standard counterfactual BC already sees both sides of a perturbation; explicit tangent loss contains no new teacher information.

**Research gap:** Does explicitly weighting the antisymmetric paired response help beyond plain BC on the same counterfactual states?

**Hypothesis:** Tangent-weighted training reduces grasp retries and improves LIBERO-10 success beyond both frozen BCall and equal-call counterfactual BC.

**Falsification and design:**

**States**

- Fresh BCall-driven rollouts from the training split, with no overlap with the 105 evaluation cells.
- Forty failed and forty lifted task-object attempts, balanced across base tasks, at most one selected attempt per rollout.
- Two anchors per attempt:

  1. first frame of the final action chunk before the close;
  2. the open→close frame.

- Total: 160 anchors. Hold out 40 anchors from training for the tangent manipulation check.
- Do not tangent-label all frames. Replay ordinary BCall data in 50% of batches to preserve global behavior.

**Perturbations**

For every anchor, use nine worlds:

- unperturbed;
- active task object ±1 cm in x/y;
- end effector ±1 cm in x/y using collision-free IK.

Object perturbations test visual target tracking; reciprocal hand perturbations test relative hand–object feedback. Reject and replace anchors if either sign causes collision, contact, or workspace invalidity. Language, destination, and history remain fixed; only current rendered geometry and corresponding proprioception change.

**Teacher calls**

- Four π0.5 samples per world.
- \(160\times9\times4=\mathbf{5,760}\) calls total.
- The two training arms reuse exactly this dataset.

**Loss and equal-call baseline**

- **CF-BC:** ordinary replay plus standard endpoint/action-flow loss on all unperturbed and perturbed teacher chunks.
- **TANGENT:** exactly the same examples, minibatches, initialization, optimizer seed, replay ratio, and 10,000 update steps, plus

\[
L_{\rm tan}=\frac14\sum_{p}
\operatorname{Huber}\left(
\frac{[m_\theta(s_p^+)-m_\theta(s_p^-)]
-[m_T(s_p^+)-m_T(s_p^-)]}{\sigma_p}
\right),
\]

where \(p\) covers object-x/y and hand-x/y; \(m\) is the mean first-eight xyz action; the teacher mean uses four samples and the student mean uses two fixed common-noise flow starts. Normalize each response dimension by its training-set teacher RMS and fix \(\lambda=1\); no sweep.

This is the exact equal-teacher-call comparison. Endpoint BC already penalizes the pairwise response implicitly; the explicit term merely reweights antisymmetric error. Therefore a win supports response-error weighting, not access to new information.

**Pre-registered 105-cell rule**

Evaluate frozen BCall, CF-BC, and TANGENT on the same 105 g301 LIBERO-Plus LIBERO-10 cells with task-cluster bootstrap, 20k draws, seed 20261201.

Define retry burden per cell as

\[
R_i=\max(0,N_i-1),
\]

where \(N_i\) is the number of open→close transitions within 8 cm of the active task object before its first certified 2 cm lift or termination.

“Tangent-specific improvement” is supported only if all hold:

1. TANGENT − CF-BC success ≥ +5 points and CI lower bound \(>0\);
2. TANGENT − frozen BCall success ≥ +5 points and CI lower bound \(>0\);
3. total retry burden is at least 20% below CF-BC and the CI upper bound for \(R_T-R_C\) is \(<0\);
4. on the 40 held-out anchors, cross-fitted tangent discrepancy is lower for TANGENT than CF-BC with CI upper bound \(<0\).

Interpretation is locked:

- CF-BC and TANGENT both improve, but TANGENT does not beat CF-BC: benefit is counterfactual-state BC.
- TANGENT beats CF-BC without reducing held-out discrepancy/retries: black-box gain, tangent mechanism unshown.
- Neither beats frozen BCall: close the direction.

**Minimal PoC/cost:** 5,760 teacher calls, two fixed-seed head fits, and 210 new evaluation episodes. No seed or \(\lambda\) sweep. Estimated aggregate cost: **2.5–3 GPU-hours**.

**Why not heuristic / incremental:** All-frame augmentation, generic Jacobian penalties, or unequal teacher-call arms cannot distinguish response matching from simply adding perturbed BC data.

**Closest prior/baseline:** VLA-MOPD and FA-OPD; the closest empirical baseline is the project’s successful perturbed-teacher BC arms such as BCVP/BCApp.

## 4. One language-understanding test: P-XINST

**Observation:** Fixed-goal paraphrase accuracy rewards both semantic invariance and complete text insensitivity.

**Research gap:** Does changing the instruction causally change which object the Pi policy manipulates when layout is held fixed?

**Hypothesis:** A language-grounded policy follows the named object across slot permutations; a layout-anchored policy chooses the same slot/object despite the instruction.

**Falsification:**

- Use ten familiar scenes, each containing two familiar, graspable candidate objects \(A,B\) and one familiar destination.
- Construct two valid, matched instructions differing only in the object phrase: “put A in D” versus “put B in D.”
- For each scene, create two layouts by swapping A/B positions while leaving everything else fixed.
- Run BCall and dagger2 on the board: \(10\times2\) layouts × 2 instructions = 40 episodes per head, **80 board episodes total**. Precompute both sentence embeddings exactly as in current deployment.
- Primary readout is the first contact-certified object lifted ≥2 cm for three steps, not nearest object at a close.
- Report:

  - named-object hit rate \(H\), separately for each layout permutation;
  - correct instruction-switch rate \(C\): paired scenes in which the policy lifts A under the A instruction and B under the B instruction.

A policy demonstrates causal object-language grounding only if:

1. \(H\ge75\%\) and its task-bootstrap CI lower bound exceeds 50% in both layout permutations;
2. \(C\ge60\%\) and its CI lower bound exceeds the random-pair baseline of 25%.

Dagger2’s “instruction-ignoring” explanation is supported only if it retains high LIBERO-PRO lan success but fails this crossed test while BCall or π0.5 passes. If dagger2 passes, that explanation is refuted.

**Minimal PoC:** 80 board episodes; optional 40-cell π0.5 reference off-board.

**Why not heuristic / incremental:** Nonsense or contradictory prompts are out-of-distribution. This test uses two valid, familiar commands and scores a behavior that must differ between them.

**Closest 2025–2026 work/baseline:** LIBERO-PRO lan and P-ROLE-S; the explicit null baseline is a slot/layout policy, with \(H=50\%\) across swaps and \(C=0\) when deterministic.

| Item | Verdict | First experiment | Cost |
|---|---|---|---|
| P-DID-LONG / CDRF | Non-informative; withholding CDRF correct. Closes late-intervention distillation, not destination mechanisms globally | None; archive the line | 0 |
| Q-Pi38 language reversal | Clean sim reversal; paraphrase score is non-identifying. Dagger2 instruction ignoring remains unproven | P-XINST crossed instruction × layout test | 80 board episodes, ~2–3 Pi-hours |
| P-TANGENT diagnostic | Registered rule passed, but estimator is noise- and object-identity-confounded; do not train yet | P-TANGENT-R | 4,096 teacher calls, ≤~1.5 GPU-hours |
| Conditional tangent training | Run only if corrected gate passes | TANGENT vs. identical-state, equal-call CF-BC | 5,760 calls + two fits + 210 eval episodes; ≤~3 GPU-hours |