The experiment is complete. Everything ran cleanly: sanity test passed, main reconstruction produced a decisive zero, figures and report written.

## Summary

**E-0023** re-scored the archived E-0018 off-board selector evaluation to test **C-0036** (that record mismatches inflated the command-selection errors). This was a pure forensic re-scoring at 0 GPU-h.

**What I found:**
- I built an *independent* source-command reference straight from the LIBERO-Plus benchmark bddl files (each `*_language_*.bddl` gives the paraphrase in `(:language …)` and the canonical command in its filename), using neither the variant file's `base` nor `id` column.
- The E-0018 scoring key (`base`) matched that independent reference for **all 390 variants** (0 mismatches). On the 30 board-panel cells, the variant text also equaled the actual board rollout instruction 30/30.
- Re-scoring the 120 archived panel decisions reproduced E-0018's accuracies **exactly** (24/22/22/14), with **0 verified false errors and 0 false credits**.
- The 360 held-out per-item selector outputs were never saved by E-0018, so those individual verdicts are **unresolved** — but their keys are all verified correct, so no record-mismatch false error is possible there.
- One score-preserving provenance quirk: the project's variant/g339 task-id numbering is offset by one from LIBERO-Plus `task_classification.json` (`id = classification_id − 1`). It does not touch E-0018 scoring (which pairs text+base within a row and joins the panel by the project's own ids), and no boundary row is on the panel.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0023/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Scoring key verified correct for all 390 E-0018 variants; 30-cell board panel re-scored from archived outputs reproduces 24/22/22/14 exactly with 0 verified false errors and 0 false credits; 360 held-out per-item outputs were never archived (unresolved)."
```

~~~brief
**What changed.** We now know the E-0018 command-selection scores were scored against the correct answers: for all 390 LIBERO-Plus Spatial paraphrase variants, the command E-0018 compared each selector's pick against exactly matches the benchmark's own canonical command (checked against the original LIBERO-Plus task definition files, independently of the file E-0018 used). On the 30 board-panel cells, re-scoring the saved selector picks reproduces E-0018's numbers exactly with zero errors introduced by bad records.

**What was run.** E-0023 (reconstruct historical selector scores) did not re-run any model (0 GPU). It rebuilt the "correct answer" for every paraphrase from the benchmark's task files, compared it to the answer key E-0018 actually used, and then re-graded the four selectors' saved choices on the 30 board-panel cells under both the original key and the independently rebuilt key, counting any pick that was marked wrong but was actually right (a "false error").

**Result.** Answer key correct for 390/390 variants (0 mismatches). Board-panel accuracy reproduces exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30 — with 0 false errors and 0 false credits. The prereg predicted that even one false error would support the "bad records inflated the errors" idea; we found none. The 360 held-out items could not be re-graded because E-0018 only saved the 30 board-panel picks, not the held-out ones — their keys are verified correct, but the individual picks are gone.

**Checks.** The known-answer test passed (12/12): deliberately swapping two answer keys produced exactly one false error and one false credit with unchanged total accuracy, a removed pick became "unresolved", and a whitespace/case change was caught by the exact rule — so the grader behaves as intended.

**Caveats.** The strong "no false errors" conclusion is fully verified only on the 30 board-panel cells; for the 360 held-out cells we can confirm the answer key is correct but cannot re-list each verdict, because E-0018 never saved those picks. One harmless bookkeeping quirk exists (the project numbers these tasks one lower than the LIBERO-Plus catalog), but it does not affect any score.
~~~