Drafting the repair now. I found one new comparator that matters, TimelyDAgger, so the gap is being turned into a contest between labelling methods.

## K2
- **title:** Where should a fixed teacher-label budget go on the deployed head's Robot-init failures: at the teacher-recoverability boundary, spread uniformly, or on the approach, or at the time a feature monitor picks?
- **root_question:** For the current head's Robot-init failures, take a fixed pi0.5 budget counted in teacher actions, with the teacher calls used to find takeover points included in that count. Which placement of labels gives the most paired held-out Robot-init board success after the same fine-tune? The placements are: (i) a window ending at the last student-visited state from which pi0.5 takeover still succeeds (the "recoverability boundary"); (ii) uniform DAgger over the same failing episodes; (iii) the pre-onset approach states; (iv) TimelyDAgger-style feature-gated takeover.
- **contribution:** The output is a choice of how to spend teacher labels on our hardest family (Robot-init 21/30, E-0029), with the alternatives defined in advance. If (i) wins, we adopt targeted relabelling at the boundary. If (iii) wins, labels go to the early approach. If (ii) or (iv) wins, targeting adds nothing beyond standard DAgger or OOD gating. If no arm beats the extra-steps control (arm 0), teacher labels are the wrong spend for Robot-init. Whether the failures are local errors or a bad plan is read second, from where the boundary sits (below). E-0027 (reset takeover 5/8) and the earlier takeover-rate design answered a different question.
- **source_type:** bridge (our audited observations × Codex scout lead, batch 4 × TimelyDAgger as the new comparator)
- **source:** E-0027 (pi0.5 solves 5/8 board-failing cells from reset, on the older BCall head); E-0029 (current head Robot-init 21/30; pre-lift failures 5→8); E-0024 (pose penalty 0.0 pp [−10.26, +8.70]); arXiv:2609.39038 TeV (Robot-init helped least, 75.6 vs 77.1); arXiv:2609.28952 App. A.2–A.3 and arXiv:2609.05178v4 §2.1–2.3 (replay-verified common states; recovery levels); arXiv:2609.33157 TimelyDAgger. TimelyDAgger matches the expert-action budget and gates on the Bridge-PCA residual of VLM→action features, with feedback-adapted thresholds (FTA). In its fixed-step timing study, immediate takeover gave 42% and takeover at step 80 gave 78% (OpenDrawer). Its setting is ManiSkill with an oracle expert, not LIBERO-Plus Robot-init with a VLA teacher.
- **thesis:** T-3 / area A (Robot-init on board) × the distillation row (where to spend teacher labels).
- **hypothesis (mechanism M1, kept):**
  - Labels help only where (a) the student is already off its training distribution and (b) the teacher's action there still leads to success.
  - States before the boundary but near it satisfy both.
  - Earlier approach states fail (a): the student still matches the teacher there, so the labels repeat existing BC data.
  - States after the boundary fail (b): the labels teach actions that don't recover.
  - Uniform DAgger spends most of its budget on those two useless sets.
  - Robot-init has its own prediction against TimelyDAgger: the shift is in the first frame, so the feature residual is high from step 0 and gating collapses toward immediate takeover. TimelyDAgger's own study found that timing worst.
  - Predictions:
    - (i) > (ii) and (i) > (iv) on board Robot-init success.
    - The monitor fires within the first 3 decisions on ≥ 50% of Robot-init failing episodes. This is measured before training; if it does not hold, the gating-collapse argument is withdrawn and (iv) is treated as a plain strong comparator.
- **rival:**
  - Placement doesn't matter at matched budget, so (ii) ≥ (i).
  - Or OOD gating already finds the right time, so (iv) ≥ (i).
  - Or the error is in the plan, so (iii) wins.
  - The rejected mechanism M2 (pre-onset approach labels as the main proposal) is kept as arm (iii). It is weaker as a proposal because the onset rule puts its states where student and teacher agree. Its labels add little new information unless the error is already present in actions that look teacher-like. Only a win for (iii) shows that.
