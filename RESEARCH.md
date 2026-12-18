# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Goal status: no deliverable met. D1 (harder benchmark, board): not met; LIBERO-Plus LIBERO-10 board 66/105 vs pi0.5 85/105 sim; 210-cell panel 187/210 vs 172/210 for the predecessor (E-0029). D2 (dynamic vs TurboVLA / pi0.5, board): not met. D3 (novel idea): none adopted. Cycles completed: 0. Closed without meeting the goal: D1 1, D2 0.
- Plan D1: 1219-0231-D1, step S1 = register E-0057 -> S2 run -> S3 board. So far: plain training on paired camera views 33 -> 65% on moved views in simulation (E-0042 p4: +26.9 pp [+8.0, +46.5], one seed, development units, unaudited; none on 3 untrained tasks); its command gain survives the Hailo features (p5: ratio 1.00 [0.97, 1.06]). Over all seven families (E-0057 p2, 140 development pairs): Camera 7 -> 12 of 20, average -2.1 pp [-12.9, +8.6], task 8 6 -> 1 of 14. Contribution: none (existing method).
- Plan D2: 1219-0343-D2 (referee), S1 = E-0058 p1 qualify TurboVLA (44/50 clean vs 99.2% published, all on task 5) and pi0.5 -> S2 train our head on pi0.5's moving-plate rollouts vs two plate-at-rest controls -> S3 register -> S4 sim, then board. Known (E-0043 p7, post hoc): our loss is 37 timeouts after the release; faster successes alone give 2.38/min vs pi0.5's 3.55. p6's counts of how stays ended were wrong (D-PI-261219-p6-corrected). E-0043 (sim, audited, OPEN): vs TurboVLA 1.37x rate [0.81, 2.47], +0.7 pp [-16.7, +18.7]; vs pi0.5 -12.7 pp [-22.7, -3.3]. Contribution: none.
- Method in use: t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none.
- Reply owed (user): do the two evaluations measure what they want (D1: average over seven perturbation families, 520 actions; D2: bowl at rest, plate reversing, 3 s on it); the machine-level install, Q-003, Q-008.
- Running: (a) E-0058 p1, gs09 GPUs 0-3 -> reading -> S2. (b) E-0057 p2 done: the design fails its own precision conditions (15.2 pp vs 13; clean 18.0 vs 10) and a Camera-only gain (+3.9 pp on the seven-family average) can never pass its +8 pp rule; not run as written. Codex reading of p2 (mine in process/readings/E-0057-p2/pi.md) -> new D1 plan.
- Next: as above; the board comparison once at the end (D-022). D1's missing piece is still a contribution.
- Ruled out: the pause as the cause (E-0039); more of E-0032's labels; belts that drive a grasped bowl (E-0038).
- Armed wait: watch.py; hourly job.
- Open decisions: Q-002, Q-003, Q-004, Q-008.
- Push: approved by the user 2026-12-18 (D-026). E-0031/code/board_chain31b.sh stays untracked.
- Site: Slurm works (RTX3090 checked 12-18, A5000 not); login2's own 12-13 experiments are E-0048..E-0056 (experiments/RENUMBERED.md).

## Standing
- Goal: novel, principled improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
- R (first reader done 2026-12-18: scouts/frontier-261218/pi_class.md; second blind reader and merge into process/frontier.md after E-0042's result): G-9 (user 12-13 06:20, refines G-8) frontier refresh with a dedicated Pi-class section (edge CPU/NPU small policies: best methods, numbers at matched device cost, limits, what none does) -> theses re-checked -> research batch from its rows. [01:15: both readers merged into process/frontier.md (Goal P refresh); next: theses re-checked against it and the batch areas, as a Direction with Codex, after the E-0043 and E-0042 p4 results. STAR (arXiv:2612.23995) is a new required baseline for D1.]
(best first; preregs exist and are locked unless noted)
0. E-0057 p2 reading (running) -> plan D1, E-0058 p1 (running).
- Storage: /data-store1 user quota 1804 of 2000 GB. Measured 12-18 23:45: this project's largest folders sum to about 75 GB (ckpt 15, huggingface 14, dfc3 13, image 8, es 7.5, dfc4 7), so most of the use is outside it: the user decides. process/site_cleanup.sh stays off: renumbered login2 experiments keep their old names on disk (E-0038 there = E-0048 here).
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-19 E-0043 closed, hold (audit pass): moving plate, simulation with Pi-measured delays, ours against released TurboVLA OPEN on both panels; no throughput win, no noninferiority, no board claim.
- 2026-12-13 (login2, merged 12-18) E-0035 INCONCLUSIVE, hold: dynamic-trained head N - base on F3 v10 +7.0 pp [-2,+16] (200 cells); the panel stops moving after release (G-10), so it does not answer D2. E-0049 (was E-0039) int8 vs float encoder KILL; E-0051 (was E-0041) pi0.5 takeover after a missed release KILL, +3.0 pp [-2.0,+8.5].
- 2026-12-18 E-0042 HOLD (audit pass, sim): swapping the picture does not explain Background and Sensor failures (OPEN); Camera cells go from 30 to 87% with the clean view (descriptive, 15 cells).
- 2026-12-18 E-0040 HOLDS (audit pass, board in the loop, target moves until touched, 5 tasks): our head's success on the board is within 10 pp of sim (-1.0 [-5.2,+3.1]); throughput unresolved; every board decision takes 2 steps.
- 2026-12-18 E-0039 KILL (audit pass, sim, target moves until touched, 5 tasks): removing the 1.2 s pause does not restore moving first grasps (OURS -13.3 pp [-24.0,-2.7], TurboVLA -6.0 [-16.0,+3.3]). Post hoc: both hands follow the bowl late and only in part.
- 2026-12-18 E-0038 HOLD (audit pass, sim, target moves until touched): moving success OURS 89/97, TurboVLA 80/97, pi0.5 91/97; D +6.7 pp [-28.0,+41.5], carried by task 8; speed ratio 3.17 at rest, 2.71 moving. E-0035 abandoned (superseded).
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
