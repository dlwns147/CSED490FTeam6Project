# E-0025 prep_4 (2026-12-12) — launch-check fix round 2 (launch_2.md recheck 1, issue: mean-gap interval); board NOT started

No Pi contact, no board job, no jobs.jsonl line. gs09 used for the sanity test (CPU, no GPU); its work dir /SSD/dl_imp_vla/work/E-0025 deleted afterwards.
Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, in experiments/E-0025): `f761e572b3bf8a97773379f76a377540d8389502fd32f2e3909a19cc522f9178` (was c5d3b8a3… in prep_3).

## Fix: code/reversal_scorer.py:clustered_gap_interval (called from code/finalize_scores.py)
- New interval: **t-interval across the complete paired seed blocks**. Block gap = Language placements − Robot-init placements in one seed block (all 30+30 cells, fixed panels and base-task memberships). Interval = mean ± t(0.975, n−1)·sd/√n; with the registered 3 blocks **df = 2, t = 4.3027**. No resampling of base tasks or cells (no secondary cell-level readout added). Pure python (login node has no numpy); only the 95% level is tabulated.
- metrics.json `mean_gap`, `mean_gap_ci95` [lo, hi] keep their keys; `mean_gap_ci_detail` now holds df, t_crit, block_gaps, sd_between_blocks, scheme. The old bootstrap fields (draws, rng_seed, n_base_tasks) are gone. `base_tasks.json` / `make_base_tasks.py` are no longer used by the interval (still loaded by finalize_scores.py as `base_of`, which the function ignores).
- Caveat in the data: with 3 blocks the interval is wide, and identical block gaps give a zero-width interval (sd 0), so a nonzero constant gap would "exclude zero" with no spread.

## Known-answer checks (sanity_test.py, gs09 run): SANITY PASSED 28/28 (was 27/27), results/sanity/sanity_result.json
| check | expected | actual |
|---|---|---|
| interval_known_answer (block gaps 4,4,4) | mean 4, [4, 4], df 2 | mean 4.0, [4.0, 4.0], df 2 |
| (a) interval_all_success_actual_panels_zero (all 60 cells of frozen_cells.json succeed in 3 blocks) | mean 0, [0, 0] | mean 0.0, [0.0, 0.0] |
| (b) interval_varying_blocks_t_interval (block gaps 1,3,5) | mean 3, 3 ± 4.302653·2/√3 = [−1.9683, 7.9683] | mean 3.0, [−1.9683, 7.9683] (tolerance 1e-9) |
The former `interval_zero_gap_is_zero` check was replaced by (a). Other checks unchanged and pass (reversal, provenance, g339 loader 22/30 vs 20/30).

## Planted finalize smoke (planted g380-format files, temp dirs, deleted; same finalize_scores.py, then score.py)
| case | expected | actual |
|---|---|---|
| complete, seed-only differences | finalize.done | passes; block gaps {5101: −1, 5207: −1, 5349: −2}; mean −1.3333, t-interval [−2.7676, 0.1009]; `score.py --results`: problems [], lock_ok true |
| one Robot-init initial state changed (new_state) | rejected | rejected: "seed 5207 Robot-init: t303: realized start differs", rc 1, no finalize.done |
| one Language cell missing (drop_cell) | rejected | rejected by loader (missing [1041], 29 of 30), rc 1, no finalize.done |
Planted outcomes are random, not data. Not rerun this call (code paths unchanged since prep_3): break_start, break_reset, new_action. Not run: the ssh/rsync/g380.done part of finalize.sh.

## Files changed
Inside experiments/E-0025: code/reversal_scorer.py, code/finalize_scores.py, code/sanity_test.py, results/sanity/sanity_result.json, results/smoke/smoke.md (copy of this note), calls/prep_4.md. Outside: none.

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0025, scratchpad plant dirs and sanity output, __pycache__. Left: code/, results/sanity.
