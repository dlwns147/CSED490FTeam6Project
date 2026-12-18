# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder (E-0029 PROMOTE; board 187/210 vs 172/210).
- Focus G-7 (D2): dynamic tasks vs pi0.5 / TurboVLA at deployment timing. E-0033/E-0034 HOLD: speed alone does not win; our head loses on F3 placing (34/54 failures in place phase). Tracks G-5/G-6: project track gets GPUs first.
- 12-18 PI runs in gs09 dlimp (login2/Slurm unreachable; no Codex). G-10 -> E-0038 continuous-motion benchmark (prereg revised after review_1 and exec_1; not locked). M1 dropped (gate g2). Two belts tried for M2: exec_4 keeps a touched bowl moving but launches it (g2 fail) -> fallback exec_3 belt, claims scoped to "moves until touched", G-10 unmet. Full run done 08:19: INCONCLUSIVE / score.py hold (results/full/stage.md): D +6.7 pp [-28.0,+41.5]; moving success OURS 89/97, N 90, TV 80, PI0 91; speed 0 OURS 97, TV 95; R_move 2.71 vs R_static 3.17; the gap is task 8 alone (TV 30% vs OURS 90%). Running: audit (Opus, audit.md, incl. task 8 cause). Next: audit -> close E-0038 -> final slides. Raw traces only on gs09 work/E-0038/out (65 MB, git-ignored). E-0035 code/results only on login2: commit when back.
- G-9 frontier refresh (scouts/frontier-261213b) was a login2 call: paused while login2 is unreachable.
- 05:45 G-8 / D2 research: batches 9, 10, 11, 11c adopted nothing (identification fails; repairs add rules). D-PI-261213-3: stop D2 scouting until new input (E-0035 result); project track carries D2. Inputs gained: E-0036 p1, E-0037 anatomy (failures = first release right after reversal lands 10-16 cm off, then failed static re-place).
- 05:15 E-0036 dropped before lock (probe p1: no release postponement; 16-18 off-target releases per episode; RC = E8). Fact -> observations, batch 10 K1.
- 04:55 E-0032 CLOSED hold (audit pass): base 58.1, C 60.0, R 58.1; R-C -1.9 [-10.7,+7.1].
- E-0031 round 2 done: screening chain GPU render + persistent workers 2.2 s/ep (chunks differ from CPU render); reference CPU 8-client 10.9 s/ep; timing claims on the single-client chain.
- Kit 463b2d9 (both models must propose: Codex stage 2 develops a lead; directives consolidated 2.3 KB; D-020 line reapplied in kit.sh). Codex window 33% of 7 d, full in ~41 h at this rate, resets 12-19 (told user 05:00).
- Storage: /data-store1 quota 90% (ours 133 GB) -> user decides. Open decisions: Q-007 (moot: E-0032 closed), Q-002, Q-003, Q-004.

## Standing
- Goal: novel, principled improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
- R: G-9 (user 12-13 06:20, refines G-8) frontier refresh with a dedicated Pi-class section (edge CPU/NPU small policies: best methods, numbers at matched device cost, limits, what none does) -> theses re-checked -> research batch from its rows.
(best first; preregs exist and are locked unless noted)
0. Next: E-0033 design (G-7 Pi-advantage dynamic tasks). Project track: E-0032 LIBERO-10 recovery distillation (running). Research track: G-4 batches 1-8 closed 0 adopted (scouts/261212-*/dispositions.md).
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
