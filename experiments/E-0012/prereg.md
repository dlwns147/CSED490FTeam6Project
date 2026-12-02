# Preregistration — E-0012: zero-fit invalidator of C-0019 (privileged factorized composition, rloop S5 recommendation)

- Type: poc (ceiling test; no training). Target claims: C-0019 (factorized supervision), C-0018, C-0020.
- Question: if a controller had a perfect name-directed planar heading but BCall's own planar speed and BCall's own z / rotation / gripper, would it lift the named object in the crossed cells (above all 1A, where every learned head so far fails) while keeping nominal placement? If even this privileged construction fails, learning it (C-0019) cannot succeed.

## Arms (harness FACT_MODE, rt_gate/rt_eval_exp.py; smoke-tested 2026-12-02 06:3x)
- **FACT** (FACT_MODE=bcall): at each decision, every step's planar command = |xy_BCall| × unit heading of ExpertP at that state toward the NAMED object; z / rotation / gripper = BCall's chunk.
- **SPEEDCTL** (FACT_MODE=speedctl, the S5 matched-speed control): identical planar command (same heading source, same BCall planar speed, same clipping), z / rotation / gripper from ExpertP.
- **BCall** (frozen, unmodified). All with --expert 1 (heading / control source), async E8 d2 NFE4.
- Cells: --xinst {0,1} × {A,B}; 10 tasks × 5 fresh pinned resets (init 75-79, seed 9700) → 200 episodes per arm (600 total), all through `python -m rloop job --exp E-0012`.

## Metrics
- Primary: Δ_1A = FACT − SPEEDCTL unconditional named-first-lift rate on the 1A cell (no-lift = failure), paired by (task, reset); task-cluster bootstrap 20k, seed 20261201.
- Secondary: FACT named first lift per cell; named placement per cell; nominal-A placement FACT − BCall; no-lift counts; first-close distance; heading windows.

## Decision rule
| Outcome | Interpretation | Next |
|---|---|---|
| FACT 1A named first lift ≥ 0.60, Δ_1A ≥ 0.15 with lower bound > 0, FACT nominal-A − BCall lower bound > −0.05 | the factorized construction carries name-directed lifts with BCall's motor profile → learn it (C-0019 fits, E-0013) | S6 prereg of the learned version |
| FACT 1A named first lift upper bound < 0.40, or Δ_1A upper bound < 0.10 | this construction is invalidated; C-0019 as specified cannot be the fix | revise (e.g. heading only pre-close; z from expert) |
| otherwise | inconclusive | report per cell |

## Budget
≈ 1 GPU-h, zero fits.
