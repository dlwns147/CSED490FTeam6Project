# Preregistration — E-0016: crossed-bowl Spatial training (relational target decorrelation; Codex round 28 card, rule proposed by Codex)

- Type: poc. Target: board fresh-Spatial teacher gap (C-0001; target-selection share), C-0003 transferred to relational references.
- Teacher acceptance (E-0015): π0.5 lifts and places the OTHER bowl under its relation in tasks 1, 3, 5, 6, 7, 9 (8-10 / 10); tasks 0, 2, 8 (teacher shortcut) and 4 (ambiguous) are excluded from training and used only as transfer cells.
- **Data (π0.5 drives and labels, --takeover 0,0 --label_rport, sync E5-equivalent labels as in the BCall rounds; pinned resets):** accepted tasks × original instruction at init 10-29 (20 episodes) and × counterfactual instruction at init 10-19 (10 episodes; same starts as original init 10-19 → same-start pairs).
- **Arms (from Spatial BCall t2_ours_dagger3bcall.pt, its original mixture dagger_r1/r2 + dagger_bcall_Sp, half of the DAgger half routed to the new bank via --group_w, early_w 8,0.5 inside it, --hist_fix 1, 8,000 updates, seed 0, aux off):** **ρ0** = original init 10-19 + counterfactual init 10-19 (10 + 10 per task, same starts); **ρ1** = original init 10-29 (20 per task). Equal episode counts and early-frame draws; matched everything else.
- **Evaluation (sim, fresh pinned resets init 40-44, seed 10200):** each head and frozen BCall × all 10 tasks × {original, counterfactual} instruction × 5 resets. Named first lift H = first object risen ≥ 2 cm is the instructed bowl; C = both instructions on the same reset lift their respective bowls; ramekin / other / none = miss; placement of the named bowl on the plate (fin_all); nominal (original-instruction) env success. Accepted tasks are primary; rejected tasks are reported as transfer.

## Rule (Codex round 28, verbatim thresholds; accepted tasks; task-cluster paired bootstrap 20k, seed 20261201)
1. **Sim qualification:** ρ0 C ≥ 0.60, C(ρ0) − C(ρ1) ≥ 0.15 with lower bound > 0, H ≥ 0.75 for both instructions with lower bounds > 0.50, nominal success ρ0 − frozen BCall lower bound > −0.05. A selection pass with failed retention rejects this deployment recipe.
2. **Board line (after Q-Pi40 and E-0013):** the qualified ρ0 head vs. deployed BCall on the same 210 Q-Pi39 cells, family-stratified paired bootstrap; positive if lower bound > 0; majority closure needs ≥ 11 net wins (183 / 210) attributable to audited reset-target rescues; upper bound < +5 excludes that size of benefit.
- Reported: per-task H / C, ramekin vs. other-bowl misses, first-close distances, transfer on tasks 0 / 2 / 4 / 8, late-redirection branches deferred to the qualified head.
## Budget
≈ 1.5 GPU-h collection (π0.5) + 0.3 fits + ≈ 1 GPU-h evaluation; all via `rloop job --exp E-0016`.
