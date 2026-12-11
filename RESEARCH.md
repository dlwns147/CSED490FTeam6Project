# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: BCall (9.5M int8 x4dn3 encoder on Hailo-8L + 12M FiLM flow head on Pi CPU); candidate = paraphrase-trained head t2_ours_para_t (E-0019).
- Running (user go 12-12, D-013..15: gs09 first, Slurm RTX3090+A5000 <= 4; machine call slots are shared and often full):
  - E-0029 board chain on gs09 (pid 933, done file rt/g379.done; probe prints "end").
  - E-0024 CLOSED HOLD (see Recent). gs09 0-3 free.
  - E-0020 RUNNING since 08:00 on gs09 4-5 (launch_4 ok, hash 975f5898): 4 capture workers (done files results/cap/done_E-0020-cap-*) then E-0020-expert (end = "EXIT" in its log, end line in the gs09 checkout jobs.jsonl); ~2.3 GPU-h. End: copy end lines, pull, finalize.sh.
  - E-0027 RUNNING since 08:35 on gs09 6-7 (launch_3 ok, hash e3719f4a): runs E-0027-full-s0/s1 (pids 88311/88342 in dlimp), 180 rollouts; end = "EXIT" line in each log (results/logs, gs09 checkout). Budget guard: cap 8 GPU-h = 4 h wall on 2 GPUs -> if not done by 12:35, end by pid and record the partial panel.
  - E-0028 ABANDONED 12-12 (review_1: open-loop first-chunk heading has no target-independent reference; question kept by E-0027). gs09 6-7 freed -> E-0027 full run.
- Idle by choice (12-12 08:35): gs09 0-3 and Slurm have no gated work; filler is not run (E-0027 kept on its checked GPUs 6-7).
- Setup done 12-12 07:06: gs09 and Slurm both hold the same assets (core, pi0.5 weights, baselines, huggingface/local, LIBERO env assets); stage tars deleted; gs11 fat image actquant:261212 removed (slim 261212slim + /NAS/SJ/actquant_261212.tar kept). turbo_ft (118 GB) not staged.
- Records owed: E-0021 ran on gs11 (pi0.5 named first lift 0.22 vs BCall 0.05): audit_1 FAILED (BCall reference rows g363 not retained -> unscorable) -> exec_a1 recovered g363 (150/150 keys matched; same intervals pi0.5 +17 [+4,+33] lift, +10 [+2,+19] place; retention gate unmet for both) -> audit_2 running. E-0025 blocked -> board after E-0029. Kit 39a5eb1 applied 12-12 06:25 (slots cap 16/8 per project, cost.py, method-contest gate rules); Codex window 75% of 7 d, +0.5%/h -> full in ~45 h, resets 12-16 04:30: ration Codex to launch checks and audits of running work; no new scout batch until E-0029 ends (its baseline is the batch's new input).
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
- 2026-12-12 E-0024 HOLD (audit pass): sim Robot-init pose penalty 0.00 pp [-10.26, +8.70], 28 cells, 8 vs 8 rescues; mechanism unqualified. E-0028 abandoned (no target-independent heading reference).
- 2026-12-12 D-011: PI moved from GS11 to the cluster login node; GPUs gs09 + Slurm RTX3090 (<= 8); kit 563c2e4 -> 11ecda5.
- 2026-12-07 migrated rloop engine -> kit 563c2e4 (engine in reference/engine/, history in archive/engine/).
- 2026-12-06 user: stop the progress for now; all jobs stopped (E-0029 at 1/210).
- 2026-12-02 engine spend $147.28 of $200 cap.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
