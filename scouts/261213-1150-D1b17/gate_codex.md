**K1 — PARK, strong.** The collision-only upper bound makes this a genuinely discriminating question. The unresolved issue is whether enough eligible failures exist across independent tasks.

**K2 — REJECT, moderate.** The proposed adoption rule can select a history-dependent head even when a cheaper, history-free alternative performs better. The published component ablation makes this a substantive rival.

```gate
gate:
- id: "K1"
  verdict: PARK
  class: strong
  pattern: ""
  parent: ""
  missing: "Does the incumbent have enough contact-free, editable failures across tasks to resolve the proposed advantage within budget? Cheapest measurement is a feasibility census of the 105 existing C trajectories, supplemented by the proposed eight-cell replay pilot where traces are insufficient. Construct the optimistic paired outcome vector from eligible contact-free failures, compute its simultaneous task-cluster bounds, and price the complete replay schedule. Advance if +5 pp and positive simultaneous lower bounds are attainable within the cap. Retire this panel if even the optimistic vector fails or the required continuations exceed the cap."
  searched: "2026-12-13 reused searches.jsonl:297 'robot manipulation learned policy reversible subgoals, handoff capability regions, and successor clearance on LIBERO', :298 'BOSS observation-space shift at long-horizon skill seams and scene restoration', :301 '2026 December VLA manipulation visual distractors colliders ghost rendering counterfactual masking skill seam object shift BOSS VLA occlusion robot placement LIBERO long', :302 'LIBERO visual physical distractor obstruction robot VLA paired same simulator state counterfactual masking object relevance contact 2026 December StageCraft'. Live extension through 2026-12-13 'LIBERO completed subgoal pose visual canonicalization residual object contact-only manipulation after:2026-12-12'. Opened arXiv:2611.32245v2 §II and 2610.10810v1. Searched internal indexes, HISTORY, claims, graveyard and outcomes for handoff, collision, re-homing, scene restoration, completed object, subtask and LIBERO-10."
  nearest: "arXiv:2611.32245v2 §II Fig. 2a, https://arxiv.org/html/2611.32245v2; arXiv:2610.10810v1 §V, https://arxiv.org/html/2610.10810v1; C-0054 / E-0032 audited HOLD, inconclusive; C-0057 / E-0042 done, E-0043 abandoned for insufficient exposure on a different dynamic task."
  shown: "The closest causal experiment reports 'hiding residue from the renderer while keeping physical colliders intact' on 640 matched, re-homed frozen π0.5 LIBERO-Goal handoffs. View reset gained 1.7 pp and world reset gained 10.0 pp. Its 64 ordered pairs have disjoint targets. BOSS-44 restoration plus recovery raised chain success from 7.6% to 26.5% while changing physical and visual state together. Neither comparison preserves a required earlier placement in a native whole-task Pi student. E-0032 measured 63/105 successes for C versus 61/105 for base and R. Its recovery comparison was −1.9 pp [−10.7,+7.1]. It establishes the failure budget, without identifying eligible handoffs."
  open: "Can predicate-preserving visual canonicalization improve native Plus LIBERO-10 full-task success by five points beyond an oracle credited with every potentially contact-mediated failure, while also beating a matched noncanonical edit?"
  reason: "The strongest objection is that visual editing could simply route the robot around an obstruction. The proposed oracle handles that objection under its explicitly restricted causal scope. For any contact-prevention-only remedy that leaves execution unchanged until a relevant baseline contact, a contact-free baseline failure cannot become a success. Every other cell is already credited optimistically by H. Thus the remedy's success is bounded above by H cellwise. The result would genuinely limit the collision-only explanation, although it would not establish familiarity as the visual mechanism or defeat proactive geometric replanning. The binding uncertainty is exposure. Let f be eligible contact-free failures. The maximum possible Δ is f/105, so f must be at least six. With ten equally resampled task clusters and k tasks carrying all favorable differences, the probability of resampling none is ((10−k)/10)^10. At k=3 this is 2.82%, already defeating a positive ordinary percentile lower bound even with no losses. At k=4 it is 0.605%, permitting a positive lower bound under a two-contrast Bonferroni percentile screen in the optimistic case. Actual adverse differences can substantially worsen precision. Task-level contact records and replay snapshots are missing in packet. The projected 315-continuation ceiling permits 137.1 GPU-seconds each before regeneration, logging and pilot overhead. If 105 full baseline regenerations cost the same as continuations, that falls to 102.9 seconds per execution. E-0042's dynamic replay costs cannot establish L10 timing. A valid loss retires the five-point superiority claim for this correction on this panel, leaving other visual mechanisms open."
  contribution: "A positive result would establish that preserving completed work visually can matter more to compact whole-task manipulation than eliminating every subsequent obstruction attributable to that work, changing whether students should be trained for placement invariance or prioritized for collision repair."
  repair: "Obtain the feasibility census and measured replay costs. Preserve the narrow contact-prevention interpretation and verify that baseline contact logging includes indirect causal paths while excluding intrinsically necessary static support contacts that cannot obstruct the successor."
  accept_if: "Re-gate after the census demonstrates attainable simultaneous bounds for both contrasts, faithful snapshot replay and a fully charged schedule within 12 GPU-hours and four wall-clock hours."

- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "2026-12-13 reused searches.jsonl:209 'LIBERO-Plus long-horizon progress conditioning, perceptual aliasing, action-history memory and student-state velocity distillation', :305 'past-token prediction long-context robot policy history diffusion policy fails to use history', :309 'ActMem-VLA abstract (arXiv:2609.37307)', :310 'DAgger imitation gap student weaker perception than teacher partial observability history helps student memoryless expert distillation robot 2026'. Live extension through 2026-12-13 'executed action history compressed student imitation learning DAgger VLA LIBERO after:2026-12-12' and 'ActMem-VLA github action memory code release history ablation'. Opened ActMem-VLA method and component ablations, its released implementation README, CritiQ §III-A and PTP. Searched internal records for action history, action prefix, aliasing, subtask, L10, recovery segments and handoff."
  nearest: "arXiv:2609.37307v1 §IV-C.1 Table I, https://arxiv.org/html/2609.37307v1; official implementation README Method, https://github.com/hit-my/PhaseVLA; arXiv:2505.09546v1 §III-A Algorithm 1, https://arxiv.org/html/2505.09546v1; arXiv:2505.09561v1 §4.1, https://arxiv.org/html/2505.09561v1; C-0054 / E-0032 audited HOLD; E-0042 p0 done for dynamic head N; HISTORY.md:254 earlier stage-cue versus DAgger proposal barred from repetition."
  shown: "ActMem-VLA already tests executed-action memory against a trainable expert without history. Table I reports 55.0% versus 40.6% over LIBERO-Mem T6–T8, with the history-free variant winning T8 at 50% versus 45%. The released method uses Mamba-2 history with four early expert calls and six frozen expert calls, unlike the four-call Pi head. CritiQ derives conflicting labels under observational aliasing and changes teacher query selection. PTP introduces auxiliary past-action prediction. E-0032 tests teacher recovery data, without testing action memory. E-0042 p0 describes N, so its input audit does not independently establish C's interface."
  open: "Does executed-action information itself improve the compressed student's closed-loop success beyond the strongest history-free training recipe at matched training and Pi inference cost, and does it resolve teacher-action ambiguity introduced by student perception?"
  reason: "The method WIN can select a dominated recipe. For example, take 126/210 C successes, 150/210 H successes and 162/210 A successes, with H rescuing 24 C failures distributed across all ten tasks and losing none. H gains 11.43 pp with a positive task-bootstrap lower bound. At 1.08× latency it passes, even if history-free A gains 17.14 pp at 1.00× latency. The stated rule still adopts H. This is exactly the auxiliary-training rival the candidate recognizes, and the published no-memory ablation establishes that it is live. A second confound is that H and A receive additional optimization from C initialization while the existing C checkpoint receives none. The proposed cause read is also insufficient. Executed history can encode velocity, grasp continuity and handoff posture, so an execution-only benefit can disappear under shuffled history and zeroed history while satisfying both seven-point contrasts. Poor linear stage decoding does not demonstrate conflicting teacher actions conditional on all student inputs. Conversely, a small probe gap and few wrong-subtask errors cannot retire history as an execution aid. The observed 1.9-point C versus base difference and inconclusive R versus C comparison do not establish that DAgger labels are unrealizable. Precision and compute are independently unverified. Two draws retain ten task clusters, and the E-0032 interval cannot determine H−C paired variance. The proposed cost ranges sum to 9–13 GPU-hours including the screening hour, before any additional matched C training, against 12 available. HISTORY records 16.92 for the prior E-0032 experiment, whose reusable component costs are missing in packet. These uncertainties do not drive the rejection because the adoption rule already fails."
  contribution: "A demonstrated advantage over equally trained history-free alternatives would establish when compressed perception makes executed-action memory worth its deployment cost, while a precise loss would retire this specific memory remedy for the tested student and task distribution."
  repair: "Make the deployment decision depend on H beating an equally optimized history-free incumbent and the deployable auxiliary-only recipe at matched cost. Separate the mechanism claim by testing whether history resolves differences in teacher action distributions conditional on the student's complete available observation and kinematic information. Restrict a loss to the tested history remedy. Replace the stage-probe veto with a feasibility criterion that cannot discard a useful execution-memory effect, and establish the fully charged compute and latency budget."
  accept_if: "Re-gate only after the strongest history-free recipe can defeat H under the primary decision rule, the proposed mechanism has a prediction that distinguishes it from execution continuity, and measured costs support the resulting comparison."
```

