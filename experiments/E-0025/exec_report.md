# Execution report — E-0025: Repeat Robot-init and Language on the Pi

## Summary
The question is whether Robot-init reproducibly finishes below Language on the
original Raspberry Pi board panels, or whether the two-placement gap observed
once (Language 22/30 vs. Robot-init 20/30, one episode per cell) is single-run
ranking noise (claim C-0042). The experiment is **board-only** — the prereg sets
Max GPU-hours to 0 and asks for 3 fresh evaluation seeds × 2 families × 30 cells
= 180 episodes on the Pi 5 + Hailo-8L. **The status is still `blocked`: those
180 board episodes have not been collected,** because the newest PI directive
(2026-12-02) reserves the Pi for E-0029 (paraphrase head on 210 fresh cells) and
forbids scheduling any new Pi job until E-0029 finishes, with board steps kept
sequential (one Pi). E-0025 is entirely a Pi experiment, so its measurement
phase cannot start now.

This report covers **audit-fix round 1**. Audit round 0 raised five blocking
issues; four of them are about the off-board scaffolding (the scorer code, its
known-answer test, matched-panel provenance, and GPU accounting) and are now
fixed and re-verified without touching the Pi. The fifth — collecting the 180
board episodes — is the one the auditor itself scheduled for "after the Pi
reservation ends," so it remains open and the family ranking remains unresolved.
No fresh board evidence about C-0042 was produced.

## What was run (and how it differs from the baseline)
- **Not run:** the 180 fresh board episodes (3 seeds × {Language, Robot-init} ×
  30 cells). These are the only source of the prereg's primary metrics (minimum
  and maximum of Language-minus-Robot-init placements across fresh seeds) and of
  the within-cell reversal rates. They require the Pi, which is locked by the
  2026-12-02 directive.
- **Run (CPU only, no Pi, no GPU):** `code/sanity_test.py`, the prereg's
  known-answer test, exercising the hardened `code/reversal_scorer.py`. It now
  runs on **serialized 30-cell board-format cell files through the same loader
  used for real board data** (not in-memory dicts) and additionally verifies
  matched-panel provenance. All 11 assertions pass.

The strongest-baseline comparison the prereg names is Language vs. Robot-init on
the same deployed BCall head; the frozen original counts it compares against are
Language 22/30 and Robot-init 20/30 from the g339 board panel (Q-Pi39), which the
loader reproduces exactly (provenance and loader checks below).

## Fixes applied this round (audit round 0 → round 1)

| # | Audit blocking issue | Status | What changed |
|---|---|---|---|
| 1 | Zero of 180 board episodes collected | **Still blocked** | Un-fixable now: the 2026-12-02 PI directive reserves the Pi for E-0029. The auditor scheduled this step for after the reservation ends. The three fresh seeds are now frozen (`frozen_seeds.json`) so collection can start immediately once the board frees, with no post-hoc seed choice. |
| 2 | `load_panel_from_dir` accepted incomplete/duplicate panels | **Fixed** | It now takes the frozen cell-id set and requires EXACTLY those 30 distinct ids per family; missing, extra, duplicate-parsed, or substituted cells raise before any metric. `within_cell_reversal_rate`/`reversals` reject empty or mismatched panels instead of returning 0. |
| 3 | `load_cell_outcome` used `rows[0]` and `bool()` | **Fixed** | It now requires exactly one episode row with a genuine JSON boolean `ok` (so the string `'false'` is rejected, not coerced to success), and requires any `rate` to be finite and to agree with `ok`. |
| 4 | Manifest "verification" only checked family sizes | **Fixed** | A sanitized frozen reference (`frozen_cells.json`, SHA-256 hashes and paths only, no Pi access values) pins the exact 30+30 cell ids and the deployment fingerprints. The sanity test compares the g339 cell ids to that frozen list and recomputes the checkpoint and Hailo-HEF SHA-256 hashes against the real artifacts (host and Pi hashes pinned identical). Logged in `results/sanity/sanity_result.json`. |
| 5 | Scorer job charged 1 GPU (2.3e-05 GPU-h) vs. a 0 cap | **Fixed** | The scorer job was rerun with `--gpus 0` (`job … --gpus 0 -- …`), recorded at gpu_h=0.0. The original 1-GPU record is preserved in `results/jobs.jsonl`; the charge is reported and reconciled in Deviations below. |

Non-blocking items: (a) I removed the previous report's speculation that E-0029's
launch was failing on a missing manifest — the supplied job log covers only this
scorer, so that diagnostic had no attached source; the Pi reservation alone
explains the deferral. (b) The `poc.md` prediction display shows the *maximum*
gap prediction as "< 0"; the locked prereg direction is `above` 0 (a positive
gap alongside the negative *minimum*). `poc.md` is engine-generated from the
prereg's `predictions` block, so this is a rendering bug to correct at publish,
not an executor-editable file.

## Exact commands
From the repository root `/NAS/SJ/POSTECH/dl_imp/project`:

