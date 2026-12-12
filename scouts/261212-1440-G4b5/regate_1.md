**K2 — REJECT as written, moderate value.** The revision resolves the original objection. My earlier reason was “a teacher that replans around an earlier mistake can clear the 60% WIN threshold even if onset labels have no value to the student.” The revision now asks “which placement of labels gives the most paired held-out Robot-init board success after the same fine-tune?” Teacher replanning alone cannot win that contest. The remaining reason to reject is that the registered WIN can select a recipe even when a competing placement gives higher board success.

**The decision rule admits the wrong winner.** Suppose approach labels score 90%, boundary labels 82%, feature-gated labels 74%, uniform labels 73%, and extra training alone 70%. Suppose the required comparisons are resolved, the other-family guard passes, and simulation agrees. Boundary WIN fires because it excludes the approach arm from its comparator set. The approach rule also fires. The same evidence directs the team to adopt two different recipes. At the other extreme, “no arm beats (0)” can arise from wide intervals. Retiring teacher labels requires upper bounds that exclude a worthwhile gain for every eligible recipe.

**The proposed search does not identify the last recoverable state.** A student can move the gripper out of reach and then bring it back. Takeovers could succeed at decisions 3 and 7 and fail at decision 5. Bisection can discard decision 7 even with deterministic probes. With two independent draws and per-draw success probability \(p\), the probability of declaring a state recoverable is \(1-(1-p)^2\). A state with only 20% teacher success passes 36% of the time. A valid method contest could evaluate this exact search heuristic, but its selected index cannot support the proposed “local error” versus “bad plan” interpretation. A cheaper rival also follows directly from the literature: spend the search actions on labels in a prespecified late window. TimelyDAgger found 78% post-training success at step 80 versus 42% for immediate takeover on OpenDrawer at equal expert-action budgets. That makes timing alone a live explanation for beating uniform collection. [TimelyDAgger, §V-B and Fig. 8a](https://arxiv.org/html/2609.33157v1)

**The other earlier objections are addressed for the primary endpoint.** Verified board-prefix replay addresses the state mismatch for accepted secondary observations. Action-distance onset now defines only the approach recipe and a secondary read. Restricting the competing windows to the same failing episodes addresses selection on failure. Counting search calls against the budget addresses free teacher compute, provided the approach arm also pays for the teacher actions needed to locate onset. Pairing by cell and clustering by task addresses pseudoreplication. Precision remains unverified: the three seeds share 30 board cells, and agreement in sign on 150 simulated cells cannot establish a board bound or the two-point retention margin. [RoboRecover, Appendix A.2–A.3](https://arxiv.org/html/2609.28952v1) · [LIBERO-RECOVER, §2.1–2.3](https://arxiv.org/html/2609.05178v4)

**The declared budget already rules out this launch.** Collection and five fine-tunes total about **19 GPU-hours** against the charter’s 12-hour cap. At the example budget of 6,000 teacher actions, five actions per decision and 60 failing episodes leave an average of **20 teacher decisions per episode** for all probes and retained labels combined. A takeover probe can consume multiple decisions. The 450 scheduled board episodes also cover only Robot-init, leaving the other-family retention test uncosted.

```gate
gate:
- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: ""
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused the prior Robot-init failure, expert-takeover, recoverability and replay searches, and the E-0024/E-0027/E-0028/E-0029 records. Revision-only queries covered 'last recoverable state bisection expert takeover timing label allocation hindsight DAgger' and 'TimelyDAgger Bridge PCA FTA OpenDrawer 42 78 takeover timing expert actions'. Followed the solvability-aware takeover result to RoG-DAgger §3."
  nearest: "TimelyDAgger, arXiv:2609.33157, Algorithm 1 and Fig. 8a. RoG-DAgger, arXiv:2608.24525, §§3.2–3.4. E-0029 promoted the current head, with 21/30 Robot-init successes. E-0027 held after π0.5 solved 5/8 older-head board failures from reset. E-0024 held on the pose contrast. E-0028 abandoned its first-command proxy."
  shown: "TimelyDAgger compared takeover times at matched expert-action budgets and measured trained-policy success on ManiSkill OpenDrawer. Its adaptive comparator updates thresholds from completed interventions and trains on successful expert suffixes. RoG-DAgger already uses rollout solvability to time intervention in CARLA and reports improved closed-loop driving with a bundled method. Neither tests a π0.5 probe budget against approach, uniform and adaptive gating on this deployed student's held-out Robot-init board cells. The internal experiments did not allocate training labels."
  open: "Does the downstream board gain from episode-specific takeover probes repay the labels spent locating intervention states, relative to a cheap late window, early approach labels, uniform collection and adaptive feature gating?"
  reason: "Boundary WIN omits the approach arm, allowing both adoption rules to fire. A fixed late window could also beat uniform and feature gating while yielding more training labels than bisection. Nonmonotone takeover success invalidates the last-recoverable interpretation. The stated 19 GPU-hours exceed the 12-hour cap before board feasibility is considered."
  contribution: "A resolved win changes where this project spends π0.5 actions on Robot-init. An upper bound excluding a useful advantage over cheaper placements would retire boundary search for this head and budget."
  repair: "Use one selection rule covering all eligible recipes, with an explicit inconclusive outcome and a useful-gain bound for retirement. Compare the paid search with a prespecified late window. Define an implementable probe rule and charge all suffix and onset-discovery actions. Preserve TimelyDAgger's adaptive feedback and successful-suffix training, identifying any feature substitution. Fit training and retention evaluation within the approved budgets and establish attainable paired board precision."
```

```searches
searches:
- date: "2026-12-12"
  query: "last recoverable state bisection expert takeover timing label allocation hindsight DAgger; TimelyDAgger Bridge PCA FTA OpenDrawer; solvability-aware takeover pre-takeover supervision"
  where: "Web search and primary arXiv methods"
  found: ["arXiv:2609.33157", "arXiv:2608.24525"]
  conclusion: "Both fixed-time and adaptive takeover have downstream training comparisons. Rollout-based solvability already guides takeover in driving. The paid boundary-search comparison on board Robot-init remains open."
refs:
- {id: "arXiv:2609.33157", title: "TimelyDAgger: Timing-Aware Expert Querying for VLA Policy Improvement", url: "https://arxiv.org/html/2609.33157v1", verified: true, checked_at: "2026-12-12"}
- {id: "arXiv:2608.24525", title: "RoG-DAgger: Rollout-Guided Post-Training for End-to-End Driving", url: "https://arxiv.org/html/2608.24525v1", verified: true, checked_at: "2026-12-12"}
papers:
- id: "arXiv:2609.33157"
  result: "OpenDrawer Grasp-OOD post-training success rose from 42% at immediate takeover to 78% at step 80 with matched expert actions and training settings."
  assumption: "The adaptive method has policy bridge features and feedback from completed expert interventions."
  endpoint: "Closed-loop success after fine-tuning."
  open: "Whether episode-specific paid probes outperform a fixed late window or adaptive feature gating on board Robot-init."
- id: "arXiv:2608.24525"
  result: "Solvability-aware takeover, expanded expert plans and field-of-view alignment together improved B2D success by 6.2 percentage points over the SimLingo starting policy."
  assumption: "A privileged driving expert and kinematic rollouts can assess feasible corrective plans."
  endpoint: "Closed-loop CARLA driving score and success."
  open: "Value of purchasing stochastic VLA takeover probes when every probe displaces a manipulation training label."
```