```searches
searches:
- query: '"LIBERO" "completed" subgoal pose visual canonicalization residual object contact-only manipulation after:2026-12-12'
  where: "Web and arXiv"
  found: ["arXiv:2611.32245", "arXiv:2610.10810"]
  conclusion: "No newer result located that bounds contact-only repair while preserving native previous-goal predicates."
  date: "2026-12-13"
- query: '"executed action history" compressed student imitation learning DAgger VLA LIBERO after:2026-12-12'
  where: "Web and arXiv"
  found: ["arXiv:2609.37307"]
  conclusion: "No newer matched-cost compressed-student result located."
  date: "2026-12-13"
- query: '"ActMem-VLA" github action memory code release history ablation'
  where: "arXiv HTML and official GitHub release"
  found: ["arXiv:2609.37307v1 §IV-C.1 Table I", "github:hit-my/PhaseVLA"]
  conclusion: "The full paper contains the no-memory ablation missing from the earlier abstract-only search. The release confirms the history-free trainable expert comparator and four-plus-six denoising schedule."
  date: "2026-12-13"
refs:
- id: "github:hit-my/PhaseVLA"
  title: "ActMem-VLA official implementation and experiment archive"
  url: "https://github.com/hit-my/PhaseVLA"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2609.37307"
  title: "Remember What You Did: Action-History Memory with Dual-Expert Denoising for Long-Horizon Vision-Language-Action Policies"
  date: "2026-09"
  result: "Additional verified result from §IV-C.1 Table I. Full 55.0% versus no execution memory 40.6% versus no PreAction Expert 53.3% on T6–T8. T8 reverses the memory comparison, 45% versus 50%."
  assumption: "A trainable early-denoising expert can use causal executed-action memory to resolve task progress."
  endpoint: "LIBERO-Mem T6–T8 closed-loop success, single training seed and three evaluation seeds with 20 trials per task per seed."
  open: "Whether causal action history beats an equally trained history-free alternative on native Plus LIBERO-10 at Pi-class cost."
  added: "2026-12-13"
```