```derivation
status: "derive"
framing: >-
  refined: Under task-sample inference, can the existing development pairs establish both precision gates for the sealed E-0057 panel, and can a preregistered rule distinguish a worthwhile suite gain from parity and concentrated harm? The finite development projection fails both gates. The task means used by that projection are noisy, so its failure does not establish that the true infinite-within-task limit fails. The two action branches are exhaustive: establish both gates and a defensible rule to advance to S2, or retain the incumbent and replan. The evidence warrants the second branch. The 13 pp quantity is a two-direction separation diagnostic. The clean 10 pp quantity is the margin needed for a one-sided lower bound to pass in 80% of panels at parity. Neither is the probability of passing the full GO rule.

feasibility:
  nearest: >-
    Field and Welsh, “Bootstrapping clustered data” (2007), analyze cluster, two-stage and random-effect bootstrap variance under explicit models. Their asymptotic results do not calibrate a percentile decision on ten tasks. [Field and Welsh](https://academic.oup.com/jrsssb/article-abstract/69/3/369/7109361)
  adds: >-
    This extends facts/reading_p2.md, analysis and next, which subtract the fixed-task variance from the clustered variance and give Gaussian separation estimates near 14.0 and 14.7 pp. The difference estimates the contribution of resampling the observed task means. Here the exact empirical limiting law, a separate correction for noise in those means, and an operating-characteristic formula for panel-specific intervals determine what S1 can establish.
  track_record: >-
    earlier/ contains no derivation or review. The same-family comparator is facts/p2.md, Step 4. It projected 15.24 and 18.0 pp at the sealed quotas, 6.67 and 8.0 pp with tasks fixed, and 13.49 and 13.33 pp after dropping task 8. These are development projections without held-out scores. The geometry and low-rank misses in the plans use a different approximation.
  forecast_vs_rival: >-
    The raw empirical task law has limiting Gaussian separations 13.9 and 14.7 pp. A moment-corrected rival using the pooled within-task proxy gives 7.8 and 2.9 pp. At the sealed quotas the rival gives about 12.8 and 10.1 pp, close enough to the gates that neither rounding nor simulation error is the main uncertainty. With stratified perturbed variance estimated from two observations per cell, the admissible development moment estimates span both sides of the primary gate. These are model-conditional comparisons.
  inputs:
    - {what: "Task and family paired margins, clean counts, quotas, p2 quantiles and decision frequencies", source: "facts/p2.md"}
    - {what: "Joint task-by-family ternary counts and exposure labels", source: "check: recover by_task_family or aggregate the existing paired development rows"}
    - {what: "Fresh within-stratum variance and task-effect tail shape", source: "check: independent eligible development pairs and independently sampled tasks under a newly specified task frame"}
    - {what: "Exact family interval algorithm of the earlier plan", source: "check: obtain its original analyzer or an explicit rule from the plan owner"}
  held_out: >-
    The 208 perturbed and 100 clean sealed pairs are held out at the episode level and reuse the ten task identities. No independent task panel is supplied. The task 3 and 8 omissions diagnose influence. They are neither independent replication nor a basis for changing the target.
  precision_needed: >-
    The primary model comparison at the limiting scale is about 6 pp and the clean comparison about 12 pp. At the sealed quotas, establishing either corrected central prediction near its gate requires uncertainty well under 1 pp in separation, including the uncertainty in the task distribution and the transfer from exposed to fresh units. A 20,000-draw check can audit the conditional calculation. It cannot supply that inferential precision.

model: >-
  Use fractions in formulas and percentage points in reported numbers. A paired difference D takes values -1, 0, +1. For task t and fixed family f let mu_tf = E[D|t,f], q_tf = P(|D|=1|t,f) and sigma_tf² = q_tf - mu_tf². P denotes the equal-seven-family mean per task, N the clean mean. Let m_t be either true task mean, Y_t its development estimate, d_t the conditional variance of Y_t, and v_t(n) the conditional variance of a verdict task mean at vector n of stratum quotas. The targets are population means over tasks. The p2 pilot and the proposed verdict both weight families and tasks equally, including the two smaller task-7 strata.

assumptions:
  - id: A1
    statement: "The population calculation treats ten task draws as independent and identically distributed from a defined task population. Bootstrap calculations draw from the empirical distribution of the source tasks."
    basis: "This is the task-sample estimand and task-resampling convention in the prereg."
    check: "Specify an eligible task sampling frame and how these ten tasks represent it. Unresolved selection limits population forecasts to the assumed task law."
  - id: A2
    statement: "Within each task, paired differences have the stated target means, and conditional samples are independent within and across strata for the displayed variance and multinomial formulas."
    basis: "The pairs use distinct variants or starts, matched across the two heads. Identical reruns support reproducibility of a given pair."
    check: "Audit identities, exposure and sampling. Dependence or sampling without replacement requires the corresponding covariance or finite-population variance. Exposure-related shifts require fresh-stratum means as additional inputs."
  - id: A3
    statement: "The Gaussian moment summaries use a centered normal error and a constant percentile offset. The pooled proxy additionally treats the fourteen perturbed differences within each task as exchangeable across families."
    basis: "These give hand-computable sensitivity summaries and can be compared with the exact discrete law."
    check: "Compare actual empirical quantiles and panel-specific bounds with the summaries. If they differ, use the discrete law for the registered algorithm and treat the pooled variance calculation as sensitivity only."
  - id: A4
    statement: "The four illustrative rule forecasts condition on one slot for each named task. They specify the ternary scenario laws below. Intervals in each synthetic panel still resample tasks jointly as registered."
    basis: "This makes the named task-8 veto evaluable on the planned design and gives closed-form rates with no hidden fitted residual distribution."
    check: "Compare with the p2 residual scenarios and with matched fresh development pairs if available. Differences change the operating forecasts. Generalization to new task panels requires a law for sampled task profiles and their omission labels."

statement: >-
  Conditional on the empirical development pools, the task-only limit, all finite p2 projections and all deletions have exact coefficient-sum forms. Under A1 and A2 the true task variance and the variance printed by the two-stage bootstrap obey different variance identities. The supplied marginals and pilot design leave the fresh task-effect distribution, and hence a robust crossing of both precision gates, underdetermined. No finite panel can be certified for S2 from this packet.

proof: |
  1. Separate estimation error from interval offsets. Under A2, v_t(n) = sum_f sigma_tf²/(49 n_tf) for P and sigma_tN²/n_tN for N. Conditional expectation of a task mean is m_t. Total variance under A1 gives Var(estimate) = [Var_T(m_T) + E_T v_T(n)]/10. Conditional on the named task identities its unit component is sum_t v_t(n)/100. For a realized panel y let vhat_t*(y) be the variance of resampling units from its empirical pools at its own quota. Independent bootstrap task draws give the exact conditional variance of the printed bootstrap distribution,
       [sum_t (y_t - mean(y))²/10 + sum_t vhat_t*(y)/10]/10.
     This identity follows by conditioning on the selected source task within each bootstrap slot. Resampling the observed y_t carries their original within-task noise. Resampling units adds another conditional component. Neither variance identity specifies a percentile width without a distribution.

  2. Exact task-only quantiles. Write C = 14 for P and C = 4 for N. The integer task vectors in order 0 through 9 are
       a_P = (-1,-1,0,4,1,0,1,-2,-5,0),
       a_N = (0,0,0,0,0,0,0,1,-2,-1).
     Each draw selects m source tasks with replacement from the m retained tasks. Set A(z) = sum_retained z^a_t, and s = sum_retained a_t. For p in (0,1), define the integer
       K_p(A,m) = m a_min + sum_{j=m a_min}^{m a_max-1}
                              1{sum_{k≤j} [z^k] A(z)^m < p m^m}.
     Expanding the product counts the equally likely ordered draws. Thus the exact centered error quantile is e_p = (K_p - s)/(Cm). In particular the full P law uses
       A = z^(-5) + z^(-2) + 2z^(-1) + 3 + 2z + z^4, m = 10, s = -3,
     and the full N law uses
       A = z^(-2) + z^(-1) + 7 + z, m = 10, s = -2.
     These are exact finite sums, including for the infinite-unit answer. With q_p denoting e_p, the p2 constant-offset separations, in pp, are
       S_P = 100 max(-q_.20-q_.025, q_.80+q_.975),
       S_N = 100(-q_.20-q_.05).
     For example the exact full P answer is (5/7) max(-K_.20-K_.025-6, K_.80+K_.975+6) pp, and the exact full N answer is (5/2)(-K_.20-K_.05-4) pp, with each K taken from its respective displayed polynomial. Use left quantiles. At a mass point, the infimum separation and passage at the infimum can differ under a strict decision inequality.

  3. Justification and finite extension. A constant lower offset q_.025 gives lower bound theta + e + q_.025. For a bound to clear zero in 80% of panels, the positive shift must clear the lower fifth of the error distribution and the interval offset. Reversing the sign and using the upper bound yields the other direction. Replacing .025 by .05 and comparing with a negative margin gives the clean diagnostic. A real panel instead has a random offset b_p(Y). Its lower-bound passage probability is P(theta + e(Y) + b_p(Y) > cut), evaluated jointly. Substituting a pilot offset for b_p(Y) is the p2 forecast convention.
     For a finite p2 projection let h_tf be the development empirical law on {-1,0,1}. The task contribution is a mixture with weight 1/m for each retained source task of the convolution of its stratum laws, each raised to its own quota and rescaled by 1/(7n_tf), or by 1/n_tN for clean. Convolve the mixture m times, rescale by 1/m and center at the pilot mean over retained tasks. Equivalently use integer powers of exp(iu/(7mn_tf)) for the ternary draws and extract coefficients on the common lattice. This gives the same separation formulas for every valid finite quota vector. The sealed quotas are n_tf=3 except n_7,Background=n_7,Light=2, and n_tN=10. Fixing tasks uses one contribution from each task in place of the task mixture. Taking every quota to infinity collapses each conditional convolution to its source mean by its variance tending to zero, giving Step 2. Convergence in distribution does not ensure convergence of a quantile at an exact CDF boundary. Report the limiting degenerate-unit experiment directly in that case. Variance decreases with larger conditional quotas under A2. Discrete percentile separations and branch probabilities have no corresponding general monotonicity guarantee.

  4. Separate observed spread from estimated latent spread. Independence and centering in A2 give E[s_Y² | tasks] = s_m² + mean_t(d_t) for the sample variance with denominator m-1. Indeed E[sum Y_t² - m mean(Y)² | tasks] = sum m_t² - m mean(m_t)² + (1-1/m)sum d_t. Under A1, the untruncated correction s_Y² - mean(dhat_t) estimates population task variance if each dhat_t is unbiased. Truncation at zero is a reporting convention. From the displayed integers:
       s_P² = (49-9/10)/(9×14²) = .02727,
       s_N² = (6-4/10)/(9×4²) = .03889.
     Clean within-task sample variances sum to 2/3 + 1/4 + 1/3 + 1/4 = 1.5. The average individual variance estimate is .15 and the development task-mean variance estimate is .15/4 = .03750. The corrected clean task variance is .00139. For perturbed strata with two observations the unbiased estimate of the development task-mean noise is sum_f(D_tf1-D_tf2)²/196. Write W for that sum of squares over all 70 strata. Mean development noise is W/1960. The task gains and losses admit W between 9 and 63. Pairing like signs first attains the minimum, leaving one unit per odd sign count to pair with a zero. Pairing opposite signs first attains the maximum, adding two to the discordance count per matched opposite-sign pair. The row counts admit both constructions, and the marginal-only bounds suffice even if family totals narrow them. The resulting truncated moment estimate lies between 0 and .02268. The reported fixed-task perturbed SE of 2.39 pp also checks W: its squared value estimates (W + W_7,sparse/2)/58800 in the exact empirical projection. Sampling error in the reported SE prevents treating its rounded value as an integer constraint. Use the actual cell counts for W.
     Under the exchangeable pooled proxy in A3, the average perturbed individual sample variance is (39-49/14)/(10×13) = .27308. Subtract .27308/14 to get .00776. The raw task-only bootstrap SEs are 4.95 and 5.92 pp. Under the corrected moments the illustrative true-estimator SE floors are 2.79 and 1.18 pp. Corrected moment estimates identify no quantile shape. As a scale check on ten tasks, a Gaussian independent homoskedastic task-mean model gives the usual chi-square interval for the observed-task SD, about .69 to 1.83 times the sample SD. This illustration describes observed means under that model. It is not an interval for the corrected latent SD. Exposure is a separate uncertainty: 119 of 140 perturbed development pairs were previously exposed, with observed discordance 29/119 exposed and 10/21 fresh. Their difference confounds composition and exposure.

  5. Leave one task out. In Steps 2 and 3 set m=9, subtract z^a_t from A and a_t from s. For the variance diagnostic use sum a² - a_t² - (s-a_t)²/9 as the centered sum of squares, and remove that task's contribution from the within-task correction. Dropping task 3 gives P polynomial A_P-z^4 and s=-7, and N polynomial A_N-1 and s=-2. Dropping task 8 gives P polynomial A_P-z^(-5) and s=2, and N polynomial A_N-z^(-2) and s=0. In the order full, omit 3, omit 8, the raw limiting SEs in pp are P 4.95, 4.17, 3.85 and N 5.92, 6.55, 3.93. The Gaussian separation summaries use factors 1.960+.842 and 1.645+.842 and give P 13.9, 11.7, 10.8 and N 14.7, 16.3, 9.8. The recorded p2 finite separations are respectively P 15.24, 14.29, 13.49 and N 18.0, 20.0, 13.33 pp. Removing task 3 removes a high P mean. Removing task 8 removes the low P and N means together. These deletions change the empirical reference distribution.
     Under A3, a balanced m_u-unit-per-task approximation has separation z sqrt((B+a/m_u)/10), using the panel-specific pair (B,a) above. To clear c it needs 10(c/z)²>B and m_u>a/[10(c/z)²-B]. At the pooled corrected moments this gives about 20 perturbed units per task and 11 clean. The approximation uses a common quota and Gaussian tails. The actual uneven perturbed strata require Step 3, and the sealed clean quota is ten. At the raw task-only moment floors both Gaussian separations already exceed their cuts.

  6. Rule frequencies. Compute exact conditional rates as follows. For synthetic scenario r set perturbed discordances in family table order (excluding Nominal) to d=(.30,.35,.15,.20,.45,.30,.20) and clean discordance to .15. Set the mean arrays (P strata, N) to
       parity: (0,0) everywhere;
       Camera: (+.27 on Camera, 0 elsewhere; 0 clean);
       broad: (+.08 in all seven families; 0 clean);
       task 8 harm: (-5/14 in every family of task 8, -.50 in its clean slot; 0 elsewhere).
     Put q=max(d,|mu|) in each stratum, and p_+=(q+mu)/2, p_-=(q-mu)/2, p_0=1-q. This is one specified law under A4, fitted for pooled discordance and stipulated for means and for how discordance changes under harm. In particular it treats parity as equality of expected success with discordance allowed. If the two heads agree on every episode the registered rule instead returns HOLD with probability 1.
     Let x range over all arrays of ternary counts with the 80 registered stratum quotas. For a named gate or verdict E, its exact rate in each of the four scenarios is the finite sum
       R_r(E) = sum_x 1{E(x)} product_strata [n!/(x_-! x_0! x_+!) × p_-^x_- p_0^x_0 p_+^x_+],
     with 0^0=1. All numerical indices and probabilities are supplied above. Use Step 3 with h=x/n to calculate the percentile bounds for each x, now without centering for the printed bounds. Use the same task index across families and clean for a joint draw. For a single task or fixed omitted subset use the corresponding fixed identities.
     For the earlier plan use E_old = {L_P>.0, L_F>.0, N≥-.05}, where L_F is, for this comparison, the .025 quantile of the mean of seven draws from the seven observed family means, conditional on those means. No exact family-bootstrap algorithm was fixed in the supplied earlier plan. This convention quantifies a family-sampling rule for comparison. For the prereg use the following indicators in order:
       H = {omitted P or N mean ≤-.10, or any omitted task P or N ≤-.20};
       K = {U_P<-.05 or two-sided U_N<-.10};
       C = {Camera>0 and other-six mean<0};
       G = {P≥.08, L_P>0, N≥0, L_N(one-sided)>-.10, all seven family points>-.10}.
     The exact valid branch rates are R_r(H), R_r(H^c K), R_r(H^c K^c C), R_r(H^c K^c C^c G) and one minus their sum. For individual passages insert the single condition in R_r. Insert E_old intersected with H^c if applying the same explicit harm screen to the earlier advancement gate. This leaves the conditional rate formulas well defined even where the earlier plan did not specify precedence.
     Useful evaluations of these sums and their components are as follows. In the first three scenarios the earlier clean point gate has exactly the same rate, the sum of coefficients of z^k for k≥-5 in (.075z^(-1)+.85+.075z)^100, approximately 92% by a continuity-corrected normal approximation. The corresponding prereg clean point gate uses k≥0, approximately 55%; its full clean pass rate uses the additional bound indicator inside R_r. Under task-8 harm the earlier point gate uses the same coefficient cut on (.075z^(-1)+.85+.075z)^90(.5z^(-1)+.5)^10, approximately 55%; the prereg again uses k≥0 and its lower-bound indicator. The planned perturbed +8 point gate alone has approximate probabilities 1.5%, 12.5%, 50%, and 0.07%, respectively. These are Gaussian summaries from the conditional variance in Step 1, using perturbed means 0, .27/7, .08 and -1/28 and SEs about 3.67, 3.60, 3.62 and 3.64 pp. Interval and harm conditions reduce the GO rates. In the last scenario the task-8 clean veto alone fires with probability 1-(1+10)/2^10 = 98.93%. Both rules with that veto permit advancement in at most 1.07% of panels under this stipulated scenario. The probability of a veto under a diffuse loss with the same suite mean need not have that value.
     With oracle family means in the Camera-only scenario, the earlier family-draw bound is zero: the chance of drawing no Camera is (6/7)^7, greater than .025. With broad +8 gains the oracle family bound is +8. With parity it is zero; with uniform-family task-8 harm in the ten slots it is -3.57 pp. The prereg keeps families fixed, making Camera-only +3.86 pp and broad +8 pp at population means. At a symmetric continuous clean parity distribution P(N≥0)=1/2, so the stricter clean gate has passage at most one half. At true P=.08 a symmetric continuous point estimator also reaches its +8 gate in only one half of panels. Ties can change these fractions. The 80% precision diagnostics concern confidence bounds alone and cannot imply 80% GO at either boundary.

  7. Identification and reproducibility. Even for a single task, a gain/loss/tie count has positive probability for every ternary law with all cell probabilities positive. This permits near-zero task effects with low discordance, as well as widely heterogeneous task effects, on the same observed counts. The task law outside the ten sampled identities is also unobserved. A bulk Monte Carlo draw cannot select between those laws. A conditional calculation does permit a check: regenerate the p2 finite projections and compare their full and deleted CDFs with Step 3, and check the task-only CDFs against Step 2. Record q_.025, q_.05, q_.20, q_.80 and q_.975, the respective SEs, the two directional P separations and the N separation. Do this for the full panel, every deletion including 3 and 8, and the fixed-task reference. For the rule check record the marginal gates and all ordered branch frequencies for the four A4 scenarios, using exact inner quantiles or reporting inner simulation error separately. Reproduce p2's published branch rates only with its own fixed-offset residual generator and precedence. Use 20,000 draws and seed 20261201 with a documented generator and quantile convention. For 20,000 independent draws a single Bernoulli frequency has Monte Carlo SE at most 0.354 pp. A simultaneous CDF or rate tolerance of 1.5 percentage points on the probability scale covers up to 200 prelisted checks at at least 95% by the DKW and Hoeffding bounds and a union bound. For each quantile compare against the exact inverse CDF at p±.015, clipped to [0,1], and propagate those brackets through the separation sums. This avoids prescribing a fixed pp tolerance for a quantile on an uneven lattice. For draw SEs compare the empirical second moment to the exact second moment, using at least three Monte Carlo SEs computed from the fourth moment, and propagate to the SE scale. Check exact coefficient moments against the integer vectors and the finite variance identities before interpreting any seed-specific discrepancy.

consequences:
  - "For D1, take S1's replan branch. Keep the E-0057 verdict panel sealed, retain the incumbent and leave the board slot closed for this checkpoint under the current plan."
  - "Use the fixed seven-family task-sample estimand if this comparison is reopened. The earlier family interval answers a family-generalization question under its own model. Within the fixed seven families it can be reported as a sensitivity analysis. The two clean gates and the +8 point gate are different decisions with different operating characteristics."
  - "No reconciled advancement rule is supported for the current panel. A future rule must specify whether the clean point target permits a five-point loss, retain a distinct noninferiority margin if required, and specify performance alternatives away from point-gate boundaries. Concentrated harm needs its own calibrated operating target."

does_not_imply:
  - "The data do not establish an impossibility theorem for ten tasks with arbitrarily many fresh units, or a performance verdict for either checkpoint."
  - "The fixed-task column is conditional information about these named tasks. Deployment performance, a causal augmentation effect and task-population coverage require separate evidence."

predictions:
  - quantity: "Sealed-quota precision with observed pilot pools"
    value: "P 15.24 pp and N 18.0 pp, versus 6.67 and 8.0 pp with tasks fixed"
    from: "fitted projection, facts/p2.md Step 4; exact conditional law in Step 3"
    uncertainty: "Conditional Monte Carlo tolerance in Step 7. Pilot transfer and task-distribution uncertainty are larger."
    refuted_if: "The same pools and quotas produce CDFs outside the Step 7 brackets under the specified convention."
  - quantity: "Raw empirical limiting SEs and Gaussian separation summaries"
    value: "P 4.95 pp SE and 13.9 pp separation; N 5.92 pp SE and 14.7 pp separation"
    from: "derived, Steps 2, 4 and 5"
    uncertainty: "The coefficient formulas give the exact discrete separations. The Gaussian numbers summarize scale."
    refuted_if: "A task-only check with the integer vectors fails the exact coefficient or second-moment checks."
  - quantity: "Rule passage under the four stipulated scenarios"
    value: "Exact rates R_r in Step 6. The +8 point gate gives about 1.5%, 12.5%, 50% and 0.07%; the task-8 clean veto alone gives 98.93% under stipulated harm."
    from: "derived, Step 6, with fitted pooled discordances and stipulated scenario means"
    uncertainty: "Full and marginal rates depend on the joint scenario law and on recomputing the bounds from each panel."
    refuted_if: "A draw from the specified scenario law misses its exact rate by more than the Step 7 tolerance."
  - quantity: "External check on raw versus corrected precision forecasts"
    value: "No independent task-panel score is available"
    from: "facts/p2.md manifest and development scope"
    uncertainty: "The sealed panel can test fresh-unit transfer conditional on its tasks only after an authorized lock."
    refuted_if: "An independently sampled, eligible task panel with paired outcomes is established."

rival:
  model: "Noise-corrected task moments with Gaussian errors, using pooled within-task variances as a tractable sensitivity model"
  predictions: "Limiting separations about 7.8 and 2.9 pp; finite balanced approximations at 208/100 about 12.8 and 10.1 pp. The published p2 rule generator separately predicts 25.3% clean gate passage and 14.9% RETRAIN at parity, and about 0.07% GO for Camera-only."
  diverges_at: "Correcting sparse pilot means can put the task-only limits well below the raw empirical summaries. At the sealed quotas the corrected model leaves the clean gate near its cut. P2 uses fixed pilot offsets and an alternative residual distribution, which produces different rule frequencies from a panel-specific percentile forecast."

design:
  choice: "none"
  differs_from_incumbent: "The S1 calculation decomposes the two sources of variation and checks panel-specific gates while preserving the preregistered task-sample scope."
  deciding_test: "First run the zero-episode check in Step 7 on existing development pairs. Passing it establishes computational agreement. To reopen the promotion design, a new plan needs independent evidence on task effects and fresh-unit variance sufficient to establish both strict precision gates and to predefine acceptable branch rates at worthwhile benefit, parity and harm."

obligations:
  - {what: "Cell discordance and within-stratum variance", check: "Recover the 70 development count triplets, compute W and W_7,sparse, and split available diagnostics by exposure", outcomes: "A robust crossing would justify reconsidering a finite allocation; sensitivity to exposure or sparse observations keeps the lock unsupported."}
  - {what: "Task-frame and tail assumptions", check: "Specify the task population and obtain independent task profiles under that sampling frame if the comparison is reopened", outcomes: "Adequate independent precision supports the task-sample decision; otherwise any fixed-task finding remains conditional."}
  - {what: "Decision tolerances and earlier family interval", check: "Resolve the earlier analyzer and agree the clean point tolerance, the bound margin, and branch error targets before any lock", outcomes: "Specified tolerances make the exact rule comparisons actionable; an unresolved tradeoff keeps S2 closed."}
```
