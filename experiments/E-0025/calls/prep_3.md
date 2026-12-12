# E-0025 prep_3 (2026-12-12) — launch-check fix round (launch_1.md, ok_to_launch false); board NOT started

No Pi contact, no board job, no jobs.jsonl line. gs09 used for the sanity test and the reset-only check (CPU/EGL, no GPU selected); its work dir /SSD/dl_imp_vla/work/E-0025 was deleted afterwards.
Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, in experiments/E-0025): `c5d3b8a3b52e67f17218500eec87df4c45cf6957573a4803a82c800e46e1a4ca` (was cb93e4ea… in prep_2).

## Issue 1 — 95% interval for the mean fixed-panel gap (finalize_scores.py, reversal_scorer.py:clustered_gap_interval, new base_tasks.json + code/make_base_tasks.py)
- Statistic: mean over the 3 seed blocks of (Language − Robot-init placements). Scheme: cluster bootstrap over **base tasks** (10 LIBERO-Spatial base instructions); each drawn base task keeps all its cells of both families in all three seed blocks (so repeated cells, shared base tasks and seed blocks stay together); resampled gap is in placement-count units summed over the drawn clusters; 20,000 draws, `random.Random(20261201)`, percentile interval with linear interpolation (pure python: finalize runs with `python3 -I` on the login node, which has no numpy).
- Base-task map `base_tasks.json`: Language cells from rt_gate/qpi39_lang_canonical.json (E-0017); Robot-init cells from their own instruction without the " view .. initstate N" suffix; all 60 cells match one of 10 bases (Language 2-5 cells per base, Robot-init 1-7).
- Emitted in metrics.json: `mean_gap`, `mean_gap_ci95` [lo, hi], `mean_gap_ci_detail` (draws, seed, scheme).
- Note: the decision rule's "interval excludes zero" must be read from `mean_gap_ci95`. With 10 clusters the interval is wide (planted example: mean −1.33, [−12.0, 7.33]).

## Issue 2 — within-cell reversal rate (finalize_scores.py, reversal_scorer.reversal_row)
metrics.json `within_cell_reversal_rate_by_family_pair[family]["a-b"] = {count, denominator, rate}` for every family and seed pair (3 pairs × 2 families); the old counts key is kept. per_unit.jsonl gets `within_cell_reversal_rate` rows (value = rate, plus `count`, `denominator`, `by` family / seed_pair).

## Issue 3 — measured delay (reversal_scorer.load_cell_record, delay_summary, cell_delay; finalize_scores.py)
Field: `rows[0].dd`, the per-decision measured delay in control steps (50 ms) that the board runner records under `--dauto 1` (all 180 jobs use it). Carried into every cell record. metrics.json `measured_delay_steps_by_seed_family["<seed>:<family>"]` = {n_decisions, n_cells_with_delay, n_cells, median_steps, p95_steps, mean_steps} pooled over decisions; per_unit.jsonl has `delay_median_steps` / `delay_p95_steps` rows per cell (by family, seed). A missing `dd` yields null (n_cells_with_delay < 30 is visible in metrics). The server-side `pi_ms` is carried in the record but not summarized.

## Issue 4 — pre-action start fingerprint (reversal_scorer.py: pre_action_start, start_sha256, verify_panel_provenance; frozen_provenance.json; reset_check.py)
- `start_sha256` hashes the board row without its last 3 columns (executed xyz action, cols 12-14) for 15-column rows; other lengths (synthetic fixtures) unchanged. Applies to original and fresh cells alike. The original's hash is recomputed from its stored full `start` row at check time.
- frozen_provenance.json: all 60 `start_sha256` values rehashed under the new definition (stored `start` rows unchanged; file re-serialized with indent=1, so the git diff is large); `start_definition` note appended.
- reset_check.py hashes the pre-action row too. Re-run on gs09 (results/sanity/reset_check.txt): the computed start equals g339 in 20 of 24 resets = all 4 cells × 5 resets with init_state_id 0 (seeds 5000/5101/5207/5349/5000), and init_state_id 1 differs in 4 of 4 cells (teeth).
- sanity_test.py new checks (all pass): `start_fingerprint_ignores_executed_action` (same scene, different action → no issue), `start_fingerprint_flags_changed_initial_state` (hand x +0.01 → 1 issue), `start_fingerprint_flags_changed_object_position`, plus known answers `interval_known_answer` (mean gap 4.0, [1.00, 7.00]), `interval_zero_gap_is_zero`, `reversal_rate_count_denominator` (10 of 30 → rate 0.3333), `delay_summary_known_answer`. Full run on gs09 (with g339): **SANITY PASSED 27/27** (was 20/20), results/sanity/sanity_result.json.

## Planted finalize smoke (180 planted g380-format files incl. `dd`; temp dir, deleted)
| planted case | expected | actual |
|---|---|---|
| complete, seed-only differences | finalize.done | passes; gaps {5101: −1, 5207: −1, 5349: −2}; mean −1.333, CI [−12.0, 7.33]; rates e.g. Language 5101-5207 14/30 = 0.467; delay median Language 2 / Robot-init 3 steps, p95 3 / 4 |
| same scene start, new executed action in every cell (new_action) | passes | passes (identical metrics) |
| one Robot-init initial state changed (hand x +0.01, new_state) | rejected | rejected: "t303 realized start differs", no finalize.done |
| one Robot-init object x +0.01 (break_start) | rejected | rejected (same cell), no finalize.done |
| one Language cell missing (drop_cell) | rejected | rejected by loader (missing t1041), no finalize.done |
| reset_seed 5101 on one cell per family (break_reset) | rejected | rejected, 2 issues, no finalize.done |
`python scripts/score.py experiments/E-0025 --results <planted>/results` on the complete planted set: `problems: []`, lock_ok true. The planted outcomes are random, not data. Not run: the ssh/rsync/g380.done part of finalize.sh (needs a finished chain).

## Issue 5 — runner on gs09 (verified, PI had deployed it)
gs09 `/NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py` sha256 `65599bd0ba0a82f3979869248da3490735200ccfea5c354c36e25f5a718ecaae` = the login checkout's file; reset expression `env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep])`; `A.reset_seed` appears once (the guard string in launch.sh / g380.sh checks for it).

## Carried over (unchanged from prep_2)
Fresh seeds move neither the scene (reset check) nor the Pi server's rng; repeats can differ only through server rng stream, timing and client seeds. Deviation to report.

## Files changed
Inside experiments/E-0025: code/{reversal_scorer.py, finalize_scores.py, sanity_test.py, plant_g380.py, reset_check.py} (changed); code/make_base_tasks.py, base_tasks.json (new); frozen_provenance.json (start hashes); results/sanity/{reset_check.txt, sanity_result.json, fixtures/*}; results/smoke/smoke.md (copy of these notes); calls/prep_3.md. Outside: none.

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0025 (code copies, <1 MB), scratchpad plant dirs, __pycache__. Left: code/, results/sanity (cited above).
