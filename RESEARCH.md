# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Method in use: BCall (9.5M int8 x4dn3 encoder on Hailo-8L + 12M FiLM flow head on Pi CPU); candidate = paraphrase-trained head t2_ours_para_t (E-0019).
- Running (user go 12-12, D-013..15: gs09 first, Slurm RTX3090+A5000 <= 4): E-0029 board chain on gs09 (pid 933, done file rt/g379.done; probe prints "end"). E-0024: launch_1 check FAILED (6 code issues: opening-step command/target/pose logging, contact pairs, replay frame hashes, cell weighting, discordance counts, resume validation) -> exec_2 done (hash 28469dc1, smoke ok, replay exact) -> recheck launch_2.md running (Codex resume); pass -> bash code/launch.sh. PI owes: prereg revision = scorer calibration on separate traces + fix-check marker (launch_1 issue 7). Executors exec_1 (sonnet, $10 each, waiting for machine call slots 6/6): E-0020 capture (gs09 4-5), E-0028 first-chunk (gs09 6-7), E-0027 teacher arms (Slurm <= 2). G-4 batch 2 scouts/261212-0600-G4b2 (rows A, B, C).
- Setup in flight: gs09 has pi0.5 weights, baselines, huggingface/local. Slurm: SIF built (8.9 GB, 05:57); GPU smoke ok (job 1756614: torch cuda on RTX3090; job.sbatch re-adds /.singularity.d/libs after renv.sh). Asset jobs 1755925 (core -> /data-store1, running), 1756264 (extra.tar), 1756448 (local.tar) -> then sim smoke (import libero, one episode). E-0027 exec_2 running.
- Next: all three Slurm setup jobs done -> Slurm smoke via cluster/job.sbatch, then delete the stage tars. Each executor ends -> cresult, read report.md; status ready -> launch check (PROCESS step 5). Batch 2 done -> gates.
- Not staged: /SSD/dl_imp_vla/turbo_ft (118 GB, TurboVLA FT ckpts + DAgger data) — gs09 /SSD has ~190 GB free; stage only the subdirs an executor names.
- E-0028 exec_1 ready (hash 51ecad40) but sanity (b) FAILS on smoke: teacher nominal |heading err| 0.31 rad (cell 270 ~0.6, 291 ~0.03) vs registered < 0.05 (void rule). Cause is design: the prereg never defines the heading target (executor chose hand -> black bowl, plan[0:8] xy). Held, not launched. PI owes prereg revision R1 (before data): a model-relative reference (perturbed first-chunk heading vs the same model's nominal-start first-chunk endpoint) or a defined grasp-approach target, with a void rule tolerant of curved approaches; Codex review, then re-smoke. Raw chunks saved, so no model rerun needed for the smoke.
- Records owed: E-0021 has exec_report.md + metrics.json (ran on gs11, pi0.5 named first lift 0.22 vs BCall 0.05) but was never audited/closed -> audit (step 7) next free PI slot. E-0025 status blocked (exec_report.md) -> board, after E-0029. experiments/index.md shows "ESTIMAND MISSING" for every prereg (index format gap) -> issue report.
- Open decisions: Q-002 E-0005/E-0009 audited?, Q-003 publish kit code in the public repo, Q-004 confirm theses + CHARTER 2b / Contributions. (Q-001 closed: user go 12-12.)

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
