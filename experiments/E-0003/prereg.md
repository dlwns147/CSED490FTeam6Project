# Preregistration — E-0003: P-DOSE: decorrelation x decision-frame dose, 3 seeds (plan probe)

> Retro-registered 2026-12-02 when the project adopted the ai-research-loop-template. The text below is the verbatim
> pre-registration from docs/QUEUE.md (its timestamp is the original registration time; QUEUE.md is in git history).
> Runs: g355.

[2026-12-02 01:24 UTC] **P-DOSE (pre-registered now; before any of these heads exist):** is the early-frame effect a **dose of decision-frame supervision acting on decorrelated data** (theory: at ρ = 1 the slot rule has zero loss on decision frames, so no name use; at ρ = 0 only the name generalises across scenes), or does decision-frame weighting alone produce name use?
- **Heads (g355; all early_w 8,0.5, same recipe):** ρ = 1 (consistent cells 0A, 1B at all 10 resets of the g354 bank; 100 / 100 / 0 / 0) seeds 0, 1, 2; UNP (ρ = 0) seeds 1, 2 (+ g354 seed 0); NCON seeds 1, 2 (+ seed 0).
- **Rule (P-REACH metrics, same panel / bootstrap):** **decorrelation necessary given dose** if for every seed s and each layout D_s = C_plan(UNP-early_s) − C_plan(ρ1-early_s) ≥ 0.15 with lower bound > 0. **Dose sufficient alone** if ρ1-early has seed-mean C_plan ≥ 0.30 in each layout. **Seed robustness** of the UNP-early effect: all three seeds C_plan ≥ 0.30 in each layout (else the seed-0 result is not reproducible). NCON vs. UNP across seeds reported descriptively (primary already excluded a material gain at the plain dose).
- **Next if decorrelation + dose holds:** the motor-retention recipe (Codex round 21/22: decision-frame selection loss on factorial expert data + same-noise chunk matching to frozen BCall on its successful nominal trajectories), closed-loop sim gate, then the 270-episode board test.
