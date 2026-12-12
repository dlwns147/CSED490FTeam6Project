**K1 — REJECT as submitted. The capacity question has strong value, but a WIN would select a data-collection recipe for one student without showing that student capacity explains the choice.**

PAD’s Figure 4 already isolates who visits the training states while the teacher labels every visit. On LIBERO-Long, switching from teacher-only to mixed rollouts improves one π0.5 student from 87.8% to 91.9%. K1’s proposed +7 points could arise with **the same underlying benefit at both sizes**. For example, suppose mixing repairs one third of the failures left by teacher-only training. That gives +4.1 points from an 87.8% baseline and +7 points from a 79% baseline. If DART ties teacher-only training and the interval clears zero, K1 declares WIN. The 79% is illustrative. The decisive unknown is where the edge student lands **after** its 30,000 teacher queries. Its historical 62.9% cannot supply that baseline, and its episode-success deficit cannot supply the per-step imitation error in the regret bound. [PAD, §3.4 and Figure 4](https://arxiv.org/html/2612.14407v1) · [Spencer et al., *Feedback in Imitation Learning*](https://arxiv.org/abs/2102.02872)

There is also a deployment decision that a WIN would leave open. The A2 velocity-distillation method collects student-visited robot states **and** supervises intermediate flow states. It could beat the winning K1 recipe at the same deployment cost. Conversely, DART is a substantive offline rival. Its published comparison shows that noise-injected teacher collection can match DAgger on simulated control tasks. K1’s simulation screen drops one offline arm before board evaluation, so the board comparison identifies the gain over the simulation-selected arm. The stated gain over the better of both offline arms remains unknown. [Multi-Teacher OPD, §§4.1–4.2 and 5.2](https://arxiv.org/html/2610.21522v1) · [DART, experiments](https://proceedings.mlr.press/v78/laskey17a.html)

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

```searches
searches:
  - date: "2026-12-12"
    query: "DART noise injection DAgger matched supervision budget mismatched learner capacity long horizon robot imitation Laskey method supervisor iterations"
    where: "Web search, CoRL proceedings and authors' implementation"
    found: ["arXiv:1703.09327"]
    conclusion: "Optimized noise in supervisor rollouts is a tested alternative to interactive labels. The published populations and budgets leave the compact LIBERO-Long comparison open."
refs:
  - id: "arXiv:1703.09327"
    title: "DART: Noise Injection for Robust Imitation Learning"
    url: "https://proceedings.mlr.press/v78/laskey17a.html"
    verified: true
    checked_at: "2026-12-12"
papers:
  - id: "arXiv:1703.09327"
    result: "Noise-injected supervisor collection achieved performance comparable to DAgger on simulated continuous-control tasks while reducing collection-time computation."
    assumption: "The supervisor can label recovery actions while disturbances are applied to its executed controls."
    endpoint: "MuJoCo cumulative reward and physical Toyota HSR grasping experiments."
    open: "DART versus mixed student rollouts for a compact flow-policy student at fixed teacher cost on board-evaluated LIBERO-Long."
```