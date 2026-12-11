I've completed the executor task for E-0025. Here is my answer.

## E-0025 — Repeat Robot-init and Language on the Pi (Exec phase)

**Status: blocked.** E-0025 is a board-only experiment — the prereg sets Max GPU-hours to 0 and requires 3 fresh evaluation seeds × {Language, Robot-init} × 30 cells = **180 episodes on the Raspberry Pi 5 + Hailo-8L**. The newest PI directive (2026-12-02) is explicit: the Pi is in use by E-0029 (paraphrase head on 210 fresh cells) and no new Pi experiments may be scheduled until E-0029 finishes, with board steps kept sequential (one Pi). Since every measurement in E-0025 needs the Pi, I did not start the board collection and did not fabricate any result.

**What I completed instead** (no Pi, no GPU — the prereg's required first step, "validate the reversal scorer"):
- Built `code/reversal_scorer.py` (per-family placement counts, Language−Robot-init gap, within-cell reversal counts over cell-JSON panels) and `code/sanity_test.py`.
- Ran the prereg's known-answer test **through the job command** (recorded in `results/jobs.jsonl`, executor=local, rc=0). All 4 checks pass:
  - duplicate 30-cell file → 0 reversals, 0 placement change;
  - flip one planted cell → exactly 1 reversal, placement change −1;
  - mismatched cell sets → scorer refuses (raises);
  - loader reproduces the frozen g339 panel exactly: **Language 22/30, Robot-init 20/30, gap +2**.
- Verified the original cell manifests: the frozen g339 panel has the complete 30 Language + 30 Robot-init cells plus `manifest.txt` pinning the deployed checkpoint and HEF by SHA-256 on both host and Pi.

**No prereg deviation** — `prereg.md`/`prereg.lock` untouched; the measurement phase simply could not start. `results/metrics.json` carries the two prediction groups with empty arrays (no seed block ran); `results/figures.yaml` is empty.

I also noted (for whoever schedules next) that E-0029's own current launch is erroring on a missing `g379/manifest.txt` — another thread's concern, but it bears on when the Pi will actually free up.

The `exec-report` and `brief` blocks are in `experiments/E-0025/exec_report.md`, reproduced here:

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0025/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Board-only experiment (180 Pi episodes) blocked by the 2026-12-02 PI directive holding the Pi for E-0029; reversal scorer built and its known-answer test passed (duplicate=0 reversals, single flip=1 reversal/-1 placement, g339 loader reproduces Language 22/30 & Robot-init 20/30), original 30+30 cell manifests verified, no fresh seeds collected."
```

~~~brief
**What changed.** We confirmed we cannot yet answer whether Robot-init really ranks below Language on the board, because this test is Pi-only and the Pi is reserved for E-0029 (the paraphrase-head retention run on 210 cells). No new board episodes were run. We did build and fully validate the tool that will score the test, and we re-checked that the original board cells are intact.

**What was run.** The experiment needs three fresh evaluation seeds on the Pi for two task families — Robot-init and Language — 30 cells each, 180 episodes total, to see whether the one-off two-placement gap (Language 22 of 30 vs. Robot-init 20 of 30) holds up or flips from seed to seed. None of those board episodes could start. What did run, on the server CPU only, is the known-answer test for the scorer that counts placements and per-cell result flips.

**Result.** No board numbers were produced. The scorer's known-answer test passed every case: duplicating a 30-cell result file gives zero flips and no change in placements; flipping one planted cell gives exactly one flip and a one-placement change; comparing mismatched cell lists is correctly refused; and reloading the original frozen board panel reproduces its known counts exactly (Language 22 of 30, Robot-init 20 of 30, a two-placement gap).

**Checks.** Sanity/known-answer test: passed (4 of 4). The original 30 Robot-init and 30 Language cells and their pinned model/hardware fingerprints are present and intact. No deviation from the locked plan — the plan's measurement step simply could not start.

**Caveats.** This yields no evidence either way about the ranking; a single original panel cannot separate noise from a real gap, which is exactly what the blocked repeats were meant to settle. The run needs the Pi free (E-0029 done) before it can proceed; separately, E-0029's current launch is failing on a missing manifest file, which may delay when the Pi frees up.
~~~