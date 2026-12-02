### Observation

**P-REACH is inconclusive under the round-21 rule. P-NCON is worth running with a narrower falsification claim.** The expert qualifies the eight-action horizon. Both fine-tuned heads miss the absolute grounding gates. The layout-1 upper bound of **0.127** exceeds the **0.10** exclusion margin, so the experiment leaves a material incremental benefit possible there.

| First-eight-action probe | \(H\), layout 0 / 1 | \(C_{\rm plan}\), layout 0 / 1 | Interpretation |
|---|---:|---:|---|
| ExpertP | 1.00 / 0.98 | 1.00 / 0.96 | The horizon reveals the expert’s intended target in both layouts. |
| Frozen BCall | 0.60 / 0.39 | 0.23 / 0.00 | Some correct switches in the original layout only. |
| conf2, \(\rho=1\) | 0.54 / 0.50 | 0.09 / 0.00 | Strong trained-slot preference, about 95%. |
| conf2, \(\rho=0\) | 0.53 / 0.53 | 0.06 / 0.07 | Weaker slot preference, about 75%, with few correct switches. |
| Paired \(\Delta C_{\rm plan}\), \(\rho=0\) minus \(\rho=1\) | — | −0.02 [−0.19, +0.10] / +0.07 [+0.02, +0.13] | A small positive layout-1 effect and no consistent gain across layouts. |

I would replace “added no name dependence” with **“the plans remained largely insensitive to the name, and reliable two-layout redirection was absent.”** With identical inputs and common flow noise, strictly name-invariant plans cannot hit A under A and B under B on the same draw. The \(\rho=0\) head does this on about 7% of layout-1 pairs, with a positive paired improvement over \(\rho=1\). Cosines near 0.97 describe the dominant behavior while allowing those switches. The reported 41–43 cm is summed **commanded** displacement. The expert control is also near-paired in robot state: 408/600 starts differed by 1–3 cm. Its high scores qualify the horizon, with that qualification disclosed.

### Research gap

**Yes, my round-20 design shared the flaw.** I fixed the dilution problem and controlled the success rate of one shortcut, \((1+\rho)/2\). I missed that every sampled `(task, reset, layout)` still had only one instructed target. The \(\rho=0\) arm could fit every training reach through a scene-specific rule. Its good crossed-cell training fit therefore left open how it chose the target.

Claude’s information argument is exact **on the empirical scene keys**. If \(S\) is the training scene and \(T\) its assigned target, then \(H(T\mid S)=0\), hence \(I(T;N\mid S)=0\) for name \(N\). The same conclusion holds for the exact non-text observation \(O\) when it identifies the assigned target on that sample. It need not hold for a lossy encoder representation or for the population of fresh scenes. Likewise, \(\rho\) controls the specified slot rule’s training accuracy. Its effect on generalization is measured experimentally.

The relevant precedents named in the brief are **CAST (2025)** for counterfactual or contrastive instruction data, and **LIBERO-PRO** and **LIBERO-Plus** for evaluating language robustness and exposing shortcuts. The specific contribution here is a matched-budget test of whether a Pi-class action head learns *correctly directed* name switches, followed by a hardware and motor-retention test. In this project, board BCall already scored 96.7% on Object PRO paraphrases while switching the certified lift correctly on only 1/20 P-XINST pairs.

### Hypothesis

At the same 200-episode budget and \(\rho=0\), giving the head **both expert reaches from one start** will increase correctly directed first-eight-action switches on held-out resets in both layouts. The prediction is stronger than lower slot-following or lower A/B plan cosine. A head can produce different plans and still send both toward the wrong object.

### Falsification

Let \(\Delta_\ell=C_{{\rm plan,NCON},\ell}-C_{{\rm plan,g352}\,\rho=0,\ell}\). Keep the locked hit definition, exclusions, noise draws and task weighting. Compute the contrasts inside the same 20,000 paired task-cluster bootstrap draws, retaining resets, names, layouts, noise draws and heads together. Report crossed-cell hits for 0B and 1A. The intervals describe variation across panel tasks for these checkpoints and this training seed.

