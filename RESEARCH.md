# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: BCall (9.5M int8 x4dn3 encoder on Hailo-8L + 12M FiLM flow head on Pi CPU); candidate = paraphrase-trained head t2_ours_para_t (E-0019).
- Running (user go 12-12, D-013..15: gs09 first, Slurm RTX3090+A5000 <= 4; machine call slots are shared and often full):
  - E-0029 board run DONE 11:27 (g379.done). exec_1 (sonnet, scoring per prereg rule; pull g379/g339/g378 rows) running -> report.md, metrics.json; then audit, close, then G-4 batch 3 (rows B, C).
  - E-0025 board next: exec_2 (sonnet) preparing rt/g380.sh (BCall, 2x30 cells x 3 seeds, 180 episodes), no launch -> then launch check (cxl) -> launch.sh.
  - E-0020 CLOSED HOLD (see Recent). gs09 0-5 free.
  - E-0027 CLOSED HOLD (see Recent). gs09 0-7 free.
- Idle by choice (12-12 09:10): gs09 0-5 and Slurm have no gated GPU work (E-0026/E-0030 are human panels); no filler; batch 3 waits for E-0029.
- Setup done 12-12 07:06: gs09 and Slurm hold identical assets (process/sites.md); stage tars and gs11 fat image removed.
- Records owed: E-0025 blocked -> board after E-0029. Kit 39a5eb1 applied 12-12 06:25 (slots cap 16/8 per project, cost.py, method-contest gate rules); Codex window 76% at 09:20, +2.5%/h -> full in ~10 h (Codex only for E-0027 audit until reset), resets 12-16 04:30: ration Codex to launch checks and audits of running work; no new scout batch until E-0029 ends (its baseline is the batch's new input).
- Open decisions: Q-002 E-0005/E-0009 audited?, Q-003 publish kit code in the public repo, Q-004 confirm theses + CHARTER 2b / Contributions.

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
0. R: G-4 -> batch 1 scouts/261212-0410-G4 done: 0 adopted (K1 stage-cue vs DAgger, K2 grasp tied to training slot: both rejected after two repairs; see dispositions.md). Uncovered frontier rows: A board Plus/PRO + robot-init, B object synonyms w/o LM, C variable delay. Next: batch 2 on A/B/C when the user agrees.
1. E-0029 paraphrase head, all 7 families x 210 cells, board (retention without losses).
2. E-0025 Robot-init vs Language repeats on the Pi (repeatability of C-0028 disagreements); audited by Codex.
3. E-0024 paired nominal/perturbed starts (C-0027; interrupted).
4. E-0020 moving-state name replay; E-0021 π0.5/TurboVLA crossed-object baselines.
5. E-0027/E-0028 teacher overlap + first-chunk comparison on Robot-init; E-0026/E-0030 reader panels (C-0029).
6. E-0023 selector-score reconstruction (audit failed); E-0022 cancelled.

## Recent
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- 2026-12-12 E-0024 HOLD (audit pass): sim Robot-init pose penalty 0.00 pp [-10.26, +8.70], 28 cells, 8 vs 8 rescues; mechanism unqualified. E-0028 abandoned (no target-independent heading reference).
- 2026-12-07 migrated rloop engine -> kit 563c2e4 (engine in reference/engine/, history in archive/engine/).
- 2026-12-06 user: stop the progress for now; all jobs stopped (E-0029 at 1/210).
- 2026-12-02 engine spend $147.28 of $200 cap.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
