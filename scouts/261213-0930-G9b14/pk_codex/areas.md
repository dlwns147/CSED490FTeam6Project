Request: G-9 research track, second batch on Goal P gaps not yet covered (batch 12 covered G-P2: int8 encoder; C-0055 / E-0039 running). Read process/frontier.md "Goal P". Deliverables D1 / D3.
Gaps to start from (name the frontier row behind the one you pick):
- G-P3: no same-board result for a low-bit flow head (W8A8 vs W4A4 / mixed) on closed-loop success; VLAQuantBench reports W4A4 head collapse (7.0% / 70.5% vs 99.0%) on GPU emulation.
- G-P4: no tail latency (p95) / thermal repeatability / energy per decision or per success on Pi + NPU.
- G-P5: compute split between the NPU encoder and the CPU flow head (action expert = 67% of time in edge VLAs); our head runs NFE 4 on the Pi CPU (head ~27 ms of the 27-32 ms decision).
Measured baseline records (ours):
- Decision 27-32 ms on Pi 5 + Hailo-8L: HEF encoder ~8.8 ms per frame (4 frames per decision, previous frames re-encoded), head ~26.6 ms (E-0038 p1, Pi-busy 1.0 s per episode).
- Board LIBERO-Plus Spatial: t2_ours_para_t 187/210 (E-0029). Float encoder on Pi CPU 105 ms per frame; HEF vs float first-chunk action error median 0.018 action std (E-0038).
- Same-seed reruns flip 3-10% of outcomes (E-0025, E-0038).
Do not re-propose: Hailo calibration recipes (batch 12 K1, rejected), scene-level HEF-vs-float variance (C-0055, running), more seeds of earlier tests.
Wanted: a mechanism for a measured Pi-class gap, a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim or <= 4 board-h, readable within 4 h).
