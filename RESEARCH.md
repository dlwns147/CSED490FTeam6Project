# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder (E-0029 PROMOTE; board 187/210 vs 172/210).
- Focus G-7 (D2): dynamic tasks vs pi0.5 / TurboVLA at deployment timing. E-0033/E-0034 HOLD: speed alone does not win; our head loses on F3 placing (34/54 failures in place phase). Tracks G-5/G-6: project track gets GPUs first.
- 08:30 E-0035 CLOSED hold (audit_2 pass): F3 +7.0 [-2,+16]; keep incumbent. D2 has no sim lead -> D-PI-261213-4: batch 13 (scouts/261213-0830-G7b13): K1 teacher rescue after first missed release; K2 position anchoring vs post-failure state. K1: Claude value re-gate -> PARK moderate (40-cell paired branch pilot); Codex value re-gate running. K2 repaired (mirror-displacement bias slope in verified-reachable region) -> Claude re-gate running; Codex K2 re-gate after its K1 re-gate (same thread: cxr gate_codex revise_2 from regate_1.jsonl -> regate_2.md). Next: apply rule.
- 06:40 G-9: Goal P (Pi-class) merged at top of process/frontier.md (check ok). Theses T-1/T-2/T-3 match gaps G-P1/G-P2/G-P4; uncovered gaps: low-bit flow head on board (G-P3), energy per decision, NPU/CPU compute split (G-P5) -> possible T-4, user to decide. Batch 12: K2 adopted as PARK -> C-0055. E-0038 feasibility done 07:45: float encoder runs on Pi (no install); p2 dev 30 cells x 2 pairs: D nonzero 3/60, none repeated, V_hat 0; projected 210-cell half-width 0.007-0.027 < 0.04; 1.3-4.8 board-h -> row 'decides within 12 board-h'. E-0039 prereg: review_1 (6 issues) answered, stage 2 removed; probe p1 done 07:56 (panel 210 scenes / 190 tasks frozen; score39.py; fixtures: noise KILL 199/200, concentrated V=.08 WIN 200/200, diffuse V=.08 WIN 47/200 else inconclusive). review_2: 1 blocking (timing replay) -> probe p2 08:11: applied ticks identical across arms, 11/12 outcomes reproduce. LOCKED 08:15; smoke ok (0 dispatch faults, decision cases as expected); full run E-0039-full on board since 08:25 (~1.3 h; gs09 dlimp work/E-0039/full_launch.log, EXIT line at end). Next: when EXIT, a call runs code/finalize.sh + Breakdown, then audit (verdict of record = score39 verdict_record.json).
- 05:45 G-8/D2 research: batches 9-11c adopted nothing; D-PI-261213-3 pauses D2 scouting until E-0035 (now inconclusive).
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
