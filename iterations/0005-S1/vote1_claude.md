## Reasoning

**Current state:** Three experiments (E-0020, E-0021, E-0022) are running or queued in the main thread and target C-0025 (name steering after motion), C-0026 (teacher/216M baseline), C-0011/C-0012 (overcounting / grasp failure), C-0014/C-0023 (coverage hypothesis). The inbox is empty — no results to analyze yet.

**S8 is excluded:** No results in inbox; "choose S8 when inbox has results, or to wait when nothing else is worth doing" (PROCESS §2). We have more worth doing.

**What's left to design:** The main competing mechanism hypotheses for why closed-loop name-following fails after reset are not yet addressed experimentally: C-0013 (recent motion substitutes for the name), C-0015 (approach geometry/slot proximity steers commands away), C-0016 (name is represented but has weak command influence in approach), C-0017 (seed variance inflates the P-MIX reset advantage). Additionally C-0028 (per-cell board vs. sim disagreement reproducibility) and C-0030 (belt delay mechanism) are open and structurally independent of the running experiments.

**Why S1:** Queue has 8 open slots; designing discriminating diagnostics for C-0013/C-0015/C-0016/C-0017 now fills the queue while E-0020–E-0022 run, so the queue never goes dry. C-0013 (motion substitution) and C-0015 (slot proximity) can be tested with near-zero GPU cost by replaying existing trajectory data with factual-history swaps and regression, making them the cheapest next reduction in uncertainty. C-0017 (seed variance on P-MIX) needs only independent re-fits and can run in parallel.

**No kills or parks:** No contradictions in the ledger warrant graveyard entries at this point; the unresolved hypotheses each have distinct falsification conditions.

```vote
next: S1
focus: [C-0013, C-0015, C-0016, C-0017]
reason: "Experiments E-0020/E-0021/E-0022 are running and cover name-steering-after-motion (C-0025), teacher/216M baseline (C-0026), grasp failure (C-0012), overcounting (C-0011), and coverage-gap solution (C-0014/C-0023). The inbox is empty so S8 is not yet warranted. The remaining mechanism hypotheses — motion substitution for the name (C-0013), slot-proximity geometry strengthening slot steering (C-0015), name represented but weakly commanding (C-0016), and seed variance inflating the P-MIX result (C-0017) — are not yet covered by any queued experiment. Designing discriminating diagnostics for these now keeps the queue from running dry and reduces the most important mechanistic uncertainty at near-zero additional GPU cost (factual-history swaps and regressions on existing trajectories for C-0013/C-0015/C-0016; independent P-MIX re-fits for C-0017)."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```