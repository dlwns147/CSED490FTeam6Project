**K2 remains REJECT, moderate.** The revision removes the original NFE configuration question and introduces a worthwhile training-method comparison. Its committed-choice comparator still allows a precision-only explanation to satisfy WIN.

### 1. Resolution of the original objections

| Earlier objection | Revised clause | Judgment |
|---|---|---|
| “A single-target precision account satisfies every WIN clause.” | “M-coupled exceeds M-commit by ≥10 pp.” | **Still open.** The two recipes change both target selection and noise coupling. |
| “First establish two executable teacher choices conditional on identical saved observations.” | “Teacher bimodal (each pot ≥20% of samples) on ≥10 inits.” | Partially resolved. Two heading clusters establish directional diversity. Their executability remains unverified. |
| “Commitment is already made there and a 0.4 s chunk barely moves the gripper.” | “At reset and the next two requests” and “heading angle toward pot A or B and displacement shrinkage.” | Resolved for probe timing and the original endpoint-distance objection. |
| “The control task's first sub-goal is the stove knob.” | “The NFE difference-in-differences against the stove task is dropped.” | Resolved. |
| “The 'deploy NFE 8' branch is a configuration knob.” | “Three NFE-4 heads of the same size.” | Resolved. G-0001's revival condition does not apply to this training contest. |
| “The claimed 3,000 queries require an unstated subsample or measured batching.” | “≈9,600 teacher samples” and “≈19 min” unbatched. | Resolved for Stage 0. The training-label acquisition budget remains unresolved. |
| “Reprice the actual probe and paired cluster variance.” | “With 50 init clusters I plan for a 95% half-width ≈13 pp.” | **Still open.** WIN uses the bimodal subset, potentially only ten clusters. |
| “A loss must retire the specified choice-preservation intervention without automatically assigning the deficit to the encoder.” | “Retire label-side remedies for the choice tasks.” | **Still open.** The proposed retirement exceeds what these two recipes establish. |

### 2. Novelty of the revised method

