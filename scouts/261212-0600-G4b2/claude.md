Stage 2 leaves one gap standing. Of the stage-1 entries, gap 1 (the Robot-init ceiling) survives in a sharpened form. Gaps 2 and 3 are dropped and moved to `leads:`.

**What stage 2 did to each first-pass entry**
- **Gap 1, Robot-init ceiling: kept, and stronger.** Libra-VLA's LIBERO-Plus table shows that fine-tuning on the LIBERO-Plus training set lifts Camera to 92.8–94.5 but leaves Robot at 21.1–41.8. For Libra-VLA, Robot even drops from 48.8 zero-shot to 41.8 after fine-tuning. The data-coverage rival does not predict that.
  - **Two counterexamples, built into the test.**
    - InteractVLA's 99.4, or Motubrain's 95.1 pooled, may imply a Robot score of 90 or more. That would kill the physically-infeasible branch, so a free table read comes first.
    - The scripted oracle might simply be weak. Its failures must therefore coincide with logged kinematic events before they count.
- **Gap 2, synonym choice vs completion: dropped.**
  - E-0019 already repairs board paraphrase on the student (29/30), so the method arm is dead.
  - The related plan-vs-execution observation (E-0004/E-0010) runs into the K2 graveyard. It also runs into the published "instructions retrieve trajectories" account (arXiv:2609.39971, ECT), whose interventions I could not read. → leads.
- **Gap 3, jitter variance at fixed mean: dropped.** G-0002 (lag-1 autocorrelation −0.01) says the board's delays are independent from one decision to the next. So the only action left is picking which delay quantile to condition on, which is a knob. Every outcome leads to "condition on the right quantile". → leads.
- **Checked from the observations, not a gap.** C-0028's 28/210 board–sim cell flips are fewer than independent single trials would give. At p≈0.85, 2p(1−p)·210 ≈ 54 flips. Same Scene, Different Answer (NeurIPS 2026), which reports large per-episode outcome variance from a fixed initial state, already accounts for that.

