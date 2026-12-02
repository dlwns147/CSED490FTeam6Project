## Observation — round-24 audit

| Card | Evidence | Verdict |
|---|---|---|
| P-MIX gate 1, float plan | UNP \(C_{\rm plan}\) was 0.34 / 0.10 by layout. Its gain over \(\rho=1\) was +0.26 [0.10, 0.43] / +0.10 [0.005, 0.21]. | **Fail.** Both layouts miss the absolute \(H\) and \(C_{\rm plan}\) gates. Layout 1 also misses the 0.15 gain margin. The stronger expert-only early-weighted result is consistent with dose sensitivity. The comparison also changes the training mixture and motor targets, and layout 1 is essentially flat from plain expert-only to P-MIX (0.11 to 0.10). A monotone dose law remains unproven. |
| P-MIX gate 2, closed loop | UNP, \(\rho=1\), and BCall each placed nominal A on 50/50 resets. UNP \(C=0.07\), with \(C_{\rm UNP}-C_{\rho1}=+0.02\) [0, 0.05]. On crossed 1A, UNP first lifted A on **0/50** and B on **36/50**. | **Nominal motor retention passes. Material switch benefit excluded at this recipe and dose.** The upper bound is below 0.10. Nominal competence coexists with a substantial wrong-object problem. |
| Q-Pi39, board | BCall succeeded on 172/210 fresh Spatial variants, 81.9% [76.7, 86.7]. Board minus float sim was −1.0 points [−5.7, +3.8], with 13 board-only and 15 sim-only successes. | **Inconclusive against the 79.76% floor.** The paired result bounds the deployment gap on this panel. A formal equivalence claim would require a prespecified tolerance. |
| P-USE, board | Decoder qualification lower bounds were 0.57 and 0.61 against a required 0.75 in each layout. Only 24 frames had matched replay controls. | **Non-informative.** The near-zero replay scores cannot adjudicate the head’s use of identity. Close the assay. |

## Research gap

UNP moved toward the named object on 32% of crossed episodes in steps 0–8, versus 10% for \(\rho=1\) and 14% for BCall. Its later shares were 22%, 19%, and 24%, still above both controls in every window. That establishes an early advantage that weakens. **The marginal shares do not identify which episodes turned back toward the slot.** A named start can end in a correct early close, a stall, lateral motion, or a slotward turn. Each changes the later denominator or numerator differently. The claim that the relevant states were absent from training also needs a coverage check.

## Hypothesis

P-DSEL tests whether **corrective labels at learner-visited pre-close states** improve named first lifts and directed switches beyond the same dose of named-object demonstrations. A competing explanation is simpler. BCall’s pre-close supervision may reinforce the slot during the same phase in which the expert stream teaches selection.

**I would run the phase-partitioned refit first in sim**, alongside a small ExpertP recovery check. It uses the existing bank and directly tests that competing explanation. Give the decorrelated expert the pre-close loss and BCall’s pool the post-close loss. Mask chunks that straddle first close by action timestep. Compare with a phase-matched \(\rho=1\) refit, match total updates and sampled pre/post action counts, and report the effective expert dose. A pass would establish a simpler recipe. A failure would leave a clear reason to collect learner-state corrections. Neither sim experiment needs the Pi.

## Falsification

Keep the round-20 closed-loop rule on **fresh pinned resets**, with the four cells and all arms paired within task and reset. Advance only if the directed-switch gain over the matched slot-label arm is at least 0.15 with lower bound above zero, absolute \(C\geq0.60\), \(H\geq0.75\) in each layout with both lower bounds above 0.50, and the nominal-A placement difference from frozen BCall has lower bound above −0.05. Score object identity at first lift and named placement directly. The ordinary success flag alone cannot score both instructions. Preserve the existing plan and HEF gates for board promotion.

For the **learner-state claim**, also require the paired \(C\) gain over a dose-matched **expert-state, named-label** refit to have lower bound above zero. If that contrast’s upper bound is below 0.10 with qualified labels and competent fits, exclude a material learner-state increment at this dose. An interval spanning zero and 0.10 leaves the question open.

