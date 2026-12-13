**K1 — REJECT, strong question.** The proposed WIN can arise from a geometric release rule without any learned slowdown trigger.

**K2 — PARK, strong question.** The controlled gripper intervention distinguishes harmful visual input from an already committed opening. Whether enough eligible, informative events exist remains unresolved.

### Evidence behind the decisions

**K1.** [GAP, §§4.1–4.3 and Table 1](https://arxiv.org/html/2602.12032v1) identifies motion transitions using position, orientation and gripper opening changes. On Meta-World pick-place, GAP achieves 94.2% versus 86.4% for proprioceptive masking and 91.8% for vision alone. That establishes a credible training remedy for modality imbalance. It leaves the proposed slowdown trigger untested. The citation for [REMAC, §4.1](https://arxiv.org/html/2601.20130v1) also needs correction. [2512.05964](https://arxiv.org/html/2512.05964v1) is Training-Time Action Conditioning.

The decisive problem is that extrapolating a proprioceptive trajectory can change inferred hand–target alignment and the arm commands subsequently executed. Consider a policy that opens when its predicted terminal hand position enters a learned placement region. It never tests for deceleration. The following hypothetical hazards satisfy K1's numerical WIN rule.

| Branch | Release hazard |
|---|---:|
| B0 recorded reversal | 70% |
| B1 continued motion | 45% |
| B2 target stops | 65% |
| B3 extrapolated arm inputs | 45% |
| B3c comparable edit preserving inferred alignment | 68% |
| B4 fresh chunk | 67% |
| B5 zero delay | 69% |

With sufficient precision, the 25-point B0−B3 difference clears WIN. Matching edit magnitude does not match the induced change in inferred terminal alignment. Moreover, WIN requires neither a B0−B1 reversal effect nor a B5 exclusion, and counts correct releases alongside premature ones. The proposed evidence cannot select proprioceptive retraining over geometric correction.

**K2.** [VLALagBench, Appendix E](https://arxiv.org/html/2611.03103v2) reports 73.0% near-static release success under continuous execution at 120 ms versus 99.5% under lazy execution. In 36/54 failures the opening command occurred far from the box. [Event-triggered π0.5, §VI-B](https://arxiv.org/html/2609.22587v1) achieves 85% on displaced-plate placement versus 60% for the best fixed gap and 40% for RTC, with 20 trials per arm. [LIBERO-MAX, Appendix G](https://arxiv.org/html/2609.36518v1) preserves prefixes within each paired event comparison across 14,400 pairs, while cadence changes can alter the prefix across configurations.

K2 isolates a comparison those results leave open. A geometric visual cue could produce its WIN, but that would still establish its stated controlled visual effect. It would not establish that reducing visual freshness improves deployment, or that the policy recognizes a reversal. Those distinctions matter when interpreting the result.

**Feasibility.** E-0037's 38/49 measures exposure conditional on failure. Neither that fraction nor TurboVLA's 17/34 estimates the requested event hazard. E-0041's audited KILL establishes weak post-miss takeover benefit, with the upper bound at +8.5 pp. Its 121 eligible misses cannot establish eligibility for either pre-release intervention. The packet contains no corresponding raw trajectories, policy input code or paired intervention outcomes.

For K1, the proposed 300-event approximation at discordance 0.30, effect 0.15 and design effect 1.8 gives a projected 95% half-width of 8.0 pp. The seven branches and four seeds require 8,400 rollouts, allowing 5.14 GPU-seconds per rollout at the full cap. Neither projection resolves its identification problem.

For K2, at 200 pairs, discordance 0.20 and an effect of 0.20, the projected independent-cell half-width is 5.5 pp. Adding 0.10 between-task effect SD under the proposed ten-task approximation gives approximately 9.6 pp. A 20-point effect would barely clear the 10-point threshold. Actual task-cluster precision and eligibility must therefore be measured together. The 11 GPU-hour confirmation allowance permits 198 GPU-seconds per eligible pair, including rejected starts.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: strong
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "2026-12-13 reused searches.jsonl 292–296, including 'imitation policy gripper release triggered by end-effector stopping proprioception shortcut causal confusion manipulation' and 'action chunk inpainting prefix conflict sudden target direction change gripper artifact real-time chunking failure 2026'. Live extension 2026-12-13: robot policy gripper deceleration end effector braking release cue masked prefix action inpainting manipulation after:2026-12-12. Checked GAP and REMAC full methods and Training-Time Action Conditioning."
  nearest: "arXiv:2602.12032 §§4.1–4.3, §5.2 Table 1; arXiv:2601.20130 §4.1; E-0037 done, unaudited measurement; E-0036 abandoned development probe; E-0035 audited HOLD; C-0047 hypothesized; C-0056/E-0041 audited KILL, G-0016."
  shown: "GAP uses motion-phase segmentation and training-time gradient adjustment. Meta-World pick-place success 94.2% versus masking 86.4% and vision-only 91.8%. REMAC addresses perception-execution mismatch. E-0036 finds 47.5% versus 50% for release commitment versus E8 on 40 development cells. E-0037 establishes failure-conditioned clustering. E-0041 rules out a 10 pp unconditional post-miss takeover benefit here. Its revival conditions concern prospective teacher selection or continued receptacle motion, neither invoked here."
  open: "Whether arm deceleration itself causes off-support opening at matched present pose, estimated placement geometry, executed arm path, visual evidence and prefix, and whether this accounts for a reversal-specific excess."
  reason: "A terminal-position release rule with no slowdown detector can yield B0/B1/B2/B3/B3c/B4/B5 hazards of 70/45/65/45/68/67/69%. Extrapolation changes inferred terminal alignment or subsequent arm motion, while a same-size edit can preserve alignment. All numerical WIN clauses pass given a sufficiently narrow interval. B1 and B5 are unconstrained by WIN. Counting all releases also permits suppression of correct openings to win. The estimated 8 pp half-width at 300 events is conditional on assumed discordance and clustering. Velocity-bearing inputs and unit records are missing in packet. The design failure is decisive independently of those unknowns."
  contribution: "Establishing a causal self-motion shortcut in static-trained placement would redirect dynamic-policy training toward modality dependence, while a valid exclusion would retire that explanation for this head and prioritize perception or execution correction."
  repair: "Demonstrate an independently editable self-motion signal at fixed current geometry and prefix. Hold executed arm commands fixed, score off-support first release, and require a genuine reversal excess plus discrimination against geometric alignment and stale execution. If velocity is inseparable from the prefix or pose, replace the causal attribution with a matched-cost training contest against GAP and the strongest eligible geometry-aware remedy. Correct the REMAC citation."
  accept_if: "Re-gate only after the repaired contrast excludes the terminal-position counterexample on implementable head inputs and its paired task-cluster precision is priced."

- id: "K2"
  verdict: PARK
  class: strong
  pattern: ""
  parent: ""
  missing: "One feasibility fact: can the proposed ten-task controlled gripper comparison resolve a 20 pp effect against the 10 pp threshold within the cap? Use the E-0035 N timestamp and queue census plus the reserved ≤1 GPU-h paired replay pilot to measure task-specific eligible yield, executable post-turn commands, replay fidelity, discordance, task variation and collection time including rejected starts. Proceed if these support a projected task-cluster half-width below 10 pp within 11 remaining GPU-h and four hours total, with meaningful episode coverage. Retire the D2 explanation if informative updates arrive too late or coverage precludes the claimed aggregate impact. Hold the screen if measured precision or throughput fails the cap."
  searched: "2026-12-13 reused searches.jsonl 288, 'site:arxiv.org dynamic VLA direction reversal moving object changes direction counterfactual motion reversal robot action chunking displacement reactive policy LIBERO-MAX', and 291, 'site:arxiv.org VLA robot visual perturbation counterfactual gripper pose intervention proprioception placement reliance target position arm height role manipulation 2026'. Also reused 2026-12-12 search 29 on VLALagBench post-grasp placement and release. Live extensions 2026-12-13: VLA robot gripper channel swap counterfactual receptacle rendering frozen arm replay opening after:2026-12-12; robot imitation manipulation action transplant gripper only counterfactual visual target swap holding arm trajectory fixed release cause opening VLA."
  nearest: "arXiv:2611.03103v2 Appendix E; arXiv:2609.22587 §VI-B Table II and Fig. 5; arXiv:2609.36518 §4.6 and Appendix G; E-0037 done, unaudited; E-0035 audited HOLD; E-0040 feasibility done; C-0056/E-0041 audited KILL, G-0016."
  shown: "VLALagBench finds near-static DynamicVLA release success of 73.0% continuous versus 99.5% lazy at 120 ms and 36/54 early-opening failures. Event-triggered pi0.5 achieves 85% versus 60% best fixed gap and 40% RTC on 20 physical displaced-plate trials per arm. LIBERO-MAX tests 18 cadence settings on 800 pairs each. E-0035 N scores 61.5% versus 54.5% base, difference +7 [-2,+16] pp. E-0041 post-miss teacher rescue is +3 [-2,+8.5] pp. G-0016 revival conditions apply to post-release takeover, a different intervention."
  open: "Among eligible F3 N cells, does truthful post-turn target imagery increase executed off-support first releases by more than 10 pp relative to continued-motion imagery through the gripper channel alone, under the truthful executed arm trajectory?"
  reason: "A purely queued opening or arm-only correction cannot generate the controlled difference if queue, replay, rendering and first-command-divergence checks hold. A position-sensitive visual opening rule can generate it and is within the stated hypothesis. No existing comparison resolves this effect. The 38/49 failure-conditioned observation supplies neither eligibility nor paired variance. At 200 pairs, assumed q=0.20, d=0.20 and between-task SD=0.10 give a projected ten-task half-width near 9.6 pp. Required half-width is below 10 pp for that planning effect. Confirmation permits 198 GPU-seconds per eligible pair including rejected starts. Actual attainable precision, coverage and throughput are missing in packet. A positive controlled effect would justify release-specific supervision, without establishing a deployment advantage for stale imagery."
  contribution: "Demonstrating that an accurate target update causally increases premature opening under fixed transport would identify a limit of freshness-based execution remedies and motivate counterfactual release supervision, while a bounded null would retire that intervention rationale for this head and event population."
  repair: "Measure the joint feasibility condition on development units before committing confirmation resources. Preserve the controlled visual-effect interpretation and report the eligible population's maximum aggregate contribution separately."
  accept_if: "Re-gate after the census and paired pilot demonstrate executable informative updates, faithful replay, sufficient coverage and resolvable task-cluster precision within the stated cap."
```

```searches
searches:
- date: "2026-12-13"
  query: "robot policy gripper deceleration end effector braking release cue masked prefix action inpainting manipulation after:2026-12-12"
  where: "Web and primary arXiv methods"
  found: ["arXiv:2602.12032", "arXiv:2601.20130", "arXiv:2512.05964"]
  conclusion: "No newer direct slowdown-trigger intervention surfaced. REMAC is 2601.20130. The existing 2512.05964 REMAC attribution is incorrect."
- date: "2026-12-13"
  query: "VLA robot gripper channel swap counterfactual receptacle rendering frozen arm replay opening after:2026-12-12; robot imitation manipulation action transplant gripper only counterfactual visual target swap holding arm trajectory fixed release cause opening VLA"
  where: "Web and arXiv full text"
  found: ["arXiv:2611.03103v2", "arXiv:2609.22587", "arXiv:2609.36518"]
  conclusion: "No matched gripper-only visual intervention on reversal-linked off-support release surfaced."
refs:
- id: "arXiv:2601.20130"
  title: "Real-Time Robot Execution with Masked Action Chunking"
  url: "https://arxiv.org/html/2601.20130v1"
  verified: true
  checked_at: "2026-12-13"
- id: "arXiv:2512.05964"
  title: "Training-Time Action Conditioning for Efficient Real-Time Chunking"
  url: "https://arxiv.org/html/2512.05964v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2601.20130"
  title: "Real-Time Robot Execution with Masked Action Chunking"
  date: "2026-01"
  result: "Identifies intra-chunk inconsistency and introduces masked action chunking with prefix-preserved sampling. See §4.1."
  assumption: "Executed actions can misalign with current perception during asynchronous inference."
  endpoint: "Real-time robot execution under inference delay."
  open: "Whether prefix mismatch causes opening at target reversal independently of estimated arm geometry and motion history."
- id: "arXiv:2602.12032"
  title: "When would Vision-Proprioception Policies Fail in Robotic Manipulation?"
  date: "2026-02"
  result: "§§4.1–4.3 use position, orientation and gripper changes for phase estimation. Table 1 Meta-World pick-place success is 94.2% GAP, 86.4% masking, 91.8% vision-only and 78.4% concatenation."
  assumption: "Phase-specific proprioceptive gradient adjustment improves visual utilization."
  endpoint: "Simulation and physical manipulation success."
  open: "Whether deceleration itself causes premature release on reversing targets at fixed geometric evidence."
```