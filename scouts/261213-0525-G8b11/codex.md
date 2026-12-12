```gaps
gaps: []
```

**First-pass disposition — dropped.** The proposed distinction between difficult stopping locations and inadequate student recovery supervision does not survive the counterexample test.

- **Rival survives WIN.** Suppose the student and teacher both learned a strong nominal-destination prior. On 40 identical post-drop states, the student places successfully in 8 and the teacher in 10. Moving the destination toward its demonstrated region raises these counts to 18 and 20, while the displacement control leaves them unchanged. Both policies gain 25 pp, and the original teacher advantage is 5 pp. These satisfy the proposed point-estimate clauses even though inadequate training coverage fully explains the result. With sufficient replication, the interval clauses could also pass. The intervention changes the very distribution whose coverage is disputed.
- **The alternative intervention is already established.** Restoring failed states and measuring continuation success is central to [Kintsugi-VLA](https://arxiv.org/abs/2609.31048). [ADAPT](https://arxiv.org/abs/2612.13296) additionally evaluates alternative actions from identical states and checks whether returning toward a demonstration restores completion. Applying those interventions to F3 would supply a useful diagnostic for E-0035, but the current evidence gives no distinct field-level prediction.
- **Precision is insufficient.** With 40 paired snapshots and 20% discordance, the approximate independent-pair 95% half-width near zero is 13.9 pp. Task clustering can widen it. Approximately 77 independent pairs would be needed for a 10 pp half-width at that discordance, before accounting for clustering or multiple contrasts. The eligible snapshot count and actual discordance remain unknown.
- **The causal premise is unverified.** E-0037 establishes that the receptacle stops at release. It does not establish that reversal-adjacent releases disproportionately select locations outside training support. The observed recovery fractions condition on eventual success and cannot establish a teacher recovery advantage.

```leads
leads:
- "E-0035 diagnostic: measure paired teacher versus student continuation from fresh, identical student-induced post-drop states before attributing a negative distillation result to the training objective. This is a feasibility check for teacher supervision."
```

```searches
searches:
- {query: "\"VLA\" \"recoverability\" cross-policy expert continuation same restored states robot manipulation failure state branching Kintsugi", where: "Web / arXiv", hits: ["arXiv:2609.31048 Kintsugi-VLA: Turning Failed Robot Rollouts into Recovery Data through Interventional Recoverability"], open: "No directly matched cross-policy destination intervention surfaced. Fixed-expert state restoration is already established."}
- {query: "\"VLA\" robot manipulation placement goal position intervention target relocation post grasp spatial bias fixed goal LIBERO placement destination generalization", where: "Web / arXiv", hits: ["AFI: Affordance Field Intervention for VLAs", "arXiv:2612.08215 From a Few Demos to the Whole Table: Active Noise Maps for Spatial Generalization of VLA Policies"], open: "Spatial interventions and rollback already address related failures. Neither separates destination support from recovery supervision in the proposed contrast."}
- {query: "after:2026-12-12 robot manipulation VLA state restoration recovery target placement policy branching", where: "Web / arXiv", hits: ["arXiv:2612.13296 Knowing Where It Matters: Branching Off Demonstrations for On-Policy and Corrective Preferences in VLA Post-Training"], open: "ADAPT already compares corrective actions from identical restored states. No newer directly decisive result was verified."}
- {query: "\"ADAPT\" \"2612.13296\" LIBERO-Plus \"ADAPT\" success rate improvement % table 1", where: "Web / arXiv", hits: ["arXiv:2612.13296"], open: "The primary abstract and Table 1 setup were accessible. Numerical ADAPT treatment effects were not independently verified in the retrieved passages."}
refs:
- {id: "arXiv:2612.13296", title: "Knowing Where It Matters: Branching Off Demonstrations for On-Policy and Corrective Preferences in VLA Post-Training", url: "https://arxiv.org/abs/2612.13296", checked: "2026-12-13"}
- {id: "AFI-CVPR2026", title: "AFI: Affordance Field Intervention for VLAs", url: "https://vla-afi.github.io/", checked: "2026-12-13"}
papers:
- {id: "arXiv:2612.13296", title: "Knowing Where It Matters: Branching Off Demonstrations for On-Policy and Corrective Preferences in VLA Post-Training", date: "2026-12", result: "Reports gains over post-training baselines for two VLA policies. Table 1 evaluates ten seeds and 10,030 LIBERO-Plus perturbation instances. Exact treatment effects unverified.", assumption: "Demonstration-anchored corrective actions and continuation success identify consequential deviations.", endpoint: "LIBERO, LIBERO-Plus and physical e-waste disassembly.", open: "Whether an irreversible environment transition makes the demonstrated recovery route unavailable to both student and teacher.", contradicts: ""}
- {id: "AFI-CVPR2026", title: "AFI: Affordance Field Intervention for VLAs", date: "2026", result: "Project page reports +23.5% average success-rate gain in real-world out-of-distribution scenes with π0 and π0.5.", assumption: "Stage monitoring, rollback and affordance-guided waypoints can restore useful execution states.", endpoint: "Real-world out-of-distribution manipulation.", open: "Recovery after a release that permanently changes the destination, under a fully on-board inference budget.", contradicts: ""}
```

**Unverified evidence:** E-0037 remains unaudited. Training destination support, paired recovery discordance, feasible counterfactual geometry, and simulation runtime per restored continuation were unavailable. No experiment was run or file written.