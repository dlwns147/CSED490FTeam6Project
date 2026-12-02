## Observation

**E-0012 remains inconclusive by its registered rule.** FACT shows that a privileged heading can steer BCall’s descent and gripper to the named object on 1A. It gives a reason to question frozen BCall motor labels on crossed trajectories. Claude’s stronger claim about BCall’s internal target belief remains a hypothesis.

| Endpoint | FACT | SPEEDCTL | Frozen BCall | What the comparison establishes |
|---|---:|---:|---:|---|
| Unconditional 1A named first lift | 42/50 | 0/50 | 0/50 | FACT achieves a large crossed-cell lift gain. FACT − SPEEDCTL is +0.84 [0.62, 1.00]. |
| Unconditional 0B named first lift | 0.64 | 0.02 | 0.10 | The other crossed cell also benefits, with substantial room for error. |
| No certified first lift, all cells | 26/200 | 199/200 | 22/200 | The same planar composition works much better with BCall’s non-planar channels. SPEEDCTL had one certified lift. |
| Nominal-A placement | 1/50 | 0/50 | 50/50 | All 50 nominal FACT episodes lifted something. Forty-nine then failed placement. Retention fails by 98 points. |

The primary contrast holds the **planar control law** fixed and changes the source of height, rotation, and grip together. The resulting trajectories can diverge immediately. It establishes compatibility of one combination through pickup. It identifies neither a particular motor channel nor a latent belief. The reported post-grasp trace gives a direct explanation for the placement collapse: ExpertP continued pointing at the held object when transport required a heading toward the basket. That failure belongs in the registered verdict even though its cause is intelligible.

The five exploratory 1A episodes changed **both** the handoff and the speed cap. Closes at steps 102–261 versus BCall’s roughly 47 confound time spent reaching grasp range with time spent waiting to close *after arrival*. A slower approach, an unfamiliar wrist pose, or too little remaining transport time can all produce the observation. The cheapest audit of those traces is to align at first entry into a common grasp-ready pose and measure steps from entry to close, then from lift to timeout. Even a persistent delay after alignment would motivate a same-state intervention. It would not, by itself, identify a slot belief.

## Research gap

**Does changing the attended object change the executable action when the image, robot state, history, and noise are identical?** The closest prior result is g270. On the same 100 hard-swap cells, both the grounded head and its `gnd_oracle` arm failed all 100 episodes without a lift. That is adverse evidence for simply supplying a better map to the old head. The aggregate does not reveal whether the oracle changed the attended features, redirected the approach, or reached a pose from which either controller could grasp.

E-0010 supplies the other essential baseline. With corrected history and no proposed auxiliary loss, its decorrelated head already reached \(C_\text{plan}=0.85/0.81\) across layouts. Closed-loop switching reached only 0.21 and nominal placement fell to 0.74. **Another reset-plan pass alone would add little.** The unresolved outcomes are redirection away from the slot at a later executable replan, conversion to a named lift, and retention of placement.

## Hypothesis

On sufficiently weighted pre-close frames where name and slot disagree, supervision of the named object’s visible cells may teach the action head to use target-relative geometry throughout the approach. That predicts an instruction-dependent reach and a timely close when the hand arrives at the newly named object. It does **not** require every motor channel to change when the name changes. At a symmetric reset, the correct height or gripper command may be identical for both targets.

Cross-entropy supervises an attention distribution. Calling that distribution the head’s internal target variable \(z\) assumes the very causal role at issue. Spatial-softmax keypoints, proprioception, and history can still drive action through other paths. Conversely, gradients from the auxiliary loss can change the motor profile. If the aim is to preserve BCall’s motor prior, hold the action-training recipe fixed across the grounding ablation. Applying full expert action loss at high dose reintroduces the approach-speed change seen in E-0010.

## Falsification

**The cheapest causal test is zero-fit, same-state attention substitution.** On the first eligible executable pre-close replan after frame 7, replay the existing head twice with its original prompt, both camera features, history, queued-action state, and noise fixed. Substitute matched, normalized maps for object A and object B at the attention weights actually consumed by the head. Verify that the objects occupy distinguishable cells, the attended feature changes, and reinserting the native map reproduces the native plan. Include grasp-ready states where one candidate lies under the gripper and the other lies outside grasp range. Those states give descent and closure a directional prediction.

