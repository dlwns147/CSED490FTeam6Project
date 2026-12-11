# Pre-launch check of E-0027: does the code compute what the prereg registered?

You check, read-only, before the full run is launched. Files here: `prereg.md` (locked), `code/`, `results/smoke/`
(smoke outputs, per_unit.jsonl, smoke.md with the sanity test and a known-answer contrast), `scripts/score.py`. You
cannot run code.

Start from `results/smoke/manifest.md` (where each quantity is computed): verify every entry rather than trust it,
and treat a missing or wrong entry as a discrepancy. For every win / kill row and the estimand, trace the registered quantity through the code to the smoke rows: which
function computes it, the operand order (ours minus baseline or the reverse), the sign and direction the prereg
expects, the units and arms it aggregates over, the split it reads. Check the known-answer contrast in smoke.md: arm
values that differ, and the computed difference has the sign and size the formula predicts. Check that the launch
commands (`code/launch.sh`) run exactly the registered arms, units and seeds, and that the scorer the smoke used is
the one score.py reads. For each reproduction or equal-budget arm, match the source configuration to the loaded
configuration and one emitted smoke row, including what sets the comparison (resident dtype, persistent buffers,
bytes against the budget); an unmatched arm is a local variant and must be named so.

Check that `prereg.md` has a `- Fix-checked: fixcheck_N` line, or a `- Reviewed: review_N` line whose review ended
`ok_to_lock: true`; neither is a discrepancy (`fix: run the fix check`).

Report only discrepancies that would change a verdict or make it unreadable (wrong sign or operand order, a quantity
other than the registered one, missing arms or units, a different scorer, a smoke that cannot show the formula's
direction). No style, no requests for more data. End with exactly one block:
```launch
ok_to_launch: true      # false if any discrepancy must be fixed first
code_sha256: <the hash in smoke.md>
issues:
- {where: "code/x.py:fn", registered: "...", computed: "...", flip: "...", fix: "..."}
```

## PI note
The prereg is engine-era (no Reviewed / Fix-checked marker): the PI overrides that item (decisions.jsonl D-PI-261212-1); do not raise it. The prereg rows carry no role, so scripts/score.py yields verdict none; the registered metrics come from code/finalize.py (results/metrics.json): check them as the verdict of record. The teacher arm reuses g360 draw 0 for the perturbed arm (210-cell run on gs11, same weights) and runs new draws 1-2 and nominal draws 0-2.
