# Preregistration — E-0011 (P-REDIRECT): do later replans read the instruction?

- Type: discriminative (accepted measurement: Codex round 23 "test later replanning", rloop iteration 0001 synthesis "same-state prompt swap at a later replan"; implemented in vivo with valid histories)
- Target claims: C-0018 (later-replan reversion), C-0006, C-0011…C-0017 (competing mechanisms from iteration 0001)
- Question: when the student's instruction is switched to the other object of the A/B pair at env step 16 (after two decision cycles; arm partly committed), does the head redirect its subsequent reach and first lift to the newly named object?

## Hypotheses & predictions
| Hypothesis | If true | If false |
|---|---|---|
| H-use: later replans of the decorrelated head (E-0010 UNP) read the name | redirect gain R_UNP ≥ 0.20 with lower bound > 0, and R_UNP − R_ρ1 ≥ 0.15 with lower bound > 0 | R_UNP ≈ 0 |
| H-copy: after the first chunk, motion history / committed geometry decides (copycat) | all heads R upper bound < 0.10; post-swap heading continues toward the original name | R_UNP material |

## Design
- Heads: E-0010 UNP (t2_obj_hmix_unp.pt), E-0010 ρ1 (t2_obj_hmix_r1.pt), frozen BCall. Conditions: swap (XSWAP_STEP=16: A ↔ B text embedding, scene / history / noise untouched) vs. no-swap, on identical pinned resets.
- Cells: --xinst {0,1}×{A,B}; 10 tasks × 3 fresh pinned resets (init 70-72, seed 9600) → 120 episodes per head × condition (720 total).
- Metric: R = P(first certified lift = the post-swap name | swap) − P(first certified lift = that object | no swap), paired by (task, cell, reset), task-cluster bootstrap 20k, seed 20261201. Secondary: per-window share of executed EE heading toward the post-swap name after step 16 (reset dumps of init 70-72), missed lifts, nominal placement.
- Sanity: the no-swap condition reproduces E-0010's per-cell pattern direction (UNP named first lifts > ρ1).

## Decision rule
| Outcome | Interpretation | Next |
|---|---|---|
| H-use criteria met | later replans can be steered by the name; reversion in E-0010 comes from the trained preference at later states, not from history lock-in → factorized target/motor distillation over the whole pre-close phase is the right fix | S4/S6 fix (factorized) |
| H-copy criteria met (all R upper < 0.10) | the decision is made in the first chunk and later replans ignore the name → the fix must sustain the first decision (commitment / history design), not more later-frame name supervision | revise S4 |
| otherwise | inconclusive; report per-cell and per-head | — |

## Budget
≈ 1.5 GPU-h rollouts; all commands through `python -m rloop job --exp E-0011`.
