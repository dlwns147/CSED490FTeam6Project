Request: R: G-4, batch 3 (user 2026-12-12 gap analysis; resume approved D-013..15; idle GPUs: gs09 0-7 and Slurm 4 wait for gated work). Batches 1-2 adopted nothing (see scouts/261212-0410-G4/dispositions.md and scouts/261212-0600-G4b2/dispositions.md; do not re-propose K1/K2 of batch 1 or the Robot-init controller-feasibility K1 of batch 2).
Rows:
- B · Goal B, rows 1-3 (LIBERO-Para arXiv:2603.28301; RageVLA pose shuffle; Anchor-Align) · open: object-name and crossed-position grounding in a <=0.3B on-device policy without an LM at inference.
- C · Goal C, rows 1-2 (our board-sim per-cell flips; A2C2 / LIBERO-Dynamic) · open: paired sim-vs-hardware gap under real, jittered delay.
- A (Robot-init only) · our board Robot-init is the hardest family for every head.
New audited inputs since batch 2 (all 2026-12-12; numbers from the reports):
1. E-0029 PROMOTE: paraphrase-trained head on board 187/210 vs BCall 172/210 (+7.14 [+2.86,+11.90]); only Language resolved (+7 cells); post-lift failures 33->15 but pre-lift 5->8; p95 latency 88 vs 123 ms. This head is now the method in use and the baseline to beat.
2. E-0021 PROMOTE: on crossed Object layouts pi0.5 beats BCall in named first lift +17 pp [+4,+33] and placement +10 [+2,+19]; TurboVLA does not (-5). Name grounding is a student-side distillation gap, not inherited from the teacher. Method idea on file: C-0026 (process/methods.md) distill the teacher's crossed-layout behaviour.
3. E-0027 HOLD: on Robot-init, pi0.5 solves 5 of BCall's 8 board failures (312, 407, 411, 417, 556) and shares 3; teacher nominal failure 39% [14,58].
4. E-0020 HOLD: the student's name-switch score falls from reset (.75/.70) to the first moving replan (.285/.155) and the last pre-close decision (.105/.03), concentrated in a few tasks; the expert reference also fails to switch on those moving states.
5. E-0024 HOLD: sim Robot-init pose penalty 0.00 pp [-10.26,+8.70]; shared difficulty in the top-drawer task.
Wanted: principled (not heuristic) methods that move a thesis on the board, testable first on the idle GPUs (training / sim screen), with the board as the decisive step.
