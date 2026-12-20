# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- PI MAIN COMPLETE 02:00 (pro_final/pi3_summary.txt): real Pi, 180 starts each: ours 119, TurboVLA 81, SmolVLA 12 (lan 0/90: SmolVLA ran about 62.7 s per decision on the Pi, twice its 30.3 s alone, so 6 decisions under the 9000-tick cap; GPU row 29/180 is the fairer one, cause not checked).
- PI RESULT 05:50 (pro_final/pi_summary.txt): real Pi, object + lan, 180 starts each: ours 119 (66.1%), TurboVLA 81 (45.0%), +21.1 pp [+12.2, +30.0]; positive in every suite and kind (LIBERO-10 +15.0 [+3.3, +26.7]). Limit: TurboVLA does worse on the Pi than on the GPU at 1.2 s (object + lan: only Pi 8, only GPU 19, p 0.052), ours better (22 vs 8): both shifts favour ours, cause unknown; GPU table +7.2 [-2.8, +17.2]. Not audited (rloop off).
- TURBOVLA CHECK RESULT 08:55 (pro_final/tchk_summary.txt): GPU repeat identical (92); delay 25 -> 86 (46 starts flip, lan 53 -> 42 as on the Pi); CPU numerics -> 89 (15 flip). Pi 81 (27 flip vs GPU, p 0.052 without swap) is within the spread of a one-step perturbation: no single cause; episodes chaotic. Main result wording: ours ahead on GPU (+7.2) and Pi (+21.1), size run-dependent.
- GOAL GPU RESULT 21:34 (pro_final/goal_summary.txt): ours 23/48, TurboVLA 17/48, +12.5 pp [+2.1, +25.0] (16 clusters); both 0 on wine-bottle tasks. Queued in the gs09 container (21:45): after pro3.log's third ENDED, `PAR=10 bash goalb.sh "0 1 2" "ours turbo"` (docs/proposal/results/main/run_goal_board.sh, goalb.log, about 1 h on the Pi; Pi head = GPU head, 0.0 difference). Then: Pi table incl. Goal (pro_table.py regex lacks goal), SmolVLA Pi table.
- GOAL FULL GPU RESULT 22:05 (pro_final/goal_summary.txt, 48 starts): ours 23 (100 ms: 18), TurboVLA 17, SmolVLA 13; ours-TurboVLA +12.5 [+2.1, +25.0] at 50 ms, +2.1 [-12.5, +16.7] at 100 ms: fragile; ours-SmolVLA +20.8 [+10.4, +31.2]. The Pi Goal run (queued) decides.
- Goal on the Pi: stopped 02:02 after 16 of ours' round 0 (user 02:00 "굳이 더 안재도 될거 같은데"); Goal stays GPU-only. Restart if wanted: `PAR=10 bash goalb.sh "0 1 2" "ours turbo"` (skips finished). Nothing running on gs09 or the Pi.
- DELAY SWAP RESULT 04:15 (pro_final/delay_summary.txt, 1440 runs): prereg (both lose more from 50 ms to 1.2 s when moving) -5.0 pp [-10.7, +0.6], not shown; at equal delay ours still leads when moving, +6.7 [-1.1, +14.7] at 50 ms, +9.4 [+1.4, +17.5] at 1.2 s. Wording: the moving-target gap (+13.6) is mostly the policy, about a third TurboVLA's own delay. Nothing running on gs09. Next: user's reading of it; no new policy from it.
- Goal status: no deliverable met. D1 (harder benchmark, board): not met; best 187/210 vs 166 for the further-trained TurboVLA, on used cells. D2 (dynamic vs TurboVLA / pi0.5, board): not met. D3 dropped (G-14). Cycles completed: 0. Closed without meeting the goal: D1 1, D2 0.
- Plan D1: 1219-1914-D1 in force (G-19, the PI's): final board run, completions per minute first (failure 60 s), success within 280 actions as safeguard, curve over time beside it, 70 pairs in 5 blocks, about 9 board-h. Used cells: 4.70 vs 1.80 a minute; 187 vs 166 of 210.
- Plan D2: 1219-2136-D2 in force (Codex's): plate passes once, two leave times shared by all arms; S1 sim 24 starts ours vs both TurboVLAs and pi0.5 -> at least 2 of 24 ahead of each and faster -> S2 board 40 starts; else replan.
- Method in use: t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none.
- Reply owed (user): a demo video of the single pass (E-0058 p10, queued 21:40); they decide on the environment after seeing it (G-20). Q-008.
- MAIN EXPERIMENT (G-28, G-29; started 22:31): LIBERO-PRO (object / lan / swap; Spatial, Object, LIBERO-10) with the target sliding at 10 cm/s, all on the real Pi: ours vs TurboVLA vs SmolVLA -> `docs/proposal/results/main/` (PLAN in pro/, `run_pro_board.sh`). gs09 container, `/SSD/dl_imp_vla/work/mainmv`: `smoke.log`, then `pro.log`, outputs `pro/*.json`; rounds of 90 starts per policy; since 22:41 ten simulators at once, the Pi serves one request at a time, unread pictures are not drawn (episodes identical, nd2.sh). Order: round 0 ours, turbo, smol; rounds 1-2 ours, turbo; SmolVLA stays at 90 (rounds 1-2 skipped unless `smol_more` exists). Quick look: SmolVLA on a GPU at the Pi's 30.3 s, same 90 starts (`run_smol_gpu.sh`, smolgpu/), replaced by the Pi run. Table: `pro_table.py pro`. Restart `PAR=10 bash pro.sh "ROUNDS" "ARMS"` skips finished jobs. Swapped positions left out since 00:15 (G-34): object + lan, 180 starts per policy; why they fail: main/swap/README.md (one line of limitation in the write-up). RESULT 00:30 (pro_final/summary.txt, 180 starts each, GPU at Pi times): ours 105, TurboVLA 92 (+7.2 pp [-2.8, +17.2]), SmolVLA 29; median 6.8 / 23.3 / 98.0 s; ours on the Pi 119 of the same 180 (cause of the +8 pp unknown). SPEED SWEEP RESULT 01:15 (pro_final/speed_summary.txt, 120 starts per speed): ours 97 / 89 / 67 / 78, TurboVLA 88 / 66 / 63 / 56 at 0 / 5 / 10 / 15 cm/s; gap +7.5, +19.2, +3.3, +18.3 pp; mean gap when moving +13.6 [+3.6, +23.9]; growth over still +6.1 [-3.1, +15.3], not shown. Queued after it (00:30): speed sweep 0 / 5 / 15 cm/s on the same scenes (`run_speed_gpu.sh`, speed.log, v0 v5 v15): does the gap grow with the speed. Since 23:36 (user asked): all three on GPUs with the Pi's decision time as the delay, 270 starts each: `run_all_gpu.sh`, gpu.log, gpu/ (ours fixed at 50 ms; user 23:45), gpu100/ (ours fixed at 100 ms). Rule: report 50 ms if the two agree, else 100 ms.
- Waiting after it: TurboVLA on LIBERO-10 / Goal / Spatial moving (main/run_turbovla_board.sh), stopped 22:31 with no finished job; supporting table.
- After it: E-0059 (still scenes, supporting): `GPU=5 bash experiments/E-0059/code/p9_board_gs.sh all`; block 1 attempt 1 broke before any episode (launch_note.md).
- E-0058 p9 (single pass) ends by itself; no further step on it unless the user wants it.
- Results behind the proposal: `docs/proposal/results/` (moving Object on the Pi: ours 83/100, TurboVLA 53/100).
- D-039: the rloop process is off; no hourly job, no Codex steps.
- E-0058 p2, p3: released TurboVLA 197 of 200 in its own environment, 176 in ours: task 5's bowl settles 3.5 cm off under MuJoCo 3.8.1 (moved back: 0 -> 9 of 10). Moving-plate checks pass only under 3.8.1.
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
0. D2 under G-18 (fast-reaction environment): plan 1219-1940-D2 -> small sim test. E-0059 (D1) and the rest of E-0058 wait for it.
- Pi timing, CLIP RN50 text encoder on the Pi CPU (user 12-20 20:30): once per task, instruction lengths of the LIBERO tasks, median of repeats; the deck (slide 3) now draws it on the Pi CPU. Start only after the SmolVLA Pi rounds in pro3.log finish (70/120 at 11:01 container time, about 6 h left): one board job at a time, and SmolVLA's Pi compute time is its simulated delay. Estimate before measuring: 0.05-0.6 s.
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
