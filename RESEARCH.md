# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-07 12:35 (migrated from the rloop engine to kit 563c2e4; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: BCall (9.5M int8 x4dn3 encoder on Hailo-8L + 12M FiLM flow head on Pi CPU); candidate = paraphrase-trained head t2_ours_para_t (E-0019).
- Running: NOTHING. User stopped all work twice (last 2026-12-06); engine, cron, GPUs, Pi all idle and clean. Do not restart without a user instruction.
- Just finished / reply owed: kit migration (this page). Owed to user: answers in decisions.jsonl Q-001..Q-004.
- Armed wait: none (stopped).
- Cluster: setup for a Slurm cluster in cluster/README.md (bootstrap.sh, job.sbatch); board jobs stay one-at-a-time from a host that reaches the Pi.
- Next (when the user says resume): E-0029 = paraphrase head on all 210 fresh LIBERO-Plus cells on the board (stopped at 1/210, no verdict; prereg locked). Restart on GS11: `mkdir -p /SSD/dl_imp_vla/rt/g379; rm -f /SSD/dl_imp_vla/rt/g379.done; bash /SSD/dl_imp_vla/rt/g379.sh` (one board job at a time). Then the queue below.
- Open decisions: Q-001 budget/continuation, Q-002 E-0005/E-0009 audited?, Q-003 publish kit/engine code in the public repo, Q-004 confirm theses + CHARTER §2b/Contributions.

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
1. E-0029 paraphrase head, all 7 families x 210 cells, board (retention without losses).
2. E-0025 Robot-init vs Language repeats on the Pi (repeatability of C-0028 disagreements); audited by Codex.
3. E-0024 paired nominal/perturbed starts (C-0027; interrupted).
4. E-0020 moving-state name replay; E-0021 π0.5/TurboVLA crossed-object baselines.
5. E-0027/E-0028 teacher overlap + first-chunk comparison on Robot-init; E-0026/E-0030 reader panels (C-0029).
6. E-0023 selector-score reconstruction (audit failed); E-0022 cancelled.

## Recent
- 2026-12-07 migrated rloop engine -> kit 563c2e4 (engine in reference/engine/, history in archive/engine/).
- 2026-12-06 user: stop the progress for now; all jobs stopped (E-0029 at 1/210).
- 2026-12-02 engine spend $147.28 of $200 cap.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
