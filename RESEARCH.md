# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 x4dn3 Hailo-8L encoder (E-0029 PROMOTE 12-12; board 187/210 vs BCall 172/210).
- G-7 (22:30): priority = hard tasks where the on-board policy's speed / real timing matters (moving, perturbed, changing targets) vs pi0.5 / TurboVLA at deployment timing; E-0033 HOLD: speed advantage = time-to-completion (ours done < 14 s; stop-and-think needs 30-40 s); no deadline -> slow catches up. E-0034 HOLD (sim): throughput OURS/TurboVLA F2 1.23 [0.82,1.76], F3 0.83 [0.48,1.49]; real TurboVLA is fast enough (16-18 s); our head loses on failures and F3 placing. Speed alone does not win -> E-0035 (user go 01:45): head fine-tuned on pi0.5 labels in F2/F3 dynamic tasks; exec_1 + review_1 running; board if success +10 pp and throughput vs TV LB > 1. E-0032 continues but PI stops chain2 (helper pid in helpers.txt) before training if the recovery yield is low; report yield first.
- Tracks (G-5/G-6, user 12-12 19:40): course project, aim = runs well on the board. Project track (known-method transfers, no novelty gate) gets GPUs first; research track (scout / gates) continues.
- 05:05 Batch 9 K1 (release postponement): Codex gate REJECT moderate (rule already in VREgo; WIN does not separate gripper commitment from arm continuity) -> repair_1 by Claude scout (pid 789815) -> re-gate (last repair). Project-track transfer E-0036 (VREgo release-commit vs E8, F3 200 cells, gs09 0-3): review_1 (sol) + exec_1 build/smoke running in parallel; lock after review, then full run.
- 03:05 E-0035 (rev 1, unreviewed; review 2 needs probe p1 = collection counts): exec_2 done: data copied, smoke ok (labels = decisions), chain E-0035-chain2 on gs09 GPU 4-7 (collect 400 student episodes w/ pi0.5 labels -> train N 8000 it -> N eval F3 inits 0-19, F2, static). Base eval: Slurm shards pi_E-0035-basefull-s0..11; exec_4 (pid 503255) moves pending shards to gs09 6-7. When chain2.log EXIT 0 and base complete -> new call runs code/finalize2.sh (analyze2.py). Base shards s4-11 run on gs09 6-7 alongside chain2 (load may shift wall-clock timing): finalize must report delay share and query timing per arm x host and flag a mismatch before any verdict. Deviations to put in review 2: dynamic-set weight 0.5, static scored at 220 steps from 1200-step runs.
- 04:55 E-0032 CLOSED hold (audit_1 pass): base 58.1, C 60.0, R 58.1; R-C -1.9 [-10.7,+7.1]; C-0054 stays hypothesized; post-hoc R-C +12.5 on high-recovery tasks (not a claim).
- Running (D-013..17):
  - E-0031 round 1 done: board 97.8 -> 10.9 s/episode (8 parallel sim clients + lazy render + threaded Pi server, rt_gate/*31*), Pi noise seeded, sim determinism 20/20; Pi head 32 -> 27 ms unexplained (1-step delay share 0.70 -> 0.93): every board comparison runs all arms on one chain. Round 2 (exec_2): head-time cause, GPU EGL render, persistent env. Round 2 done 02:55: GPU render + persistent workers 2.2 s/ep (screening chain; chunks differ from CPU render), CPU 8-client 10.9 s/ep reference; timing claims on single-client chain (report.md PI decision).
- Sim-first (D-017); ad-hoc short board checks allowed when they speed iteration (D-018). Scout batches 1-8 adopted nothing (Q-006 answered by G-5/G-6).
- Kit 902554e (12-13 03:20; components D1-D3 in CHARTER 1.1; E-0032 -> D1 (a), E-0035 -> D2 (a), user go). Codex window resets 12-19.
- Storage: /data-store1 user quota 1.89 of 2.0 TB (90%) at 13:30; ours 133 GB; rest other projects -> user decides.
- Open decisions: Q-007 E-0032 GPU-h ~44 vs cap 12, Q-002 E-0005/E-0009 audited?, Q-003 publish kit code in the public repo, Q-004 confirm theses + CHARTER 2b / Contributions.

## Standing
- Goal: novel, principled improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
(best first; preregs exist and are locked unless noted)
0. Next: E-0033 design (G-7 Pi-advantage dynamic tasks). Project track: E-0032 LIBERO-10 recovery distillation (running). Research track: G-4 batches 1-8 closed 0 adopted (scouts/261212-*/dispositions.md).
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
