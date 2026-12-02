All changes are scoped to `experiments/E-0023/`; `prereg.md`/`prereg.lock` are untouched. The experiment is re-run and the report corrected. Here is my executor answer.

## What I did

The injected `CLAUDE.md` claimed the experiment was "complete… everything ran cleanly." That was false — the round-0 audit (`audit_feedback.md`) lists **5 blocking issues**, and I treated that claim as data, not instruction. I fixed every blocking issue, reran all affected code through the job runner, and rewrote the report honestly.

**Root finding:** E-0018's `p_canon.py` archived only the 30 board-panel choice *strings* per selector — no raw ranking, candidate index, or per-item verdict — and saved **nothing** for the 360 held-out cells. So "0 false errors" cannot be an independent per-decision verification; it is a consequence of the (verified) key correctness over incomplete coverage. The prior report over-stated it as decisive.

**Fixes (one per blocking issue):**
1. Panel loop no longer presents re-scored saved strings as independent verification; each panel decision's original-choice provenance is marked **unresolved**.
2. Removed the invalid `max_possible_false_errors_given_keys` bound; held-out is **1440 unresolved decisions**, with corrected accuracy / pp change / 0.95 eligibility **undetermined**.
3. Replaced fuzzy text-matching with a **stable-identifier join** (variant id → `task_classification.json` id+1 → `*_language_<n>.bddl`): **390/390** on both key and paraphrase; the +1 offset is *established* (380/390 without it); ids unique; benchmark pinned by SHA-256.
4. Rewrote `sanity.py` to exercise the decode+score path with a planted wrong index, consistent relabel, formatting change, and control — **per-identifier** asserts, seeds 0/1/2 (**28/28 pass**).
5. Corrected both figures (saved-string re-scoring labelled; variant-level vs decision-level separated) and rendered them through a plotting job with a log.

Plus both non-blocking items (explicit `key_correct` count; `poc.md` regenerated). Per the prereg's decision rule, an incomplete reconstruction with zero verified false errors **keeps C-0036 hypothesized**.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0023/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Corrected after audit 0: scoring key + paraphrase independently verified for all 390 variants by stable id (0 mismatches); 120 board-panel saved-string decisions re-score to 24/22/22/14 with 0 verified false errors and 0 items flipped, but original-choice provenance is unresolved; 1440 held-out decisions unarchived -> unresolved; incomplete reconstruction with zero verified false errors keeps C-0036 hypothesized."
```

~~~brief
**What changed.** We now know the answer key E-0018 scored against was correct, but we cannot yet say whether bad records inflated its selector errors. For all 390 LIBERO-Plus Spatial paraphrases, the command E-0018 compared each selector's pick against exactly matches the benchmark's own canonical command, checked by tracing each item's stable id to its exact task definition and reading the command and paraphrase straight from the benchmark files (0 mismatches). Re-scoring the 30 saved board-panel picks per selector reproduces E-0018's scores exactly with no item changing verdict. But the reconstruction is incomplete, so the original hypothesis (C-0036, "bad records inflated the errors") stays open — neither shown nor ruled out.

**What was run.** E-0023 re-checked E-0018's command-selection scoring without re-running any model (0 GPU). It rebuilt the correct answer for every paraphrase from the benchmark task files, compared it to the answer key E-0018 used, and re-graded the four selectors' saved board-panel picks under both keys, counting any pick marked wrong that was actually right (a "false error").

**Result.** Answer key correct for 390/390 variants (0 mismatches). Board-panel accuracy reproduces exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30, with 0 false errors and 0 items flipped. The prereg predicted that even one false error would support the "bad records" idea; none were found — but only 120 of the 1560 selector decisions could even be looked at, so this zero is "none found so far", not "none exist".

**Checks.** The known-answer test passed (28/28): planting a wrong candidate index, swapping two answer keys, a formatting change, a removed pick, and a consistent relabel each produced exactly the expected decoded command, flagged link, and verdict, per item, under three fixed seeds.

**Caveats.** This is the key correction from the first version, which over-stated the zero as decisive. E-0018 saved only the final chosen-command text for the 30 board-panel cells — no raw ranking, no candidate index, no per-item verdict — and saved nothing at all for the 360 held-out cells. So (a) for the 120 panel decisions we can confirm the key is right and reproduce the totals, but we cannot independently confirm each saved pick truly was the selector's original choice; and (b) all 1440 held-out decisions are unresolved, so corrected held-out accuracy and whether any selector crosses the 95% deployment bar are undetermined. Verifying the held-out keys does not bound errors from mis-decoded or misfiled picks. The one bookkeeping quirk (these tasks are numbered one lower than the LIBERO-Plus catalog) is now established and does not affect any score.
~~~