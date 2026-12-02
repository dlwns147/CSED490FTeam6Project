# Preregistration — E-0009: does the DAgger history-boundary bug change the P-DOSE conclusions?

- Type: diagnostic (robustness of supported claim C-0003 to a training bug found by Codex's E-0005 audit)
- Target claims: C-0003
- Question: with each DAgger row's history taken from its own episode (`--hist_fix 1`; legacy code gave frame 0 the previous episode's last frame, exactly the frames early_w up-weights), do early-weighted ρ = 0 heads still make directed plan switches and ρ = 1 heads still not?

## Design
- Manipulated: --hist_fix 1 (vs. the legacy E-0003 heads, already scored). Controlled: everything else identical to E-0003 (g354 bank, ρ = 1 r1x2 / UNP unp2 / NCON ncon2 sets, early_w 8,0.5, 4,000 updates, init BCall, file-balanced), seeds 0, 1, 2 for ρ = 1 and UNP; seed 0 for NCON.
- Readout: P-REACH (locked g345 panel, g353 expert control, 4 noise draws, 20k task-cluster bootstrap, seed 20261201), identical script.

## Decision rule
| Outcome | Interpretation | Claim status |
|---|---|---|
| For every seed and layout, C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0, and ρ1 seed-mean C_plan < 0.30 | C-0003 robust to the bug | C-0003 stays supported (evidence + E-0009) |
| Any seed / layout fails the contrast, or ρ1 seed-mean ≥ 0.30 | C-0003's support depended on the bug | C-0003 → hypothesized; E-0003/4/5 numbers flagged |
| |C_plan(UNP, fixed) − C_plan(UNP, legacy)| > 0.15 in a layout (seed-matched) | magnitudes bug-affected even if the conclusion holds | report; quantitative claims restated |

## Budget
≈ 0.2 GPU-h (7 fits × ~1 min + probes), zero rollouts.
