**K1 — REJECT, moderate value. K2 — PARK, strong value.** Neither candidate duplicates G-0001. K2 has a genuinely discriminating intervention. K1’s screening result cannot support the inference-allocation decision it is supposed to govern.

### K1 — Sample selection versus solver depth

E-0032 establishes the deficit, with 61 successes and 44 failures in simulation. The control premise needs correction. E-0025 measured reversals on Language and Robot-init, E-0027 measured teacher overlap, and E-0038 measured encoder substitution. None establishes the same-noise rescue rate on these 44 failures.

The closest published objection is [Selectable Headroom, Figure 2 and Tables 3–8](https://arxiv.org/html/2610.37196v1). It separates candidate quality from subsequent rollout luck by executing individual candidate chunks and evaluating independent continuations. Its results directly challenge the proposed screen. [TeV, Tables 1 and 3 and Appendix B](https://arxiv.org/html/2609.39038v1) also establishes that verifier design matters substantially at fixed candidate count.

Two counterexamples decide the verdict.

- **False WIN.** Suppose 15/44 failures are rescued by fresh draws, 2/44 by identical-noise reruns, and 6/61 successes break. Then H is 29.5 pp and B is 9.8 pp. Spread can exceed 0.05 and the difference can be distributed across tasks. All screening conditions can pass even when the successful continuation is determined by unpredictable later perturbations and every current candidate has identical expected continuation value.
- **False KILL.** Suppose ten successive decisions each have a recognizable correct mode with independent probability 0.5. A fresh complete rollout succeeds with probability 0.098%, and four retries succeed with probability 0.39%. A perfect four-candidate selector at every decision succeeds with probability \((1-0.5^4)^{10}=52.4\%\). The proposed screen can retire an effective selection method.

There is also an estimand mismatch. Four fresh draws versus two controls can manufacture apparent rescue even under identical independent per-attempt success probabilities. At \(p=0.2\), the difference is \(0.8^2-0.8^4=23.04\) pp.

The corrected four-versus-four screen costs 840 episodes. The six-arm contest costs 1,260 episodes before selector training. Its projected 15–25 GPU-hours exceeds the cap. The 210 observations per arm still occupy 105 cells and ten task clusters. The proposed paired outcomes are missing in the packet, so the borrowed ±9 pp is not an attainable precision estimate for this contest.

### K2 — Conditional arm–gripper dependence

[Coupling Execution Horizon and Sampling Depth, Proposition 1 and Table III](https://arxiv.org/html/2610.32102v1) establishes a serious rival. Freezing redraws reduces ten-step π0 success from 81.2% to 42.3% at horizon five on LIBERO-Long. [Let It Be Simple, §6.2 and Appendix C](https://arxiv.org/pdf/2606.05737) establishes localized gripper timing sensitivity and retained one-step sensitivity on screened transitions. Neither independently resamples the gripper sequence while preserving both conditional trajectory marginals.

K2's intervention distinguishes these accounts. Given independent fresh draws from the same conditional generator, the crossed chunk has exactly the product of the two conditional marginal laws. A valid large loss would establish a consequential dependence effect. It would justify requiring joint-distribution evaluation during compression. It would leave the specific attribution of G-0001's solver gap open.

The inexpensive deciding fact is the frequency of **native successful episodes exposed to a changed executed gripper command**. Under coupled execution, let \(D\) indicate the first such difference. Then

\[
\Delta
= P(Y_J=1,Y_P=0)-P(Y_J=0,Y_P=1)
\le P(Y_J=1,D=1).
\]

This is tighter than the proposed all-episode exposure bound. With 61 native successes, at least 16 of them must be exposed to permit a 15-point empirical loss on 105 cells. The proposed ten-cell screen cannot establish a sub-15% population upper bound even with zero exposures under optimistic independent sampling. Its one-sided 95% upper bound is 25.9%. Replaying available native successful traces with a second noise stream is the cheapest useful screen.

The full comparison needs 210 episodes at ≤205.7 GPU-seconds each before separate development costs. Charging the additional 20 development episodes reduces that allowance to 187.8 seconds. The four-hour wall-clock condition must also hold. At the historical 87-second board median, 210 episodes project to 5.1 board-hours before additional sampling. Actual crossed-policy discordance and runtime are missing in the packet. Historical discordance permits an illustrative 9.7–10.9 pp independent-cell half-width at the proposed margin, with task clustering still unresolved.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-12 'LIBERO Plus Long teacher student continuation rollout ranking teacher action candidates student success best of N policy distillation long horizon December 2026 pi0.5 LIBERO verifier preference' and 2026-12-13 'test-time sampling verification small robot policy best-of-N LIBERO-Plus RoboMonkey 2026 lightweight verifier latency', 'memory-bandwidth bound action head batch candidates free best-of-N sampling edge CPU robot policy latency'. Live 2026-12-13 'robot policy VLA equal NFE sampling breadth depth parallel samples denoising steps inference budget LIBERO best of N December 2026', 'best-of-N denoising steps robot VLA sampling inference scaling compute allocation after:2026-11-01', 'after:2026-12-12 VLA flow gripper timing verification candidate robot policy'. Checked HISTORY, experiment and claim indexes, graveyard, outcomes and literature for noise, reruns, sampling, verification, selectors, NFE and solver depth."
  nearest: "arXiv:2610.37196 Figure 2, Tables 3–8; arXiv:2609.39038 Tables 1, 3 and Appendix B; arXiv:2610.21985 §§3.2–3.3 and Table 9; arXiv:2611.29383 §2. E-0032/C-0054 HOLD audited; E-0025 HOLD audited; E-0027 HOLD audited; E-0038 done; G-0001 graveyard."
  shown: "E-0032 baseline 61/105, recovery 58.1 versus fine-tune 60.0. E-0025 reversals concern other families. E-0027 concerns teacher overlap. E-0038's 0.018 is an encoder discrepancy, with no demonstrated selection threshold. G-0001 found NFE1 minus NFE4 −8.6 [−18.1,+1.0] and requires a timing-matched delivery benefit exceeding solver cost to revive. That condition remains unmet. Selectable Headroom separates selection and continuation noise on WAMs. TeV at M=4 reaches 79.8 versus TACO 76.0 and base 73.2 on Plus, with GPU acceleration. VeriVLA uses selective latent progress verification with 326 ms additional activated latency. Self-Refining VLA Sampling reports a 5.25% improvement on 450M SmolVLA using two-chunk refinement."
  open: "Whether identifiable differences between native chunks of this distilled head support a deployable selector that beats the strongest eligible refinement and deeper integration at equal measured Pi latency on Plus L10."
  reason: "Whole-episode retry headroom is neither necessary nor sufficient for decision-level selection. H=13/44, B=6/61 and spread above 0.05 can pass under unpredictable continuation luck with equal current candidate values. Ten independent decisions with 0.5 correct-mode probability give four-retry success 0.39% but recognizable four-way per-decision selection success 52.4%. Four versus two attempts alone generate 23.04 pp apparent H at identical p=0.2. The corrected screen needs 840 episodes. The 1260-episode contest projects to 15–25 GPU-h versus 12 allowed before training, requiring ≤34.3 GPU-seconds per episode if separately budgeted. Paired task-cluster precision is missing in packet. The prescribed board confirmation of one winner cannot establish the matched-cost contrast."
  contribution: "A valid win would redirect spare Pi compute toward actionable candidate diversity. A valid loss would retire the tested selector family at that latency on this checkpoint, leaving other selectors and diversity itself open. Applying existing configurations alone has moderate allocation value."
  repair: "Replace whole-episode rescue as the mandatory gate with independently scored common-state chunk continuation value and an observable selection rule, or directly contest a mechanism-derived selector against eligible TeV-style temporal verification, two-chunk refinement, zero noise and deeper integration at matched end-to-end Pi latency. Charge training and all arms. Establish paired task-level resolution and board confirmation of the decisive contrast."
  accept_if: "Re-gate when the proposed screen cannot discard useful sequential selection under the stated rival, and a costed comparison can change the deployment choice within the cap or an approved extension."
- id: "K2"
  verdict: PARK
  class: strong
  pattern: ""
  parent: ""
  missing: "Is the native-success exposure to an independent decoded gripper redraw large enough to support a resolvable 15 pp loss? Replay the existing native successful E8 prefixes with a second keyed noise stream, recording the first changed executed gripper command, exact identity recombination and timing in the same probe. If the coupled upper bound is below 15 pp, retire the large-effect hypothesis. If exposure is sufficiently widespread across task clusters to permit a lower bound of 15 pp and the timed implementation fits the cap, advance to the paired intervention. Ten development cells alone cannot certify low exposure."
  searched: "Reused 2026-12-13 'Robot flow matching numerical solver truncation error, policy bias, convergence, execution horizon and closed-loop sampling depth', 'VLA action denoising conditional dispersion, centroid displacement, independent action noise and gripper transition timing', 'One-step Euler VLA endpoint accuracy, stability, policy bias and matched-cost endpoint correction'. Live 2026-12-13 'robot flow policy gripper independent sampling arm trajectory marginal dependence decoupling correlation VLA diffusion policy gripper motion 2026', 'gripper decoupled arm motion gripper synchronization diffusion policies independent prediction gripper timing robot imitation learning arxiv 2026', 'after:2026-12-12 VLA flow gripper timing verification candidate robot policy'. Checked HISTORY, experiment and claim indexes, graveyard, outcomes and literature for gripper, grasp, recombination, noise, solver, NFE, joint distribution, copula and factorization."
  nearest: "arXiv:2610.32102 Proposition 1, Figure 4 and Table III; arXiv:2606.05737 §6.2, Appendix C Figures 10–12. G-0001 graveyard; E-0032/C-0054 HOLD audited; E-0031 done; E-0038/C-0055 feasibility done."
  shown: "On π0 LIBERO-Long at horizon five, freezing sampling noise reduces ten-step success 81.2 to 42.3, while two-step success falls 5.6 pp. Let It Be Simple locates transitions within two steps at 81% of 32 screened composed-flow anchors and 88% for the deployed one-step map. Neither tests conditional product sampling. E-0031 establishes keyed noise and a deterministic simulator check. E-0032 establishes a 58.1% baseline. G-0001 retained NFE4 and requires timing-matched delivery benefit exceeding solver cost for revival. K2 neither revives adaptive NFE nor assumes the observed one-step loss is real."
  open: "Does breaking only within-chunk arm–gripper conditional dependence cost at least 15 pp of completion on this frozen four-step Plus L10 policy under identical dispatch, with both complete trajectory marginals preserved?"
  reason: "Independent conditional draws make the product intervention discriminating against marginal dispersion and independent transition timing. Under coupled execution Δ≤P(native success and first changed executed command), requiring at least 16 exposed native successes among 105 for a 15 pp empirical effect. Exposure and task distribution are missing in packet. At zero exposures in ten independent episodes the one-sided 95% upper bound is still 25.9%. The proposed 210 paired-arm episodes plus 20 development episodes permit 187.8 GPU-seconds per episode under 12 GPU-h, subject to four-hour wall time. Historical q=0.28–0.35 projects 9.7–10.9 pp independent-cell half-width at Δ=0.15, with actual clustered precision unknown. Historical board median projects 5.1 hours before extra sampling. No precision rejection follows from a different intervention."
  contribution: "A large causal loss would establish that correct conditional arm and gripper trajectory marginals can be inadequate for compressed control and justify preserving their dependence. An upper bound below 15 pp would retire that large-effect preservation requirement for this checkpoint and execution contract."
  repair: "Use the native-success exposure bound and task-level attainable effect from the replay screen. Verify that keyed recombination preserves decoded marginal laws and dispatch. Keep the finding scoped to joint dependence, since the four-step intervention alone cannot mediate the one-step gap."
  accept_if: "Re-gate after the timed exposure probe establishes a valid intervention, sufficient task-distributed exposure for a decisive comparison, and an executable cap-compliant schedule."
```

```searches
searches:
- query: "robot policy VLA equal NFE sampling breadth depth parallel samples denoising steps inference budget LIBERO best of N December 2026"
  where: "Web and arXiv primary papers"
  date: "2026-12-13"
  found: ["arXiv:2610.21985 VeriVLA", "arXiv:2610.37196 Selectable Headroom", "arXiv:2609.39038 TeV"]
  conclusion: "Adaptive verification, continuation-value estimation and temporal verification exist. No verified matched Pi student breadth-versus-depth result surfaced."
- query: "robot flow policy gripper independent sampling arm trajectory marginal dependence decoupling correlation VLA diffusion policy gripper motion 2026"
  where: "Web and arXiv primary papers"
  date: "2026-12-13"
  found: ["arXiv:2610.32102", "arXiv:2606.05737"]
  conclusion: "Noise redraw and transition steering are established. No verified conditional product-of-trajectory-marginals closed-loop intervention surfaced."
- query: "after:2026-12-12 VLA flow gripper timing verification candidate robot policy"
  where: "Web"
  date: "2026-12-13"
  found: []
  conclusion: "No newer verified result resolving either contrast surfaced."
refs:
- id: "arXiv:2610.21985"
  title: "VeriVLA: Adaptive Test-Time Verification for Flow-Based VLAs with Latent World Models"
  url: "https://arxiv.org/html/2610.21985v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2610.21985"
  title: "VeriVLA: Adaptive Test-Time Verification for Flow-Based VLAs with Latent World Models"
  date: "2026-10"
  result: "Reports +14.7 pp real-world completion score. Table 9 gives 96 ms deactivated and 422 ms activated, with 326 ms additional verification latency."
  assumption: "Initial action samples and temporal disagreement trigger additional sampling and latent world-model progress ranking."
  endpoint: "Real-world task completion and activated inference latency."
  open: "Whether verification is competitive with solver depth at matched latency on a distilled 12M Pi flow head."
  passage: "Sections 3.2–3.3, Figure 5 and Table 9."
  url: "https://arxiv.org/html/2610.21985v1"
```