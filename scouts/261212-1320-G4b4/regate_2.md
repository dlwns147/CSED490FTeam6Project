**K1 — REJECT as submitted, class strong.** The revision fixes the earlier comparator and board-selection objections. A matched-compute choice among three recipes for the deployed head remains open. The decisive problem is that a board WIN can still select a useful recipe while giving the wrong explanation for why it won.

The closest published comparison is **PAD Appendix §8.5, Table 10**. In the same mixed-rollout pipeline on LIBERO-Long, the shared-coordinate student scored **94.8% with velocity targets and 91.9% with action labels**. For the student with different coordinates, the corresponding scores were **8.0% and 90.4%**, despite an affine bridge. The candidate’s 67.9% figure comes from the separate velocity-OPD pipeline **with shared coordinates**. It does not establish an action-target advantage. The appendix also reports 353 versus 295 seconds per epoch. Its π0.5-family simulation comparison leaves the edge head’s board ranking at equal teacher GPU-seconds open. [PAD, §4.3 and Appendix §8.5, Table 10](https://arxiv.org/html/2612.14407v1#S8.SS5)

| Earlier objection | Revision clause | Judgment |
|---|---|---|
| “One edge-student contrast cannot estimate the capacity interaction.” | “A capacity-interaction account … needs several student sizes.” | Resolved for the experiment. Scope adoption to this head, as the revision already does for retirement. |
| “Restricting V to teacher-visited robot states removes a component of the cited frontier rival.” | V uses “the same rollout procedure and seeds” as B. | Resolved for student-driven collection. Once the policies update differently, common seeds no longer guarantee common observations. |
| “Screening all rivals down to one” and “the fallback can select a recipe without executing B on the board.” | “All three go to the board” and “DART is untested.” | Resolved for the three named recipes. The offline conclusion covers plain teacher-rollout BC. The earlier DART counterexample falls outside that stated comparison. |
| “Verify the disjoint L10 roster, episode duration and attainable clustered precision.” | Step 0 measures wall time and projects a paired half-width from “existing board L10 per-task success variance.” | Partly resolved. The roster and timing check address eligibility and cost. A single head’s task success rates cannot determine paired precision. Two arms can both score 50% on every task while succeeding on identical cells or on entirely disjoint cells. The projected decision interval needs paired discordance and variation in the arm differences across tasks. |

**A concrete rival still passes WIN.** Suppose B and V learn equally well from valid targets, but the affine bridge gives V inaccurate targets at intermediate noise levels. B can clear both seven-point margins. A low chunk MSE at initialization is compatible with that outcome because it checks an endpoint, while V trains on the field along the denoising path. PAD documents this distinction directly. Different numbers of labelled states per teacher GPU-second provide a second route to a genuine recipe win. Either route matters for deployment, but neither identifies a general advantage of action targets for compact students. [PAD, §§3.2, 4.4 and 8.5](https://arxiv.org/html/2612.14407v1)

The three board arms can support a clean adoption decision. Estimate the fixed paired contrasts **B−V, B−A and V−A** with simultaneous task-clustered bounds. Adopt a named on-policy recipe when its own comparison clears the adoption rule. Retire both tested recipes only when **both** upper bounds against A fall below seven points. Applying Holm to Δ1 and an ordinary interval for whichever arm wins on the same board data does not establish that coverage. Also count a functioning arm that scores below E-0029 as a possible loss. Performance alone cannot diagnose a broken implementation.

```gate
gate:
  - id: "K1"
    verdict: REJECT
    class: strong
    pattern: "artifact-defense"
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused the PAD β-ablation, student-state versus velocity OPD, DART and matched-teacher-compute searches and the prior internal record review. Targeted the new operation with 'physical action distillation velocity OPD affine bridge noise shared coordinates 67.9 normalization appendix algorithm student driven action flow target'. Read PAD §8.5 Table 10 and its accompanying cost and bridge analysis."
    nearest: "arXiv:2612.14407 §8.5 Table 10 directly swaps velocity and action supervision within PAD. arXiv:2610.21522 §§4.1–4.2 supplies the student-driven velocity rival. Internally, G-0001 retired the one-step solver on L10, C-0023 is a hypothesized pre-close relabelling intervention, E-0024 held on the Robot-init contrast, and E-0029 was promoted on Plus paraphrase retention."
    shown: "Within PAD, velocity/action L10 success was 94.8/91.9 with shared coordinates and 8.0/90.4 in the different-coordinate setting. Velocity took about 20% longer per epoch. G-0001 shows that changing inference step count can hurt this head. It did not compare training targets, and K1 keeps the solver fixed."
    open: "At 0.5 teacher GPU-h per recipe, which of the two implementable student-driven recipes improves this head’s board L10 success by a useful amount over plain teacher-rollout BC, and can the board distinguish the two recipes?"
    reason: "An affine bridge can preserve endpoint agreement while supplying poor intermediate velocity targets, producing an action-label WIN under the published coordinate-mismatch account. Independent student rollouts and unequal label counts further prevent attribution to target type alone. Selecting the larger board estimate before its comparison with A also leaves the stated adoption bounds unsupported."
    contribution: "A valid win would select how to spend the teacher budget for this deployed head. Upper bounds below seven points for both on-policy recipes versus A would justify keeping plain offline collection on L10 at this budget."
    repair: "Frame the result as a matched-compute recipe choice for this head. For a target-specific conclusion, establish compatible flow coordinates and compare targets on genuinely shared observations. Use simultaneous bounds on the three fixed board contrasts, retain valid adverse results, and base the feasibility decision on the disjoint roster, measured wall time and attainable paired precision."
```

```searches
searches:
  - date: "2026-12-12"
    query: "physical action distillation velocity OPD affine bridge noise shared coordinates 67.9 normalization appendix algorithm student driven action flow target"
    where: "arXiv full text, PAD §§3.2, 4.3–4.4 and 8.5"
    found: ["arXiv:2612.14407"]
    conclusion: "Table 10 already compares the two targets inside the same PAD pipeline. The observed ordering reverses across coordinate settings. The matched-teacher-compute board comparison on the deployed edge head remains open."
refs: []
papers: []
```