The proof is **valid**: I re-derived every number by hand and none failed. Its forecast is **not ready**, and its `design: none` rests on a blocker that doesn't hold. Replanning is still the right decision.

**First feasibility error (it changes the forecast and design verdicts).** The author says the deciding input needs "independently sampled tasks under a newly specified task frame" and that no independent panel exists. That doesn't follow:
- The raw model and the noise-corrected rival disagree about one thing: how much the true task means of *these ten tasks* vary.
- The pilot's within-stratum replicate statistic W measures exactly that. It is already in `dev_analysis.json` (`by_task_family`) and costs zero episodes. Fresh development pairs on the same ten tasks would also measure it.
- LIBERO-10 has exactly ten tasks, so "new tasks" can't be drawn inside this suite anyway.

**Step 1 implies a design the author doesn't take.** The identity in Step 1 is correct: the printed bootstrap variance is [Σ(y_t−ȳ)²/10 + mean of the within-task resampling variance]/10. Its expected value is about [0.9·Var_T + 1.9·d]/10, where d is the within-task noise in a task mean. The true variance is [Var_T + d]/10. So the registered two-stage bootstrap counts within-task noise about twice. This is the textbook result for two-stage bootstraps (Davison & Hinkley 1997, §3.8).
- At the sealed quotas under the rival (Var_T ≈ .0078, d ≈ .0131), the printed SE is about 5.6 pp against a true 4.6 pp.
- That gap decides whether the rival's finite panel passes the 13 pp gate. The standard fix is to resample tasks only (one-stage cluster bootstrap).
- So the honest design label is "reduces to the one-stage cluster bootstrap", not "none" with a missing-evidence blocker.

**The statement is weaker than it needs to be.** "Underdetermined" rests on W being somewhere in [9, 63]. That reflects what is missing from the packet, not statistical uncertainty. One extra line makes the replan robust to whatever W turns out to be:
- Under the Gaussian assumption (A3), the 95% upper bound on the variance of the observed task means is 9 × .02727 / 3.325 = .0738.
- Subtract the largest possible within-task noise (.0321) and the latent task variance can still be .0417.
- That gives a limiting SE of at least 6.5 pp and a separation of at least 18 pp, above 13.
- So "robustly below 13" can't be established from ten tasks for any W.

**What I checked (all correct):**
- Task vectors a_P, a_N; the polynomials; the sums s = −3 and −2.
- The quantile formula K_p and the (5/7) and (5/2) scale factors.
- s_P² = .02727, s_N² = .03889; corrected clean variance .00139; pooled proxy .27308 → .00776.
- W bounds 9 and 63; truncated range 0 to .02268.
- SEs 4.95/5.92 and leave-one-out 4.17, 3.85, 6.55, 3.93 pp; separations 13.9/14.7; rival 7.8/2.9 and 12.8/10.07 pp; about 20 and 11 units per task.
- Rule numbers: SEs 3.67/3.60/3.64 and gate rates 1.5%, 12.5%, 0.07%; clean point gates 92% and 55%; task-8 veto 98.93%; (6/7)^7 > .025.
- Simulation-check tolerance: DKW bound 2e^−9 × 200 < .05.

**Known parts:** the variance identity in Step 1 and the moment correction in Step 4 are standard (Davison & Hinkley 1997; the one-way random-effects ANOVA estimator). What's new for this decision is the W range, the exact lattice laws and the rule operating rates.

