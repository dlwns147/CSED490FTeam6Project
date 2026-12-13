# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder (E-0029 PROMOTE; board 187/210 vs 172/210).
- Focus G-7 (D2): dynamic tasks vs pi0.5 / TurboVLA at deployment timing. E-0033/E-0034 HOLD: speed alone does not win; our head loses on F3 placing (34/54 failures in place phase). Tracks G-5/G-6: project track gets GPUs first.
- 08:30 E-0035 CLOSED hold (audit_2 pass): F3 +7.0 [-2,+16]; keep incumbent. D2 has no sim lead -> D-PI-261213-4: batch 13 (scouts/261213-0830-G7b13): K1 teacher rescue after first missed release; K2 position anchoring vs post-failure state. K1 ADOPTED as PARK -> C-0056; E-0040 feasibility done 09:23 (eligible N failures 12/40, replay faithful, dev +2.5 pp, ~3 GPU-h) -> E-0041 200-cell crossover prereg: review_1 4 blocking (KILL scope, motion contract, b-c both restored, analyzer of record) all accepted; LOCKED 09:35; exec_1 running (runner b/c restored, score41.py, smoke, 200 cells on gs09 4-7). K2 not adopted (Codex R2 REJECT: execution-tracking rival; no accept_if). Next: answer E-0041 review, lock, run on gs09 4-7.
- G-9: batch 14 (scouts/261213-0930-G9b14): K1 few-step flow student sample-recoverable success / candidates vs steps; K2 joint arm-gripper timing in few-step policy; R1: K1 both REJECT moderate -> author repair; K2 value split (Codex PARK strong / Claude REJECT superficial) -> value re-gates running. K1 repaired 09:43; Next: when each gate thread finishes its K2 re-gate, run its K1 last-repair re-gate (revise_2: cxr from regate_1.jsonl -> regate_2.md; clr from regate_1_claude.json -> regate_2_claude.md). Goal P section heads process/frontier.md; theses T-1..T-3 match gaps G-P1/P2/P4; uncovered: low-bit head, energy, NPU/CPU split (possible T-4, user decides).
- E-0039 (C-0055, int8 HEF vs float encoder scene-level variance, 210 scenes x 2 pairs, board): LOCKED 08:15, smoke ok, full run E-0039-full since 08:25 (hef_r1 done 08:47 in 21.6 min; float chains ~3x -> end ~11:20, within 4 board-h; gs09 dlimp work/E-0039/full_launch.log, EXIT line at end). Next: when EXIT, a call runs code/finalize.sh + Breakdown, then audit (verdict of record score39 verdict_record.json). Feasibility E-0038 done (dev: V_hat 0).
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
(best first; preregs exist and are locked unless noted)
0. Next: E-0033 design (G-7 Pi-advantage dynamic tasks). Project track: E-0032 LIBERO-10 recovery distillation (running). Research track: G-4 batches 1-8 closed 0 adopted (scouts/261212-*/dispositions.md).
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-13 E-0035 HOLD (audit_2 pass): student-state pi0.5 DAgger on F3 +7.0 pp [-2,+16], inconclusive sim screen; keep incumbent.
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
