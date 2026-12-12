**K1 — PARK, moderate.** The teacher-budget decision is still open. PAD already ran the crucial action-versus-velocity comparison on the same rollout pipeline. On LIBERO-Long, velocity won 94.8% to 91.9% with shared coordinates and lost 8.0% to 90.4% with different coordinates. The unresolved question is whether either recipe earns seven points over teacher-rollout BC on this deployed head at 0.5 teacher GPU-hours. Cost could change the winner because PAD caches action labels, while its velocity arm queries the teacher at every optimization update. One head can settle that deployment decision. It cannot establish a rule for all students under 20M parameters. [PAD, rollout ablation and Appendix §8.5, Table 10](https://arxiv.org/html/2612.14407v1) · [Multi-Teacher OPD, Fig. 1 and LIBERO-40 comparison](https://arxiv.org/html/2610.21522v1)

**K2 — REJECT, incremental.** A teacher can undo a bad early approach, finish the task, and satisfy WIN even when the deployed student cannot learn the recovery from its onset observation. Conversely, a failed takeover could reflect the teacher’s own weakness at a recoverable state. Both outcomes matter for teacher takeover, but neither selects where to spend training labels. There is also a population mismatch. Selecting a board-failing cell and rolling the student forward again in simulation can produce a different contact, divergence step, or failure. RoboRecover’s action-prefix replay and state checks show how to establish which state was actually tested. [RoboRecover, Appendix A.2](https://arxiv.org/html/2609.28952v1) · [LIBERO-RECOVER, §2.1–2.3](https://arxiv.org/html/2609.05178v4)

```gate
gate:
- id: K1
  verdict: PARK
  class: moderate
  pattern: ""
  parent: ""
  missing: "Can the eligible, disjoint L10 roster deliver simultaneous task-clustered half-widths below 7 pp for the three paired contrasts in 12 board-hours? The packet supplies no such projection. Cheapest check: join the held-out cell roster to archived L10 board episode times and paired outcomes, budget all three executions per cell, and project widths using observed task-level discordance. If attainable, PASS the matched-budget contest. If unattainable, stop under the current cap."
  searched: "2026-12-12. Reused 'PAD arXiv:2612.14407 LIBERO-Long β ablation, BC/DART baselines, failure timing, small students' and 'on-policy distillation robot state action flow teacher student FastOPD LIBERO velocity recovery student observations privileged teacher partial observability VLA distillation'. Live follow-up: PAD velocity/action distillation Raspberry Pi matched compute, including after:2026-12-11. Searched internal records for L10, one-step solving, teacher rollouts, relabelling and board time."
  nearest: "arXiv:2612.14407 Fig. 4 and Appendix §8.5 Table 10. arXiv:2610.21522 Fig. 1 and LIBERO-40 results. Internally E-0029 promoted the starting head on Plus Spatial. G-0001 retired one-step solving on L10."
  shown: "PAD's mixed rollouts scored 91.9 versus 87.8 for teacher-only rollouts on its vanilla student. Its same-pipeline target comparison reversed across coordinate systems. Multi-Teacher OPD found a 6.4–9.5 pp velocity advantage over action OPD and teacher-rollout SFT on LIBERO-40. G-0001 measured one versus four solver steps, −8.6 pp [−18.1,+1.0]. Its timing-based revival condition is inapplicable with four steps held fixed. E-0029 tested paraphrase training, with no teacher-budget contrast."
  open: "At 1,800 teacher GPU-seconds per arm, does mixed-rollout action or compatible velocity supervision improve held-out board L10 success by at least 7 pp over plain teacher-rollout BC, and can the direct paired contrast distinguish the two?"
  reason: "The strongest published recipe is represented. Charge rollout actions, label generation and update-time velocity calls to each arm's own budget, including any shared collection charged as a standalone recipe would incur it. The prior board solver interval had a half-width near 9.6 pp and cannot supply the new contrasts' precision. A half-width exactly 7 also leaves a point gain of 7 compatible with zero. If both arms qualify against BC and their direct contrast is unresolved, both remain eligible."
  contribution: "A win changes how this head spends its teacher budget. Upper bounds below +7 pp for both recipes retain BC and retire these two alternatives for this head, suite and budget."
  repair: "Supply the roster-and-timing precision result, with the compatible velocity path and per-arm teacher charges specified for the recipes being costed."

- id: K2
  verdict: REJECT
  class: incremental
  pattern: association-as-mechanism
  parent: ""
  missing: ""
  searched: "2026-12-12. Reused 'LIBERO-Plus robot initial state failure analysis early trajectory compounding error distillation student teacher 2026'. Live follow-up: expert takeover from learner failure states, recoverability, switching point, backtracking, DAgger intervention recovery, LIBERO RoboRecover, and newer Robot-init takeover work through 2026-12-12. Searched internal records for Robot-init, teacher overlap, takeover, relabelling, recovery and board/sim disagreement."
  nearest: "arXiv:2609.28952 Appendix A.2–A.3, replay-validated execution deviations. arXiv:2609.05178v4 §2.1–2.3, Eqs. 4–6 and recovery levels. E-0027 hold, E-0024 hold, E-0028 abandoned, E-0029 promoted. C-0028 remains open."
  shown: "RoboRecover evaluates policies from common replayed states on 200 LIBERO test scenarios and verifies reconstruction against simulator state. LIBERO-RECOVER distinguishes retrying a grasp from restoring displaced objects or clearing an obstruction. Neither compares label allocation on this head. E-0027 found that π0.5 succeeded from reset on 5/8 of the older BCall head's board-failing cells. E-0024's pose penalty was 0.0 pp [−10.26,+8.70]. E-0028 abandoned a first-command error proxy without a valid reference. E-0029 supplies the current head's 21/30 Robot-init result."
  open: "How often π0.5 can finish from the current head's actual board-onset states remains unknown. The proposed simulation estimates takeover on a selected subset of simulated failures. Neither rate identifies the better training intervention."
  reason: "A teacher that replans around an earlier mistake can clear the 60% WIN threshold even if onset labels have no value to the student. A teacher that lacks a recovery skill can clear the low-takeover threshold even when a recovery exists. First action-distance threshold crossing can also mark a valid alternative approach. Same-step successes and reset controls leave these rival explanations intact. Three takeover draws per state do not add independent failure cells or tasks."
  contribution: "High takeover would identify failure states recoverable by this teacher under the tested timing. Low takeover would retire reliance on that teacher at those states. Neither outcome chooses between onset relabelling and earlier approach training."
  repair: "Compare spending the same teacher budget on onset-state corrections versus pre-onset approach labels, then score the resulting students on paired held-out Robot-init board success. Use verified board action-prefix replays for the secondary takeover read."
```

```searches
searches:
- date: "2026-12-12"
  query: "robot imitation learning expert takeover from learner failure states recoverability switching point backtracking robot manipulation DAgger intervention recovery LIBERO RoboRecover"
  where: "Web search and primary arXiv method sections"
  found: ["arXiv:2609.28952", "arXiv:2609.05178"]
  conclusion: "Replay-validated intermediate-state evaluation and recovery requiring replanning are established. The papers leave the onset-versus-pre-onset label allocation decision open."
refs:
- id: "arXiv:2609.05178"
  title: "LIBERO-RECOVER: Beyond Task Success Towards Failure Recovery in Robotic Manipulation Models"
  url: "https://arxiv.org/html/2609.05178v4"
  verified: true
  checked_at: "2026-12-12"
papers:
- id: "arXiv:2609.05178"
  result: "Section 2 defines recoverability by the existence of a successful continuation and distinguishes action retry, action adaptation, object restoration and environmental recovery."
  assumption: "Benchmark failure states are selected to admit recovery."
  endpoint: "Task completion from recorded execution failures."
  open: "Whether an edge student benefits more from learning recovery at onset or preventing the earlier error at matched teacher cost."
```