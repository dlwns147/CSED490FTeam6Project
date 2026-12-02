**Round 28 decision.** Uphold the E-0014 graveyard entry for the tested auxiliary loss. Give Claude’s crossed-bowl Spatial card the next training experiment. Put the late-redirection assay inside that card. The board evidence supports wrong-target selection as a contributor to the gap. Whether it explains most of the gap is the claim to test.

### Observation

In E-0014, turning the auxiliary loss on at \(\rho=0\) moved closed-loop switching \(C\) from 0.25 to 0.27. Both the increment \(D_0=+0.02\;[-0.03,+0.08]\) and the interaction \(+0.02\;[-0.03,+0.08]\) miss the registered rule. The upper bound is below the prespecified 0.10 material increment. The readout did respond to the name under decorrelation, although the nearly fixed slot coordinates allow a lookup explanation. “Inert” is justified for the **incremental behavioral benefit at this dose**. The loss changed what could be decoded.

The formal clean-kill clause required motor retention. Nominal-A was 0.80 with aux on and 0.82 with it off, against 1.00 for BCall. That clause therefore remains unmet. The practical graveyard decision still stands. Decorrelation reproduced the earlier +0.19 closed-loop gain on fresh resets, with +0.21 in the off arms and +0.23 in the on arms. Those are two contrasts within one factorial experiment. Absolute qualification still failed at \(C=0.27\) and \(H=0.65/0.42\).

On the actual deployment panel, the board finished **21 fewer episodes** than π0.5. The family breakdown matters for the proposed remedy.

| Fresh Spatial family, 30 cells each | BCall board successes | π0.5 successes | Teacher minus board | Documented wrong-object lifts among board failures |
|---|---:|---:|---:|---:|
| Background | 25 | 30 | +5 | 1/5 |
| Camera | 25 | 24 | −1 | Unreported |
| Language | 22 | 29 | +7 | 4/8 |
| Light | 29 | 30 | +1 | Unreported |
| Layout | 26 | 29 | +3 | Unreported |
| Robot init | 20 | 25 | +5 | 4/10 |
| Sensor noise | 25 | 26 | +1 | Unreported |
| **All 210** | **172 (81.9%)** | **193 (91.9%)** | **+21 (+10.0 points)** | **9 documented among 38 failures** |

### Research Gap

The nine documented wrong lifts could yield at most **4.29 board points** if all nine became placements and every existing success survived. Only five are known from the supplied intersections to be teacher-solved wrong lifts: four Language and one Background. In Robot init, the overlap between the four wrong lifts and six teacher-solved failures is unspecified. Also, a ramekin lift can reflect confusion between the landmark and the referent, while an alternate-bowl lift can reflect choosing the wrong instance. Keep those outcomes separate.

Before fitting, blind-score all 38 BCall failures for first-chunk direction, first lifted object and final placement. Mark an ambiguous first chunk as unresolved. Join the labels to the teacher outcome afterward. The 33 after-lift failures alone cannot supply an object identity or a decision time. The teacher also ran native E5 synchronously at zero delay, so the 10-point difference measures the deployed-system gap and leaves room for execution effects.

### Hypothesis

At a fixed decision-frame dose, training a Spatial head on both relational targets will increase the probability that **changing only the relation changes which bowl is first lifted**. Some of those corrected lifts will become placements on Q-Pi39, especially on relational Language variants. To count as explaining *most* of the observed gap, the mechanism must account for at least **11 net successes** across the 210 cells. Even perfect recovery of all eight Language failures would require gains elsewhere.

### Falsification

- **Selection.** On held-out crossed layouts, score a switch only when both prompts produce the correct respective first lift from the same start. Count a ramekin lift, another object or no lift as a miss. A higher ordinary language-family score alone leaves the layout shortcut viable.
- **Timing.** E-0014 prospectively found \(R_{\rm away}=0.00\)–0.02 and \(R_{\rm toward}=0.09\)–0.19 at step 16 in four fitted **Object** heads. \(R\) is a difference in first-lift probabilities. A near-zero difference can coexist with changed commands, delayed corrections or opposite changes across episodes. Frozen BCall had no prospective branch result in that table. **A standalone “ignores the name after the first chunk” card should not go first.** Branch Spatial states immediately before the first executable replan after chunk one and again at step 16. Hold observation, history, queued actions and noise fixed, swap only the relation, and measure both the next executable heading and eventual first lift. Verify that the expert can still redirect away on those states. A changed heading with an unchanged lift locates the failure downstream of reading the prompt.
- **Board ceiling.** Let \(m\) be the number of baseline failures caused by a wrong reset decision that this treatment could repair. Under a reset-only mechanism, the maximum board gain is \(100m/210\) points, equivalently \(18.1(m/38)\) points. Thus \(m\le10\) rules out majority closure by that mechanism. The nine observed wrong lifts neither establish \(m=9\) nor bound it from above. A measured gain above a well-audited reset ceiling calls for a later-selection or motor explanation.

