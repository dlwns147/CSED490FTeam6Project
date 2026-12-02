# Preregistration — E-0010: P-MIX with episode-correct history (--hist_fix 1)

- Type: poc (re-run of E-0004's design after the history-boundary bug; E-0009 showed the bug suppressed reset-frame name use: UNP-early C_plan 0.49-0.54 → 0.83-0.86 with the fix)
- Target claims: C-0003, C-0005
- Question: once the decision frame's history is correct, does the motor-retaining mixture (BCall's original 50% demos + 50% DAgger, half of the DAgger half routed to the reset-pinned factorial expert stream with early_w 8,0.5) turn name-directed plans into name-directed closed-loop first lifts while keeping BCall's nominal placement?

## Arms (identical to E-0004 except --hist_fix 1)
- ρ = 1 (dagger_obj_r1x2) vs. UNP ρ = 0 (dagger_obj_unp2); --group_w GLOB:0.5, --early_w 8,0.5, --hist_fix 1 (applies to every DAgger file, incl. BCall's own pool); init BCall; 8,000 updates; seed 0; final checkpoint. Frozen BCall reference.

## Gates (E-0004's rule, verbatim thresholds)
- Gate 1 (P-REACH, g345 panel, g353 control): UNP H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60 and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0, in each layout.
- Gate 2 (closed-loop P-XINST, **fresh pinned resets init 60-64, seed 9500**, 10 tasks × 4 cells × 5 = 200 episodes per arm, BCall on all 4 cells): advance only if C_UNP − C_ρ1 ≥ 0.15 with lower bound > 0, C_UNP ≥ 0.60, H_UNP ≥ 0.75 in each layout with lower bounds > 0.50, and nominal-A UNP − BCall lower bound > −0.05. Material benefit excluded if C_UNP − C_ρ1 upper bound < 0.10 **and** nominal competence retained in both trained arms (lower bound > −0.05 vs. BCall). Otherwise inconclusive.
- Mechanism reported: per-window heading shares and the heading → first-lift table (reset dumps g363d).
- Board (only after both gates): HEF replay of the plan probe, then the 270-episode board test, after Q-Pi40.

## Budget
≈ 0.5 GPU-h fits + ≈ 3 GPU-h rollouts.
