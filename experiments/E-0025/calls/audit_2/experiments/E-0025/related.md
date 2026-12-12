# Literature map: board, repeatability, Robot-init

7 papers (newest 2026-11); showing 7. Ids listed here need not be searched again.

- arXiv:2611.22584 (2026-11) InteractVLA: Turning VLAs into Interactive Tools for Agentic Robotic Manipulation
  - result: 99.4% with RSI; MR-0 alone 88.5%
  - assumption: External planner and practice instances
  - endpoint: Plus overall success
  - open: No matched-board deployment; comparator populations differ
- arXiv:2611.39249 (2026-11) Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction
  - result: Steering achieved 3.7–7.8 times base-policy success on held-out LIBERO tasks. The real Franka score rose from 32% to 79%.
  - assumption: A person or vision-language model supplies the target position used to choose a steering direction.
  - endpoint: Executed manipulation success on held-out LIBERO tasks and a real-arm score.
  - open: Can the board policy identify and retain the target well enough to realize the motor capability that external steering reveals?
- arXiv:2610.02832 (2026-10) FastOPD: On-Policy Distillation for Lightweight VLA Deployment
  - result: 81.8% two-step vs 71.4% base student
  - assumption: Frozen backbone and teacher flow access
  - endpoint: Four-suite clean LIBERO success
  - open: 59.6% Long; no board robustness
- arXiv:2609.29166 (2026-09) HarnessPAI
  - result: LIBERO-PRO 96.5%
  - assumption: off-board agent
  - endpoint: %
  - open: out of scope
- Entropy:28(9):975 (2026-09) Restoring the Right Stream: Training-Free OOD Robustness for VLA Policies (G-PSMR)
  - result: Frozen OpenVLA-OFT on LIBERO-Plus. Robot-init 26.3→32.2 (+5.8, CI [3.2, 8.5]) with proprio orientation debiasing on 600 gated instances. Blind test 23.8→28.7, not significant after Holm correction. Overall 71.4→72.1. Latency +1.9 ms.
  - assumption: Robot-init perturbation acts through the proprioceptive token
  - endpoint: LIBERO-Plus per-factor success, OpenVLA-OFT
  - open: Gain shrinks to +2.0 at ≥0.35 rad with no dose-response, so most Robot-init loss is unexplained. Single policy, sim only.
  - contradicts: data-coverage account as the only route (training-free gain)
- arXiv:2609.39038 (2026-09) Looking Back to Move Forward: Temporal Verification for Generative Robot Policies
  - result: TeV scored 79.8% on the seven-family average versus 76.0% for TACO and 73.2% for base π0.5. On Robot-init, TeV scored 75.6%, TACO 77.1%, and base π0.5 72.3%.
  - assumption: The verifier can access recent observations and actions and rank four candidate chunks per decision.
  - endpoint: Executed success in simulation on the LIBERO-10 portion of LIBERO-Plus, covering 2,519 task instances.
  - open: Transfer of candidate selection into a single-sample student at matched Pi latency and energy.
- arXiv:2606.16458 (2026-06) RHO
  - result: coding-agent manipulation; Molmo/SAM localise relocated targets with high confidence; failures from a fixed grasp schedule
  - assumption: off-board agent
  - endpoint: LIBERO-PRO
  - open: out of scope (off-board); informs the reach-vs-success gap

## Searches already made

- Raspberry Pi 5 Hailo 8L LIBERO pi0.5 distilled board latency LIBERO Plus; December 2026 small VLA distillation Raspberry Pi edge -> No external Hailo-8L outcome at the target decision and energy budget located.
- LIBERO-Plus leaderboard December 2026; InteractVLA 99.4; Motubrain 2.0 LIBERO Plus model card; official OpenVLA-OFT+ leaderboard -> Agent practice, pooled success and seven-family means differ.
- LIBERO-PRO leaderboard position task December 2026; RageVLA 73%; HexaShell Universal LIBERO-PRO Table 8 -> Full protocol, partial state sets, depth, planning and instruction source affect comparability.
- LIBERO-Plus leaderboard robustness VLA 2026 -> π0.5 not in the official table; 1 trial per cell
- VLA leaderboard LIBERO-Plus pi0.5 total success 2026 robust fine-tuning -> π0.5 LIBERO-Plus total not found
- LIBERO-PRO Robot-init distillation student teacher robustness December 2026 after:2026-12-11 LIBERO Plus -> No qualifying newer board comparison surfaced. The December 9 physical-action paper predates the refresh but is missing from its distillation row.
