# E-0023 — Execution report: reconstruct historical E-0018 selector scores (corrected after audit round 0)

## Summary
E-0023 is a 0-GPU forensic re-scoring that asks whether record mismatches made any original E-0018
command-selection choice score wrong when it was actually right (claim **C-0036**). After the round-0
audit, the honest result is: the **scoring key and paraphrase are independently verified correct for
all 390 variants** by stable identifier, and re-scoring the 120 archived board-panel choice strings
reproduces E-0018's panel totals (24/22/22/14) with **0 items flipping verdict**. But the
reconstruction is **incomplete at the decision level**: E-0018 archived only the final choice string
for the 30 panel cells — no raw ranking, chooser response, candidate index, or item verdict — and
saved **nothing** for the 360 held-out cells. So of 1560 selector decisions, 120 have a saved string
(whose faithfulness to the original decoded choice is unverifiable), **0** are independently decoded,
and **1440 are unresolved**. Per the prereg's decision rule, an incomplete reconstruction with zero
verified false errors **keeps C-0036 hypothesized**: error inflation is neither demonstrated nor
excluded. This report corrects a round-0 version that over-stated the zero as decisive.

## Question (one sentence)
Did a traceable mismatch in the source command, the scored candidate mapping, or the saved prediction
cause any original E-0018 text-selector choice to be scored wrong as a failure (C-0036: record
mismatches inflate command-selection errors)?

## Background: what E-0018 was
E-0018 (`rt_gate/analysis/p_canon.py`) is an off-board, zero-rollout evaluation of four frozen text
"canonicalizers" that map a paraphrased LIBERO-Plus Spatial instruction to one of the 10 training
commands. Each of the 390 language variants in `rt_gate/spatial_language_variants.json` has a `text`
(the paraphrase the selector reads) and a `base` (the command E-0018 scores the choice against, by
exact string equality). The 360 variants not on the Q-Pi39 board panel are the held-out split; the 30
on the panel are reported separately. No selector reached the 0.95 eligibility bar (held-out / panel:
bge-base 0.789 / 24-of-30, Qwen2.5-7B-Instruct chooser 0.719 / 22, all-MiniLM-L6-v2 0.625 / 22,
gte-Qwen2-7B 0.378 / 14; from the E-0018 job logs).

**Key provenance fact (drives everything below):** in `p_canon.py` the held-out predictions (`ph`,
line 44) are computed but **never written**; only the 30 panel predictions (`pp`) are dumped, as the
chosen catalog-command **string**, to `experiments/E-0018/panel_<selector>.json` (line 50). No raw
ranking, candidate index, chooser logit, or per-item verdict is saved anywhere.

## What this experiment did, and how it differs from E-0018 (0 GPU-hours)
It takes the archived E-0018 outputs as fixed and checks whether the records they were scored against
were correct. Changes from the round-0 version, one per audit blocking issue:

1. **Independent source by STABLE IDENTIFIER (audit 3).** Instead of fuzzy normalized-text matching,
   each variant id is traced to its exact benchmark task: variant id → `task_classification.json`
   id (= id + 1) → task name (gives base task + `language_<n>` index) → the matching
   `<base>_language_<n>.bddl` file → its `(:language …)` paraphrase. The source command is read from
   the benchmark (task name / bddl filename), using neither the variant file's `base` nor its `text`.
   Two independent links are checked per id: the **key link** (benchmark canonical command == stored
   `base`) and the **text link** (bddl paraphrase == variant `text`). A jointly-misplaced text+key or
   a within-command id swap breaks the text link, because a different id yields a different
   `language_<n>` paraphrase. Identifiers are required unique; missing/ambiguous joins are recorded.
2. **Panel choice provenance marked unresolved (audit 1).** The panel loop no longer presents
   re-scored saved strings as independent verification. For each panel decision it records that no
   independent record of the original decoded choice exists (`expected_choice=None`), so the decode
   link is **unverified**; it still re-scores the saved string under the historical and corrected
   rules and counts verified false errors/credits found.
3. **No decision-level bound from key counts (audit 2).** The old
   `max_possible_false_errors_given_keys = (# mismatched keys)` bound is removed. Held-out is reported
   as **360 unresolved decisions per selector (1440 total)**; corrected held-out accuracy, its pp
   change, and the 95% eligibility decision are **undetermined**. Verifying the 360 held-out keys
   bounds key-induced errors only — not decode/saving/association errors, which are a different unit.
