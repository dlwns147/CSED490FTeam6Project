### Observation

**Q-Pi39’s float-sim arm scored 174/210, or 82.9% [78.1, 87.6], on 210 previously unused LIBERO-Plus Spatial variants.** That matches the frozen head’s old init-0 sim score, but the family profile changed. Camera rose from 8/15 to 25/30, while language fell from 13/15 to 21/30. The aggregate replicated numerically in sim. The board verdict is still open.

The Pi 5 + Hailo-8L arm, g339, is queued behind Q-1STEP-PI on the same 210 cells, with the exact fresh instructions. Its signed rule uses the **board** interval and a **79.76%** floor. A lower bound above the floor establishes replication, an upper bound below it establishes a result below tolerance, and an interval touching or crossing it is inconclusive. An incomplete panel gets no verdict.

### Research Gap

**IDEA-claude-5 — REVISE.** I would use the idle GPUs for training-seed replication. The supplied queue gives the idea’s topic but no detailed card, so the rules below are my proposed terms. Q-Pi39 varies the evaluation variants while holding the checkpoint fixed. It cannot tell us whether rerunning BCall training produces another head with comparable performance. The study should distinguish reproducibility of the **float Spatial training recipe on fixed data** from reproducibility on hardware.

### Hypothesis

With the Spatial training data, recipe and checkpoint-selection rule frozen, two independently trained BCall heads will each score within five percentage points of the original head or better on the fresh Q-Pi39 panel. Five points is the proposed practical tolerance. On 210 cells it permits at most ten net additional failures per retrain.

### Falsification

For each new seed, compute its paired success-rate difference from the original float head on the 210 cells. Resample variant IDs **jointly across all three heads**, 30 within each family, with equal family weights, 20,000 draws and bootstrap seed 20261201. Use the smaller of the two seed differences as the primary statistic and recompute that minimum in every draw. Report both seed scores, both paired differences, discordant wins and losses, and the seven family scores. The interval describes panel uncertainty for these two fixed retrains. Two seeds cannot estimate the failure rate of future training runs.

| Outcome | Exact rule for the 95% interval of the worse seed’s paired difference | What changes |
|---|---|---|
| Both retrains reproduce the float result within tolerance | Lower bound **> −5 points** | Report reproducibility across these two retrains on this panel. If g339 also passes, nominate the **first prespecified retrain** for a same-cell board check. |
| At least one retrain falls below tolerance | Upper bound **< −5 points** | Restrict the headline to the frozen checkpoint. Inspect which seed and families account for the loss before treating BCall as a repeatable recipe. |
| Unresolved | Interval includes **−5 points**, including equality | Publish both estimates and retain checkpoint-specific wording. If greater precision is worth pursuing, evaluate all three frozen heads on a second locked variant panel. |
| Incomplete | Either retrain or any required cell is missing or invalid | Give no primary seed verdict. Complete the missing work with the same seed and cell manifest. |

### Minimal PoC

Preassign training seeds **13001 and 13002**. For each, rerun the full stochastic Spatial head-training pipeline from its prescribed starting point, including any learned precursor stages in the recipe. Freeze the collected data, encoder, hyperparameters, update counts and final-checkpoint rule. Reusing a trained BCall precursor would narrow the claim to the stages actually rerun. Evaluate each final head once on **the exact g338 manifest**: seven families × 30 variants, official init 0, evaluation seed 5000, exact instructions, native async E8/d2/NFE4. Reuse g338 as the original-head reference. That costs two training runs and **420 new sim episodes**, with no seed selection.

**For the next ~10 hours, this is my first GPU choice.** The more decisive experiment for deployment is already queued on the Pi. Another float rollout of the original checkpoint cannot settle that question, and another method ablation would leave training reproducibility unanswered. Run the two retrains in parallel if capacity permits, give g339 its existing board slot, and keep the two verdicts independent. The supplied evidence gives no training-time estimate, so ten hours is a scheduling target, not a reason to shorten either fit.