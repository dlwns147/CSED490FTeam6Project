```first_pass
first_pass: []
```

**Row D has a missing baseline that changes the proposed contest.** The frontier describes on-policy supervision as acting only along the denoising path. That description applies to FastOPD. MT-OPD also collects student robot rollouts, and VLA-MOPD queries the teacher at both the visited observation and the intermediate flow state. A comparison against teacher-rollout BC would therefore leave open whether an existing method already recovers the same failures. Physical-Action Distillation adds a strong rival on the same question: it queries physical actions on visited states and reports 91.9% versus 67.9% for velocity distillation on LIBERO-Long with shared action coordinates. [MT-OPD](https://arxiv.org/abs/2610.21522) · [VLA-MOPD](https://arxiv.org/abs/2611.12286) · [Physical-Action Distillation](https://arxiv.org/abs/2612.14407)

**The five teacher rescues do not establish recoverable damage for the current head.** E-0027 identifies five Robot-init cells where π0.5 succeeds and BCall fails. E-0029 establishes that the stronger paraphrase-trained head still loses nine of 30 Robot-init cells, but the supplied observations do not identify which of those nine the teacher solves. E-0024 also finds 60/84 placements from each start condition, with eight rescues in each direction. These results leave room for a distillation gain, but give no prediction that distinguishes a new recipe from physical-action or velocity supervision on the same visited states. I would update the frontier and retain the deployed head as the board baseline.

**Row H lacks the corresponding board result.** RageVLA establishes substantial PRO headroom in simulation. The packet gives no paired Position or Task result for the strongest deployed head under a fixed instruction source. Consequently, it cannot identify how much of that head’s loss a teacher could recover on those cells. The first informative result would be the overlap between teacher successes and current-head failures on the same PRO starts. That is a baseline measurement, so it does not enter `first_pass`. [RageVLA](https://arxiv.org/abs/2611.23517) · [Official LIBERO-PRO protocol](https://github.com/RLinf/LIBERO-PRO)

```searches
searches:
  - query: "on-policy distillation robot state action flow teacher student FastOPD LIBERO velocity recovery student observations privileged teacher partial observability VLA distillation"
    where: "Web search, verified against arXiv"
    hits: ["arXiv:2610.02832", "arXiv:2610.21522", "arXiv:2611.12286", "arXiv:2612.14407"]
    open: "The papers disagree on the size and direction of the advantage of velocity supervision over action supervision across protocols. None of the retrieved results decides the contest on the deployed head's harder-benchmark failures."
  - query: "LIBERO-PRO Robot-init distillation student teacher robustness December 2026 after:2026-12-11 LIBERO Plus"
    where: "Web search through the 2026-12-12 frontier refresh date"
    hits: []
    open: "No qualifying newer board comparison surfaced. The December 9 physical-action paper predates the refresh but is missing from its distillation row."
  - query: "robot imitation learning privileged teacher partial observability adaptive teacher policy distillation robot visuomotor DAgger action aliasing expert robot policy"
    where: "Web search"
    hits: ["Distilling Realizable Students from Unrealizable Teachers", "arXiv:2609.34018"]
    open: "Observation aliasing is a plausible explanation. The packet supplies no pair of states indistinguishable to the deployed student that require different successful actions."
  - query: "LIBERO-PRO position task RageVLA LIBERO-Plus robot initial state Libra-VLA Robot generalization distillation December"
    where: "Web search, arXiv and official project repositories"
    hits: ["arXiv:2611.23517", "RLinf/LIBERO-PRO", "distortionlab/pre-execution-return"]
    open: "PRO position changes and Plus robot-start changes perturb different quantities. The Robot-init audit cannot establish damage on PRO Position."

refs:
  - {id: "arXiv:2610.02832", title: "FastOPD: On-Policy Distillation for Lightweight VLA Deployment", url: "https://arxiv.org/abs/2610.02832", checked: "2026-12-12"}
  - {id: "arXiv:2610.21522", title: "Multi-Teacher On-Policy Distillation for Flow-Based Vision-Language-Action Models", url: "https://arxiv.org/abs/2610.21522", checked: "2026-12-12"}
  - {id: "arXiv:2611.12286", title: "VLA-MOPD: On-Policy Distillation for Multi-Task VLA Policy Consolidation", url: "https://arxiv.org/abs/2611.12286", checked: "2026-12-12"}
  - {id: "arXiv:2612.14407", title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers", url: "https://arxiv.org/abs/2612.14407", checked: "2026-12-12"}
  - {id: "arXiv:2611.23517", title: "RageVLA: Augmentation-Trained Perception and Action for State-of-the-Art Robustness on LIBERO", url: "https://arxiv.org/abs/2611.23517", checked: "2026-12-12"}

papers:
  - id: "arXiv:2610.21522"
    title: "Multi-Teacher On-Policy Distillation for Flow-Based Vision-Language-Action Models"
    date: "2026-10"
    result: "Velocity supervision gains 6.4–9.5 percentage points over action-loss OPD and teacher-rollout SFT on LIBERO-40."
    assumption: "The trainer can query teacher velocities along student flow paths at student-visited robot states."
    endpoint: "Closed-loop success on LIBERO-40, with additional CALVIN and Meta-World evaluations."
    open: "Per-family Plus and PRO outcomes under the deployed student's resource limits."
    contradicts: ""
  - id: "arXiv:2611.12286"
    title: "VLA-MOPD: On-Policy Distillation for Multi-Task VLA Policy Consolidation"
    date: "2026-11"
    result: "LIBERO mean success-once reaches 98.9% with velocity supervision and 98.15% with endpoint action distillation, from a 75.4% starting point."
    assumption: "Instruction-routed specialist teachers can label observations visited by a shared student."
    endpoint: "Executed LIBERO success-once across tasks."
    open: "Whether the small endpoint-versus-velocity difference survives a robustness shift or an int8 student encoder."
    contradicts: ""
  - id: "arXiv:2612.14407"
    title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers"
    date: "2026-12"
    result: "On LIBERO-Long, physical-action supervision reaches 91.9% versus 67.9% for velocity supervision in shared coordinates. With mismatched normalization the figures are 87.9% and 57.2%."
    assumption: "The trainer can obtain executable teacher action chunks on the collected observations and express them in the student's action convention."
    endpoint: "Executed LIBERO-Long task success for a π0.5 student initially at 0.2%, with a 93.8% teacher."
    open: "The student scale, teacher setup and suite differ from MT-OPD. The reversal in method ranking has no common-unit explanation yet."
    contradicts: "Opposite method ranking to arXiv:2610.21522 across protocols, not a same-unit contradiction."
```