# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 x4dn3 Hailo-8L encoder (E-0029 PROMOTE 12-12; board 187/210 vs BCall 172/210).
- G-7 (22:30): priority = hard tasks where the on-board policy's speed / real timing matters (moving, perturbed, changing targets) vs pi0.5 / TurboVLA at deployment timing; design E-0033 next. E-0032 continues but PI stops chain2 (helper pid in helpers.txt) before training if the recovery yield is low; report yield first.
- Tracks (G-5/G-6, user 12-12 19:40): course project, aim = runs well on the board. Project track (known-method transfers, no novelty gate) gets GPUs first; research track (scout / gates) continues.
- 22:10 E-0032: Slurm teacher start fixed (n40 bad node, Triton libcuda, feat npz); pool-slurmf (Slurm 4) + gs09 pool/base eval running (gs09 parallelism 16 -> 8); old chain stopped; exec_5 writes chain2 helper + smoke items. E-0031 round 2 board passes running on gs09 (next: code/r2_pull.sh).
- Running (D-013..17):
  - G-4 batches 3-5 closed 0 adopted (batch 5: K1 stopped on board precision, K2 dropped as RoG-DAgger transplant). Q-005 to the user: board precision cap (A raise cap, B sim-primary + board for >=15 pp, C Plus variants as clusters); PI default B+C.
  - E-0031 round 1 done: board 97.8 -> 10.9 s/episode (8 parallel sim clients + lazy render + threaded Pi server, rt_gate/*31*), Pi noise seeded, sim determinism 20/20; Pi head 32 -> 27 ms unexplained (1-step delay share 0.70 -> 0.93): every board comparison runs all arms on one chain. Round 2 (exec_2): head-time cause, GPU EGL render, persistent env.
  - E-0032 (project track): LIBERO-10 BCall head (board 62.9, pi0.5 81.0) + pi0.5 labels + recovery segments; rev 1 after exec_1 caught a Spatial-head base; rev 3 locked (D-PI-261212-3). Base eval running gs09 4-7 (E-0032-base-eval); exec_3 collects pool + recovery (rev 3 trigger) on gs09 0-3 + Slurm 4, trains C/R, analyze.py.
- Sim-first (D-017); ad-hoc short board checks allowed when they speed iteration (D-018). Idle by choice: gs09 0-7, Slurm 0/4. Batch 7 (scouts/261212-1745-G4b7, T-2): K1 projection vs paraphrase training: REJECT strong x2 -> re-gate 2 REJECT -> batch 7 closed, 0 adopted. Batch 8 (LIBERO-10 / moving) 0 candidates (TILDE answers on-policy distillation). Batches 1-8 dry -> Q-006 answered by G-5/G-6.
- Kit 6aa03c9 (12-12 21:05). Codex window resets 12-19.
- Storage: /data-store1 user quota 1.89 of 2.0 TB (90%) at 13:30; ours 133 GB; rest other projects -> user decides.
- Open decisions: Q-007 E-0032 GPU-h ~44 vs cap 12, Q-002 E-0005/E-0009 audited?, Q-003 publish kit code in the public repo, Q-004 confirm theses + CHARTER 2b / Contributions.

## Standing
- Goal: novel, principled improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0013 name response transfers to HEF features (Δ≤0.008); E-0014 aux target loss inert.
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
(best first; preregs exist and are locked unless noted)
0. Project track: E-0032 LIBERO-10 recovery distillation (running). Research track: G-4 batches 1-8 closed 0 adopted (scouts/261212-*/dispositions.md).
1. E-0029 paraphrase head, all 7 families x 210 cells, board (retention without losses).
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).
4. E-0020 moving-state name replay; E-0021 π0.5/TurboVLA crossed-object baselines.
5. E-0027/E-0028 teacher overlap + first-chunk comparison on Robot-init; E-0026/E-0030 reader panels (C-0029).

## Recent
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
