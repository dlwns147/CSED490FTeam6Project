Request: R: G-9 (user 2026-12-13: first establish the newest, best work for Pi-class deployment and its gaps, then propose). Read process/frontier.md section "Goal P" (Pi-class leaders: IMPACT/vla.simd, MINERVA, NanoVLA, Ash, RTPolicy, Pi 5 + Hailo-8L depth student arXiv:2611.32718, VLAQuantBench, ActQuant, NPU-offload papers) and its stated gaps. Deliverables D1 (better board head on a harder benchmark) and D3 (one principled idea the board confirms).
Goal P gaps to start from (pick one, name the frontier row behind it):
- G-P1 no Pi-class result on held-out robustness families (Plus/PRO, noun swaps, paraphrases) with task-cluster intervals at matched Pi cost.
- G-P2 no sim-to-board gap analysis of pi0.5 -> NPU-CNN distillation (what the int8 NPU encoder loses, per family).
- G-P3 no same-board W8A8 vs low-bit flow-head success; INT4 heads collapse in VLAQuantBench (7.0% / 70.5% vs 99.0%).
- G-P4 no tail latency (p95) / thermal repeatability or energy per decision / per success on Pi + NPU.
- G-P5 compute allocation between NPU encoder and CPU head (action expert = 67% of time in edge VLAs).
Measured baseline records (ours, board unless noted):
- Method in use t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029); BCall Plus Spatial board 84.8%.
- 9.5M int8 CNN encoder on Hailo-8L + 12M flow head on Pi 5 CPU, async loop E8 at 50 ms, 27-32 ms per decision.
- LIBERO-10 (sim, E-0032): base 58.1, C 60.0, R 58.1 (105 Plus cells); recovery DAgger did not help on average (R-C +12.5 on tasks 2,3,7,8, -10.8 on the rest).
- Dynamic F3 (sim, E-0037): ours 50/100, pi0.5 68/100, TurboVLA 62/100; failures in the place phase.
Do not re-propose: release commitment / split-clock release (batch 9), velocity-input or foresight heads (batch 10), recovery DAgger mixes (E-0032), paraphrase training (E-0029, done).
Wanted: a mechanism for a measured Pi-class gap, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h), and a board confirmation step. Several candidates welcome.
