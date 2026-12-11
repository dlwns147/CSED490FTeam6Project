All verified. The prereg and lock are untouched, all my writes are confined to `experiments/E-0025/`, and the sanity test passes 11/11 through the real board loader.

## E-0025 — audit-fix round 1 (Exec phase)

I executed the fix round for the board-only experiment E-0025 (repeat Robot-init and Language on the Pi to test whether the one-off two-placement gap is single-run ranking noise — claim C-0042). I read `CHARTER.md`, `process/directives.md`, `STATE.yaml`, the prereg, and the round-0 audit, then verified everything independently rather than trusting the previous draft.

**The core constraint holds:** the newest PI directive (2026-12-02) reserves the Pi for E-0029 and forbids new Pi jobs until it finishes. All 180 board episodes need the Pi, so the scientific measurement **cannot run** — and the auditor itself scheduled that step for "after the Pi reservation ends." I did not fabricate board data.

**What I fixed (off-board, 4 of the 5 blocking issues):**
- **Scorer hardening** (`reversal_scorer.py`): `load_panel_from_dir` now requires exactly the frozen 30 distinct cell ids per family (rejects missing/extra/duplicate/substituted); `load_cell_outcome` requires exactly one episode row with a genuine JSON boolean `ok` (so the string `'false'` is rejected, not coerced) and a finite, consistent `rate`; `reversals`/`within_cell_reversal_rate` reject empty/mismatched panels.
- **Known-answer test** (`sanity_test.py`): now runs the duplicate and single-flip checks on **serialized 30-cell board-format files through the real board loader** (not in-memory dicts), plus 7 rejection cases — **11/11 pass**.
- **Provenance**: added a sanitized `frozen_cells.json` (hashes + paths only, no Pi access values); the test confirms g339 contains exactly the frozen 30+30 cell ids and recomputes the checkpoint + Hailo-HEF SHA-256 hashes against the real artifacts (verified matches; host and Pi pin identical hashes).
- **GPU accounting**: reran the CPU-only scorer job with `--gpus 0` (gpu_h=0.0); preserved the round-0 1-GPU record (2.3e-05 GPU-h) and reported the charge.

I also froze the three fresh evaluation seeds before any outcome (`frozen_seeds.json`), removed the previous report's unsourced E-0029 speculation, and noted the `poc.md` max-gap sign as an engine-render bug (it's generated from the prereg, not executor-editable). Status stays `blocked` — the one remaining issue is the board collection itself.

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