```
# audit-fix round 1: rerun the scorer known-answer test on ZERO GPUs
/SSD/dl_imp_vla/env/bin/python -m rloop --root /NAS/SJ/POSTECH/dl_imp/project \
    job --exp E-0025 --gpus 0 --name sanity -- \
    /SSD/dl_imp_vla/env/bin/python experiments/E-0025/code/sanity_test.py \
    experiments/E-0025/results/sanity/sanity_result.json
```

Recorded in `results/jobs.jsonl` (executor=local, rc=0, 6.4 s, gpus=0,
gpu_h=0.0); log under `results/jobs/` and `results/logs/`.

## Environment
- Host: GS11 (local executor). Interpreter `/SSD/dl_imp_vla/env/bin/python`.
- The sanity test is pure Python on CPU. It builds its own serialized board-format
  cell JSONs under `results/sanity/fixtures/`, reads the read-only frozen board
  panel at `/SSD/dl_imp_vla/rt/g339`, reads `frozen_cells.json`, and hashes the
  deployed checkpoint and HEF under `/SSD/dl_imp_vla/handover/part1/`.
- The Pi 5 + Hailo-8L was not contacted.

## Known-answer / sanity test — PASSED (11/11)
`results/sanity/sanity_result.json`; log in `results/logs/` and `results/jobs/`.

| Check | Expected | Observed | Result |
|---|---|---|---|
| Duplicate 30-cell score **files** (via board loader) | 0 reversals, 0 placement change | 0 reversals, 0 placement change | PASS |
| Flip one planted cell in a 30-cell file | 1 reversal, placement change −1 | 1 reversal, −1 | PASS |
| Load a 29-of-30 panel | rejected | ValueError | PASS |
| Load an empty panel | rejected | ValueError | PASS |
| Load a panel with a substituted cell id | rejected | ValueError | PASS |
| Two files parsing to the same task id | rejected | ValueError | PASS |
| Cell with two episode rows | rejected | ValueError | PASS |
| Cell whose `ok` is the string `'false'` | rejected (not a success) | ValueError | PASS |
| Cell with `rate=0.0` but `ok=True` | rejected | ValueError | PASS |
| Provenance: frozen cell ids + checkpoint/HEF SHA-256 | all match | cells match; both hashes match; gap +2 | PASS |
| g339 loader reproduces original counts | Language 22/30, Robot-init 20/30, gap +2 | 22/30, 20/30, +2 | PASS |

The known-answer checks now run on serialized board-format files through
`load_panel_from_dir` (the real board loader), addressing the audit's note that
round 0 used in-memory dictionaries. The last two checks are loader/provenance
checks; they are **not** new evidence about C-0042.

## Matched-panel provenance (prereg step 1) — verified and logged
`frozen_cells.json` (added this round) is the sanitized frozen reference: the
exact 30 Language and 30 Robot-init cell identifiers of the g339 panel (seed
`sc5000`) and the deployment fingerprints, as SHA-256 hashes and file paths only
(no Pi host/user/port/key material). The sanity test verified, with results
logged in `results/sanity/sanity_result.json`:
- the g339 directory contains **exactly** those 30+30 frozen cell ids (the
  hardened loader raises otherwise);
- the deployed checkpoint `t2_ours_dagger3bcall_q39_pi_full.pt` hashes to
  `8ecc2aec…41f1fa` and the Hailo HEF `x4dn3.hef` to `e68560fc…70ec79`, matching
  the frozen manifest; the host and Pi entries pin identical hashes, so both
  sides run the same artifact.

## Fresh evaluation seeds — frozen before any board outcome
`frozen_seeds.json` records the three independent board evaluation seeds
(5101, 5207, 5349), fixed now, before any fresh board episode exists, each to be
applied to both the Language and Robot-init panels with randomized interleaved
family order per seed. This removes the audit's concern that seed choice could
follow the data; collection can start the moment the Pi is free.

## Results table
No fresh board results exist, so the primary metrics are undefined.
`results/metrics.json` carries the two prediction groups with empty arrays.

| Metric (group) | Predicted (prereg) | Observed | Seeds |
|---|---|---|---|
| minimum_language_minus_robot_init_placements (fresh_board_repeats) | < 0 (a strict reversal) | — (not collected) | 0/3 |
| maximum_language_minus_robot_init_placements (fresh_board_repeats) | > 0 (both orderings) | — (not collected) | 0/3 |

Reference (frozen original, one episode per cell, not a fresh repeat): Language
22/30, Robot-init 20/30, gap +2 placements.

## Deviations from the prereg
- **Measurement phase not entered.** The 180 board episodes were not run,
  because the 2026-12-02 PI directive reserves the Pi for E-0029. This is a
  deferral forced by an external resource lock, not a change to the locked
  design; `prereg.md` and `prereg.lock` are unmodified.
- **GPU-hour accounting.** The round-0 scorer job was mistakenly launched on
  1 GPU and charged 0.08 s = 2.3e-05 GPU-h against the prereg's 0 GPU-h cap. That
  record is preserved in `results/jobs.jsonl`; this round's scorer job was rerun
  with `--gpus 0` (gpu_h=0.0). Total measured GPU usage for E-0025 is the
  residual 2.3e-05 GPU-h from the round-0 record — a CPU-only scorer wrongly
  billed one GPU, now corrected for all future jobs.
