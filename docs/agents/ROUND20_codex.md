## Round 20 — Observation

**Uphold the P-CONF no-advance verdict. Accept dilution as a design criticism. Whether dilution caused the flat result remains open.** g349 tested how much a small factorial supplement could change BCall’s first lift. It provides a clear answer for that recipe.

| g349 head | Estimated crossed share of all training draws¹ | H original | H swapped | Correct switch C | Nominal-A placement |
|---|---:|---:|---:|---:|---:|
| Expert subset ρ = 1 | 0% | 53% | 33% | 5% | 100% |
| Expert subset ρ = 0.5 | 1.5% | 50% | 30% | 5% | 96% |
| Expert subset ρ = 0 | 3% | 54% | 30% | 5% | 100% |
| Deployed BCall, evaluated in sim | — | 54% | 30% | 5% | 100% |

¹Assumes 6% expert sampling weight and fully slot-consistent legacy data. Under those assumptions the slot rule is correct on **100%, 98.5%, and 97%** of training draws. The corresponding alignment score \(2P(\text{slot correct})-1\) is **1.00, 0.97, and 0.94**. It equals the factorial correlation under balanced binary marginals. The queue verifies expert **episode** counts. Exact full-mixture correlations would require legacy cell labels, marginals, and realized loss weights over sampled action chunks. “Around 0.95 in every arm” gets the weak treatment contrast right but overstates what was measured.

The paired \(C_0-C_1\) was **0 points [0, 0]**. All arms achieved five correctly directed switches per 100 task–reset–layout pairs. The bootstrap interval reflects the observed task contrasts on these ten tasks. First-lift agreement was 178/200 for ρ = 0 versus BCall and 177/200 versus ρ = 1, so some individual choices changed without improving directed switching. One correction to the queue wording matters: weak monotonicity held by equality, and nominal no-harm passed. The effect-size and absolute grounding gates failed. The real-board baseline remains g331, where deployed BCall switched correctly in **1/20** pairs.

## Research Gap

Does removing the trained-slot advantage from **every fine-tuning update** let the existing BCall Object head follow the object name across both layouts while retaining its pick-and-place skill? That is a testable claim about this checkpoint, expert and intervention. Even a positive result would establish directed instruction following on this panel. Generalization to new objects or arbitrary layouts would require a separate test.

