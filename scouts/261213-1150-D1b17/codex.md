```gaps
gaps:
- title: "Can the visible result of a completed subgoal derail a compact policy even when it cannot obstruct the next skill?"
  root_question: "On native long-horizon manipulation tasks, can correcting the visual appearance of completed work recover at least five percentage points of full-task success beyond the maximum recoverable by eliminating collisions with that work?"
  contribution: "A positive result would establish a boundary of the physical-clearance account of skill composition. Designers of compact whole-task policies would have evidence to prioritize visual invariance to valid earlier placements before investing in geometric handoff repair."
  source_type: "bridge (our observation x a paper's account)"
  source: |
    Goal P, P1 rank 1 (BCall), and Goal A / D1.
    arXiv:2611.32245 §II, Fig. 2a. Across 640 re-homed π0.5 handoffs, hiding displaced objects gained 1.7 pp while restoring their physical state gained 10.0 pp. Removing this source eliminates the specific collision-dominance rival and its intervention.
    arXiv:2610.10810 §V. Scene restoration plus recovery raised BOSS-44 chain success from 7.6% to 26.5%. Removing this source eliminates the strongest demonstrated alternative practice of repairing displaced scene state.
    stage2/observations.md:3. The 12M board head scored 62.9% on LIBERO-10 against π0.5's 81.0% in simulation on the same cells. Removing this observation eliminates the evidence that the long-horizon deployment gap warrants priority. The 18.1-point difference mixes hardware and policy effects.
    stage2/observations.md:15, E-0032. The strongest measured Plus LIBERO-10 simulation control C scored 60.0% on 105 cells. Adding recovery segments scored 58.1%. Removing this observation eliminates the measured 42-failure budget and the appropriate existing control.
    stage2/observations.md:13, G4b5 K1. Board comparisons have 28–35% discordance and substantial task clustering. Removing this record would permit an unjustified claim that a five-point deployment comparison is decisive in one cycle.
  first_pass: |
    Stage 1 proposed independently modifying the rendering and suppressing contact. The second source makes the attainable precision and incidence of eligible failures central. I also found that the original visual WIN could arise entirely through collision avoidance. The repaired estimand charges every potentially collision-mediated baseline failure to the rival, even if the visual intervention rescues it.
  thesis: "D1 and G-9. Establish whether the physical workspace account of skill composition also explains the limiting errors of a Pi-class whole-task action head."
  hypothesis: |
    A head trained on a narrow distribution of successful first placements can use their appearance as a cue for the successor action. A valid but unfamiliar first placement can consequently divert the successor before physical interaction with that object. Rendering the prior placement at a familiar, predicate-equivalent pose should increase full-task completion even after granting a clearance-only intervention perfect recovery of every baseline failure involving the completed object. Predicted excess is at least 5 pp across the full 105-cell panel.
  rival: |
    The strongest competing account is the policy-specific swept-volume mechanism of arXiv:2611.32245. Apparent sensitivity to the previous placement can arise because a different image induces a path that avoids an actual obstruction. Under the pure collision account, visual intervention cannot outperform an oracle credited with rescuing every baseline failure exposed to the relevant contact. The predicted excess is at most zero.
    A separate rival is that any image edit perturbs an unstable flow sample and occasionally rescues a trajectory. An equally sized, predicate-preserving noncanonical visual edit controls for generic disruption.
  estimand: |
    For each original cell i, let B_i be native baseline success and V_i be success under canonical rendering. Let C_i indicate a failed baseline continuation with any potentially consequential contact involving the completed object. Define H_i = max(B_i,C_i), the success of a deliberately optimistic collision-removal oracle. Noneligible cells retain the baseline outcome in every arm.
    Primary estimand Δ = mean(V_i - H_i) over all 105 cells.
    This is a lower bound on the canonical visual intervention's advantage over any remedy whose only causal action is to prevent the completed object's subsequent obstructing contacts along the original execution. Its scope excludes geometric interventions that proactively change the robot's initial pose or the successor trajectory for other reasons.
  poc: |
    Suite v1 simulation, with the frozen E-0032 C checkpoint as the strongest measured Plus LIBERO-10 comparator. Reproduce the incumbent's original settings and verify the E-0032 scorer, normalization, instruction source, action indexing and async queue behavior before branching. Retain the charter incumbent as a reference if C and the deployed checkpoint differ.
    First inspect baseline trajectories for all 105 cells. Identify the first stable, completed placement whose predicate must remain true, where subsequent manipulation has a distinct target. Require the hand to have detached and the object to have settled. Record the physical contacts, including indirect interactions through manipulated objects and supports, until termination. Treat ambiguous contact cases conservatively as exposed. The eligible number is unknown. At least six baseline failures free of these contacts are necessary for a five-point positive result. Check their distribution across tasks before spending GPU time on interventions.
    From each eligible saved state, restore identical physics, the two-frame observation history, queue, sampler state and remaining episode budget. Run the native continuation, a renderer-only canonical placement drawn from an independently fixed successful demonstration of the same task, and a renderer-only noncanonical edit matched for projected displacement. Both edited poses must satisfy the original predicate and preserve target visibility, geometric plausibility and the identity of the completed object. Use the same two-camera rendering convention. Exclude edits that reveal an otherwise occluded successor target or obscure required contact cues. Check identical-render restoration against the uninterrupted continuation.
    Score native environment completion, including preservation of all final predicates. Record first changed action, pre-contact wrist trajectory, successor target approached, contacts, final predicate vector and timing. Simulator state is available exclusively to the diagnostic intervention.
    The first screen uses existing traces where sufficient, then a capped pilot of eight eligible cells to measure continuation cost and restoration reliability. At most three continuations per eligible cell, no policy training, capped at 12 GPU-hours and four wall-clock hours on the authorized lanes. The measured pilot determines whether the entire panel fits. Preserve the full denominator and stop with a feasibility result if it cannot be completed.
  win_kill: |
    WIN requires Δ ≥ +5 pp with a paired task-cluster 95% lower bound above zero, plus a positive canonical-versus-matched-edit contrast with its lower bound above zero. Use Suite v1 clustering and simultaneous inference for the two contrasts. A valid WIN directs subsequent Pi-head development toward invariance to incidental completed-object pose, retaining the completion relation and the geometry needed for the next operation.
    KILL the proposed five-point advantage over the conservative oracle if the upper bound on Δ is below +5 pp. This retires that particular superiority claim on the measured panel. It cannot establish that all remaining failures are collisions because the oracle is intentionally generous. A canonical arm indistinguishable from the matched edit leaves the specific familiarity mechanism unresolved. A wide interval is inconclusive.
    Counterexample to stage 1: suppose twelve failed cells involve an obstruction, canonical rendering routes around nine, and suppression of direct arm contact rescues only two because carried-object collisions remain. The original +7/105 visual advantage could pass its five-point criterion under entirely physical obstruction. Under the repaired rule the oracle receives all twelve rescues, so even with no losses Δ = -3/105. The magnitude clause fails and the lower-bound clause cannot pass.
    Counterexample after repair: suppose seven collision-free failures are rescued solely by random action perturbation, with no baseline successes lost. Δ can exceed five points when there are zero collision-exposed failures. If the matched edit rescues the same seven, the canonical-specific contrast is zero and its lower-bound clause fails. A systematic visual effect that depends on a different image property than familiarity remains possible. Restrict the primary claim to the advantage of the tested visual correction over collision-only repair.
    Cheapest existing controls are identical-render snapshot replay, demonstration-valid placement checks and the matched noncanonical edit. A replay mismatch is an implementation issue. A gain confined to collision-exposed cases is compatible with published geometric repair. A valid excess on the conservative estimand establishes the proposed boundary.
  arithmetic: |
    E-0032 C has 63/105 successes and 42 failures. Five points require at least six net cells. If c baseline failures are credited to the collision oracle, a WIN requires at least c+6 net additional visual successes over baseline. Fewer than six contact-free eligible failures makes the proposed margin impossible on this panel.
    A paired cell-level approximation gives SE = sqrt((d-Δ²)/105), with d the discordance fraction between V and H. At d = 0.10 and Δ = 0.05 the nominal 95% half-width is 6.0 pp. At d = 0.20 it is 8.5 pp. These are planning calculations before task clustering. With six favorable discordances and no adverse ones, a two-sided independent sign test gives p = 0.03125, but concentration within a few tasks can erase that evidence. Use the actual task allocation and attainable cluster-bootstrap bounds in the initial feasibility check. A nominal six-cell effect alone is insufficient evidence.
    The published +1.7 and +10.0 pp come from view and world resets on re-homed π0.5 LIBERO-Goal skill pairs. They provide rival predictions, not expected effect sizes for this student. The observed 28–35% board discordance is between different heads and is not an estimate for these snapshot interventions.
    Every executed arm uses the same 9.5M INT8 encoder and 12M head, four flow evaluations per decision and one E8 execution schedule. Raw encoder weights are approximately 9.5 MB. Head weights would occupy 48 MB at FP32 or 24 MB at FP16, with storage precision unverified. Policy FLOPs are identical across arms. Renderer editing, snapshot restoration and contact logging are charged to the simulation screen. No extra deployable preprocessing or memory is assumed. The oracle is an analytical bound with zero policy evaluations.
    At the worst-case 315 continuations, 12 GPU-hours permits 137 GPU-seconds per continuation before baseline regeneration or other overhead. Actual continuation time and snapshot availability require the pilot. Board confirmation of any later deployable method is separate. The recorded 87 s median per LIBERO-10 episode implies approximately 5.1 board-hours for two 105-cell arms before overhead, while G4b5 K1 shows that this budget alone cannot resolve a five-point recipe difference.
leads:
- "Independent stage-2 lead, G-0001 and arXiv:2611.13311: distinguish persistent solver bias from closed-loop amplification of zero-mean integration error. A direction-reversed correction around a converged flow reference could separate them, but I could not verify that the reference forecast stays on the same action mode or that the contrast excludes ordinary policy sensitivity. The existing one-versus-four-step board interval already contains zero."
- "A deployable consequence of the handoff hypothesis would be predicate-preserving variation of completed-object appearances during head training, with unchanged physical action labels only where swept geometry is unaffected. Its necessary damage incidence, valid relabeling support and superiority to existing visual augmentation remain unverified. It is premature as a method contest."
```

