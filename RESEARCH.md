# RESEARCH.md — Pi 5 + Hailo-8L robot policy (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-12 (moved to gsai-login-2, kit 11ecda5; engine-era page: archive/engine/RESEARCH_engine.md)

## Now
- Goal status: no deliverable met. D1 (board gain on a harder benchmark over the method in use): not met; the method in use itself scored 187/210 on the board vs 172/210 for its predecessor (E-0029). D2 (dynamic tasks vs TurboVLA / pi0.5 on the board): not met, E-0038 inconclusive in sim. D3 (one adopted novel idea): not met, scout batches 1-11 adopted none. Cycles completed (theory -> design -> test): 0. Closed without meeting the goal: D1 1 (E-0032), D2 4 (E-0033, E-0034, E-0036, E-0038) -> a D2 strategy decision review is due, right after the E-0039 result.
- Method in use: paraphrase-trained head t2_ours_para_t on BCall's 9.5M int8 Hailo-8L encoder.
- Math target: none (no `deliverable: math` component).
- Reply owed: the user decides on the kit's machine-level install (kit.json `"machine": false` until then) and on Q-003.
- Running: E-0039 exec_1 (Opus subagent of this session; build, sanity, smoke; gs09 GPUs 0-7, released at the end of the full run). Prereg revised after review_1 (4 issues accepted), not locked.
- Next: exec_1 report -> lock E-0039 -> full run (10 cells x ~150) -> audit -> D2 strategy review. E-0040 (board in the loop on E-0038's M2): review_1 done (5 issues accepted, prereg revised: one client, sim rerun, BOARD-MIX arm, exclusive outcomes); exec_1 builds it (board sanity only). Possible flaw in E-0038 to settle here: its simulated delay mix (93% one-step) is faster than the one-client board (55-74%); its board run does not overlap the E-0039 full run.
- Ruled out: E-0038 M1 family (launch gate) and the substep belt (launches); belt motion after contact is unsolved, so G-10 is not met.
- Just finished: kit 463b2d9 -> 14b8358 (12-18); E-0038 closed hold, audit pass.
- Armed wait: subagent notifications of this session; hourly check job.
- Open decisions: Q-002, Q-003, Q-004.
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
0. E-0039 and E-0040 (running).
- Kit follow-ups: memory tidy (`mtidy`), first findings digest, process/site_cleanup.sh through scripts/unused.py: next hourly check.
2. E-0025 HOLD: 3 Pi repeats, Language-minus-Robot-init 0/+1/+4 (mean +1.67 [-3.50, 6.84]); Robot-init flips more (10-17% vs 3-10%).

## Recent
- 2026-12-18 E-0038 HOLD (audit pass, sim, target moves until touched): moving success OURS 89/97, TurboVLA 80/97, pi0.5 91/97; D +6.7 pp [-28.0,+41.5], carried by task 8; speed ratio 3.17 at rest, 2.71 moving. E-0035 abandoned (superseded).
- 2026-12-12 E-0029 PROMOTE (audit pass): board paraphrase head 187/210 vs g339 BCall 172/210, +7.14 [+2.86,+11.90]; Language +7 only resolved family; post-lift failures 33->15; now the method in use. C-0053.
- 2026-12-12 E-0027 HOLD (audit pass): pi0.5 fails 3/8 of BCall's board Robot-init failures, solves 5 (student-side gap); teacher nominal failure 39% [14,58]; no inheritance/difficulty rule met.
- 2026-12-12 E-0020 HOLD (audit pass): sim name-switch score reset .75/.70 -> first moving replan .285/.155 -> last pre-close .105/.03; expert reference fails on moving states too, so decline vs state difficulty unresolved; all actions open.
- 2026-12-12 E-0021 PROMOTE (audit_2 pass): crossed Object, pi0.5 vs BCall named first lift +17 pp [+4,+33], placement +10 [+2,+19]; TurboVLA -5 [-15,0]; C-0026 observed. Name grounding is a real student gap vs the teacher, not a teacher-inherited one.
- E-0019 qualified (paraphrase head); E-0018 NO-GO (off-board canonicalizer); E-0014 NO-GO (aux loss); E-0016 not qualified.
