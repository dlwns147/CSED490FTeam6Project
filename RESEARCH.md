# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Goal status: no deliverable met. D1 (harder benchmark, board): not met; best 187/210 vs 166 for the further-trained TurboVLA, on used cells. D2 (dynamic vs TurboVLA / pi0.5, board): not met. D3 dropped (G-14). Cycles completed: 0. Closed without meeting the goal: D1 1, D2 0.
- Plan D1: 1219-0640-D1 (Codex's, in force): ours vs TurboVLA further trained on pi0.5-labelled rollouts, LIBERO-Plus Spatial, both on the Pi; used cells +10.0 [+3.8, +15.3] by base task, [+0.9, +20.2] by family. S1 passed (E-0059 p3: rival verified, panel list rebuilt; E-0058 p2: parity) -> S2 prereg -> S3 sim screen -> S4 board. Board hours: 70 pairs 6.4, 140 12.7, 210 19.0, cap 12; chance to show a true +10: 40, 62, 76%.
- Plan D2: 1219-1134-D2 (referee, Codex's order, in force): MuJoCo 3.8.1, plate at 10 cm/s, tasks 2, 6, 8, 9; ours vs released TurboVLA vs TurboVLA-BC at Pi timing, official pi0.5 beside them. S1 rules reviewed, then openpi repeats, quiet timing, clock -> S2 prereg -> S3 sim -> S4 live. Data (sim): 53, 45, 51, pi0.5 59 of 60; ten cells in p4: 7, 7, 8, 9-10.
- Method in use: t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none.
- Reply owed (user): asked 12-19 06:42, 07:42, 08:20: (1) D1 scoring (same fresh starts, success within 280 actions, speed apart), (2) up to 19 board-hours for the D1 run instead of 12 (12 h holds only 70 pairs); (3) D2: new seeds on starts used before (tasks 6, 8 have no unused one); Q-008. Storage: do not ask until needed (D-037).
- Running: (a) E-0059 p4 (executor, 10:27, gs09 0-3): do both D1 policies keep their ranking when the bowl sits right; resets, head file, action count, drawing time -> reading -> D1 prereg (Codex author), simulator 3.8.1. (b) review of E-0058/results/p5_protocol.md (process/reviews/E-0058-p5-protocol) -> E-0058 p5.
- E-0058 p2, p3: released TurboVLA 197 of 200 in its own environment, 176 in ours; the cause is task 5's bowl settling 3.5 cm off under MuJoCo 3.8.1 (bowl moved back: 0 -> 9 of 10). The further-trained TurboVLA is not hurt (9, 8 of 10 there). D2's four tasks: 76 vs 77 of 80. Moving-plate checks pass only under 3.8.1 (100; 93, 88 of 100 in older ones).
- Next: as above; the board comparison once at the end (D-022). Novelty is not required (G-14).
- Ruled out: the pause as the cause (E-0039); more of E-0032's labels; belts that drive a grasped bowl (E-0038).
- Armed wait: watch.py; hourly job.
- Open decisions: Q-002, Q-003, Q-004, Q-008.
- Push: approved by the user 2026-12-18 (D-026). E-0031/code/board_chain31b.sh stays untracked.
- Site: Slurm works (RTX3090 checked 12-18, A5000 not); login2's own 12-13 experiments are E-0048..E-0056 (experiments/RENUMBERED.md).

## Standing
- Goal: measured improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
- R: G-9 frontier refresh: merged into process/frontier.md (done); its theses check and research batch served D3, dropped with it (G-14). STAR (arXiv:2612.23995) stays a required comparison to name for D1.
(best first; preregs exist and are locked unless noted)
0. E-0059 p4 -> D1 prereg; E-0058 p5 -> D2 prereg.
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