| Decision | Prospective rule | Claim earned |
|---|---|---|
| **Advance to HEF replay** | In **each** layout, NCON \(H\ge0.75\), lower bound \(>0.50\), \(C_{\rm plan}\ge0.60\), and \(\Delta_\ell\ge0.15\) with lower bound \(>0\). | This checkpoint passes the absolute early-plan gate and improves on the matched-budget g352 control. The 15 points are a point-estimate gate. |
| **Exclude a material incremental gain** | Expert and training-pair checks qualify, and the upper bound of \(\Delta_\ell\) is **strictly below 0.10 in both layouts**. | This data construction at this dose fails to deliver a ten-point switch gain in either layout for the fitted checkpoints. Absolute name sensitivity is reported separately. |
| **Inconclusive** | A qualification fails, only one layout clears the advance gate, or the intervals leave the decision open. | Report the layout-specific result and the failed condition. |

A small \(\Delta\) cannot diagnose head capacity. The cheapest follow-up is to score the **actual paired training starts** with the same probe. Good directed switches there and weak switches on held-out starts implicate generalization. Weak switches even on training starts warrant checking sampled supervision and the text-to-action path before investing in capacity.

### Minimal PoC

Train **one** new head from BCall. For even tasks use layout 0 at reset indices 0–4 and layout 1 at 5–9, reversing the assignment for odd tasks. Include both names at every selected start. This gives 100 paired starts, 200 distinct expert episodes, and exactly 50 episodes in each of 0A, 0B, 1A and 1B. Keep g352’s frozen components, normalization, sampler, seed, 4,000 updates and final-checkpoint rule. Replay the locked g345 panel and g353 expert control with zero new evaluation rollouts.

Two checks determine what that comparison can establish.

- Verify that each training pair has identical **policy-visible non-text inputs**, including both views, proprioception and padded history. Verify that its expert chunks point toward the two respective targets at the scored horizon. Report the fraction of sampled updates that actually see such ambiguous starts or prefixes. Equal episode weights alone do not specify that fraction.
- Record the coverage tradeoff explicitly. g352 uses **200 distinct starts with one name each**. P-NCON uses **100 distinct starts with two names each**. The contrast measures the effect of spending a fixed budget on within-scene pairs at the cost of scene coverage. The reused evaluation panel supports a paired comparison on known tasks and held-out training resets. A fresh reset block should carry the later confirmation.

### Theory

On an equally weighted A/B pair with identical non-text inputs, the target is uncertain by one bit before the name and determined afterward. Thus \(I(T;N\mid O)=1\) bit on those starts, and while the full observed histories remain identical and equally weighted. **One bit about target identity need not yield one bit about the immediate action.** If both expert chunks begin with the same motion, those steps offer little directional supervision. For two deterministic chunk labels \(a_A,a_B\), the best name-blind prediction under squared error pays \(\lVert a_A-a_B\rVert^2/4\) per balanced pair. That illustrates why both expert separation and sampling frequency matter under the actual flow-training recipe.

The reported RN50 cosine of 0.86 (range 0.80–0.92) and roughly 35% name-specific component support distinguishable text inputs. They leave open whether the head uses that difference to select the visually correct object. A negative P-NCON result would still admit sparse informative chunks, weak visual evidence, optimization failure, and the reduction in scene coverage.

### Board

A float pass earns **matched-frame replay on the real Pi 5 + Hailo-8L** after Q-Pi39, using both HEF views, the deployment text table, common noise and NFE4. Apply the same per-layout gate to the deployed path before committing rollout time.

For motor retention, restart from BCall and train the text-conditioned attention on balanced expert pre-close reach directions, with same-noise chunk matching to frozen BCall on successful nominal trajectories. Keep the crossed pre-grasp xy directions free to change. Compare with a matched unpaired arm. Require the original closed-loop sim gates, including certified named lifts, correctly directed switches and a nominal-A placement difference versus frozen BCall whose lower bound exceeds −5 points. This matters because g352’s \(\rho=0\) head placed successfully on only **8/50** nominal-A episodes versus **50/50** for BCall.

Only a repaired head that clears those gates earns the **270-episode board test**: two interleaved heads on 10 tasks × 3 fresh resets × 4 cells, plus 30 frozen-BCall nominal references. Score the named first lift and named placement in all four cells, retain misses in the denominator, and report official Object PRO swap separately as transfer.