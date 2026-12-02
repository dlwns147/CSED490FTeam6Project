## Observation

**Round 23 verdict. The two-factor reading is justified for directed reaches at reset in the tested recipes. Run Claude’s P-MIX first.** P-DOSE establishes the contribution of decorrelation at a fixed early-frame dose more cleanly than P-NCON establishes the contribution of decision frames themselves. Neither experiment establishes later replanning or motor retention.

| Audit item | Evidence from the supplied ledger | Verdict |
|---|---|---|
| Reset-index drift | Same-step auto-reset advanced the old multi-episode reset cursor after a termination. Pinning episode \(k\) to `init0 + k` gave exact first-frame feature and state agreement on all four verification resets. The new g354 bank then passed all 100 NCON start-pair checks. | Accept the fix for the new comparison. Earlier multi-episode fingerprints identify nominal cells. After divergent termination histories, per-reset discordances and reset-block freshness require actual-state verification. Task-level differences of means remain interpretable over the resets each arm visited. Single-episode jobs are unaffected. |
| P-NCON primary, plain dose | Paired \(C_{\rm plan}\) gain from NCON over UNP was +0.003 [−0.023, +0.032] in L0 and +0.018 [−0.012, +0.047] in L1. Both upper bounds clear the prespecified exclusion criterion of <0.10. | **Material incremental gain excluded** for the 4,000-update, seed-0 recipe. This compares 100 two-name starts with 200 one-name starts at equal episode count. It estimates the practical pairing-for-coverage trade. |
| P-NCON declared secondary | With early weighting, UNP reached \(C_{\rm plan}=0.52/0.44\) and NCON reached 0.56/0.49. The NCON-minus-UNP upper bounds were 0.105 in both layouts. | Both arms acquired directed switches. The incremental pairing result is **inconclusive** at this dose. Neither arm cleared the absolute 0.60 switch gate. |
| P-DOSE, matched early weighting | UNP-minus-\(\rho=1\) was +0.43 to +0.48 in L0 and +0.41 to +0.44 in L1. All six lower bounds were positive. UNP cleared 0.30 in every seed and layout. The \(\rho=1\) heads scored 0.05–0.06/0.00 with A/B plan cosine 0.99–1.00. | **Decorrelation necessary given this dose, dose alone insufficient, UNP effect seed-robust**, by all three registered rules. The three training seeds share one locked evaluation panel. |

## Research gap

**The dose confound concerns which expert actions receive the loss.** The g354/g355 heads already trained on expert-only data. Early weighting increased the share of *approach-style* expert commands and reduced the share of grasp, transport and placement commands. It also concentrated the loss on the phase tested by P-REACH. Both early-weighted arms in P-DOSE received that treatment, so it cannot by itself explain why only the decorrelated arm redirected on crossed cells. It does qualify the plain-versus-early interpretation.

There are two different dose denominators. In P-MIX, the expert stream is 25% of the batch and half its draws come from frames 0–7. Thus **12.5% of all draws are early expert frames**. With uniform sampling inside that window, about **1.56% of all draws are expert frame 0**. The NCON audit found a median identical-observation prefix of one frame. Calling the entire 12.5% strictly ambiguous would overstate the evidence.

P-REACH answers a real deployment question: on a held-out start, does changing only the name send the first chunk toward the other object? Its phase match to training is appropriate for that question. A successful initial choice can carry a rollout through placement even if the policy never consults the name again. Later redirection therefore needs its own test.

## Hypothesis

At \(\rho=1\), the habitual slot predicts the correct target on every expert training start. At \(\rho=0\), it fails on half the balanced cells. Giving early reaches more weight makes those slot errors costly while the arm pose still provides little evidence about the intended target. UNP shows that exact within-scene duplicates are unnecessary for this behavior to generalize across the tested resets.

The stronger claim that **exactly** \(\rho=0\) and a particular decision-frame fraction are necessary remains open. The registered three-seed comparison tested the two correlation endpoints at high dose. The pinned plain-dose comparison supplies seed-0 evidence. A replicated correlation-by-dose interaction, with expert share fixed, would support a stronger causal claim.

## Falsification

- **Test later replanning without retraining.** From fresh pinned resets, save the first geometry-eligible pre-close replan *after* frame 7 under a common rollout prefix. Replay each saved state under A and B with identical history and noise. Score directed two-name switches by layout, including the cases where the new name requires turning away from the ongoing reach. Report eligible starts over attempted starts. A reset gain followed by slot- or motion-following on these frames localizes the benefit to initial selection.
- **Distinguish redirection from faster motion.** Alongside the registered hits and switches, report first-eight commanded xy displacement and angular preference for the named object over the alternative on the same frames. The observed 43 versus 18 cm is a **commanded chunk displacement**, about 2.4× BCall’s. Increased displacement with unchanged angular preference would support a reach-amplitude explanation. Correctly reversing angular preference under a name change is stronger evidence of selection.
- **Test the dose mechanism separately if needed.** Cross plain and early weighting with both \(\rho\) values on the pinned bank, matching training seeds, expert-stream mass and updates. Estimate the interaction directly. For timing specificity, use an equal-count later pre-close window matched on expert displacement where the data allow. P-MIX can answer the deployment question before this mechanism study.

