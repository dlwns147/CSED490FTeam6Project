**K1 clears the value objection. My judgment remains moderate, PARK.** The question is unchanged, and the original feasibility condition remains open.

### Value split

The other gate correctly identifies a limitation of the contribution. Neither the deployed BCall policy nor E-0032 currently selects handoffs using teacher continuation success. Consequently, a win would change the choice of supervision strategy under consideration. It would establish no improvement to the current board policy.

That limitation supports a moderate rating. The proposed comparison still distinguishes two actionable approaches to selecting supervision states.

| Deciding evidence | What it establishes | What remains open |
|---|---|---|
| [arXiv:2612.03777, §5.4 and Table 1](https://arxiv.org/html/2612.03777v1) | Policy-specific handoff scoring on ten LIBERO-Object scenes, 500 executions per policy-method pair. Learned selection versus historical-best selection yields 86.2 versus 86.8%, 55.0 versus 56.2%, and 37.0 versus 33.2% full-task success. | Whether transferring another controller’s ordering performs worse than uniform selection on identical pre-grasp pairs. |
| G-0016 / E-0041, killed | Teacher takeover reportedly produces +3.0 pp [−2.0,+8.5]. | Whether teacher continuation outcomes are harmful selection signals before first placement. Takeover changes the executing policy. K1 keeps the student as the evaluated continuation policy. |
| E-0032, audited HOLD | Recovery training versus student-state labels produces −1.9 pp [−10.7,+7.1] on 105 Plus L10 cells. | The effect of selecting between physically realized handoffs using teacher continuation outcomes. |
| Batch 15 K1, not adopted | Teacher-value distillation exceeded the available computational budget. | A frozen-policy simulation diagnostic with no training or value model. |

### Objection resolution

**Own-state familiarity — present earlier, first raised now.** The original clause is “two prespecified approach rollouts, one per policy.” Covariate shift can indeed produce WIN. For instance, teacher and student own-state advantages of 0.6 each produce \(D=+0.18\).

This counterexample defeats an attribution to intrinsic geometric preference or a particular learned representation. It preserves the proposed decision about teacher-based selection. The candidate explicitly states, “The experiment cannot identify which internal representation produces that ordering.” Own-state familiarity is therefore a possible explanation for the measured reversal. It does not invalidate the reversal or rescue the teacher selector.

Drawing both states from an independent generator would answer a broader transfer question on a different population. That change is unnecessary for the registered decision.

**Peripheral or measurement-only — present earlier, first raised now.** The candidate says WIN “would retire teacher-only handoff selection for these candidate distributions.” That is a prospective research allocation decision. WIN eliminates this selection rule for the specified distribution. A sufficiently precise KILL eliminates a consequential adverse transfer effect as the reason to abandon it. KILL alone would provide no evidence that teacher selection improves performance.

The other gate's objection correctly prevents a strong rating because the experiment neither establishes a superior supervision method nor changes an existing deployment practice. The published result leaves the prospective decision open.

**Precision — still open.** My earlier reason was “The actual task-level products are missing in packet.” The unchanged candidate says “Use the observed eligibility, task dispersion and runtime to decide whether the 105-cell panel can resolve the margin.” This specifies a measurement without supplying its result. The other gate's approximate requirement of a 10–15 pp observed reversal under the stated optimistic half-widths is reasonable as a planning calculation. It cannot establish infeasibility without the actual paired products and eligible task distribution.

**Single remaining blocker:** whether the eligible paired handoffs provide sufficient clustered precision within the simulation budget.

No new literature search was necessary. The re-gate introduces no new research component, operation, comparator or setting.

```gate
gate:
- id: "K1"
  verdict: PARK
  class: moderate
  pattern: ""
  parent: ""
  missing: "Still open. Measure whether eligible paired pre-contact handoffs support a decisive task-cluster interval around the 5 pp margin within 12 GPU-h and four hours. Use the proposed 33-cell prefix census and restored continuation quartets to measure eligibility, signed products by task, restoration fidelity and total runtime. Proceed if the projected complete panel can decide the contrast. Retire this screen if insufficient eligible pairs, task concentration or runtime prevents that distinction."
  searched: "Reused 2026-12-12 'LIBERO Long manipulation training subtask transition distribution chaining demonstrations skill handover recovery trajectories 2026 robot imitation learning December' and 'after:2026-12-12 LIBERO handoff distillation skill terminal state successor policy'. Reused 2026-12-13 'handoff VLA cross-policy rank transfer grasp handoff states December 2026 2612.03777' and 'robot teacher student handoff ranking continuation reversal VLA policy-specific after:2026-12-12'. No new operation in this value-only re-gate."
  nearest: "arXiv:2612.03777 §5.4 Eq. 5, §6.1 and Table 1, https://arxiv.org/html/2612.03777v1. arXiv:2607.16506 Foresight Residual RL. Internally C-0054/E-0032 audited HOLD, C-0058/E-0044 feasibility stopped, G-0016/E-0041 killed, batch 15 K1 not adopted."
  shown: "Policy-specific handoff scoring already improves grasp success. On ten LIBERO-Object scenes at 500 executions per policy-method pair, learned versus historical-best selection gives 86.2 vs 86.8, 55.0 vs 56.2 and 37.0 vs 33.2% full-task success. E-0032 recovery training R−C was −1.9 pp [−10.7,+7.1]. G-0016 concerns teacher takeover. Neither comparison evaluates teacher-selected versus uniformly selected pre-grasp states with the same frozen student executing both."
  open: "Whether a one-rollout-per-state teacher selector reduces student first-placement success by more than 5 pp on the specified teacher/student-generated approach pairs. The result determines whether adverse transfer disqualifies this prospective supervision-selection strategy."
  reason: "Value split resolved in favor of moderate. Own-state familiarity can produce WIN and constitutes one explanation for adverse cross-controller ordering on these units. It cannot make the teacher selector harmless while satisfying WIN. The published policy-specific scorer, killed takeover intervention and earlier recovery training do not settle this contrast. No current board practice uses this selector, limiting the contribution to prospective supervision allocation. The original precision objection remains. At q=.25 and D=0, projected independent-cell half-width is 4.78 pp at 105 eligible cells and 8.53 pp at 33. Actual clustered precision and complete runtime remain missing in packet."
  contribution: "Teacher-success filtering can systematically disadvantage a distilled controller on reachable handoffs, establishing when teacher continuation outcomes should be excluded as a supervision-selection criterion for that candidate distribution."
  repair: "Resolve the existing eligibility, clustered precision and complete-runtime condition. Preserve the registered operational claim. Do not infer an intrinsic geometric preference or a particular representation from a reversal."
  accept_if: ""
```