```gaps
gaps:
- title: "What sets the LIBERO-Plus Robot-initial-state ceiling: physical/controller feasibility, an OOD proprioceptive input, or start states outside demo support?"
  root_question: "Why does Robot-initial-state success stay ≤ ~62 for every policy, when the same perturbed training that lifts Camera to ~93 leaves Robot at 21-42?"
  contribution: "If it wins: a sizeable share of LIBERO-Plus Robot-axis failures come from initial joint configurations where the benchmark's end-effector operational-space controller cannot execute even a privileged plan. The Robot column then measures controller feasibility, not policy robustness. Benchmark users would report Robot success on feasible initial states. Method papers would stop treating the ~62 ceiling as a robustness target. Our board student's Robot weakness would be re-read. If it loses, the decomposition names which of two fixes applies (proprioceptive reference renormalisation vs teacher rollouts from perturbed starts), and we build that one."
  source_type: "lit-lit (perturbed-training papers vs the coverage account) + lit-open"
  source: "(1) Libra-VLA arXiv:2604.24921 Table 2. SFT on the LIBERO-Plus training set lifts Camera to 92.8-94.5 (OFT+ 92.8, Libra 94.5) but Robot stays 21.1 (π0*), 41.7 (π0.5*), 30.3 (OFT+), 41.8 (Libra). Libra zero-shot Robot is 48.8, above its fine-tuned 41.8. Removing it removes the anomaly against the coverage rival, and the gap falls back to an absence. (2) G-PSMR Entropy 28(9):975: proprioceptive-token debiasing gives +5.8 (26.3→32.2), shrinking to +2.0 at ≥0.35 rad with no dose-response. Removing it removes arm (iii)'s prior and the evidence that the proprioceptive account is partial. (3) LIBERO-Plus arXiv:2510.13626 + CVPR supplement: qpos noise 0.1-0.5, read as 'lack of deep kinematic understanding'. This is the conclusion that would change, and it defines the units. (4) Frontier Goal A rows 1/6: Robot-init is our board student's weakest family; 'no method above ~62'. Removing it removes the board arm only."
  first_pass: "Stage-1 gap 1. Stage 2 added the Libra-VLA per-axis table (perturbed SFT fixes Camera, not Robot), which counts directly against the frontier's coverage rival. It also added a kill precheck: an InteractVLA/Motubrain Robot column ≥90 without homing would refute physical infeasibility. The observations file has no Robot-init line, so it adds no anchor."
  thesis: "New: whether a benchmark axis that every 2026 robustness paper reports measures the policy at all. It serves Goal A (harder benchmarks on the board)."
  hypothesis: "H-feas: a large share of perturbed qpos sit near joint limits or low manipulability, where the end-effector-delta operational-space controller saturates. Under H-feas, a privileged closed-loop scripted oracle using the same controller succeeds on ≤75% of Robot-axis initial states (vs ≥95% nominal). Its failures coincide with logged joint-limit or torque-saturation events. ≥60% of π0.5's Robot-axis failures fall on oracle-infeasible initial states, and π0.5 scores ≥80% on oracle-feasible ones. Second mechanism kept as the fallback branch, H-support: the initial states are feasible, but the policy's trajectory passes through states outside demo support. Under H-support the oracle reaches ≥90%, homing to nominal qpos recovers most of the loss, and proprioceptive nominalisation does not."
  rival: "Frontier coverage account: Robot failures are policy covariate shift, fixed by perturbed data or teacher rollouts. G-PSMR proprioceptive account: the OOD proprioceptive token causes the drop. Both predict a ≥90% oracle and π0.5 failures spread evenly over oracle-feasible initial states. The proprioceptive account further predicts that arm (iii) recovers most of the gap."
  estimand: "Share of π0.5's Robot-axis loss (clean minus Robot success) that falls on initial states where the privileged oracle fails with a logged kinematic event"
  poc: "Free precheck first: read the Robot column for InteractVLA and Motubrain 2.0, and whether the Libra/OFT+ SFT set contains Robot-init perturbations. Units: all LIBERO-Plus Robot-axis initial states, ~1,400 (unverified; ~1/7 of 10,030). Arms: (i) a privileged-state scripted pick-place oracle through the benchmark's own operational-space controller, plus a joint-space-planned oracle that bypasses it, on CPU; (ii) π0.5 and the BCall student as-is, in sim; (iii) the student with nominal proprioception; (iv) the student after scripted homing to nominal qpos. Board: the Robot cells inside our 210-cell set, as-is vs homing (≈30 cells, ≤2 board-h). Scorer: LIBERO success, plus per-step joint-limit and operational-space-controller saturation logs. Precision: ±1.3 pp SE per proportion at n≈1,400; task-cluster bootstrap with 20k draws, seed 20261201. Cost: ≈8 GPU-h for π0.5, ≈2 for the student; the oracle runs on CPU. Within the cap."
  win_kill: "WIN (H-feas), all three needed: nominal oracle ≥95% (an oracle validity gate); Robot oracle ≤75% with ≥80% of its failures carrying a kinematic event; ≥60% of π0.5's Robot failures on oracle-infeasible initial states. Basis: the best Robot score is SRPO's 62, and perturbed SFT stays ≤42. If the joint-space oracle succeeds where the operational-space one fails, the cause is the controller, and a policy-side remedy follows (joint-space or null-space posture actions), tested against OFT+/π0.5 at matched cost. KILL H-feas: oracle ≥90%, or precheck finds a Robot column ≥90 without homing. Then the branch decides. (iii) ≥ (iv) − 5 pp → proprioceptive account; build state-reference renormalisation for the student. (iv) ≫ (iii) → support account; build π0.5 teacher rollouts from perturbed starts (Goal A2) vs perturbed SFT at equal data. Each outcome changes a different action."
```

