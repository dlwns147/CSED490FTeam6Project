All three audit blocking issues are fixed, all jobs reran cleanly through the job command (0 GPU-h, measured), sanity passed 33/33, and both figures are regenerated and visually verified.

## What I did

I re-ran E-0023 as the executor, fixing every blocking issue from `audit_feedback.md` (round 1). The prereg/lock were untouched; all changes are inside `experiments/E-0023/`.

**Blocking 1 — grader counted a false error without independent evidence.** The old `reconstruct_item` graded the *same* decoded string against both keys, so the verdict needed no independent original choice. Now `score_item`/`reconstruct_item` compute the **historical grade** from the documented historical record (`decoded_stored == scoring_key`) and the **corrected grade** from a *separate* independently-decoded original choice (`original_choice == true_source`), and a verified `false_error`/`false_credit` is counted **only when both are present** — otherwise `unresolved`. The key-level **saved-string-flip** count is retained but kept explicitly separate. `sanity.py` fixture 2 (correct pick `cmd0` under a corrupt stored index `3`) now yields **one verified false error with evidence, and zero (unresolved) when the independent choice is withheld**; fixture 4 likewise no longer scores a false error without that evidence. Sanity: **33/33**.

**Blocking 2 — manifest/provenance.** `benchmark_pin` (3 JSONs hashed; task defs/rollouts only *counted*; the 4 selector files omitted) is replaced by `input_manifest`, which content-hashes **every** input incl. the 4 `panel_*.json` files E-0018 scored, and the bddl/g339 files per-file. It also pins the **original evaluator `p_canon.py` and the three E-0018 job logs** (which print the 24/22/22/14 counts), lists what was **never archived**, and qualifies the historical claims (snapshot reproduces the totals and links to the logs, but byte-identity is not separately verifiable). Full manifest → `results/input_manifest.json`.

**Blocking 3 — figures.** Fig 1 is relabelled "same 120 saved choice strings graded under two keys", labels derived from paired rows, no hard-coded zero; its caption states 0 saved-string flips does **not** imply 0 verified false errors (the fixture-2 decode defect) and that all 1,560 original choices are independently unverified. Fig 2(b) now shows "indep. verified original choices: 0". Both PNGs regenerated (≤ 300 KB) and inspected.

The scientific result is unchanged but now honest: key correct for 390/390, panel reproduces 24/22/22/14, but `verified_false_error_count = 0` **by construction** (no independent original choice exists for any of the 1,560 decisions) → C-0036 stays hypothesized.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0023/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Fixed 3 round-1 audit blockers: grader now requires BOTH a documented historical record and an independently decoded original choice to count a verified false error (saved-string-flip count kept separate); input manifest hashes every input incl. the 4 selector files and links to E-0018 job logs with historical claims qualified; figures relabelled saved-string-under-two-keys. Scoring key verified for all 390 variants (0 mismatches); 120 panel saved strings reproduce 24/22/22/14 but have no independent original choice, so all 120 verified-unresolved and 1440 held-out unarchived; 0 of 1560 original choices independently verified -> verified_false_error_count=0 by construction; incomplete reconstruction keeps C-0036 hypothesized."
```

~~~brief
**What changed.** We now know the answer key E-0018 scored against was correct, but we **cannot** say whether bad records inflated its selector errors, because E-0018 never saved the evidence needed to check. For all 390 LIBERO-Plus Spatial paraphrases, the command each selector's pick was compared against exactly matches the benchmark's own canonical command, checked by tracing each item's stable id to its exact task definition (0 mismatches). Re-grading the 30 saved board-panel picks per selector reproduces E-0018's scores exactly. But confirming a "false error" (a correct pick scored wrong) needs a second, independent record of what each selector actually chose, and E-0018 saved none — so the hypothesis C-0036 ("bad records inflated the errors") stays open: neither shown nor ruled out.

**What was run.** E-0023 re-checked E-0018's command-selection scoring with no model re-run (0 GPU). It rebuilt the correct answer for every paraphrase from the benchmark task files, compared it to E-0018's answer key, and re-graded the four selectors' saved board-panel picks. To count a false error it now requires two separate records — how E-0018 scored the item, and an independent record of the selector's original choice — and marks the item "unresolved" when the second is missing.

**Result.** Answer key correct for 390/390 variants. Board-panel accuracy reproduces exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30. Zero verified false errors — but this zero is "cannot be checked", not "checked and none found": 0 of all 1,560 selector decisions have the independent original-choice record needed, so every one is unresolved. The prereg predicted even one verified false error would support the idea; none could be verified either way.

**Checks.** The known-answer test passed (33/33). The decisive new check: a correct pick stored under a corrupted index is counted as exactly one verified false error **when** its independent original choice is supplied, and "unresolved" (zero) **when** that choice is withheld — the grader no longer credits a false error without the evidence for it.

**Caveats.** This corrects the earlier version, which figured and counted the zero as a demonstrated result. E-0018 saved only the final chosen-command text for the 30 panel cells — no raw ranking, candidate index, or per-item verdict — and nothing for the 360 held-out cells. So corrected held-out accuracy and whether any selector crosses the 95% deployment bar are undetermined, and even on the panel a mis-decoded or misfiled pick could not be detected. We reproduce the totals from the current saved files and link them to E-0018's own run logs, but cannot prove byte-identity with what E-0018 scored at the time. The one bookkeeping quirk (these tasks numbered one lower than the LIBERO-Plus catalog) is established and affects no score.
~~~