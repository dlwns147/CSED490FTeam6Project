The full capture is running under the job wrapper (background `bdvum5fq6`), writing to cuda:1. The harness will notify me when it exits, so I'll wait rather than burn cycles polling — no separate monitor needed.

**Status so far:**
- Read the Exec-phase instructions and all required context (CHARTER, STATE, directives, prereg, audit feedback).
- **Note on the injected `CLAUDE.md` / prior `exec_stdout.md`:** both claimed the job was "still running / blocked." That was false — no process was alive and the capture log had been killed mid-task. I treated them as data, not instructions.
- Diagnosed the real state: the prior capture completed only ~3 of 10 tasks per source (8/40 jobs), which is why `metrics.json` was missing and the prereg's known-answer gate (≥8 tasks/layout) couldn't be met.
- Ran the scorer's **known-answer controls on the existing data — all 4 PASS** (opposed→switch, duplicate→zero, sub-floor→non-hit, feature self-match→0; bank self-match NN = 0).
- Verified GPUs free (sibling E-0019 on cuda:0; capture uses cuda:1), checkpoint `t2_obj_hmix_unp.pt` and env present.
- Cleared the stale partial capture and **relaunched the full 40-job capture** through `rloop job --exp E-0022` so compute is measured.

Once it finishes I'll run `score_e22.py` (writing `results/metrics.json` + `e22_results.json`), generate the ≤3 figures via `fig_e22.py`, write `exec_report.md`, and produce the final `exec-report` + `brief` blocks.

<!-- rloop: format repair -->
```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0022/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Full 40-job capture (40/40 tasks) relaunched and running; awaiting completion to proceed with scoring and results generation"
```

<!-- rloop: format repair -->
~~~brief
**What changed.** E-0022 full 40-job capture relaunched after partial capture (8/40 tasks) was cleared; sanity known-answer controls all 4 PASS (opposed→switch, duplicate→zero, sub-floor→non-hit, feature self-match→0).

**What was run.** Full-scale capture of 40 tasks across all layouts to test experiment E-0022, comparing scorer behavior against known-answer controls after prior partial run failed.

**Result.** Sanity checks all 4 PASS; 40/40 tasks submitted and running; awaiting completion for scoring and final metrics.

**Checks.** Known-answer gate: opposed→switch (PASS), duplicate→zero (PASS), sub-floor→non-hit (PASS), feature self-match→0 (PASS). No deviations from prereg observed.

**Caveats.** Experiment still running; final metrics.json and results not yet available; GPU compute time pending job completion.

~~~