```searches
searches:
- {query: "Motubrain 2.0 LIBERO-Plus per-dimension results Robot initial state Camera", where: "web", hits: ["llmreference Motubrain 2.0 catalog (no numbers)", "github sylvestf/LIBERO-plus leaderboard"], open: "Motubrain per-axis Robot score not found"}
- {query: "LIBERO-Plus Robot initial state per-dimension table 2026 state of the art", where: "web (arXiv)", hits: ["arXiv:2604.24921 Libra-VLA", "arXiv:2611.20314 NF-VLA (Robot 53.8)", "arXiv:2610.22178 REKI", "arXiv:2609.13984 What Makes an Efficient VLA?"], open: "no Robot score ≥62 found; perturbed SFT does not lift Robot"}
- {query: "arXiv:2604.24921 html Table 2", where: "arXiv HTML", hits: ["arXiv:2604.24921"], open: "whether the LIBERO-Plus training set includes Robot-init perturbations"}
- {query: "arXiv:2609.39971 abstract", where: "arXiv", hits: ["arXiv:2609.39971 When Instructions Retrieve Trajectories"], open: "whether language is masked after target choice; ablation numbers not in abstract"}
- {query: "InteractVLA LIBERO-Plus 99.4 per-dimension", where: "web", hits: [], open: "InteractVLA not found; its Robot column is the main kill precheck"}
refs:
- {id: "arXiv:2604.24921", title: "Libra-VLA: Achieving Learning Equilibrium via Asynchronous Coarse-to-Fine Dual-System", url: "https://arxiv.org/html/2604.24921", checked: "2026-12-12"}
- {id: "arXiv:2609.39971", title: "When Instructions Retrieve Trajectories: Diagnosing and Mitigating Generalization Failures in VLA Models", url: "https://arxiv.org/abs/2609.39971", checked: "2026-12-12"}
- {id: "github:sylvestf/LIBERO-plus", title: "Official repository of LIBERO-plus", url: "https://github.com/sylvestf/LIBERO-plus", checked: "2026-12-12"}
papers:
- {id: "arXiv:2604.24921", title: "Libra-VLA", date: "2026-04", result: "LIBERO-Plus zero-shot avg 79.5 (Robot 48.8, Camera 68.9). SFT avg 82.3 (Robot 41.8, Camera 94.5). Reproduced SFT baselines: π0.5* Robot 41.7 / Camera 70.3; OFT+ Robot 30.3 / Camera 92.8.", assumption: "SFT on the LIBERO-Plus training set (perturbation content unstated)", endpoint: "LIBERO-Plus per-axis success", open: "Why SFT lifts Camera but not Robot (Robot falls 48.8→41.8)", contradicts: "the frontier's data-coverage account for the Robot axis"}
- {id: "arXiv:2609.39971", title: "When Instructions Retrieve Trajectories: Diagnosing and Mitigating Generalization Failures in VLA Models", date: "2026-09", result: "ECT: π0.5 position-swap 36→59% on LIBERO-PRO; UR5e unseen-position 8→88%", assumption: "Instructions retrieve memorised trajectories via task-conditioned internal states", endpoint: "position-swap / unseen-position success", open: "Interventions not visible in the abstract. Does not explain first windows that head for the named object and then fail to lift (our E-0004/E-0010)?", contradicts: "arXiv:2602.24143"}
```

```leads
leads:
- E-0004/E-0010 (first actions head for the named object, yet the named object is rarely lifted first, and no start moved toward the target slot recovers, 0/162) vs arXiv:2602.24143 (skills transfer across layouts) and ECT arXiv:2609.39971 (the instruction retrieves a trajectory, which predicts first windows toward the training slot). Neither account fits. Not proposed, because of the overlap with K2 and ECT's unread interventions.
- Jitter: G-0002 says board delays are independent from one decision to the next, so history-based delay estimators like Motubrain's max-of-recent-delays queue gain nothing. What remains is a quantile knob, not a gap.
- G-0001: 1 vs 4 integration steps costs −8.6 pp on LIBERO-10 for the distilled head, while π0.5 tolerates 1 step (Same Scene, Different Answer). This is the paper's open point 'why few-step tolerance is policy-specific', applied to distilled students.
- E-0019 × Q-Pi40 × CoTinyVLA: does paraphrase training of a 12M head trade off Camera robustness? CoTinyVLA says the cost stays on the language axis at 0.9B. Pending E-0029.
```

I could not verify:
- InteractVLA's and Motubrain 2.0's Robot columns. This is the main kill check, and it costs nothing to run first.
- Whether the LIBERO-Plus training set used for fine-tuning includes robot-initial-state perturbations. If it does not, the coverage explanation survives and the anomaly gets weaker.
- The number of Robot-axis cells in LIBERO-Plus.
- ECT's ablation numbers and interventions.
- What E-0004's "32/82" means exactly.

Sources:
- [Libra-VLA (arXiv:2604.24921)](https://arxiv.org/html/2604.24921)
- [When Instructions Retrieve Trajectories (arXiv:2609.39971)](https://arxiv.org/abs/2609.39971)
- [LIBERO-plus GitHub](https://github.com/sylvestf/LIBERO-plus)
- [NF-VLA (arXiv:2611.20314)](https://arxiv.org/pdf/2611.20314)
- [Motubrain 2.0 catalog entry](https://www.llmreference.com/model/motubrain-2.0-libero-plus)
- [LIBERO-Plus CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Fei_LIBERO-Plus_A_Progressive_Robustness_Benchmark_for_Visual-Language-Action_Models_CVPR_2026_paper.html)
- [OpenVLA-OFT+ model card](https://huggingface.co/argo11/parc2026-openvla-oft-plus-base)
