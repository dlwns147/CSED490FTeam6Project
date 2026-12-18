# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Goal status: no deliverable met. D1 (harder benchmark, board): not met; LIBERO-Plus LIBERO-10 board 66/105 vs pi0.5 85/105 sim; 210-cell panel 187/210 vs 172/210 for the predecessor (E-0029). D2 (dynamic vs TurboVLA / pi0.5, board): not met. D3 (novel idea): none adopted. Cycles completed: 0. Closed without meeting the goal: D1 1, D2 0 since the strategy review (D-PI-261218-D2).
- Cycle D1: theory: the LIBERO-10 head loses to pi0.5 mainly when the camera viewpoint changes (E-0042, descriptive: 30 -> 87% with the clean view), not through background or noise -> method: none (contribution: none yet; closest existing: paired-view velocity agreement, arXiv:2608.06965, a baseline) -> baseline t2_l10_dagger3bcall -> prediction: none -> last result: E-0042 OPEN on appearance -> missing link: is it the view or the instruction tag (p1), then a design. Budget 8 GPU-h, 2 spent.
- Cycle D2: theory "the pause costs moving grasps" refuted (E-0039); the board matches sim for our head (E-0040) -> method: head in use (contribution: none, a system comparison) -> baseline TurboVLA at Pi timing -> prediction: E-0043 prereg -> missing link: test. Budget 20 GPU-h, then 8 board-h.
- Method in use: t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none.
- Reply owed: the user decides the machine-level install, Q-003, Q-008.
- Running (Opus subagents): E-0042 probe p1 (Opus subagent, GPUs 4-7, about 0.6 GPU-h): cost of the benchmark's instruction tag. E-0043 exec_1, plate that never stops, Pi timing of TurboVLA, checkpoint pilot, GPUs 1-3 and the Pi.
- Next: p1 -> D1 design for viewpoint change through the gate. E-0043 report -> fix check -> lock -> stage S in sim; the board once at the end (D-022).
- Moving (D-023, D-025): gsai-login-2 merged the gs09 line locally on 2026-12-18 (not pushed; backup branch backup/login2-pre-merge-261218). One PI at a time: login2 starts no run, call or push until the gs09 session has committed, pushed and ended. Then: pull, `bash cluster/preflight.sh`, asset sync, smokes (cluster/README.md steps 3-6).
- Ruled out: the pause as the cause (E-0039); more of E-0032's labels; belts that drive a grasped bowl (E-0038).
- Just finished: E-0039 KILL, E-0040 HOLDS, E-0042 hold (audits pass); E-0041 gates pass.
- Armed wait: subagent notifications; watch.py; hourly job. Idle GPUs are assigned to the builds.
- Open decisions: Q-002, Q-003, Q-004, Q-008.
- Push (D-006, Q-008): checked 2026-12-18, no unpushed file or commit holds the Pi address or key path; the user name (12 files) and the port digits (129 files, may be chance) match, and both already match files on the public main. User decides before login2's commits are pushed. Keep experiments/E-0031/code/board_chain31b.sh untracked until it is checked.
- Site: login2 and Slurm reachable again (checked 2026-12-18 21:56); Codex CLI is here. Login2's own 12-13 experiments are now E-0048..E-0056 (experiments/RENUMBERED.md).

## Standing
- Goal: novel, principled improvements to a distilled robot policy on Pi 5 + Hailo-8L, board-measured, on harder benchmarks, vs π0.5 / TurboVLA at deployment timing -> CHARTER.md
- Theses (proposed, await Q-004): T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim deployment gap -> process/theses.md
- Claims (full ledger knowledge/claims.jsonl, ~43; graveyard knowledge/graveyard.jsonl):
  - C-0001 board Spatial 81.9 [76.7, 86.7], board−sim −1.0 [−5.7, +3.8] (E-0001); BCall vs TurboVLA +2.9 [−2.9, +8.6] (Q-Pi40); π0.5 ref 91.9.
  - C-0002 crossed-name Object: directed first-lift switch 1/20 on board. C-0003 reset-frame steering needs rho=0 + early weighting (0.83-0.86 with hist fix, E-0002/3/9). C-0005 steering does not convert to lifts in closed loop (E-0004).
  - E-0017 board canonical instruction 30/30 vs raw 24/30; E-0018 no off-board canonicalizer ≥0.95 (best 0.79).
  - E-0019 paraphrase-trained head qualified on board 29/30 vs BCall 23/30 (6-0), control 21/30; sim +28 net vs BCall.

## Queue
- R (first reader done 2026-12-18: scouts/frontier-261218/pi_class.md; second blind reader and merge into process/frontier.md after E-0042's result): G-9 (user 12-13 06:20, refines G-8) frontier refresh with a dedicated Pi-class section (edge CPU/NPU small policies: best methods, numbers at matched device cost, limits, what none does) -> theses re-checked -> research batch from its rows.
(best first; preregs exist and are locked unless noted)
0. E-0042, E-0043 (building).
- Kit follow-ups: directives tidy (one Active entry does not fit the Resume), findings digest (due 12:50 UTC): next check.
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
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
