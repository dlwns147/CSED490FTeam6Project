# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: BCall (9.5M int8 x4dn3 encoder on Hailo-8L + 12M FiLM flow head on Pi CPU); candidate = paraphrase-trained head t2_ours_para_t (E-0019).
- Running: no experiment (D-008). G-4 analysis: frontier refreshed (process/frontier.md, 2026-12-12, two readers merged); scout batch scouts/261212-0410-G4 running (scout_batch.sh; then gates, repair, dispositions, report to the user). Setup: slim image saved (/NAS/SJ/actquant_261212.tar, 19.4 GB); gs09 docker load (~/dl_imp_setup/load.log) + NAS extract (extract.log); Slurm 1755925 assets, 1755939 image -> SIF.
- Site: PI moved to gsai-login-2 (D-011, 2026-12-12); GS11 retired. GPUs: gs09 0-7 (container dlimp) + Slurm RTX3090 <= 8 (Singularity image); Pi reachable from login, gs09, RTX3090 nodes. Facts: process/sites.md.
- Just finished: kit 563c2e4 -> 11ecda5 applied (kit files, CLAUDE.md rebuilt, CHARTER restructured + goal_sources, sites / memory / probe / cleanup, settings.json). Reply owed: readiness report to the user (Korean).
- Armed wait: none while stopped; cron wake (scripts/wake.py) gives the hourly check (progress + kit pull) when the session is idle.
- Next (setup, no decision needed): when both logs end -> extract the stage tars into /NAS/SJ/dl_imp_vla_data (gs09 mounts it, no local copy); `sbatch cluster/fetch_assets.sbatch` (assets -> /data-store1/.../ssd, SIF build); on gs09 `docker load` + create dlimp (sites.md Container line); smoke both (torch on GPU, import libero, one sim episode via scripts/renv.sh); then delete the stage tars.
- Next (after the user says go): E-0029 board chain from gs09 (`bash /SSD/dl_imp_vla/rt/g379.sh` inside dlimp, one board job). Kit once-items before new scouting: process/frontier.md (two frontier readers), methods.md for supported claims, fix check for unlocked preregs, preregs reported final without audit relabelled (Q-002).
- Open decisions: Q-001 resume (now: D-011 prepares; go pending), Q-002 E-0005/E-0009 audited?, Q-003 publish kit code in the public repo, Q-004 confirm theses + CHARTER 2b / Contributions.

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
- 2026-12-12 D-011: PI moved from GS11 to the cluster login node; GPUs gs09 + Slurm RTX3090 (<= 8); kit 563c2e4 -> 11ecda5.
- 2026-12-07 migrated rloop engine -> kit 563c2e4 (engine in reference/engine/, history in archive/engine/).
- 2026-12-06 user: stop the progress for now; all jobs stopped (E-0029 at 1/210).
- 2026-12-02 engine spend $147.28 of $200 cap.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
