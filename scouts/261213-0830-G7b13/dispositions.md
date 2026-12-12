# Dispositions — batch 261213-0830-G7b13 (D2, resumed by D-PI-261213-4)
Status 08:40 (round 1 done):
| K | source | Codex R1 | Claude R1 | rule | next |
|---|---|---|---|---|---|
| K1 teacher rescue after first missed release | codex #1 | PARK moderate (40-cell pilot) | REJECT incremental (win changes nothing: E-0035 already transfers; teacher capacity vs 120.7 ms dispatch vs learned recovery not separated) | value split | both threads re-gate on value |
| K2 position anchoring vs post-failure state | claude #1 | REJECT moderate (workspace-clipping rival satisfies WIN; association-as-mechanism) | PARK moderate (Step 0 on E-0034/E-0037 traces: sign agreement and cosine on post-re-grasp hovers) | split PARK, different clearing results named -> repair | author repair (clsr) then re-gate by both |
Round 2 (08:45):
- K1: value split resolved: Codex R2 PARK moderate, Claude R2 PARK moderate -> ADOPTED as PARK: C-0056, E-0040 feasibility (40-cell paired branch pilot; decisions quoted in E-0040 prereg). Claude R2 shown/open quoted there.
- K2: author repair done (mirror-displacement bias slope in a verified-reachable region; last repair); re-gates by both running.
Round 3 (08:47, last repair):
- K2: Codex R2 REJECT moderate (execution-tracking rival: a controller that aims at x0+d but releases at x0+0.6d gives beta 0.4, mirror sign reversal and the success loss, so WIN cannot separate a learned prior from execution error; teacher-success filtering; budget 900 vs 300 episodes; slope half-width ~0.215), accept_if empty. Claude R2 PARK moderate with accept_if (reach-only exclusion; |d| from logged F3 displacements). Rule: after the last repair, adoption needs accept_if from both gates -> NOT ADOPTED; stops.
- Open question recorded (Codex R2): "Whether inward release errors at reachable displaced destinations follow the learned nominal destination independently of execution tracking and post-failure state, and whether position coverage beats N at matched training and deployment cost."
- Published / shown (Codex R2): Active Noise Maps (82.70% on dense feasible grids, +56 pp over frozen pi0.5); Position Correction on SmolVLA (195/300 -> 215/300 on LIBERO-Spatial bowl placement under reduced gain); LIBERO-MAX; PSG.
Batch result: 1 adopted (K1 -> C-0056, E-0040), K2 not adopted.
