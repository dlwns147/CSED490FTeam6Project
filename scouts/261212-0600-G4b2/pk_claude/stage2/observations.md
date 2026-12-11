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

- (2026-12-12, batch 1 lesson) Rejected leads, do not re-propose: K1 stage-cue vs DAgger on LIBERO-10 (false choice; undecidable on the board), K2 grasp tied to the training slot (ECT arXiv:2609.39971 ablation already separates data 38.3->71.1 from pairing 70.8).
