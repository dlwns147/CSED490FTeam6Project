# Preregistration — E-0041: does pi0.5 taking over after N's first missed release rescue >= 10 pp of F3? (C-0056)

**In plain words**: on the moving-receptacle task (F3) our dynamic head N fails mostly after its first off-target
release, then keeps retrying without placing. We save each episode at that moment and continue it twice: once with N
and once with pi0.5 at its real 120.7 ms timing. If pi0.5 rescues at least 10 points of the whole panel, recovery
control is the part worth teaching the small head; if not, teacher imitation after the miss is retired as a route to a
10-point gain on this task, and D2 effort goes elsewhere.

- Type: discriminative (simulation diagnostic; no deployment claim)
- Target claims: C-0056 (D2)
- Depends on: E-0040 (feasibility, results/probes/p1.md)
- Source: scouts/261213-0830-G7b13 K1; gates PARK moderate x2 (dispositions.md there).
- Gates' shown (Claude R2, quoted): "Policies differ on common failure states (RoboRecover). Mixed student-state teacher-label DAgger gives +7 [-2,+16] on F3 with release offset unchanged (E-0035). Neither splits post-miss from moving-phase headroom on N's states at the 60 s deadline."
- Gates' open (quoted): "Does pi0.5 at 120.7 ms, taking over after N's first unresolved lifted release, give >= +10 pp net 60 s success over continued N across all 200 F3 v10 cells, counting N-only losses?"

## Premises (E-0040 p1, 40 development cells, measured)
- Eligible N failures 12/40 (30%, CP upper 46.5%); all N failures had a branch point; 23 successes had none.
- Restored N replay agrees with the in-run continuation in final success 16/17 and diverges at the same rate as an independent rerun from reset (render / GPU nondeterminism); no restore-specific drift.
- Dev effect b - a = +1 cell / 40 (+2.5 pp), task bootstrap [0, +7.5]; projected 200-cell half-width 2.2-4.9 pp; cost about 3 GPU-h, 40 min wall on gs09 GPUs 4-7.

## Machine-readable predictions
```predictions
- claim: C-0056
  metric: rescue_diff
  group: teacher_minus_N
  direction: above
  threshold: 0.10
  why: "lower 95% bound >= +10 pp = pi0.5 post-miss control rescues a tenth of the panel; upper < +10 pp retires the route"
```

## Design
- Units: 200 fresh F3 v10 cells, LIBERO-Spatial tasks 0-9 x 20, inits 20-29 and 34-43 (never used: E-0034 5-14, E-0035 0-19, E-0040 30-33), seeds 8000+100*task+init (as E-0035), 60 s clock (1200 steps), E-0035 F3 flags.
- Branch (E-0040 code, rt_eval_e40.py, unchanged): first request boundary at which the receptacle has stopped after the first lifted release, target speed < 0.02 m/s for 5 steps, no success; in-process snapshot of sim, controller, loop and RNG state.
- Arms: (a) N continued (the uninterrupted episode); (b) pi0.5 from the snapshot, delay law of E-0034 (2 or 3 steps, mean 120.7 ms), same async / hold rule; (c) N from the snapshot (fidelity check only). Cells without a branch point: b = a (contribute 0).
- Rival: post-miss states are equally hard for either controller (pi0.5's native advantage comes from reaching better states): b - a < +10 pp.
- Known-answer / sanity: re-score E-0040's 40 dev cells with the production scorer and reproduce +2.5 pp; a fixture with 20 planted teacher-only rescues of 200 must give WIN-side lower bound > 0.

## Metrics
- Primary: rescue_diff = mean over 200 cells of (Y_b - Y_a), success by 1200 steps; 95% interval by task-cluster bootstrap (10 tasks, 20,000 draws, seed 20261201).
- Secondary: eligible count; teacher-only and N-only completions; per-task differences; c vs a agreement; teacher plan arrivals; successes per minute; for every teacher-only rescue: steps from branch to success, re-grasp count, release offset.
- Breakdown: task.

## Decision rule
| Outcome | Interpretation | C-0056 | Next |
|---|---|---|---|
| lower 95% bound >= +0.10 | teacher post-miss control rescues >= 10 pp | supported | scout a matched-cost method that teaches post-miss recovery to the small head (vs E-0035 N) |
| upper 95% bound < +0.10 | post-miss teacher control cannot give 10 pp on F3 | refuted -> graveyard | retire post-miss teacher imitation as a 10 pp route; D2 effort to the moving phase (before the first release) |
| otherwise | inconclusive | open | report; no more units |
| c vs a final-success agreement < 0.85 on eligible cells | branch not faithful | no verdict | tooling fix |

## Budget
- <= 4 GPU-h on gs09 GPUs 4-7 (sim + pi0.5 servers); wall <= 2 h. No board.

## Pseudocode
```
for cell in cells: run a (N) with snapshot at the branch; if branch: restore -> run b (pi0.5), restore -> run c (N)
diff = mean(Y_b - Y_a) (b = a without branch); CI = task_cluster_bootstrap(20000, 20261201)
```
