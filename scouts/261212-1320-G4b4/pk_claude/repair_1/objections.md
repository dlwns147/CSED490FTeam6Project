# Gate objections, round 1 (Codex value gate, quoted)
```gate
gate:
  - id: "K1"
    verdict: REJECT
    class: strong
    pattern: "strawman-rival"
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'PAD arXiv:2612.14407 LIBERO-Long β ablation, BC/DART baselines, failure timing, small students', 'Spencer Feedback in Imitation Learning: The Three Regimes of Covariate Shift realizability DAgger', and 'on-policy distillation VLA student robot states DAgger teacher labels vs velocity matching flow policy 2026'. Live searches covered DART versus DAgger under mismatched learner capacity and matched supervision, and compact-student LIBERO action distillation through December 12. Searched internal records for DAgger, stage cue, teacher rollout, on-policy distillation, DART, LIBERO-10, E-0024 and E-0029."
    nearest: "arXiv:2612.14407 §3.4 and Fig. 4, rollout-policy ablation. arXiv:1703.09327, DART versus DAgger experiments. arXiv:2610.21522 §§4.1–4.2 and 5.2, A2 velocity rival. Internally, C-0023 is hypothesized and targets the first eligible pre-close replan. Batch-1 stage-cue versus DAgger was rejected. E-0024 is an audited hold on the Robot-init pose contrast. E-0029 was promoted for board paraphrase retention."
    shown: "PAD already compares teacher-labelled mixed and teacher-only collection on L10 at roughly 61,000 queries per training run, with gains of 1.1–4.1 pp depending on the student setting. DART establishes noise-injected offline coverage as a competitive recipe on other control tasks. E-0024 found a 0.00 pp pose penalty in simulation, with interval [−10.26,+8.70]. E-0029's 187/210 versus 172/210 concerns a paraphrase-trained head on Plus. None of these internal comparisons tests the proposed L10 collection recipes."
    open: "Does reducing student capacity change the gain from mixed versus offline collection under a common teacher, query budget, training protocol and L10 evaluation? Separately, which collection and supervision recipe wins on the deployed head at matched cost?"
    reason: "One edge-student contrast cannot estimate the capacity interaction. A common fraction of offline failures repaired can satisfy WIN even if capacity has no effect on that fraction. A velocity-supervised student could also beat all three arms. At the proposed 210 pairs and 25% discordance, the nominal independent-cell 95% half-width is about 6.8 pp before task clustering. An observed tie would therefore miss the +3 pp upper-bound KILL. The packet does not establish that the 210 Plus cells used in E-0029 are eligible L10 pairs."
    contribution: "A capacity-dependent reversal in which collection recipe wins would change how edge-VLA teams spend teacher queries. A precise absence of a useful interaction would retire capacity as a reason to switch recipes across the tested capacities and budget."
    repair: "Estimate the difference in mixed-versus-offline gains across controlled capacities on the same L10 units and query budget, with an explicit prediction against the common failure-recovery account. If the intended contribution is instead recipe selection for the deployed head, compare against A2 velocity supervision at matched teacher compute and board cost, and carry the offline comparison needed for the claimed board endpoint. Scope any retirement to the tested model and budget."
```