- **estimand:** Paired difference in held-out board Robot-init success between arms, all fine-tuned from the same head checkpoint with the same steps and data mix. The only difference is where B teacher actions are placed. Unit = cell; clustered by task.
- **poc:**
  - **Label-collection units:** new Robot-init perturbations from the LIBERO-Plus generator on the board's tasks. They are disjoint from all board cells, and only failing student rollouts are kept (target ≥ 60 failing episodes over ≥ 8 tasks).
  - **Budget B:** teacher actions, e.g. 6k at 5 per decision. Every teacher call counts against B, including the boundary search's takeover rollouts in (i) and the monitor-calibration rollouts in (iv). The other arms get the same B as labels.
  - **Arms:**
    - (0) Extra steps on the original data, no new labels: controls for extra training.
    - (i) Boundary window. For each failing episode, bisect on decision index with pi0.5 takeover (2 draws per probe; "recoverable" = at least 1 success). Label the K decisions ending at the last recoverable state.
    - (ii) Uniform DAgger over all decisions of the same failing episodes.
    - (iii) Approach window: decisions 0 to onset−1, with onset = first student–teacher action distance above the 95th percentile on successes.
    - (iv) TimelyDAgger: Bridge-PCA gate plus FTA on the student's VLM→action features. Feasibility check: the student exposes such a layer. If it doesn't, use the penultimate action-head features and record the substitution.
  - **Evaluation:** All 30 board Robot-init cells × 3 seeds, paired across arms. Other families are evaluated for non-inferiority (≤ 2 pp drop overall). A larger sim held-out Robot-init set (≥ 150 cells) serves as a powered secondary.
  - **Secondary cause read:**
    - Replay board action prefixes in sim and accept a state only if object and robot pose error is within tolerance (RoboRecover-style check). Then measure pi0.5 takeover at onset on the accepted board states.
    - Report the position of the boundary relative to onset. A boundary at or after onset means local errors; a boundary well before onset means the plan.
  - **Cost:**
    - ~4 GPU-h for collection and bisection.
    - 5 fine-tunes at ~3 GPU-h each.
    - One board pass per arm. Board slots needed: 5 × 90 episodes. This must be confirmed against the board quota before launch.
- **win_kill:**
  - **WIN** = (i) beats the best of {(ii), (iv)} on paired board Robot-init success, with the task-clustered lower 95% bound > 0, and also beats (0), with no other-family regression above 2 pp. The sim held-out difference must point the same way. Outcome: adopt boundary relabelling.
  - **KILL** for (i) = (ii) or (iv) ≥ (i) at an upper bound < +3 pp. Outcome: adopt whichever of (ii)/(iv) is best if it beats (0).
  - If (iii) is best with lower bound > 0 vs (i), approach labelling is the route.
  - If no arm beats (0), teacher labels are the wrong spend for Robot-init.
  - The cause read (boundary vs onset) is reported only as a secondary result.

**Counterexample test (stage 2).**

- **Rival "the plan is wrong (unrecoverable at onset)" is true, yet WIN fires:**
  - In that case the bisection puts the boundary before onset, so (i) labels approach states. A win for (i) is then still the correct choice of method, because the contest picks a method, not a cause.
  - The cause read stays separate: the boundary sits before onset, which reads as "plan." So WIN does not imply "local error."
  - This survives because WIN no longer claims a cause.
- **Rival "the teacher replans around the mistake" is true:**
  - Replanning makes boundaries look late. If the student can't learn the replan, (i) doesn't beat (ii), so WIN doesn't fire.
  - If it can learn it, the labels have real value. Either way, WIN tracks student value, not teacher skill.
- **Rival "the teacher lacks a recovery skill":**
  - This moves the boundary earlier.
  - It is the same case as the plan rival: the method contest is still valid, and only the cause read is affected. That is reported as "recoverability by pi0.5."
- **Rival "(i) wins only because its labels sit on failing episodes":**
  - (ii) and (iii) draw from the same failing episodes, so this can't explain the gap.
- **Rival "(i) gets extra teacher compute from bisection":**
  - Bisection calls count against B, so (i) actually gets fewer labels.
- **Rival "the action-distance onset marks a valid alternative approach":**
  - The primary arm (i) no longer uses onset; only (iii) and the secondary read do.
- **Rival "the 3 takeover draws per state are pseudo-replication":**
  - The unit is now the cell, clustered by task. Collection uses ≥ 60 episodes across ≥ 8 tasks, and evaluation is paired on cells.
- **Remaining case:** WIN fires through seed noise on 30 board cells. The required matching sign on the sim held-out set (≥ 150 cells) covers this.

No counterexample remains, so the contrast is unchanged.