```proof_review
verdict: "valid"
points: [{at: "statement", issue: "'Underdetermined' rests on W being unknown in [9,63], but W can be recovered from by_task_family at zero cost. As written, the conclusion depends on what the packet left out rather than on the data. Step 4 shows a chi-square interval but never turns it into a bound on the decision.", fix: "Add the Gaussian upper bound: 95% upper variance of observed task means 9(.02727)/3.325 = .0738; minus max mean d .0321 leaves ≥ .0417; limiting SE ≥ 6.5 pp; separation ≥ 18 pp > 13 for every W. The replan then follows whatever W is."},
 {at: "step 1 / design", issue: "Step 1 proves that the registered two-stage bootstrap prints about [0.9 Var_T + 1.9 d]/10 against a true [Var_T + d]/10: within-task noise is counted twice (Davison & Hinkley 1997 §3.8). The author does not draw the consequence. Under the rival at the sealed quotas, printed SE ≈ 5.6 pp vs true ≈ 4.6 pp, which decides the 13 pp gate.", fix: "Consider the one-stage task-cluster bootstrap (resample tasks only) as the redesign. Give its separation under the raw and corrected moments, and say whether the replan keeps the registered two-stage test."},
 {at: "feasibility (inputs, held_out)", issue: "Says the deciding input needs independently sampled tasks under a new frame. The raw and rival models differ only in the variance of the true means of these ten tasks, which W (already recorded) and fresh same-task development pairs measure. LIBERO-10 has no other tasks, so obligation 2 cannot be met inside the suite.", fix: "Make W recovery and fresh same-task development pairs the first obligation. State that population-level task inference is about a hypothetical population of tasks."},
 {at: "A2", issue: "All verdict units are fresh, while 119/140 development pairs were exposed. Fresh discordance is 10/21 = .48 vs 29/119 = .24 for exposed. Raising within-task variance to about .47 moves the rival's finite perturbed separation from 12.8 to about 15 pp, so the finite-panel answer rests on this assumption.", fix: "Redo the rival's finite separations with fresh-only discordance as a bound, or run fresh development pairs."},
 {at: "consequence", issue: "The task asked for one reconciled rule or a statement that none exists. The derivation shows both existing rules have low power (≤50% GO at true +8, clean point gate about 55% at parity) but proves no non-existence. 'None supported' does not answer the question. The S1 replan does not depend on it.", fix: "Either state a candidate rule (e.g. lower bounds only, no point gates) with its rates from the Step 6 formula, or limit the claim to the two rules given."}]
counterexample: "none"
scope: "All exact coefficient laws, variance identities and rule-rate formulas hold conditional on the 2-pair (perturbed) and 4-pair (clean) development pools and the A4 scenario laws. The replan conclusion holds within the registered task-sample estimand for any W once the Gaussian upper-bound line is added. Population statements are about a hypothetical population of tasks, since LIBERO-10 has exactly ten tasks. With tasks held fixed, the p2 column (6.67 and 8.0 pp) passes; that column is information only, as the task requires."
open: [{assumption: "A2 (exposure transfer)", decision_it_changes: "Whether any finite panel near the sealed quotas passes the 13 pp gate under the corrected model", cheapest_check: "Recompute with the 21 fresh pairs' discordance (data in hand); then run a fresh development batch on the same ten tasks (about 1.9 GPU-h per 360 episodes)"},
 {assumption: "A3 (pooled within-task variance / W)", decision_it_changes: "Whether the corrected limiting perturbed separation is near 0 or about 13.3 pp, i.e. whether the clean and limit questions even need replanning", cheapest_check: "Read by_task_family in results/p2out/dev_analysis.json and compute W and W_7,sparse (zero episodes)"},
 {assumption: "A1 (ten tasks drawn iid from a task population)", decision_it_changes: "Whether task-sample gates are the right target at all; the fixed-task gates already pass", cheapest_check: "An argument or PI decision on the estimand; the task currently fixes it as a sample"},
 {assumption: "A4 (stipulated scenario laws)", decision_it_changes: "The operating rates of the replan's rule, not the S1 branch", cheapest_check: "Compare the Step 6 rates with p2's residual-generator rates on the same scenarios"}]
design: "unsupported: 'none' blames missing independent task evidence, but Step 1 itself yields a known redesign that cuts the printed width at equal units, so the label should be 'reduces to the one-stage task-cluster bootstrap' (Davison & Hinkley 1997 §3.8), tested at the sealed quotas against the registered two-stage bootstrap. Its pass/fail at 13 pp differs between the raw and corrected models."
predictive: "not ready: the numerical predictions recompute fitted p2 quantities and include no held-out fact. The raw and rival models diverge on the variance of the true task means for these ten tasks, which W (in hand) and fresh same-task pairs can measure. The derivation gives no forecast for that quantity, e.g. the slope of fresh task means on development task means (1 under raw, about .28 under the rival) or the expected fresh task-mean variance (.047 vs .027) with a 9-df band and a refuting result."
```