De Haan, Jayaraman and Levine showed how imitation can fit demonstrations using cues that fail under intervention. Xing et al. (2025) showed how limited diversity within robot datasets can sustain shortcuts despite diversity in the pooled corpus. Zhang et al. (2026) make a distinction directly relevant here: a scene can cue its usual task, and an instruction can cue an object’s usual location even when visual attention tracks the moved object. Crossing names with layouts and scoring the first certified lift tests the behavioral consequence of both shortcuts. [de Haan et al., NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/947018640bf36a2bb609d3557a285329-Abstract.html) · [Xing et al., CoRL 2025](https://proceedings.mlr.press/v305/xing25a.html) · [Zhang et al., 2026 preprint](https://arxiv.org/abs/2611.32206)

## Hypothesis

Starting from identical BCall weights, expert-only fine-tuning at ρ = 0 will increase correctly directed switches by at least **15 percentage points** over expert-only ρ = 1, achieve the existing absolute grounding thresholds, and preserve nominal-A placement relative to frozen BCall.

## Falsification

Retain the P-XINST definitions. \(H\) is the fraction of episodes whose **first certified lift** is the named object. \(C\) credits a matched task–reset–layout pair only when instruction A first lifts A **and** instruction B first lifts B. A missing lift scores zero. Score nominal-A placement separately. In B-instruction episodes the environment’s original-A success flag cannot score named placement.

Use paired 95% task-cluster bootstrap intervals, 20,000 draws, seed 20261201, keeping arms, names, layouts and resets together. Apply these prospective rules in sim and on the board.

| Outcome | Exact rule and interpretation |
|---|---|
| Advance in sim / confirm on board | **All** of the following: \(C_0-C_1\ge15\) points with lower bound \(>0\); \(C_0\ge60\%\); \(H_0\ge75\%\) in **each** layout with each lower bound \(>50\%\); nominal-A placement for ρ = 0 minus frozen BCall has lower bound \(>-5\) points. |
| Material decorrelation prediction fails | With verified sampling, evidence that the heads fit their assigned expert actions, and nominal competence retained in both arms, the **upper** bound of \(C_0-C_1\) is \(<10\) points. This excludes a material switching benefit for this fine-tuning recipe. |
| Switching improves, motor retention fails | Report the first-lift gain and placement loss separately. Correct first lifts followed by failed placements localize an execution cost. No board promotion. |
| Other outcomes | Inconclusive. In particular, widespread missed lifts or failure to fit the assigned demonstrations makes a flat \(C\) weak evidence about identity learning. |

## Minimal PoC

Use the existing **400-episode** bank from the unstyled expert, with 10 tasks × 10 resets × four cells and **400/400 named first lifts**. That fidelity qualifies the selection labels. Score named placement separately, and retain expert episodes regardless of the environment’s original-goal success flag.

| Arm | Expert-only fine-tuning set | Purpose |
|---|---|---|
| Frozen BCall | Zero updates | Paired deployed-policy reference for nominal motor retention. |
| ρ = 1 | Per task, both slot-consistent episodes at each of 10 resets. **100/100/0/0** episodes in queue cell order. | Controls for expert motor style, optimization and continued training from BCall. |
| ρ = 0 | Per task, use the two slot-consistent episodes at five resets and the two crossed episodes at the other five. Counterbalance the reset assignment across tasks before fitting. **50/50/50/50** episodes. | Removes the slot advantage while matching the control’s **200 distinct episodes**, all 100 task–reset blocks, and both name and layout marginals. |

Fine-tune only the Object head. Freeze the encoder, text table and normalization. Match optimizer, learning-rate schedule, training seed, action-chunk budget and update count. Use the final checkpoint at a common budget fixed before fitting. Give every selected episode equal loss weight and balance cells at the **action-chunk sampler**, so differing trajectory lengths cannot reintroduce a dose difference. Verify the realized counts at the loss input before interpreting either head. Report expert-action fit by cell, including pre-grasp chunks.

Evaluate on five fresh, locked resets per task, outside training and the inspected g349 block: **200 factorial episodes per trained head**, plus frozen BCall on the 50 matched nominal-A episodes. Record first lift as A/B/other/none, trained-slot occupant, and named placement. This makes the distinction operational: reaching for the correct object and subsequently dropping it is different evidence from repeatedly lifting the old slot’s occupant.

## Theory

For the balanced factorial sampler, the trained-slot policy’s named-hit probability is \((1+\rho)/2\). The proposed intervention moves that probability from **1 to ½** during fine-tuning. In g349 the estimated change across the full recipe was only **1 to 0.97**. This arithmetic explains why g349 offered little leverage. It does **not** predict a flat learning curve: rare counterexamples can have large gradients. Likewise, exact ρ = 0 removes the slot’s predictive advantage during fine-tuning while leaving BCall’s learned prior in its initialization. Whether the available object and instruction features can overcome that prior is the empirical question.

## Board

**Keep g349 off the Pi. Give the next uncommitted board slot to the expert-only pair only after the sim gate passes.** Interleave ρ = 0 and ρ = 1 on the real **Pi 5 + Hailo-8L**, using native async E8, NFE4 and measured delay. Lock three fresh resets per task and randomize head order within matched cells. That gives **120 factorial episodes per trained head plus 30 paired frozen-BCall nominal references**, or **270 board episodes**. Record head, HEF and text-table hashes. Apply the same two-arm grounding and no-harm rule above. Report official LIBERO-PRO Object swap separately as transfer.