```repair
repair:
- {id: "K2", answers: ["teacher replanning can clear the takeover WIN without label value to the student -> endpoint is now the trained student's paired board Robot-init success; takeover is only used to place labels and in the secondary read", "teacher lacking a recovery skill can fire the low-takeover branch -> no takeover threshold decides anything; a missing recovery skill only moves the boundary, and the outcome is read through student success after training", "first action-distance crossing can mark a valid alternative approach -> primary arm (i) places labels by measured takeover success (bisection), not by action distance; onset is used only for arm (iii) and the secondary read", "same-step and reset controls leave rivals intact -> replaced by a matched-budget contest: arm 0 (extra steps), arm (ii) uniform DAgger on the same failing episodes, arm (iv) TimelyDAgger gating; cause read is secondary", "3 takeover draws do not add independent cells or tasks -> unit is the cell, clustered by task; >=60 failing episodes over >=8 tasks for collection; 30 board cells x 3 seeds plus >=150 sim held-out cells for evaluation", "neither rate chooses between onset relabelling and earlier approach training -> arms (i) boundary window vs (iii) approach window vs (ii)/(iv) at equal teacher-action budget, scored on paired held-out board Robot-init success, with the route chosen by pre-set rules", "use verified board action-prefix replays for the takeover read -> secondary read replays board prefixes in sim with a pose-error acceptance check before takeover"], changed: "Method contest replaces takeover-rate estimation. New mechanism: label at the teacher-recoverability boundary found by takeover bisection, with bisection calls counted against the label budget. New strongest comparator: TimelyDAgger (Bridge-PCA + FTA), with a pre-registered Robot-init prediction that feature gating collapses to near-immediate takeover. Approach-label mechanism kept as arm (iii), judged weaker. Endpoint is now trained-student board success; boundary-vs-onset position is a secondary cause read.", dropped: ""}
```

```searches
- 2026-12-12 standard/extended: "DAgger label budget allocation recoverability boundary expert takeover bisection imitation learning VLA 2026" -> arXiv:2609.33157 TimelyDAgger (read: Bridge-PCA residual gate + FTA, expert-action budget matched, ManiSkill 11 variants + real cable insertion, oracle expert, fixed-step timing 42%->78%; no LIBERO/LIBERO-Plus, no recoverability bisection); arXiv:2612.13474 CoEvoDAgger (agentic teacher, reversible handback; title/abstract only); arXiv:2609.05513 (ThriftyDAgger budget framing; snippet only). No boundary-bisection label placement found.
- 2026-12-12 standard: "targeted on-policy relabeling failure states vision-language-action distillation student teacher critical states query budget" -> arXiv:2603.26666 VLA-OPD, arXiv:2611.02777 REPAIR, arXiv:2610.21522 multi-teacher on-policy distillation for flow VLAs, arXiv:2605.09410 RePO-VLA (snippets only). None places a fixed teacher budget by measured recoverability on Robot-init.
```

Sources:
- [TimelyDAgger (arXiv:2609.33157)](https://arxiv.org/html/2609.33157v1)
- [CoEvoDAgger (arXiv:2612.13474)](https://arxiv.org/abs/2612.13474)
- [OopsieRecover (arXiv:2611.08462)](https://arxiv.org/html/2611.08462)
- [When and What to Teach (arXiv:2609.05513)](https://arxiv.org/pdf/2609.05513)
- [RouterVLA (arXiv:2606.27355)](https://arxiv.org/pdf/2606.27355)
- [Sampling Luck Masquerades as Allocation Gain (arXiv:2608.13087)](https://arxiv.org/pdf/2608.13087)
- [DAgger Explained (ay-robots blog)](https://www.ay-robots.com/blog/en/dagger-dataset-aggregation-imitation-learning-explained)
- [VLA-OPD (arXiv:2603.26666)](https://arxiv.org/pdf/2603.26666)
- [Beyond Policy Patches / REPAIR (arXiv:2611.02777)](https://arxiv.org/pdf/2611.02777)
- [Multi-Teacher On-Policy Distillation (arXiv:2610.21522)](https://arxiv.org/pdf/2610.21522)
- [Learning from Hindsight (arXiv:2607.09042)](https://arxiv.org/pdf/2607.09042)
- [RePO-VLA (arXiv:2605.09410)](https://arxiv.org/pdf/2605.09410)
- [Refined Policy Distillation (arXiv:2503.05833)](https://arxiv.org/pdf/2503.05833v2)
- [Distilling Internet-Scale VLMs into Embodied Agents (arXiv:2301.12507)](https://arxiv.org/pdf/2301.12507)

**Before launch:** two feasibility facts are still unverified. First, whether the student exposes a VLM→action feature layer for the TimelyDAgger arm (if not, the arm uses action-head features instead, and that substitution is recorded). Second, whether the board quota covers 5 arms × 90 episodes.
