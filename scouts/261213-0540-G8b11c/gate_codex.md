```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-13 searches 'robot policy moving target placement post grasp slip transport acceleration dynamic VLAs placement object relative grasp errors' and 'robot on policy distillation VLA corrective DAgger dynamics velocity matching student FastOPD 2610.02832', plus the REUSE and grasp-conditioned placement records. Live 2026-12-13 searches covered counterfactual visual perturbations, held-object versus goal displacement, grasp-offset compensation, visuomotor feedback gain, action Jacobians, and newer VLA distillation and recovery work after 2026-12-12. Searched HISTORY, experiment and claim indexes, graveyard, outcomes and literature for placement, attachment, re-grasp, wrist, recovery and feedback aliases."
  nearest: "arXiv:2612.03212, Not Where You Think, Fig. 3a and supplementary commanded/realized correction definitions, https://arxiv.org/html/2612.03212v1. arXiv:2612.16579, REUSE §5.1 Table 1, https://arxiv.org/html/2612.16579v1. arXiv:2612.08282, visual-to-action Jacobian derivation and Fig. 4, https://arxiv.org/html/2612.08282v1. Frontier FastOPD arXiv:2610.02832 §3 and Tables 2–5. Internal E-0037 done, unaudited measurement; E-0036 abandoned; E-0035 running; E-0034 HOLD; C-0054/E-0032 audited HOLD. G-0003 concerns delay-compensated labels and its revival condition is unmet and distinct."
  shown: "Not Where You Think compares pushed and unpushed branches through the next query, separating commanded from realized correction. Realized recovery falls from 3.9% to 1.6% per step near closure, supporting a general feedback-gain rival. REUSE reports 46.7% direct use versus 89.7% with two-view judgment and teacher regrasp on 698 simulated pencil starts, and documents spontaneous correction by the scissors teacher. These are functional-use interventions with additional regrasp execution. The camera-placement study measures feature Jacobians to rank views. FastOPD improves two-step 451M clean LIBERO success from 71.4% to 81.8% with training-time teacher supervision. None establishes the proposed visual gain contrast. E-0037 reports 48/49 failures re-grasping, without establishing stable attachment variation or teacher compensation. E-0036 finds repeated off-target releases, with release commitment 47.5% versus E8 50.0% on 40 development cells. E-0035 tests ordinary dynamic teacher labeling. E-0032 compares recovery segments against teacher-label fine-tuning on different tasks, yielding -1.9 pp [-10.7,+7.1]. No internal parent owns this intervention."
  open: "Does the student selectively attenuate attachment feedback after accounting for an overall change in feedback gain, and would preserving that sensitivity improve F3 recovery over ordinary teacher labeling at matched deployment cost?"
  reason: "The proposed WIN admits a controller with no attachment-specific loss. Suppose the teacher's target and held gains are 0.20 and 0.60, and the student simply multiplies both by 0.25, yielding 0.05 and 0.15. This preserves the teacher's relative cue weighting exactly. Yet D = (0.05−0.15)−(0.20−0.60) = 0.30. Both directional checks pass, and identical task means would put the bootstrap lower bound above 0.25. The student actually responds more to attachment than destination. Even equal student gains of 0.15 and 0.15 give D = 0.40 against this teacher. Thus a general reduction in feedback can trigger grasp-specific supervision. Conversely, student gains 0.55/0.05 against teacher 0.60/0.30 give D = 0.20 and could trigger KILL despite a large student attachment deficit. This invalidates the allocation decision independently of sample size. The proposed cost for 100 eligible states is correctly 800 calls, 6,400 prefix ticks and 68.28 seconds nominal inference before collection and shams. Ten task clusters give the stated approximate half-widths of 0.143 and 0.250. Eligible yield and paired task dispersion are missing in packet, so neither a precision rejection nor a feasibility clearance is justified. The question has moderate value because a valid answer could direct recovery supervision, while the screen alone cannot establish a deployment improvement."
  contribution: "A selective loss of grasp-dependent visual correction during distillation would justify preserving teacher responses across feasible attachments, while a valid negative result would retire that explanation for stable F3 re-lifts and favor general feedback recovery."
  repair: "Make the decisive prediction distinguish selective attachment attenuation from a shared multiplicative change in feedback gain. Require the claimed within-student target-over-attachment deficit and a teacher-relative departure from proportional cue weighting on the same states. For example, under an explicit common-gain rival with positive teacher target response, Gstudent,target × Gteacher,held − Gstudent,held × Gteacher,target vanishes under proportional scaling. Specify the scale and practical margin independently of weak or reversed teacher responses, and give WIN and KILL rules that address the same loss. Then establish attainable precision and eligible coverage on the corrected paired contrast. A strong method claim would additionally require the proposed matched-cost recovery contest against the validated incumbent or E-0035."
  accept_if: "Re-gate once the revised decision rule excludes the proportional-gain counterexample and the feasibility slice establishes usable attachment interventions and attainable task-cluster precision."
```

```searches
searches:
- query: "robot manipulation policy visual perturbations feedback gain target jump in-hand object pose compensation placement grasp offset visuomotor policy sensitivity action Jacobian"
  where: "Web and arXiv, visual-to-action Jacobian derivation and evaluation"
  date: "2026-12-13"
  found: ["arXiv:2612.08282 Can an Off-the-Shelf Robot Policy Guide Camera Placement?"]
  conclusion: "Action-conditioned visual sensitivity is an established diagnostic for camera selection. Its feature derivatives do not establish executed correction to equivalent destination and attachment displacements."
- query: "VLA policy counterfactual visual perturbations action sensitivity held object goal displacements grasp offset feedback gain placement teacher student after:2026-12-12"
  where: "Web and arXiv"
  date: "2026-12-13"
  found: []
  conclusion: "No newer verified result settling selective attachment-feedback transfer surfaced."
refs:
- id: "arXiv:2612.08282"
  title: "Can an Off-the-Shelf Robot Policy Guide Camera Placement?"
  url: "https://arxiv.org/html/2612.08282v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2612.08282"
  title: "Can an Off-the-Shelf Robot Policy Guide Camera Placement?"
  date: "2026-12"
  result: "Action-conditioned gradients and motion dispersion support camera-pose ranking. Dispersion alone matches the full score for π0.5 but falls to random-level success for π0.5-FedAvg."
  assumption: "Local visual-feature Jacobians around sampled action chunks provide information about view quality."
  endpoint: "Execution-success ranking of camera poses across tasks and checkpoints, Fig. 4 and ablations."
  open: "Whether a distilled policy selectively loses executed feedback about carried-object geometry after accounting for overall feedback gain."
```