4. **Sanity rewritten to exercise the reconstruction path (audit 4).** `sanity.py` now runs
   `reconstruct_item()` (decode index→command, score, localize the broken link) on fixtures with a
   planted wrong candidate index, a consistent table+identifier permutation, a formatting change, and
   an untouched control. Every check asserts the decoded command, the first broken link, and the
   verdict **per identifier** (no sorted-multiset compare, no scorer bypass), under seeds 0/1/2.
5. **Figures corrected (audit 5).** Fig 1 is labelled saved-string re-scoring and establishes item
   flips (0/120) from paired per-item records, not from equal bars. Fig 2 separates the 390
   variant-level key checks from decision-level coverage (120 panel / 0 independently decoded / 1440
   held-out, in decision units). Both are rendered through the job runner (plotting job + log).

Non-blocking fixes: `key_correct` is counted explicitly from labels (never by subtraction), with
missing/conflicting joins reported separately; `poc.md` is updated to show the completed, incomplete
run.

## Exact commands (run from repo root, via the job runner, 0 GPU)
```
JC="/SSD/dl_imp_vla/env/bin/python -m rloop --root /NAS/SJ/POSTECH/dl_imp/project job --exp E-0023"
$JC --gpus 0 --name sanity      -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/sanity.py
$JC --gpus 0 --name reconstruct -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/reconstruct.py
$JC --gpus 0 --name figures     -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/fig.py
```

## Environment
Python `/SSD/dl_imp_vla/env/bin/python`. Inputs read read-only and pinned by SHA-256 in
`results/reconstruction.json → benchmark_pin`: `rt_gate/spatial_language_variants.json`,
`baselines/data/spatial_instructions.json`, `task_classification.json` and the
`libero_spatial/*_language_*.bddl` files under `/SSD/dl_imp_vla/bench/libero_plus/…`,
`experiments/E-0018/panel_*.json`, and `/SSD/dl_imp_vla/rt/g339/pibcallSp_Langu_*.json` (board rollout
dumps, used only for the `desc` cross-check). No GPU; measured compute 0.0 GPU-h (`results/jobs.jsonl`).

## Known-answer / sanity test (passed, 28/28 checks, 0 failures)
`sanity.py` asserts, per identifier, through the decode+score path:
- **control** round-trips (A agree_correct, B agree_wrong, C agree_correct) and is invariant under row
  shuffles with ids intact (seeds 0/1/2);
- a **planted wrong candidate index** decodes to the corrupt table entry, is localized at the
  **decode** link, and flips the verdict (seeds 0/1/2);
- a **consistent relabel** of the candidate table and the frozen index preserves the decoded command
  and verdict with no broken link (seeds 0/1/2);
- **swapping two scoring keys** yields exactly one false_error (localized at the **source** link) and
  one false_credit, with unchanged aggregate accuracy (asserted per identifier, not as a multiset);
- a **removed output** yields `unresolved` for that row only;
- a **whitespace/case** change is flagged at the **score** link under the exact rule and round-trips
  under normalization.

## Results (factual)

**Scoring-key / identity verification by stable id (all 390 variants).** identity_confirmed = 390,
key_mismatch = 0, text_mismatch = 0, both_mismatch = 0, unresolved_identity = 0. Variant ids are
unique (390). Panel `text` equals the g339 board rollout instruction (`desc`) 30/30. The variant →
classification numbering offset is **established**: base-from-name matches the stored base at id+1 for
390/390 and at id for 380/390, so +1 is the correct offset (score-preserving; E-0018 never indexes
`task_classification.json`).

**Panel stratum (120 decisions with a saved choice string; original-choice provenance unresolved).**

| Selector | Historical acc (/30) | Corrected acc (/30) | Verified false errors | False credits | Items flipped (paired) | Invalid choice |
|---|---|---|---|---|---|---|
| bge-base | 24 | 24 | 0 | 0 | 0 | 0 |
| Qwen2.5-7B-Instruct (chooser) | 22 | 22 | 0 | 0 | 0 | 0 |
| all-MiniLM-L6-v2 | 22 | 22 | 0 | 0 | 0 | 0 |
| gte-Qwen2-7B-instruct | 14 | 14 | 0 | 0 | 0 | 0 |

Each selector covers exactly the 30 panel ids; all archived choices are valid catalog commands.
Primary metric **`verified_false_error_count` (group `reconstruction`) = 0**, found under incomplete
coverage. The historical and corrected columns coincide because the key is verified correct for every
panel id, so no key-induced false error is possible there — but this is **not** an independent check
of each original decoded choice, which cannot be reconstructed from the archived string alone.

