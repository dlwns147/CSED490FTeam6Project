# Preregistration — E-0041: does pi0.5 taking over after N's first missed release rescue >= 10 pp of F3? (C-0056)

**In plain words**: on the moving-receptacle task (F3) our dynamic head N fails mostly after its first off-target
release, then keeps retrying without placing. We save each episode at that moment and continue it twice: once with N
and once with pi0.5 at its real 120.7 ms timing. If pi0.5 rescues at least 10 points of the whole panel net, recovery
control is the part worth teaching the small head (transfer needs its own experiment); if not, this unconditional
takeover is abandoned as a D2 route, and its gross rescues are reported as headroom for other recovery methods.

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
  role: win
  note: "inclusive: WIN iff the lower 95% bound >= 0.10 (score41.py is the verdict of record; score.py rows are not the decision)"
  why: "lower 95% bound >= +10 pp = pi0.5 post-miss control rescues a tenth of the panel; upper < +10 pp retires the route"
```

## Design
- Setting (review 1 issue 2): the registered motion contract is E-0035's release-stopped F3 v10 (receptacle 10 cm/s within +-10 cm, random reversals, stops for good at the first lifted release; flags exactly as E-0035 prereg.md / code), not the charter's two-second resting endpoint; every verdict and action below is limited to this setting.
- Units: 200 fresh F3 v10 cells, LIBERO-Spatial tasks 0-9 x 20, inits 20-29 and 34-43 (never used: E-0034 5-14, E-0035 0-19, E-0040 30-33), seeds 8000+100*task+init (as E-0035), 60 s clock (1200 steps), E-0035 F3 flags.
- Branch (E-0040 code, rt_eval_e40.py, unchanged): first request boundary at which the receptacle has stopped after the first lifted release, target speed < 0.02 m/s for 5 steps, no success; in-process snapshot of sim, controller, loop and RNG state.
- Arms (review 1 issue 3): both primary suffixes start from the same restored snapshot: (b) pi0.5 from the snapshot, delay law of E-0034 (2 or 3 steps, mean 120.7 ms, applied at plan arrival), same async / hold rule; (c) N from the snapshot. (a) the uninterrupted N episode is the reconstruction check only. Cells without a branch point: b = c = a (contribute 0).
- Branch-state check (smoke and every eligible cell): at the first request after restore, the policy inputs (images, state, instruction), simulator state (qpos, qvel, time) and scheduler state (pending / active plan indices, next request tick) equal the snapshot's for both b and c; logged per cell; any mismatch -> that cell is invalid -> no verdict until rerun.
- Rival: post-miss states are equally hard for either controller (pi0.5's native advantage comes from reaching better states): b - c < +10 pp.
- Known-answer / sanity: re-score E-0040's 40 dev cells with score41.py (b - c run 1: 0/40); fixtures as listed under the analyzer.

## Metrics
- Primary: rescue_diff = mean over 200 cells of (Y_b - Y_c), success by 1200 steps (b and c both restored; ineligible cells 0); 95% percentile interval by task-cluster bootstrap (10 tasks, 20,000 draws, seed 20261201), on unrounded bounds.
- Analyzer of record (review 1 issue 4): code/score41.py writes results/verdict_record.json. Order: (1) completeness: all 200 scheduled cells have arm a; every eligible cell has rows b and c -> else no verdict (incomplete); (2) validity: branch-state check passes for every eligible cell and c-vs-a final-success agreement >= 0.85 -> else no verdict; (3) decision: WIN iff lower >= 0.10 (inclusive), KILL iff upper < 0.10 (strict), else inconclusive. Locked fixtures run in the smoke: 20 planted rescues two per task -> WIN; 20 concentrated ten each in two tasks -> report (expected inconclusive); one missing eligible b row -> no verdict; c-vs-a agreement 72/85 with lower bound 0.10 -> no verdict; interval [0.08, 0.10] -> inconclusive (not KILL); E-0040 dev cells re-scored.
- Secondary: eligible count; teacher-only and N-only completions; per-task differences; c vs a agreement; teacher plan arrivals; successes per minute; for every teacher-only rescue: steps from branch to success, re-grasp count, release offset.
- Breakdown: task.

## Decision rule
| Outcome | Interpretation | C-0056 | Next |
|---|---|---|---|
| lower 95% bound >= +0.10 | teacher post-miss control rescues >= 10 pp net | supported | scout a matched-cost method that teaches post-miss recovery to the small head (vs E-0035 N); transfer to N needs its own experiment |
| upper 95% bound < +0.10 | unconditional pi0.5 takeover at this trigger cannot give 10 pp net | refuted -> graveyard | abandon this takeover policy as a D2 route (review 1 issue 1); gross teacher-only rescues are reported as headroom for a selective or learned recovery method, which needs its own experiment |
| otherwise | inconclusive | open | report; no more units |
| incomplete panel, a branch-state mismatch, or c vs a agreement < 0.85 | not scorable (checked first) | no verdict | rerun missing / invalid cells or fix tooling |

## Budget
- <= 4 GPU-h on gs09 GPUs 4-7 (sim + pi0.5 servers); wall <= 2 h. No board.

## Pseudocode
```
for cell in cells: run a (N) with snapshot at the branch; if branch: restore -> run b (pi0.5), restore -> run c (N)
diff = mean(Y_b - Y_c) (0 without branch); CI = task_cluster_bootstrap(20000, 20261201)  # code/score41.py -> results/verdict_record.json
```

## Review dispositions
- Review 1 issue 1: accepted — KILL action narrowed to abandoning this unconditional takeover; gross rescues reported as headroom.
- Review 1 issue 2: accepted — Setting line registers E-0035's release-stopped motion contract and limits every action to it (no change of protocol).
- Review 1 issue 3: accepted — primary contrast b - c, both from the same restored snapshot; a is the reconstruction check; per-cell branch-state check.
- Review 1 issue 4: accepted — analyzer of record score41.py / verdict_record.json with completeness, validity precedence, inclusive WIN / strict KILL and the listed fixtures.
- Fix check 1: issue 1 log-only -> the plain-words paragraph now states the narrowed KILL action; new conflicts -> rival uses b - c; the predictions row says inclusive and names score41.py as the verdict of record.
