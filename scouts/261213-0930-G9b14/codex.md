```gaps
gaps:
- title: "Does a few-step robot policy need to preserve the joint timing of arm motion and gripper commands?"
  root_question: "When compressing a four-step flow head for a Pi-class robot, must the student preserve which gripper sequence accompanies each sampled arm trajectory to avoid losing at least 15 percentage points of long-horizon task success?"
  contribution: "A positive result would establish that matching the separate conditional distributions of arm and gripper trajectories can leave a consequential closed-loop deficit, giving designers of one-step policies a specific joint distribution to preserve."
  source_type: "bridge"
  source: |
    Goal P G-P5, frontier P2.5–P2.6. E-0038 measures a 26.6 ms four-step CPU head. Removing it removes the deployment reason to compress this particular operation.
    G-0001 reports a one-step versus four-step board difference of −8.6 pp [−18.1,+1.0] on LIBERO-10. Removing it removes the observed uncertainty about what the extra evaluations buy. The interval permits zero loss.
    arXiv:2610.32102, Proposition 1 and Table III, identifies conditional dispersion and noise redraws as candidate explanations of solver-depth effects. Removing it removes the principal rival and the requirement to preserve complete marginal trajectory distributions.
    arXiv:2606.05737, §6.2 and Appendix C, finds noise-sensitive gripper transitions and can steer their timing. Removing it removes the specific intervention on the gripper sequence.
    G4b5 K1 establishes the board precision limitation for LIBERO-10. Removing it changes the decision margin and the need for a staged simulation screen.
  first_pass: |
    Repaired first-pass entry 2. The original reflection test could favor four-step Euler whenever its residual changes action dispersion, even if its signed error never compensates for policy bias. The new solver paper directly establishes that possibility. The revised test intervenes on dependence between action channels while preserving each channel group's trajectory distribution.
  thesis: "New D3 explanation serving G-P5. Determine which statistical property of a multi-step action generator is worth preserving when distilling away CPU evaluations."
  hypothesis: |
    A shared noise draw coordinates the approach path with the timing of closure and release. The resulting conditional dependence matters even given the complete arm-trajectory distribution, complete gripper-trajectory distribution, observation, execution horizon and replanning schedule. Replacing their joint law with the product of its conditional marginals will reduce LIBERO-Plus LIBERO-10 completion by at least 15 pp.
  rival: |
    The strongest simpler account combines the dispersion-and-redraw explanation of arXiv:2610.32102 with the transition-timing result of arXiv:2606.05737. Accurate arm trajectories and correctly distributed gripper transitions independently suffice given the observation. On this account, redrawing both components independently from their correct conditional distributions costs less than 15 pp.
    Counterexample to the original WIN: suppose four-step success is 66%, converged success 55% and reflected success 47%. The original 8-point contrast and direction check both pass if the original Euler residual merely contracts excessive arm dispersion. The bias-compensation conclusion fails.
    Counterexample after repair: suppose native success is 66%, crossed success 64%, and gripper transitions differ on 40% of replans. Arm dispersion remains beneficial and gripper timing remains noise-sensitive. The marginal-preservation and intervention checks pass, while the 2-point success difference fails WIN. Conversely, a large loss caused by breaking arm–gripper compatibility is precisely the dependence being tested. A loss caused by changing the marginal gripper law, queue timing or RNG consumption invalidates the experiment.
  estimand: |
    Δ = E[Y_joint − Y_product] over the fixed Suite v1 Plus LIBERO-10 panel, where Y is environment completion and each policy replans from its own visited observations. The intervention changes conditional dependence at each replan. The estimand includes subsequent closed-loop consequences.
  poc: |
    First check feasibility on development traces. Confirm that the deployed head draws new noise at replans, that final gripper commands vary across noise draws on executed prefixes, and that the action decoder permits channel recombination without changing command interpretation. Measure the fraction of native episodes in which an independent gripper draw would first change an executed command. If its upper bound is below 15%, the proposed effect is impossible under coupled execution and the test stops.
    Use the 105 Suite v1 Plus LIBERO-10 cells, the frozen t2_l10_dagger3bcall checkpoint, identical encoder configuration, E8 execution, keyed reset and noise seeds, and the same recorded Pi dispatch schedule. At each observation generate two ordinary four-step chunks from independent Gaussian draws z and w. Write their decoded arm and gripper sequences as (A_z,G_z) and (A_w,G_w).
    Joint arm executes (A_z,G_z). Product arm executes (A_z,G_w). Both compute both chunks. Preserve the complete gripper sequence, including its within-chunk temporal structure. Attach the chosen sequence before the common queue and command-processing path. Key both random streams by cell and decision index. An identity-recombination control must reproduce native commands exactly on fixed observations.
    Score paired environment success. Inspect the first differing executed command, gripper transition time, arm pose at closure or release, and subsequent contact. Keep all eligible cells in the denominator. Use the charter's 20,000-draw task/family-cluster bootstrap with seed 20261201.
    Begin with a timed 10-cell, 20-episode development screen. A complete 210-episode comparison fits 12 GPU-h if aggregate GPU consumption averages at most 205.7 seconds per episode, including both samples. Four parallel GPU workers must finish within the four-hour cycle. Actual simulation speed and eligibility remain unverified.
    Board confirmation would use the existing sequential chain with an identical two-sample diagnostic implementation in both arms and measured median/p95 timing. The diagnostic is an intervention for identifying the mechanism. Its doubled work does not establish a deployment speedup.
  win_kill: |
    WIN if the paired 95% lower bound for Δ is at least 15 pp and the marginal-law, noise and dispatch checks pass. Prioritize compression that explicitly preserves arm–gripper dependence and require joint-action evaluation before accepting separate-output matching.
    KILL if the paired upper bound is below 15 pp. Retire preservation of this dependence as a necessary large-effect explanation for this checkpoint, panel and execution contract. A confidence interval spanning 15 pp is inconclusive. A failed implementation check or insufficient eligibility is a feasibility result.
    The 15-point margin follows the project's G4b5 K1 resolution assessment for near-equal long-horizon heads. It is a consequential-effect threshold, deliberately larger than the uncertain G-0001 point estimate. This test cannot establish that dependence explains the one-step gap without a subsequent mediation experiment.
    The cheapest remedy to check first is exact preservation of the existing joint decoder, shared noise and command ordering during export. If a decoder bug accounts for the discrepancy, repair the implementation. A successful causal result would motivate testing joint distributional training such as ESP against FastOPD and the deployed head at matched board cost in a separate method contest.
  arithmetic: |
    For each observation, both diagnostic arms execute one common encoder path and 2 × 4 = 8 head evaluations. Each uses the same 12M head weights, approximately 48 MB at FP32 if stored densely, and nominally 9.5 MB of INT8 encoder weights. Both hold two output chunks. For H predicted actions with seven FP32 coordinates, this is 56H bytes. No additional learned parameters. If one head evaluation costs F FLOPs, each intervention costs 8F plus the same encoder work. Absolute FLOPs and resident memory require the implementation.
    For 105 paired cells and discordance q, the independent-cell planning half-width is 1.96 sqrt((q − Δ²)/105). At Δ=0.15 and q=0.28–0.35, this is approximately 9.7–10.9 pp. The discordance range comes from G4b5 K1's near-equal board heads, a different intervention and population. Task clustering can widen it substantially. At that illustrative precision, an observed effect around 25–26 pp or larger could clear a 15-point lower bound. Effects near the threshold remain unresolved. The same planning calculation at zero effect gives 10.1–11.3 pp, allowing a useful KILL under favorable clustering.
    The G4b5 median of 87 seconds per board LIBERO-10 episode implies 5.1 board-hours for 210 episodes before charging additional sampling. Its 160-second p90 would imply 9.3 hours if sustained. These are projections from a different board comparison. A full confirmation needs staged cycles and a fresh runtime check. The cheapest first decision is the simulator intervention.
```