## Minimal PoC

**Choose P-MIX as the first motor-retention test.** It keeps BCall’s original labels, loss and replay sources for 75% of each batch and asks whether a fixed expert allocation can carry the selection effect into closed-loop behavior. The direction-only alternative addresses the speed mismatch more directly, but introduces a new objective and a retention weight. A negative result there could arise because the anchor suppressed redirection. P-MIX gives a simpler first decision, provided nominal placement has veto power.

| Arm | Fixed recipe | Role |
|---|---|---|
| Frozen BCall | Zero updates. Evaluate on the same fresh pinned resets. | Reference for absolute nominal-A placement retention. |
| P-MIX, \(\rho=1\) | Start from BCall. Each batch is 50% original LIBERO demos, 25% original teacher-labeled DAgger pool and 25% reset-pinned expert data from the consistent cells. | Controls for continued training, expert motor style and early-frame dose. |
| P-MIX, UNP \(\rho=0\) | Same recipe, with the UNP factorial allocation across consistent and crossed cells. | Candidate. The between-trained-arm contrast estimates the effect of decorrelating the expert stream. |

Set \(P=0.5\) **of the DAgger half**. Apply `early_w 8,0.5` only inside the expert stream. Use the same BCall initialization, frozen encoder/text/normalization, sampler budget, optimizer settings and matched training seed across the two fits. Score the final checkpoint at **8,000 updates**. The minimal card requires two fits and one frozen reference. If run at one training seed, its motor-retention verdict is specific to that seed.

**Advance rule**

1. **Float P-REACH.** Reuse the locked panel, geometry exclusions, first eight actions, four common noise draws, expert qualification and 20,000 paired task-cluster bootstrap replicates with seed 20261201. In **each** layout require candidate \(H\ge0.75\) with lower bound \(>0.50\), candidate \(C_{\rm plan}\ge0.60\), and \(C_{\rm plan}(\mathrm{UNP})-C_{\rm plan}(\rho=1)\ge0.15\) with lower bound \(>0\). Report crossed-cell hits 0B and 1A separately.
2. **Closed-loop simulation.** Run the P-XINST protocol on fresh, explicitly pinned resets shared across arms, with both names in both layouts. Apply the full round-20 rule, scoring the instructed object for each cell. Its nominal-A retention clause is strict: the lower bound for candidate minus frozen BCall placement success on 0A must be **greater than −5 percentage points**. The remaining round-20 numerical cutoffs are absent from the supplied excerpt, so the card incorporates the registered rule by reference. A probe pass alone cannot release the board episodes.
3. **Fallback if selection passes and retention fails.** Run matched \(\rho=0\) and \(\rho=1\) direction-only arms. On eligible expert pre-close chunks, minimize one minus the cosine between predicted and expert net first-eight xy reach, using the valid pre-close prefix and excluding zero expert displacement. On BCall’s successful nominal trajectories, match the full chunk from frozen BCall at the identical observation, instruction and noise draw. Keep the anchor on those nominal samples so it does not explicitly penalize the desired turn on crossed expert samples. Fix one loss weighting for both arms before scoring and reuse both gates. This targets the observed motor-style risk while retaining supervision for close, transport and release.

## Theory and prior work

For two equally likely expert reaches \(a_A,a_B\) from an identical start, the best name-blind squared-error predictor pays \(\lVert a_A-a_B\rVert^2/4\) on that pair. Its contribution to training depends on how often such decisions are sampled. The same expression also explains the motor concern: full-chunk imitation weights large displacement errors heavily. A fast expert can teach the student both *where* to reach and *how far* to move in one update.

Group DRO emphasizes loss in poorly served labeled groups, and JTT upweights examples an initial model misclassifies. P-DOSE uses known layout-by-name cells to control shortcut availability directly. Wen et al.’s copycat work explains why previous motion can become predictive during imitation, and their keyframe work supplies precedent for emphasizing moments when that predictor fails. CAST is the closest VLA precedent for changing language–action supervision with counterfactual labels and synthetic trajectories. The contribution here is the controlled comparison of slot correlation, frame weighting, directed switches and eventual deployment behavior. [Sagawa et al., Group DRO](https://arxiv.org/abs/1911.08731) · [Liu et al., JTT](https://arxiv.org/abs/2107.09044) · [Wen et al., copycat agents](https://arxiv.org/abs/2010.14876) · [Wen et al., keyframe-focused imitation](https://proceedings.mlr.press/v139/wen21d.html) · [Glossop et al., CAST](https://arxiv.org/abs/2508.13446)

## Board

**First board action after a float pass: matched-frame HEF replay on the Pi 5 + Hailo-8L.** Replay both trained arms on the identical probe frames with both deployed visual views, the deployment text table, common noise and NFE4. Apply the same per-layout P-REACH gate and inspect float-to-HEF changes in crossed-cell direction and commanded displacement. **Release the 270-episode board test only after both the HEF replay and the full closed-loop simulation rule pass**, including nominal-A no-harm against frozen BCall.