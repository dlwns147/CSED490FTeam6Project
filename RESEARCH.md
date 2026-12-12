# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder (E-0029 PROMOTE; board 187/210 vs 172/210).
- Focus G-7 (D2): dynamic tasks vs pi0.5 / TurboVLA at deployment timing. E-0033/E-0034 HOLD: speed alone does not win; our head loses on F3 placing (34/54 failures in place phase). Tracks G-5/G-6: project track gets GPUs first.
- 05:40 E-0035: base arm incomplete (14/30 jsons at 05:20; exec_5 started 8 lanes on gs09 0-3, code/gs09_base_lane5.sh); N arm complete; collection 400 eps, 31,225 queries. Next: when 30 base jsons exist, a call runs finalize2.sh + Breakdown + Deviations, then audit. Note: Slurm env step ~17x slower than gs09 (query time and delay share matched).
- 06:40 G-9: Goal P (Pi-class) merged at top of process/frontier.md (check ok). Theses T-1/T-2/T-3 match gaps G-P1/G-P2/G-P4; uncovered gaps: low-bit flow head on board (G-P3), energy per decision, NPU/CPU compute split (G-P5) -> possible T-4, user to decide. Batch 12 (scouts/261213-0640-G9b12): 2 candidates, both G-P2 (K1 Hailo int8 calibration recompile on photometric Plus families; K2 scene-level backend effect variance). Codex gate: K1 REJECT moderate, K2 PARK strong. Claude gate: K1 REJECT moderate, K2 REJECT incremental. K1 repaired 06:52 (3-arm compile-recipe contest: 64-row incumbent A vs vendor-strong student-visited B vs B+photometric aug D; WIN D-B >= +8 pp). Running: Codex K2 value re-gate (pid 1087273, regate_1.md), Claude re-gate K1 last repair + K2 value (pid 1090641). Next when regate_1 ends: cxr gate_codex revise_2 (K1 last repair) -> regate_2.md; then apply PROCESS rule, dispositions.
- 05:45 G-8 / D2 research: batches 9, 10, 11, 11c adopted nothing (identification fails; repairs add rules). D-PI-261213-3: stop D2 scouting until new input (E-0035 result); project track carries D2. Inputs gained: E-0036 p1, E-0037 anatomy (failures = first release right after reversal lands 10-16 cm off, then failed static re-place).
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