```leads
leads:
- title: "First-pass entry 1 — reversal-aligned deadline misses"
  status: "Unresolved causal contrast"
  challenge: "WM4VLA and What Makes a VLA Reactive? identify visual staleness and chunk discontinuity as separate causes. A delay block at reversal can make both worse. E-0037 also reports that the receptacle permanently stops at the first lifted release, making the timing of that transition part of the scoring dynamics."
  counterexample: "A 15-point reversal-specific loss, equal p95 and miss counts, and an old-direction release offset all occur if the delayed handoff introduces a discontinuity at the reversal. Every original WIN clause passes without establishing stale target-direction information as the cause."
  repair: "Cross stale versus oracle-current visual history with continuous versus ordinary chunk handoff under the same recorded delay block. The oracle intervention follows WM4VLA. An ordinary handoff can still change the executed prefix, robot state and release timing simultaneously. An oracle view of a changed robot state also supplies additional proprioceptive information through the image."
  remaining_failure: "The packet supplies neither a measured natural miss rate at the deployed E8 operating point nor the number of eligible lifted reversals before first release. The timing result alone cannot establish a consequential deployment effect. The cheapest check is to count actual deadline-induced command changes and eligible reversals in a warmed board trace."

- title: "G-P3 — calibrated low-bit head as an alternative to reducing solver depth"
  status: "Independent stage-2 alternative, insufficient measured damage"
  challenge: "VLAQuantBench Table 4 already recovers the cited 7.0% W4A4 result to 99.0% through calibration. FoldQuantVLA and Quantizing in the Loop supply stronger remedies. LoopQ's matched-engine comparison further challenges comparisons against weak quantizers."
  repair: "Consider a matched-cost contest between calibrated four-step low-bit execution and a distributionally trained one-step floating-point head, using identical HEF inputs and deployment timing."
  remaining_failure: "No measured native low-bit Pi head latency, energy or calibrated closed-loop loss establishes that the arms occupy a common budget or leave a deficit worth repairing. A pure bit-width comparison would repeat a known limitation. The first required measurement is a faithful native W8A8 CPU head with per-channel weights and dynamic activations, including packing and conversion overhead, followed by an eligible native mixed-precision implementation if available."
```