| Test | Prospective decision rule |
|---|---|
| Does the existing attention path steer the reach? | Score the same paired two-target hit used by P-REACH on the substituted maps. As a **proposed diagnostic threshold**, require \(C_\text{plan}\ge0.60\) in each layout, including correct away-from-slot reaches. If verified substitution moves the attended feature but leaves the plan effectively unchanged, deprioritize oracle steering of this frozen head. A failed substitution check makes the assay inconclusive. |
| Does the path also affect grasp timing? | On grasp-ready pairs, preregister the signed contrast in close-command probability for the map selecting the object under the hand versus the distant object. Require a positive task-cluster lower bound in each layout. A reach response alone supports planar steering. A close response supports local dependence of that command on this path. |
| Does a learned head redirect in closed loop? | Fork swap and no-swap runs from the identical pre-close state and action queue. Score unconditional first lift of the post-swap object. Report 0B and 1A switches **toward** the slot separately from 0A and 1B switches **away**. For the new away-redirection claim, require a positive lower bound for the away effect and its gain over the matched control. Report the toward-minus-away interaction and both layouts. |

A flat frozen-head substitution leaves open whether *training* can teach the head to use the path. Likewise, a prompt-swap response alone cannot establish attention mediation because the prompt reaches other parts of the head.

## Minimal PoC + Theory + Board

**Fit the smallest comparison that can attribute a gain to grounding.** Use history-fixed, early-weighted \(\rho=0\) heads with grounding **on and off**, plus a matched grounded \(\rho=1\) control. Reuse E-0010’s checkpoints for an off arm only if the action losses, data, sampler, initialization, updates, and seed match. The on/off contrast at \(\rho=0\) measures the auxiliary loss’s increment. Grounded \(\rho=0\) versus grounded \(\rho=1\) measures the benefit of crossing under supervision. A full interaction claim also needs the ungrounded \(\rho=1\) arm.

Use per-camera targets on visible, separable cells through the pre-close replans, including frames after step 7. Report the eligible fraction and actual loss weight there. End object-map supervision at the phase boundary so the policy can attend to the basket during transport. Check that action labels on the crossed examples actually serve the named task and that B-cell scoring follows the named object. The environment’s nominal success flag and an “after lift” failure count cannot recover named first-lift identity.

**Theory.** At \(\rho=1\), slot attention can satisfy both the action and map losses. Crossed examples make that particular rule wrong. Identification depends on crossed support at the relevant decision states, visible target separation, and an action consequence for choosing the wrong target. Exact \(\rho=0\) is a clean experimental choice. E-0009 supports a decorrelation effect on reset plans under this recipe. It leaves open which pathway governs later closure.

The training-only masks follow Vapnik and Vashist’s *Learning Using Privileged Information*. Chen et al.’s *Learning by Cheating* is the related privileged-teacher precedent. Pani et al. directly regularize VLA attention with a training-time gaze target. Jiang et al.’s *VIMA* supplies the complementary object-centric precedent through object tokens and prompt conditioning. These works motivate the design. The causal substitution and behavioral gates establish what SpPolicy actually uses. [LUPI](https://doi.org/10.1016/j.neunet.2009.06.042) · [Learning by Cheating](https://arxiv.org/abs/1912.12294) · [Gaze-Regularized VLAs](https://arxiv.org/abs/2603.23202) · [VIMA](https://arxiv.org/abs/2210.03094)

**Board decision.** Preserve the queued post-Q-Pi40 slot for E-0010’s matched-frame HEF reset replay. For the new head, apply the existing gates on held-out, pinned cells with paired task-cluster intervals. Float P-REACH requires \(H\ge0.75\) with lower bound \(>0.50\), \(C_\text{plan}\ge0.60\), and a \(\rho=0\) gain over \(\rho=1\) of at least 0.15 with lower bound \(>0\), in **each** layout. Round 20 requires closed-loop \(C\ge0.60\), gain in \(C\ge0.15\) with lower bound \(>0\), the same per-layout \(H\) criterion, and a nominal-A placement difference versus frozen BCall with lower bound \(>-0.05\). Widespread missed lifts leave the switching mechanism inconclusive. Claim an auxiliary-grounding benefit only if the matched \(\rho=0\) on/off comparison also supports it.

A candidate clearing both gates earns matched-frame Pi 5 + Hailo-8L replay with both HEF views, deployment text, common noise, and NFE4. A replay pass earns the 270-episode board test. The deployed candidate uses its learned attention from ordinary observations. Privileged maps enter only training and the explicitly labeled causal diagnostic.