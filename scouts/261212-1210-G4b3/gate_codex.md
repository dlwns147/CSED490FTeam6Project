**K1 — REJECT, moderate value.** Forking at the same pickup gives the equal-mean delay comparison a clear interpretation. The proposed WIN still cannot select the deployed method. A controller can lose more at three steps than it gains at one, even if its only failure is stale state or a mismatch at chunk handover. Training on both delays could then recover five points while a cheaper correction at handover recovers as much. That rival already has direct evidence under per-request jitter. On LIBERO-10, it raised success from 61.0% to 77.3% using the realized delay and commands already sent. Standard training-time RTC also samples a delay for each training example. [FIT, Appendix A.3, Table S5](https://arxiv.org/html/2612.10255v1#A1.SS3) · [FIT reference implementation](https://github.com/Detachm/fit-async) · [Training-time RTC, Algorithm 1](https://arxiv.org/html/2512.05964v1)

**K2 — REJECT, strong value.** A 12M student that reliably outgrounds its own teacher on unseen pairings would change how teams source demonstrations. The proposed WIN can pass with 15 named lifts for the student, five for the loss arm and 22 for the teacher, given sufficient paired agreement and intact retention. It can also pass when replaying transformed demonstrations would produce a better student for less compute. Full ECT already supplies that concrete rival. It transforms an existing path, replays it in the changed scene and keeps successful demonstrations. At matched training steps and batch size, it raised π0.5’s mean LIBERO-PRO swap success from 36% to 59%. The internal teacher audit establishes the teacher’s advantage over BCall. It leaves the value of the teacher as a *training-data source* open. [ECT, §5.1 and Table 2](https://arxiv.org/html/2609.39971v1) · [E-0021 audited outcome](./knowledge/outcomes.jsonl#L3)

```gate
gate:
  - id: K1
    verdict: REJECT
    class: moderate
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'latency variance versus mean delay robot policy success asynchronous action chunk timing jitter same mean delay' and 'action chunking variable stochastic inference delay jitter real-time chunking training-time delay distribution 2026'. Live extension covered prefix-delay training, empirical latency distributions, queue underrun and jitter correction."
    nearest: "arXiv:2612.10255 Appendix A.3 Table S5 and reference implementation fit/correction.py. arXiv:2512.05964 Algorithm 1 samples training prefixes. Internally, G-0003 retired future-observation teacher labels after Δ₂ = −4 pp [−14,+5] at about 13% dose. G-0002 retired pre-dispatch depth selection."
    shown: "FIT gains 16.3 pp [9.7,23.3] over asynchronous execution on GR00T N1.5, 300 LIBERO-10 episodes per arm, execution length eight, shared per-request delays drawn uniformly from four through eight. Correction uses issued commands at handover without another policy call. The fixed-six row in Table S4 uses execution length ten, so subtracting those tables would confound variance with execution length. G-0003 tested a label change. G-0002's lag-one correlation of −0.01 establishes neither independence nor the proposed one/three-step distribution."
    open: "From identical lifts at fixed execution length, does board-distribution training improve placement beyond realized-delay correction and ordinary range-trained RTC at matched board latency and energy?"
    reason: "K1 identifies the effect of changing the delay process on the chosen controller. A nonlinear loss from stale state or prefix mismatch can satisfy both WIN thresholds. A stationary belt still leaves a moving arm and payload. The stated ±6 pp precision also exceeds the ±5 pp equivalence interval required for KILL. Neither internal graveyard condition has been met: predicting deadline crossings requires held-out AUC above 0.6, and reviving delayed labels requires an undiluted task where displacement dominates error. Neither intervention is needed for this comparison."
    contribution: "A residual advantage over corrected execution would justify board-specific delay training, while a precise tie would retire that extra training for the tested post-pickup delay range."
    repair: "Keep the identical-lift forks. Compare board-distribution training with realized-delay prefix correction and range-trained RTC under the same trace, execution length and board budget. Make incremental placement benefit the decision, and use the paired discordance to establish whether a practically equivalent result is attainable."

  - id: K2
    verdict: REJECT
    class: strong
    pattern: strawman-rival
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'VLA position shortcut object identity swapped layout language grounding distillation small policy counterfactual data 2026' and 'Counterfactual Instruction Grounding VLA language-invariant imitation optimum'. Live extension covered hindsight instruction relabeling, wrong-object trajectories, and teacher counterfactual demonstrations."
    nearest: "arXiv:2609.39971 §5.1 Eq. 6 and Table 2, full ECT. arXiv:2612.01887 §4.2 Eq. 6, reuse of completed alternative behaviors. E-0021/C-0026 promoted after audit. G-0014 retired auxiliary target-position supervision."
    shown: "ECT already obtains action-valid counterfactuals by successful transformed replay. Its 36% to 59% result is large-policy swap completion. E-0021 measured named first lifts on matched crossed cells: π0.5 beat BCall by 17 pp [4,33], with five tasks at zero for all tested policies. G-0014 changed a target readout but yielded only +0.02 [−0.03,+0.08] in closed-loop switch increment. None tested a student trained on filtered teacher successes."
    open: "Can teacher-selected trajectories yield a 12M student that beats both its teacher on the same held-out pairings and a student trained with ECT replay at equal total data-generation and training cost?"
    reason: "The WIN threshold compares only the two students. A 15% filtered student can beat a 5% loss student by ten points while remaining below a 22% teacher. Even the predicted 25% versus 22% edge is smaller than the stated ±8 pp precision. Teacher collection alone costs an estimated 18–20 GPU-h against a 12 GPU-h cap. Five zero-yield tasks make pooled yield a poor guide to which pairings can teach grounding. Low scores throughout would therefore leave training coverage and student capacity confounded."
    contribution: "A paired advantage over both teacher and replay would establish a reason to buy rollouts from a slot-biased teacher, while a precise loss to replay would retire that acquisition route for this student and pairing distribution."
    repair: "Make both paired advantages decision-bearing. Compare filtered teacher collection with full ECT-style transformed replay from the same available source data, charging collection, verification and training to each recipe. Use the teacher on the actual held-out cells and account for named-lift coverage by training pairing. Keep the loss-only arm as a reference."
```

```searches
searches:
  - date: "2026-12-12"
    query: "robot real time chunking inference delay jitter empirical latency distribution prefix delay training queue underrun equal mean robot policy December 2026"
    where: "Web search, arXiv Appendix A.3 and authors' reference implementation"
    found: ["arXiv:2612.10255", "arXiv:2512.05964"]
    conclusion: "Per-request jitter has a published method comparison. Standard TT-RTC already samples training delays. The equal-mean effect after an identical pickup remains open."
  - date: "2026-12-12"
    query: "robot policy language hindsight goal relabeling wrong object successful trajectory imitation language table robot teacher relabel object pick distillation"
    where: "Web search and arXiv methods and ablations"
    found: ["arXiv:2612.01887"]
    conclusion: "ReViSE retains completed alternative behaviors under revised instructions. Its ablation finds a smaller contribution from relabeling than from corrective supervision. It leaves the held-out 12M teacher-student comparison open."
refs:
  - {id: "arXiv:2612.10255", title: "Fitting Execution Length to Inference Time for Asynchronous Visuomotor Policies", url: "https://arxiv.org/abs/2612.10255", verified: true, checked_at: "2026-12-12"}
  - {id: "arXiv:2612.01887", title: "ReViSE: From Expert Intervention to Corrective Visual Supervision for Iterative Policy Improvement", url: "https://arxiv.org/abs/2612.01887", verified: true, checked_at: "2026-12-12"}
papers:
  - id: "arXiv:2612.10255"
    result: "Table S5 reports 77.3% with prefix correction, 61.0% asynchronous and 60.3% chunk averaging under shared delay jitter."
    assumption: "Incremental pose commands, realized delay and issued command history are available at handover."
    endpoint: "Whole-episode LIBERO-10 success with GR00T N1.5."
    open: "Equal-mean fixed versus jittered delay at the same execution length after identical pickup, including board cost."
  - id: "arXiv:2612.01887"
    result: "Removing hindsight relabeling reduced mean success by 0.65 pp on position perturbations and 0.60 pp on task perturbations. Removing corrective VQA cost 6.80 and 5.30 pp."
    assumption: "An assessor can verify the alternative behavior completed in a rollout."
    endpoint: "LIBERO-PRO position and task success in the reported ablation."
    open: "Whether filtered or relabeled rollouts from a slot-biased teacher improve held-out named lifts over ECT replay in a board-sized student."
```