**Held-out stratum (1440 decisions = 360 × 4).** No per-item selector outputs were archived, so **all
1440 held-out decisions are unresolved**. The 360 held-out keys are identity-confirmed, which bounds
key-induced errors only. Corrected held-out accuracy, its change in percentage points, and any change
to the 0.95 eligibility decision are **undetermined**.

**Coverage.** Of 1560 total decisions: 120 have a saved choice string, 0 are independently decoded,
1440 are unresolved; 0/120 panel items flip verdict. Completeness: **incomplete**.

## Decision-rule outcome
Prereg row "Incomplete reconstruction with zero verified false errors, or a failed sanity check" →
**keep C-0036 hypothesized**; report the missing artifacts and affected counts (done above). This goes
to S8 to record the limits; S1 (diagnosis) is the return path only if a specific recoverable artifact
(e.g. a re-dumped held-out prediction set from a re-run of E-0018) could make the test decisive.

## Deviations from the prereg
None in design; the round-0 reporting deviations the audit flagged are corrected. The prereg's
stable-identifier source tracing, per-selector/per-stratum reporting, unresolved marking of missing
outputs, and the seed-0/1/2 wrong-index / consistent-relabel / formatting / control fixtures are now
all implemented. The prereg's "independent output provenance" requirement for the panel cannot be met
from E-0018's archives (only the choice string was saved); this is reported as unresolved, as the
prereg's "mark missing output … as unresolved" instruction requires.

## Raw outputs
`results/metrics.json` (engine chart), `results/reconstruction.json` (full report incl. `benchmark_pin`,
`identity`, `key_verification`, `id_offset`, `by_selector`, `heldout`, `coverage`),
`results/key_verification.json` (per-variant key+text links by stable id),
`results/panel_per_item.json` (120 panel decisions with historical/corrected verdicts),
`results/summary.txt`, `results/figures/{panel_recon,coverage}.png`, `results/figures.yaml`,
`results/jobs.jsonl` (measured compute: three 0-GPU jobs).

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
**What changed.** We now know the answer key E-0018 scored against was correct, but we cannot yet say
whether bad records inflated its selector errors. For all 390 LIBERO-Plus Spatial paraphrases, the
command E-0018 compared each selector's pick against exactly matches the benchmark's own canonical
command, checked by tracing each item's stable id to its exact task definition and reading the command
and paraphrase straight from the benchmark files (0 mismatches). Re-scoring the 30 saved board-panel
picks per selector reproduces E-0018's scores exactly with no item changing verdict. But the
reconstruction is incomplete, so the original hypothesis (C-0036, "bad records inflated the errors")
stays open — neither shown nor ruled out.

**What was run.** E-0023 re-checked E-0018's command-selection scoring without re-running any model
(0 GPU). It rebuilt the correct answer for every paraphrase from the benchmark task files, compared it
to the answer key E-0018 used, and re-graded the four selectors' saved board-panel picks under both
keys, counting any pick marked wrong that was actually right (a "false error").

**Result.** Answer key correct for 390/390 variants (0 mismatches). Board-panel accuracy reproduces
exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30, with 0
false errors and 0 items flipped. The prereg predicted that even one false error would support the
"bad records" idea; none were found — but only 120 of the 1560 selector decisions could even be looked
at, so this zero is "none found so far", not "none exist".

**Checks.** The known-answer test passed (28/28): planting a wrong candidate index, swapping two answer
keys, a formatting change, a removed pick, and a consistent relabel each produced exactly the expected
decoded command, flagged link, and verdict, per item, under three fixed seeds.

**Caveats.** This is the key correction from the first version, which over-stated the zero as decisive.
E-0018 saved only the final chosen-command text for the 30 board-panel cells — no raw ranking, no
candidate index, no per-item verdict — and saved nothing at all for the 360 held-out cells. So (a) for
the 120 panel decisions we can confirm the key is right and reproduce the totals, but we cannot
independently confirm each saved pick truly was the selector's original choice; and (b) all 1440
held-out decisions are unresolved, so corrected held-out accuracy and whether any selector crosses the
95% deployment bar are undetermined. Verifying the held-out keys does not bound errors from mis-decoded
or misfiled picks. The one bookkeeping quirk (these tasks are numbered one lower than the LIBERO-Plus
catalog) is now established and does not affect any score.
~~~