```searches
searches:
- query: "Robot flow matching numerical solver truncation error, policy bias, convergence, execution horizon and closed-loop sampling depth"
  where: "arXiv and web"
  hits: ["arXiv:2610.32102 Coupling Execution Horizon and Sampling Depth in Flow-Matching VLA Policies"]
  open: "The paper establishes a solver–horizon interaction and tests noise rescaling and freezing. Its interventions leave the conditional dependence between arm and gripper trajectories intact."
- query: "VLA action denoising conditional dispersion, centroid displacement, independent action noise and gripper transition timing"
  where: "arXiv and web"
  hits: ["arXiv:2606.05737 Let It Be Simple: One-Step Action Generation for Vision-Language-Action Models", "arXiv:2612.01298 Consecutive Action Chunks Generation for Vision-Language-Action Models", "arXiv:2611.29383 Self-Refining VLA Sampling"]
  open: "Noise-sensitive gripper timing and candidate dispersion are measured. No retrieved experiment independently redraws the complete gripper sequence while preserving both conditional trajectory marginals and scoring task completion."
- query: "One-step multimodal robot action generation, conditional-mean regression and distributional scoring for VLA policies"
  where: "arXiv"
  hits: ["arXiv:2610.07696 ESP: Energy-Score Policy for One-Step Multimodal Action Generation"]
  open: "One-step distributional training is already competitive. The contribution of cross-channel dependence to its success remains unresolved."
- query: "Exogenous target reversal, observation forecasting, action handoff continuity and robot placement under asynchronous inference"
  where: "arXiv and web, targeted primary-paper checks"
  hits: ["arXiv:2612.17132 Real-Time VLAs with World Model Foresight", "arXiv:2611.15491 What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation", "arXiv:2611.41679 Adapting Vision-Language-Action Policies to Moving Objects with Kinematic Residuals"]
  open: "Forecasting, continuity and live velocity correction each provide a plausible alternative explanation of a reversal-aligned timing effect."
refs:
- {id: "arXiv:2610.32102", title: "Coupling Execution Horizon and Sampling Depth in Flow-Matching VLA Policies", url: "https://arxiv.org/html/2610.32102v1", checked: "2026-12-13"}
- {id: "arXiv:2606.05737", title: "Let It Be Simple: One-Step Action Generation for Vision-Language-Action Models", url: "https://arxiv.org/html/2606.05737", checked: "2026-12-13"}
- {id: "arXiv:2612.01298", title: "Consecutive Action Chunks Generation for Vision-Language-Action Models", url: "https://arxiv.org/html/2612.01298v1", checked: "2026-12-13"}
- {id: "arXiv:2611.29383", title: "Self-Refining VLA Sampling", url: "https://arxiv.org/html/2611.29383v1", checked: "2026-12-13"}
- {id: "arXiv:2610.07696", title: "ESP: Energy-Score Policy for One-Step Multimodal Action Generation", url: "https://arxiv.org/html/2610.07696v1", checked: "2026-12-13"}
- {id: "arXiv:2612.17132", title: "Real-Time VLAs with World Model Foresight", url: "https://arxiv.org/html/2612.17132v1", checked: "2026-12-13"}
- {id: "arXiv:2611.15491", title: "What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation", url: "https://arxiv.org/html/2611.15491v1", checked: "2026-12-13"}
- {id: "arXiv:2611.41679", title: "Adapting Vision-Language-Action Policies to Moving Objects with Kinematic Residuals", url: "https://arxiv.org/html/2611.41679v1", checked: "2026-12-13"}
papers:
- id: "arXiv:2610.32102"
  title: "Coupling Execution Horizon and Sampling Depth in Flow-Matching VLA Policies"
  date: "2026-10"
  result: "On π0 LIBERO-Long, reducing sampling depth from ten to two changed success from 81.2% to 78.5% at horizon five and from 86.9% to 90.5% at horizon twenty. Freezing noise reduced deep short-horizon success to 42.3%. Scaling input noise failed to reproduce the interaction."
  assumption: "Solver depth regulates conditional dispersion, and the execution horizon determines whether dispersion helps recovery or produces drift."
  endpoint: "Closed-loop LIBERO and RoboTwin success, physical manipulation and fixed-observation action-cloud geometry."
  open: "Which dependence structure inside a sampled trajectory makes redraw diversity valuable, and whether a compact distilled policy preserves it."
  contradicts: []
- id: "arXiv:2606.05737"
  title: "Let It Be Simple: One-Step Action Generation for Vision-Language-Action Models"
  date: "2026-06"
  result: "At 32 screened transition anchors, the leading gripper-direction peak localized recorded transitions within two steps at 81% for the composed flow map and 88% for the one-step map. The pure-noise control reached 28% on its own anchors."
  assumption: "Conditional action distributions are concentrated for much of a rollout, with localized sensitivity near discrete task transitions."
  endpoint: "Controlled noise steering and gripper-event timing around selected transitions, alongside one-step policy evaluation."
  open: "Whether retaining the marginal gripper transition distribution while breaking its association with arm motion preserves closed-loop success."
  contradicts: []
- id: "arXiv:2612.01298"
  title: "Consecutive Action Chunks Generation for Vision-Language-Action Models"
  date: "2026-12"
  result: "The fixed-context analysis uses 20 independently initialized action chunks per observation and finds localized dispersion peaks near grasping and placement. Attention predicts when to invoke history-guided candidate selection."
  assumption: "Large conditional arm-action dispersion identifies contexts where history-guided selection improves continuity."
  endpoint: "Action dispersion along LIBERO rollouts and history-guided candidate selection."
  open: "The effect of coupling arm motion with the gripper sequence at fixed marginal distributions."
  contradicts: []
- id: "arXiv:2611.29383"
  title: "Self-Refining VLA Sampling"
  date: "2026-11"
  result: "Predict-and-Perturb improved SmolVLA performance by a reported 5.25% across 400 LIBERO episodes. Its episode-level uncertainty achieved failure-detection AUC 0.851."
  assumption: "Some stochastic samples correspond to undesirable interpolations that refinement can suppress."
  endpoint: "LIBERO task completion and episode-level failure detection."
  open: "Whether joint arm–gripper compatibility accounts for consequential differences between individually plausible samples."
  contradicts: []
- id: "arXiv:2610.07696"
  title: "ESP: Energy-Score Policy for One-Step Multimodal Action Generation"
  date: "2026-10"
  result: "With the same action-head architecture and frozen π0.5 backbone, one-step ESP scored 91.8% average and 81.3% Long10 versus ten-step flow at 89.1% and 80.2%. Three training seeds and 2,400 rollouts per head."
  assumption: "A strictly proper distributional score can learn multimodal action generation in a single evaluation."
  endpoint: "Clean LIBERO closed-loop success at five executed actions per ten-action chunk, with separate A100 latency."
  open: "Whether preserving specific cross-channel dependencies is necessary for the one-step result or transfers to a 12M Pi head."
  contradicts: []
- id: "arXiv:2612.17132"
  title: "Real-Time VLAs with World Model Foresight"
  date: "2026-12"
  result: "Fixed-schedule Meta-World success averaged 47.56% with stale observations, 55.91% with forecasts and 60.53% with oracle observations. Physical conveyor picking scored 31/50 versus RTC at 26/50."
  assumption: "Predicting the observation at execution time reduces consequential visual staleness."
  endpoint: "Controlled simulation observation substitutions and physical conveyor picking."
  open: "Visual information versus continuity effects when a measured Pi delay coincides with a reversal."
  contradicts: []
- id: "arXiv:2611.15491"
  title: "What Makes a VLA Reactive? A Study of Execution Strategies for Dynamic Manipulation"
  date: "2026-11"
  result: "The study reports a preferred prediction horizon near one second and finds that continuity-preserving approaches lead. Its static-cylinder timing table reports time to first action of 0.244 s for ABPolicy and 0.339 s for RTC in the listed short-horizon configurations."
  assumption: "Frequent replanning benefits execution when successive chunks join smoothly."
  endpoint: "Dynamic manipulation simulation, three physical tasks and execution timing across scheduling strategies."
  open: "A phase-aligned delay intervention that independently controls visual age and the command discontinuity."
  contradicts: []
```

**Unverified evidence.** The deployed sampler's noise-redraw behavior, frequency of independently changing gripper commands, simulator throughput, task-clustered precision for the proposed intervention, native low-bit CPU head performance, natural deadline-miss exposure and whole-board energy remain unverified. The proposed experiment is a causal screen. Board confirmation and a matched-cost compression result remain separate requirements.