### Minimal PoC + Theory + Board

**Training.** Clone each eligible reset with two visible black bowls and two unambiguous relations. Hold images, proprioception, history and destination identical. Change the referring expression and the scored target together. Generate a genuine successful trajectory for each instruction using π0.5 or a privileged expert. Verify first-lift identity and placement against simulator object IDs, and record teacher acceptance by relation and layout. Use the same demonstrator for both branches of each pair so its motor style cannot identify the counterfactual. Reverse which physical side satisfies each relation across layouts. Reserve unseen layouts and phrasings for evaluation.

Fit a crossed head and a matched \(\rho=1\) control from Spatial BCall. Match the target marginals, expert source, updates, training seeds and early-frame draws. Reuse E-0010’s mixture of 50% demos, 25% original DAgger and 25% expert draws, with half the expert mass on frames 0–7, giving **12.5% early expert draws overall**. Use pinned resets and `hist_fix` in both arms. Call this a motor-retention *test*: E-0010 lost 26 nominal-placement points despite that mixture. Keep the auxiliary loss off.

**Theory and prior work.** With one target per layout, a layout-only policy can fit the observed choices. Balanced same-start target pairs make that shortcut fail on one of the two instructions. For distinct expert chunks \(a_A,a_B\), the minimum mean squared error of a name-blind prediction on the pair is \(\lVert a_A-a_B\rVert^2/4\). This explains why the demonstrator’s first chunks must actually diverge and why their sampling weight matters. Exact same-start pairs identify the instruction effect cleanly in evaluation. Their necessity for *learning* would overstate E-0009, where decorrelated, unpaired starts learned nearly as well. Held-out side reversals and paraphrases test whether the policy learned the relation beyond a phrase-to-slot lookup.

Use **CAG-style inference mixing** as the zero-crossed-data comparator, with a qualified language-unconditioned policy and mixing strength selected on development cells. Record its additional inference time on the Pi. **PerturBot** supplies the training-time comparison for shortcut-breaking perturbations. LIBERO-Plus fresh families and PRO Language test transfer to rewordings. The same-start P-XINST analogue supplies the missing intervention in which the correct bowl actually changes. On the supplied PRO Language panel, BCall already scored 24/30 versus π0.5’s 30/30, making it a useful secondary endpoint.

**Proposed exact rule, to lock before fitting.**

1. **Sim qualification.** On fresh pinned crossed-bowl cells, require the crossed head to reach \(C\ge0.60\), exceed matched \(\rho=1\) by at least 0.15 with paired 95% lower bound above zero, and achieve named first-lift rate \(H\ge0.75\) in each layout with lower bounds above 0.50. Require the lower bound for nominal placement versus frozen BCall to exceed −5 points. Use paired base-task clusters. Report all seven fresh-panel family scores and CAG on the same cells. A selection pass with failed retention rejects this deployment recipe.
2. **Board line.** After the already queued hardware work, run one locked Spatial head on the **same 210 Q-Pi39 cells** as deployed BCall, 30 per family, init 0, seed 5000, one episode per variant. Use the Pi 5 + Hailo-8L deployment path, both camera views, deployed text table, E8 asynchronous, NFE4 and measured delay. Pair against g339 by fingerprint and cell key. Report candidate-only wins, BCall-only wins, first-lift identity, placements, latency and delay. Estimate equal-family \(\Delta\) with the Q-Pi39 family-stratified paired bootstrap, 20,000 resamples, seed 20261201, plus base-task-cluster sensitivity.
3. **Verdict.** A positive board result requires the paired 95% lower bound for \(\Delta\) above zero. **Observed majority closure** requires at least 11 net wins, or **183/210** successes. To attribute that closure to reset target selection, at least 11 net wins must remain after counting only audited wrong-reset-to-correct-lift-and-placement rescues and subtracting regressions. A lower bound above +5 points supports majority closure beyond the point estimate. An upper bound below +5 excludes that size of benefit for this recipe. An interval spanning +5 leaves majority closure unresolved. Q-Pi39 is a known panel used to motivate the card, so report the result as paired improvement on those cells.