- **Known-answer fixtures.** Round 0 duplicated/flipped in-memory dictionaries;
  the prereg specified score files. This round rebuilds the duplicate and planted
  flip as serialized 30-cell board-format files and scores them through the real
  board loader.

## Files written (all inside experiment_dir)
- `code/reversal_scorer.py` — hardened placement/gap/reversal scorer.
- `code/sanity_test.py` — known-answer test on serialized files + rejection cases + provenance.
- `frozen_cells.json` — sanitized frozen cell-id + deployment-hash reference (new).
- `frozen_seeds.json` — the three fresh evaluation seeds, frozen before any outcome (new).
- `results/sanity/sanity_result.json`, `results/sanity/fixtures/` — sanity outcomes and generated fixtures.
- `results/jobs/…`, `results/logs/…`, `results/jobs.jsonl` — job logs and records (both the round-0 1-GPU and round-1 0-GPU runs).
- `results/metrics.json`, `results/figures.yaml` — empty prediction groups / no figures (no board data yet).

## Caveats
- The scientific question is untouched: no fresh board data means no evidence for
  or against C-0042. The hardened scorer only guarantees that, once 180 episodes
  exist, reversals and the Language-minus-Robot-init gap will be scored correctly
  and that an incomplete or substituted panel cannot be silently scored.
- The provenance check uses the single frozen g339 panel; a single panel cannot
  distinguish ranking noise from a stable deficit — that is exactly what the
  blocked fresh-seed repeats were meant to resolve.
- To run this experiment the board must be free (E-0029 finished) and the Pi-lock
  directive satisfied. I did not attempt to diagnose E-0029.

```exec-report
status: blocked
gpu_h_used: 2.3e-05
results_dir: experiments/E-0025/results
sanity_test_passed: true
deviations:
  - "Measurement phase not entered: the 180 Pi episodes were not run because the 2026-12-02 PI directive reserves the Pi for E-0029 (no new Pi jobs until it finishes). prereg.md/prereg.lock unchanged."
  - "GPU accounting: the round-0 CPU-only scorer job was wrongly launched on 1 GPU and charged 2.3e-05 GPU-h against the 0 GPU-h cap; that record is preserved and this round's scorer job was rerun with --gpus 0 (gpu_h=0.0)."
  - "Known-answer test now runs on serialized 30-cell board-format files through the real board loader (prereg specified score files; round 0 used in-memory dicts)."
changed_files_outside_experiment: []
summary: "Fix round for board-only E-0025: still blocked on the 180 Pi episodes by the 2026-12-02 Pi-reservation directive, but 4/5 audit blockers resolved off-board — scorer hardened (exact 30 frozen cell ids, strict boolean/rate validation), known-answer test rerun on serialized board-cell files (11/11 pass), matched-panel provenance verified (frozen cell ids + checkpoint/HEF SHA-256), three fresh seeds frozen before any outcome, and the scorer job rerun with --gpus 0."
```

~~~brief
**What changed.** We still cannot answer whether Robot-init really ranks below Language on the board — the test needs 180 fresh episodes on the Raspberry Pi, and the Pi is reserved for another run (E-0029) by the latest PI instruction, so no board data was collected. What did change is that we repaired and re-checked all the off-board machinery flagged in the first review: the scoring tool, its self-test, the proof that we are reusing the exact original cells and model, and a mistaken compute charge.

**What was run.** Only a CPU self-test of the scoring tool — no Pi, no GPU. The 180 board episodes (three fresh seeds × two task families, Language and Robot-init, 30 cells each) were not started. We also locked in the three evaluation seeds in advance so they cannot be chosen to fit the data later, and we recorded, as hashes only, the exact 30 + 30 original cells and the deployed model and accelerator file so the later board run is provably the same setup.

**Result.** No board numbers were produced. The scoring tool's self-test passed all 11 cases: duplicating a 30-cell result file gives zero flips; flipping one cell gives exactly one flip and one fewer placement; and the tool now refuses incomplete, empty, substituted, duplicated, or malformed result files instead of scoring them. The provenance check confirmed the original board cells are exactly the frozen set and that the deployed model checkpoint and accelerator file match their pinned fingerprints. Reloading the original panel reproduces its known counts (Language 22 of 30, Robot-init 20 of 30, a two-placement gap).

**Checks.** Self-test: 11 of 11 passed. Of the five blocking problems the first review found, four (the two scoring-code bugs, the unproven provenance, and a stray one-GPU charge of 0.000023 GPU-hours against a zero-GPU budget) are fixed and re-verified; the scoring job was rerun on zero GPUs and the old charge is kept on record. The fifth — actually collecting the 180 board episodes — is the step the reviewer itself said must wait until the Pi is free.

**Caveats.** This still gives no evidence either way about the ranking; a single original panel cannot separate noise from a real gap, which is exactly what the deferred board repeats are meant to settle. The run can begin as soon as the Pi is free (E-0029 finished); the seeds and provenance are already locked so it can start without further setup.
~~~
