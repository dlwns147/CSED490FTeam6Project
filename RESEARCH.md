# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Goal status: no deliverable met. D1 (board gain on a harder benchmark over the method in use): not met; the method in use itself scored 187/210 on the board vs 172/210 for its predecessor (E-0029). D2 (dynamic tasks vs TurboVLA / pi0.5 on the board): not met, E-0038 inconclusive in sim. D3 (one adopted novel idea): not met, scout batches 1-11 adopted none. Cycles completed (theory -> design -> test): 0. Closed without meeting the goal: D1 1 (E-0032), D2 5 (E-0033, E-0034, E-0036, E-0038, E-0039) -> strategy review done (D-PI-261218-D2: board head-to-head first; count restarts at 0).
- Cycle D1: theory = the LIBERO-10 head misses by centimetres because of the perturbed picture, either at the moment of grasp / release or through the arrival state (post hoc, untested) -> method: none yet (depends on E-0042) -> strongest baseline: the head in use on LIBERO-10, t2_l10_dagger3bcall, board 66/105; reference pi0.5 85/105 sim -> frozen prediction: E-0042's I and S -> last result: none -> missing link: theory test (E-0042). Budget 8 GPU-h for E-0042; spent: smoke only.
- Cycle D2: theory "the pause costs moving grasps" refuted (E-0039) -> method: the head in use, unchanged -> strongest baseline: TurboVLA at Pi timing, pi0.5 at GPU timing -> frozen prediction: none (written after E-0040) -> last result: E-0038 sim, unresolved; E-0040: the board matches sim for our head -> missing link: a valid continuous-motion task (E-0041) and the board test. Budget: E-0040 3 board-h; E-0041 6 GPU-h.
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none (no `deliverable: math` component).
- Reply owed: the user decides on the kit's machine-level install (kit.json `"machine": false` until then) and on Q-003.
- Running: E-0042 exec_1 (Opus subagent, GPUs 4-7): builds the view swap on LIBERO-Plus LIBERO-10. E-0041 (Opus subagent, GPUs 1-3): the plate keeps moving with sound physics (g1, g2, g4 pass), the pose-based success check failed twice; gate g3c tests an observed-stability check, last attempt before the family is dropped.
- Next: (1) E-0043: prereg of the three-arm board head-to-head (TurboVLA really on the Pi CPU, about 1.2 s per decision; pi0.5 at GPU timing), on the moves-until-touched family unless E-0041 passes; D2 stays not met until G-10 holds. (2) D1, LIBERO-Plus LIBERO-10 (board 66/105 vs pi0.5 85/105 sim; cause analysis process/analysis/261218-D1-L10-cause.md, post hoc): E-0042 report -> fix check -> lock -> run -> design for the cause found. (3) Later: faster on-Pi resize (about 7 ms, could reach one-step delay).
- Ruled out: E-0038 M1 family (launch gate) and the substep belt (launches); belt motion after contact is unsolved, so G-10 is not met.
- Just finished: E-0039 closed KILL, E-0040 closed HOLDS, both audits pass.
- Armed wait: subagent notifications (E-0041, E-0042 builds); E-0040 end waiter and 12-min stall monitor; hourly check job. GPUs 1-3 belong to E-0041, 4-7 to E-0042 while they build, so "idle" wakes need no filler.
- Open decisions: Q-002, Q-003, Q-004, Q-008 (access values in old files).
- Site: PI in gs09 dlimp; login2 / Slurm unreachable, no Codex here (Opus subagents take its seats). E-0035 code / results and the G-9 frontier refresh exist only on login2: commit when back. D2 scouting stopped (D-PI-261213-3).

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
0. E-0041, E-0042 (running), E-0043 (to write).
- Kit follow-ups: none open.
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-18 E-0040 HOLDS (audit pass, board in the loop, target moves until touched, 5 tasks): our head's success on the board is within 10 pp of sim (-1.0 [-5.2,+3.1]); throughput unresolved; every board decision takes 2 steps.
- 2026-12-18 E-0039 KILL (audit pass, sim, target moves until touched, 5 tasks): removing the 1.2 s pause does not restore moving first grasps (OURS -13.3 pp [-24.0,-2.7], TurboVLA -6.0 [-16.0,+3.3]). Post hoc: both hands follow the bowl late and only in part.
- 2026-12-18 E-0038 HOLD (audit pass, sim, target moves until touched): moving success OURS 89/97, TurboVLA 80/97, pi0.5 91/97; D +6.7 pp [-28.0,+41.5], carried by task 8; speed ratio 3.17 at rest, 2.71 moving. E-0035 abandoned (superseded).
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