Replace “every later window must stay above window 0” with a paired mechanism test. From the **same held-out, slotward-committed snapshots**, switch only the name, use common policy noise, and measure directed redirection at the next executable replan. In free rollouts, tabulate both named-start → slot-first-lift and slotward-start → named-first-lift, retaining other lift and no lift as outcomes. Report counts by crossed cell and task-cluster intervals. This distinguishes losing a correct start from recovering a wrong one. A policy with a poor first window could satisfy the proposed monotonicity rule trivially.

## Minimal PoC + theory

Roll out frozen UNP once on all four training cells at pinned inits 20–29. At each pre-close decision, save the learner observation and history, simulator and controller state, pending actions, and RNG state. Clone at the point where the new chunk can actually take effect. Branch ExpertP for 16 steps, restore, and let UNP continue. On a stratified pilot, verify exact restore and that ExpertP can redirect its **first executable eight actions** and recover a named lift from partially committed states in both layouts. Reset-start expert qualification does not establish mid-reach recovery.

| Refit | State source | Expert target | What the comparison identifies |
|---|---|---|---|
| P-DSEL | Frozen UNP decisions | Named object | Candidate recovery policy |
| Slot-label control | **Identical saved decisions and histories** | Slot occupant | Effect of target assignment at fixed state coverage. This is a slot-label control, not the original \(\rho=1\) sampling design. |
| Coverage control | Expert trajectories on the same tasks, resets, layouts, and names | Named object | Increment from learner-visited states beyond extra correct supervision |

Use the same starting checkpoint, optimizer, seeds, update budget, and 50/25/25 demo/original DAgger/expert mixture. Match **sampled decision chunks and their loss weight** by cell and replan window. Equal episode counts allow long failed approaches to dominate. Explicitly allocate a fixed fraction of the expert stream to later decisions in all three arms and report both reset and later-replan dose. Applying the original first-eight-frame weighting afresh to every cloned chunk would silently change the treatment.

Ross et al.’s DAgger argument motivates querying the expert where the learner acts. The familiar linear-in-horizon excess-cost result requires low error on the induced state distribution and bounded cost of a recoverable mistake. One frozen-collector iteration with a privileged 16-step expert does not inherit that guarantee. Wen et al.’s copycat explanation predicts that arm history can reveal the previous choice and suppress attention to the name. The same-state name flip tests that prediction directly.

## Board — run the matched hard-benchmark baseline now

**Run deployment-timed, BC-adapted TurboVLA on the exact 210 Q-Pi39 LIBERO-Plus Spatial cells.** The board already supplied the student side of this comparison. The missing measurement is how a properly adapted competitor performs on the same fresh variants at its measured deployment cadence. On the earlier 105-cell panel, adapted Turbo scored **86/105** at deployment timing (g304), versus **91/105** at zero delay (g302) and **91/105** for board BCall (g300). Five successes changed the apparent ranking. Those earlier margins cannot settle the fresh panel.

| Board card item | Locked specification |
|---|---|
| Cells and arms | All seven g339 families, 30 variants each, exact task/reset/episode keys, init 0, seed 5000. Reuse the 210 g339 BCall outcomes. Run the g304 adapted Turbo checkpoint and deployment path, E12 synchronous with measured delay. Record actual model location, latency, and delay. The remote runner flag alone does not establish local inference. |
| Reference | Score remote \(\pi0.5\) on the same keys at its native E5, zero-delay setting as a teacher reference. Keep this distinct from the deployment-timed comparison. |
| Primary statistic | Equal-family success difference, **board BCall minus deployment-timed adapted Turbo**, with a paired 95% interval from cell outcomes, stratified by family and clustered by shared base task where applicable. Report discordances, family scores, failures before/after lift, and elapsed time per episode. |
| Decision | **Proposed margin, fixed before running:** call BCall competitive on success if the lower bound exceeds −5 points, and superior if it exceeds zero. If the upper bound is below −5, conclude a material deployment deficit. Otherwise the comparison is inconclusive. Keep the separate Q-Pi39 floor verdict intact. |

This card spends one new deployment arm to turn an existing hard-benchmark board score into a head-to-head result. It can proceed immediately while the selection experiments stay in sim.