```searches
searches:
- query: "LIBERO-10 list tasks libero_10 BDDL both basket mug microwave moka pot living room site:github.com LIBERO benchmark task map"
  where: "GitHub, official LIBERO repository"
  hits: ["Lifelong-Robot-Learning/LIBERO libero_suite_task_map.py", "LIBERO libero_10/tasks_info.txt"]
  open: "The task list establishes candidate multi-placement tasks. It does not establish how many of the project's 105 cells reach a valid, contact-free handoff."
- query: "2026 December VLA manipulation visual distractors colliders ghost rendering counterfactual masking skill seam object shift BOSS VLA occlusion robot placement LIBERO long"
  where: "Web search and arXiv"
  hits: ["arXiv:2611.32245 VLAs Execute, Code Recovers: 3D Skill Envelopes Bridge the Compositional Gap in Agentic Manipulation", "arXiv:2609.24350 LIBERO-VPro: Benchmarking Closed-Loop Visual Robustness of Robotic Foundation Models"]
  open: "The retrieved work does not bound the gain from visual correction after granting the collision explanation every exposed baseline failure."
- query: "LIBERO visual physical distractor obstruction robot VLA paired same simulator state counterfactual masking object relevance contact 2026 December StageCraft"
  where: "Web search, arXiv and OpenReview"
  hits: ["arXiv:2603.20659 StageCraft: Execution Aware Mitigation of Distractor and Obstruction Failures in VLA Models", "arXiv:2609.24350 LIBERO-VPro: Benchmarking Closed-Loop Visual Robustness of Robotic Foundation Models", "LIBERO-Occ: Evaluating and Improving Vision-Language-Action Models"]
  open: "Initial scene modification and manipulation-region occlusion do not settle the effect of retaining a completed goal while changing only its appearance."
- query: "2026 LIBERO-Plus long-horizon flow action head 1 4 steps robot action numerical error initial noise direction phase integration trajectory solver locally stable execution numerical bias"
  where: "Web search and arXiv"
  hits: ["arXiv:2611.13311 One Trajectory, Two Requirements: Accuracy and Local Stability in Euler Sampling for Flow Matching Policies"]
  open: "Numerical error and local stability have different step requirements. Their separate contributions to this student's closed-loop losses remain unidentified."
- query: "after:2026-12-13 handoff causal occlusion prior skill LIBERO robot Raspberry Pi long horizon edge VLA"
  where: "Web search"
  hits: []
  open: "No verified result newer than the frontier refresh superseded the relevant Pi-class comparison."
refs:
- {id: "LIBERO-task-map", title: "LIBERO/libero/libero/benchmark/libero_suite_task_map.py", url: "https://github.com/Lifelong-Robot-Learning/LIBERO/blob/master/libero/libero/benchmark/libero_suite_task_map.py", checked: "2026-12-13"}
- {id: "arXiv:2609.24350", title: "LIBERO-VPro: Benchmarking Closed-Loop Visual Robustness of Robotic Foundation Models", url: "https://arxiv.org/abs/2609.24350", checked: "2026-12-13"}
- {id: "arXiv:2603.20659", title: "StageCraft: Execution Aware Mitigation of Distractor and Obstruction Failures in VLA Models", url: "https://arxiv.org/abs/2603.20659", checked: "2026-12-13"}
papers:
- id: "arXiv:2609.24350"
  title: "LIBERO-VPro: Benchmarking Closed-Loop Visual Robustness of Robotic Foundation Models"
  date: "2026-09"
  result: "Approximately 196,000 simulated episodes and 200 physical rollouts across six models show substantial sensitivity to disrupted local interaction evidence and familiar spatial priors, alongside resilience to some object occlusions."
  assumption: "Controlled changes to available visual evidence reveal which observations a policy depends on during execution."
  endpoint: "Closed-loop robustness over 3,296 task-condition cases and physical Franka rollouts."
  open: "Whether canonicalizing completed-object appearance can rescue native long-horizon failures beyond the maximum attributable to subsequent obstruction."
  contradicts: ""
- id: "arXiv:2603.20659"
  title: "StageCraft: Execution Aware Mitigation of Distractor and Obstruction Failures in VLA Models"
  date: "2026-03"
  result: "The authors report a 40-percentage-point absolute improvement across three physical task domains through VLM-directed initial scene manipulation."
  assumption: "Rollout videos and outcomes reveal which environmental impediments to remove before execution."
  endpoint: "Executed manipulation success in three real-world domains and RLBench simulation."
  open: "Whether a completed placement that must remain physically intact can be corrected through its visual representation alone."
  contradicts: ""
unverified:
- "The number and task distribution of contact-free eligible failures on the 105-cell panel, including whether indirect contacts can be classified conservatively."
- "Availability and fidelity of saved simulator snapshots, demonstration poses and synchronized two-camera counterfactual rendering."
- "Whether E-0032 C is the exact deployed LIBERO-10 checkpoint, and whether the historical 62.9% board result used that checkpoint."
- "Actual continuation runtime, exact head storage precision, FLOPs and energy. The cost calculations are feasibility bounds."
- "The full experimental details of LIBERO-Occ and the numerical-solver paper's proposed closed-loop implications. Neither supports a claimed result here."
```