The closest additional result is [SeFA-Policy, arXiv:2511.08583, Algorithm 1 and Tables IV–V](https://arxiv.org/html/2511.08583v1).

Its reflow procedure already generates actions from sampled noise, retains the resulting noise-action coupling, and trains along their linear interpolation. This is the central operation of M-coupled.

The paper also establishes an important competing explanation. Across Pen, Assembly and Plate Slide Side, ordinary one-step reflow averages 49.0% success, compared with 61.7% for one-step selective flow alignment. Ordinary reflow reaches 55% with 100 solver steps and 58% with RK45. Action fidelity and integration error can therefore matter independently of preserving alternative target choices.

The earlier [Euler study, §4.4](https://arxiv.org/html/2610.30735v1), [IMLE method, §III-C](https://arxiv.org/html/2603.09415v1), and [PAD Table 11](https://arxiv.org/html/2612.14407v1) remain relevant. None establishes whether preserving teacher choices beats committing to one target on the proposed 12M, NFE-4 student.

**Value remains moderate.** A valid answer could change how compact policies are trained on ambiguous manipulation tasks. The noise-coupling technique itself is established, and success on this single task would leave its broader applicability open.

### 3. Decisive counterexample

**Still open — single-target precision can satisfy WIN.**

The revision assumes that a precision improvement must benefit M-commit and M-coupled equally. Their objectives give no such guarantee. Only M-coupled straightens the noise-action transport.

Consider this admissible outcome on 30 bimodal and 20 unimodal initializations.

| Measurement | Teacher-bimodal | Teacher-unimodal |
|---|---:|---:|
| Teacher target frequencies | 50/50 | 98/2 |
| C between-pot rate | 35% | 5% |
| M-coupled between-pot rate | 10% | 5% |
| C first placement | 40% | 85% |
| M-commit first placement | 50% | 85% |
| M-coupled first placement | 80% | 85% |

Suppose the bimodal initializations have approximately equidistant pots and require more precise lateral movement. The unimodal initializations permit a short, direct approach. C consistently intends one pot but undershoots on difficult reaches. Coupling reduces numerical displacement error. M-commit retains independent-noise integration and consequently retains most of that error.

If twelve of the thirty bimodal initializations recover on all three draws without losses, the paired gain is 40 pp with an approximate cluster-based lower bound of 22 pp. Every WIN condition passes. The coupled student could even execute one target exclusively.

That reverses the proposed research decision. The result would justify investigating transport accuracy, while the author would conclude that preserving alternative choices is necessary. Even requiring the predicted reduction in between-pot rate would leave this counterexample intact.

**This is the single objection that would independently block adoption.**

### 4. Additional consequences of the revision

**Created by this revision — the committed comparator changes two factors.** The relevant clauses are “teacher ε kept with each label” and “nearest pot to the gripper), independent noise.”

The missing comparison is coupled training with a committed target. It would establish whether retaining target diversity adds value when both recipes receive the same transport improvement. A decision to adopt distribution-preserving labels could reverse if that simpler committed recipe performed equally well.

Nearest-pot relabeling also assumes the nearer pot is an executable teacher mode. If the teacher rarely selects it because of handle orientation or clearance, forcing it introduces a separate disadvantage.

**Created by this revision — a failed feasibility condition is interpreted as scientific retirement.** The clause is “If P1 fails: stop; no teacher choice exists to preserve.”

If all 50 initializations are genuinely bimodal, P1 fails because the unimodal control is empty. Teacher choice is abundant in that case. Its absence and the absence of a usable control imply different decisions. The final WIN/KILL paragraph partly acknowledges this distinction, but the Stage 0 retirement rule contradicts it.

**Created by this revision — the method margin is priced on the wrong population.** The clauses are “≥10 inits per class” and “M-coupled exceeds C by ≥20 pp in first placement on bimodal inits.”

For \(m\) eligible initializations, three draws per initialization, paired discordance \(q\), paired gain \(\Delta\), and within-initialization correlation \(\rho\), an illustrative normal-approximation half-width is

\[
h \approx 1.96\sqrt{\frac{(q-\Delta^2)(1+2\rho)}{3m}}.
\]

At the proposed \(q=0.30\) and \(\Delta=0.20\):

| Eligible bimodal initializations | Independent draws | Perfectly correlated draws |
|---:|---:|---:|
| 10 | ±18.2 pp | ±31.6 pp |
| 30 | ±10.5 pp | ±18.2 pp |
| 40 | ±9.1 pp | ±15.8 pp |

A 20 pp observed gain requires a half-width below 13 pp to clear the registered lower bound. The required paired variances are missing in packet. These projections do not establish impossibility. They establish that P1 alone cannot certify feasibility. Furthermore, the decisive 10 pp comparison against M-commit lacks an uncertainty requirement.

The revised Stage 0 arithmetic is sound. At 120.7 ms per teacher sample, 9,600 samples cost approximately 0.322 GPU-h unbatched. The projected 30,000 training-label queries cost approximately 1.01 GPU-h before any resampling. If committed labels require rejection sampling with target acceptance probability \(p\), their expected query requirement scales as \(1/p\). At \(p=0.2\), producing 30,000 accepted labels would require approximately 5.03 GPU-h. Actual acceptance rates, reusability of labels with recorded teacher noise, and fine-tuning costs remain unverified.

### 5. Last-repair decision

There is no admissible `accept_if` correction preserving the registered arms and decisive rival. Restricting the conclusion to which of the two recipes wins would discard the central decision about whether preserving choice is necessary. Establishing that decision requires changing the comparator so that target diversity can vary independently of noise coupling.

```gate
gate:
- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: "association-as-mechanism; strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-12 'few-step flow matching policy one step fails multimodal states long-horizon distillation mode averaging robot 2026', 'PAD arXiv:2612.14407 LIBERO-Long β ablation, BC/DART baselines, failure timing, small students' and the 2026-12-13 original K2 mode-averaging searches. New 2026-12-13 searches: 'robot policy distillation teacher noise-action pairs reflow coupling action chunks robot pi0.5 LIBERO straightening flow', 'robot imitation learning manipulation committed single mode selection nearest target relabeling multimodal demonstrations flow matching mode pruning robot choice', 'site:arxiv.org SeFA-Policy reflow action pairs' and 'site:arxiv.org robot flow policy reflow action noise distillation multimodal teacher LIBERO 2026 mode selection deterministic'."
  nearest: "arXiv:2511.08583 Algorithm 1 and Tables IV–V, https://arxiv.org/html/2511.08583v1. arXiv:2603.09415 §III-C, arXiv:2610.30735 §4.4 Fig. 4, arXiv:2612.14407 Table 11. Internally E-0032 audited HOLD, E-0044 unaudited census, G-0001 withdrawn."
  shown: "Reflow already trains a policy on generated noise-action pairs using straight interpolation. On Pen, Assembly and Plate Slide Side, ordinary one-step reflow averages 49.0%, selective alignment 61.7%, and ordinary reflow with 100 steps 55%. The Euler study observes reduced mode diversity with comparable success. PAD establishes a training-target difference on both pots. E-0032 tests recovery training, while E-0044 establishes 0/7 full-task success without the task-specific first-placement deficit. None settles the revised comparison."
  open: "Does retaining alternative executable teacher target choices improve first placement over committed-choice training when both receive equivalent noise-action coupling, with identical compact-head deployment cost?"
  reason: "Still open and independently decisive: the single-target precision rival can satisfy WIN. On 30 bimodal and 20 unimodal initializations, C between-pot rates of 35% and 5% satisfy P2. If numerical reach improvement alone raises bimodal success from C 40% to coupled 80% versus committed 50%, twelve paired init recoveries give an approximate lower bound of +22 pp. WIN fires even if the coupled student consistently selects a single pot. Created by this revision: M-commit changes mode selection and retains independent noise, so it cannot exclude the transport-accuracy explanation. P1 can also fail when every init is bimodal, making its proposed retirement invalid. The precision projection uses 50 clusters while WIN can use ten. At q=.30 and a 20 pp gain, ten eligible initializations give projected half-width 18.2–31.6 pp for within-init correlation zero to one, against the required <13 pp. Actual paired variance and committed-label generation cost remain missing in packet. The verdict rests on identification independently of feasibility."
  contribution: "Determining whether target diversity itself improves compact-policy success beyond the benefits of accurate noise-action transport would guide label construction for ambiguous manipulation tasks."
  repair: "Hold transport coupling fixed between the choice-preserving and committed-choice recipes, establish executable target alternatives, and evaluate the paired advantage on the eligible bimodal population. Separate an unavailable unimodal control from absent teacher diversity. Restrict a loss to the interventions actually tested. Price accepted committed labels and the eligible paired variance."
  accept_if: ""
```

```searches
searches:
- query: "robot policy distillation teacher noise-action pairs reflow coupling action chunks robot pi0.5 LIBERO straightening flow"
  where: "Web and arXiv"
  found: ["arXiv:2511.08583 SeFA-Policy"]
  conclusion: "Generated noise-action coupling and straight-path training are established reflow operations. Their effect on duplicate-instance choice remains open."
  date: "2026-12-13"
- query: "robot imitation learning manipulation committed single mode selection nearest target relabeling multimodal demonstrations flow matching mode pruning robot choice"
  where: "Web and arXiv"
  found: []
  conclusion: "No directly matching comparison of committed and diversity-preserving labels under identical transport coupling surfaced."
  date: "2026-12-13"
- query: "site:arxiv.org SeFA-Policy reflow action pairs; site:arxiv.org robot flow policy reflow action noise distillation multimodal teacher LIBERO 2026 mode selection deterministic"
  where: "arXiv HTML, Algorithm 1 and Tables IV–V"
  found: ["arXiv:2511.08583 SeFA-Policy"]
  conclusion: "Reflow straightens noise-action trajectories. Selective alignment and solver choice affect execution success, providing a concrete precision rival."
  date: "2026-12-13"
refs:
- id: "arXiv:2511.08583"
  title: "SeFA-Policy: Fast and Accurate Visuomotor Policy Learning with Selective Flow Alignment"
  url: "https://arxiv.org/html/2511.08583v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2511.08583"
  title: "SeFA-Policy: Fast and Accurate Visuomotor Policy Learning with Selective Flow Alignment"
  date: "2025-11"
  result: "Algorithm 1 trains reflow on generated noise-action couplings. Tables IV–V report 49.0% one-step reflow, 61.7% one-step selective alignment and 55% 100-step reflow across three simulation tasks."
  assumption: "Noise-action transport and observation-action alignment can independently affect execution accuracy."
  endpoint: "Closed-loop success on Pen, Assembly and Plate Slide Side in the selective-alignment ablation."
  open: "Whether retaining multiple executable target choices beats committed-target training at identical noise coupling and compact NFE-4 deployment cost."
  added: "2026-12-13"
```