# Observations no account explains (process/observations.md; PI; scouts read this, never the records)

- 2026-12-07 · E-0004/E-0010 · name-directed first windows 32-82% but named first lifts far lower (32/82); no slotward start recovers (0/162) · plan-level steering should imply execution
- 2026-12-07 · Q-Pi40 · TurboVLA wins Language 29 vs 22 but BCall wins Camera 25 vs 17 at equal overall · a single capacity/robustness ranking
- 2026-12-07 · C-0028 · 28/210 Spatial cells disagree between board and sim with overall Δ only −1.0 · deterministic deployment equivalence
- 2026-12-07 · moving belt · two-step delay costs post-pickup success unexplained by latency alone
- 2026-12-12 · README / docs/PI_RESULTS.md · one 12M head on the board: LIBERO-Plus Spatial 84.8 (210 cells), Object 81.0, LIBERO-10 62.9; π0.5 in sim 89.5 / 88.6 / 81.0 on the same cells · the gap is largest on long-horizon LIBERO-10
- 2026-12-12 · E-0017 · on 30 board Language cells the same head scores 30/30 with the canonical instruction and 24/30 with the raw paraphrase
- 2026-12-12 · E-0018 · no off-board canonicalizer reached 0.95 mapping accuracy (best 0.79)
- 2026-12-12 · E-0019 · paraphrase-trained head 29/30 vs deployed BCall 23/30 vs matched control 21/30 on the board; sim +28 net vs BCall; retention on the other 6 LIBERO-Plus families unmeasured (E-0029 at 1/210)
- 2026-12-12 · E-0014 · an auxiliary target-object loss left closed-loop success unchanged
- 2026-12-12 · G-0001 · flow head with 1 vs 4 integration steps on the board: −8.6 [−18.1, +1.0] on LIBERO-10
- 2026-12-12 · G-0002 · deadline crossings of the CPU head: lag-1 autocorrelation of head time −0.01
- 2026-12-12 · README · TurboVLA (216M) on the Pi CPU: Object 53 vs ours 83 on the board; on official LIBERO-Plus / LIBERO-PRO ours ≈ TurboVLA, π0.5 far ahead
- (2026-12-12, E-0028 smoke, 2 cells, not audited) pi0.5 nominal-start first chunk (plan[0:8] xy) points 0.6 rad off the hand->bowl direction on cell 270 and 0.02-0.04 rad on cell 291: first chunks need not aim at the object.
- (2026-12-12, literature, verified by Codex seat) LIBERO-Plus Robot-init: Motubrain 2.0 94.2 (no homing reported), InteractVLA + RSI 98.9 (planner); perturbed-SFT models stay 21-42 (Libra-VLA Table 2) and LIBERO-Plus training data omits robot-init perturbations (App. D).
- (2026-12-12, E-0027 smoke, not a result) pi0.5 reruns with the same noise seed are not bit-identical on gs09 (cell 412 perturbed draw 0: success here, failure in g360 on gs11); per-draw teacher outcomes on a cell are stochastic beyond the seed. CORRECTION (launch_2 of E-0027): the runner never sent the seed to the pi0.5 server (shared per GPU), so "same seed" was not the same noise; the non-reproducibility is unexplained until the seed reaches the server.
- (2026-12-12, E-0024, audited hold) Sim BCall Spatial Robot-init: placement 60/84 in both nominal and perturbed starts on 28 cells (pose penalty 0.00 pp [-10.26, +8.70]); 8 rescues each way; top-drawer base task fails in both arms 11/21.
- (2026-12-12, E-0027 smoke after the seed fix, 2 cells, not a result) with the seed reaching the pi0.5 server, chunk outputs are order-independent (max diff 0.0), but whole rollouts still differ across reruns (trace max diff 0.057; 1 of 6 cell-412 outcomes flipped: nominal draw 1): residual GPU / simulator nondeterminism over a 120-step episode.
- (2026-12-12, E-0021, audited promote) Crossed LIBERO-Object (sim): named first lift pi0.5 22/100, BCall 5/100 (all in one task), BC-TurboVLA 0/100; usual-slot first lifts pi0.5 55/100, TurboVLA 90/100; 5 of 10 tasks 0 for all three.
