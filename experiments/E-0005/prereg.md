# Preregistration — E-0005: P-PHASE: phase-partitioned sources (plan + closed loop)

> Retro-registered 2026-12-02 when the project adopted the ai-research-loop-template. The text below is the verbatim
> pre-registration from docs/QUEUE.md (its timestamp is the original registration time; QUEUE.md is in git history).
> Runs: g361, g361d.

[2026-12-02 02:36 UTC] **P-PHASE rule fixed (pre-registered now, before any fit; baselines/train_t2.py --phase_src):**
- **Implementation:** demos keep only frames at / after their first gripper close (41,732 of 63,662); original DAgger files keep only post-close frames; the expert stream (g354 bank, UNP or ρ = 1) keeps only pre-close frames, with chunk timesteps at / after the close masked out of the loss (24,000 masked label steps for UNP); expert stream = 0.5 of the DAgger half (25% of draws), early_w 8,0.5 inside it (half of the expert mass on frames 0-7, half on later pre-close replans 8+). Smoke test passed (50 updates). Arms ρ = 1 (r1x2) vs. UNP (unp2), same everything, 8,000 updates, seed 0; frozen BCall reference.
- **Gate 1 (P-REACH, g345 panel, g353 control):** UNP H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60 and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0 in each layout.
- **Gate 2 (closed-loop P-XINST, fresh pinned resets init 55-59, seed 9400, 200 episodes per arm, BCall on all 4 cells; g361):** round-20 rule — advance only if C_UNP − C_ρ1 ≥ 15 points with lower bound > 0, C_UNP ≥ 60%, H_UNP ≥ 75% in each layout with lower bounds > 50%, nominal-A UNP − BCall lower bound > −5. Material benefit **excluded** if C_UNP − C_ρ1 upper bound < 10 with nominal competence retained. Mechanism (Codex): per crossed cell, paired outcome table first-window heading (named / slotward / other) × first lift (named / slot / other / none), from reset dumps of the same resets (g361d).
- **Board:** a pass on both gates earns the HEF plan replay and then the 270-episode board test, after Q-Pi40 (Pi busy ≈ 11 h).
