# E-0023 — Execution report: reconstruct historical E-0018 selector scores (corrected after audit round 1)

## Summary
E-0023 is a 0-GPU forensic re-scoring that asks whether record mismatches made any original E-0018
command-selection choice score wrong when it was actually right (claim **C-0036**). The honest result
is: the **scoring key and paraphrase are independently verified correct for all 390 variants** by
stable identifier, and the 120 archived board-panel choice strings reproduce E-0018's panel totals
(24/22/22/14). But a **verified false error requires two independent pieces of evidence** — the
documented historical record *and* an independently decoded original choice — and E-0018 archived the
latter for **no decision**. So all 120 panel decisions are **verified-unresolved** and all 1,440
held-out decisions are unarchived: **0 of 1,560 original choices can be independently verified**, and
`verified_false_error_count = 0` holds **by construction, not by demonstration**. Per the prereg's
decision rule, an incomplete reconstruction with zero verified false errors **keeps C-0036
hypothesized**: error inflation is neither demonstrated nor excluded.

This version fixes the three round-1 audit blocking issues: (1) the grader now computes the historical
and corrected grades from *different* records and counts a verified discrepancy only when both are
present; (2) the input pin is replaced by a full content **manifest** (every file hashed, incl. the 4
selector prediction files and the benchmark task definitions) linked to E-0018's own job logs, with
historical claims qualified where that link is incomplete; (3) the figures are relabelled as
saved-string-under-two-keys and no longer infer "zero false errors" from "zero saved-string flips".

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
gte-Qwen2-7B 0.378 / 14; these numbers are printed in the E-0018 job logs, pinned in the manifest).

**Key provenance fact (drives everything below):** in `p_canon.py` the held-out predictions (`ph`,
line 44) are computed but **never written**; only the 30 panel predictions (`pp`) are dumped, as the
chosen catalog-command **string**, to `experiments/E-0018/panel_<selector>.json` (line 50). No raw
ranking, candidate index, chooser logit, or per-item verdict is saved anywhere, for any cell.

## What this experiment did, and how it differs from E-0018 (0 GPU-hours)
It takes the archived E-0018 outputs as fixed and checks whether the records they were scored against
were correct. Changes from the round-0 version are organised by the round-1 audit blocking issue:

1. **Grader needs evidence for both grades (audit blocking 1).** `recon_lib.score_item` /
   `reconstruct_item` now compute two grades from two different records: the **historical grade** from
   the documented historical record (the archived output decoded, vs the key E-0018 used,
   `historical_correct = decoded_stored == scoring_key`) and the **corrected grade** from an
   *independently decoded original choice* (vs the independently rebuilt source,
   `corrected_correct = original_choice == true_source`). A verified verdict
   (`false_error` / `false_credit` / `agree_*`) is produced **only when both are present**; a missing
   independent original choice yields **`unresolved`**. The separate, key-level **saved-string-flip**
   count (same saved string graded under the two keys) is retained but is explicitly *not* a
   false-error count — by construction it cannot see a decode/saving defect. `sanity.py` fixture 2
   (a correct original choice `cmd0` with a corrupt stored index `3`) now yields **one verified false
   error with complete evidence**, and **zero verified cases when the independent choice is withheld**.
2. **Full input manifest + qualified historical claims (audit blocking 2).** `benchmark_pin` is
   replaced by `input_manifest`, which hashes **every** input: the 3 JSONs, the task-definition bddl
   files (per-file + a combined digest, not just a count), the g339 rollout dumps, and — previously
   omitted — the **4 selector prediction files** E-0018 scored. It also pins the **original evaluator**
   (`p_canon.py`) and the **E-0018 job logs**, which print the panel counts this reconstruction
   reproduces, and lists the inputs that were **never archived** (held-out predictions; all raw
   rankings / chooser responses / item verdicts). The full manifest is written to
   `results/input_manifest.json`; the report states that agreement is reproduced from the current
   `panel_*.json` snapshot and linked to E-0018's logs, but **byte-identity with the historical inputs
   is not separately verifiable** (no per-item hashes were recorded then).
3. **Figures corrected (audit blocking 3).** Fig 1 is relabelled "the SAME 120 saved choice strings
   graded under two keys"; its bars and flip counts are derived from the paired per-item rows, the
   historical series is no longer mislabelled, and the title/legend no longer hard-code a zero. Its
   caption states that **0 saved-string flips does NOT imply 0 verified false errors** (a corrupt
   candidate index flips a verdict without changing the saved string — fixture 2) and that all 1,560
   original choices, including the 120 with saved strings, are independently **unverified**. Both PNGs
   are regenerated through the job runner and committed as inspectable renders.

Carried over from round 0: independent source tracing by **stable identifier** (variant id →
`task_classification.json` id (= id + 1) → task name → `<base>_language_<n>.bddl` → `(:language …)`),
using neither the variant file's `base` nor its `text`; `key_correct` counted explicitly from labels.

## Exact commands (run from repo root, via the job runner, 0 GPU)
```
JC="/SSD/dl_imp_vla/env/bin/python -m rloop --root /NAS/SJ/POSTECH/dl_imp/project job --exp E-0023"
$JC --gpus 0 --name sanity      -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/sanity.py
$JC --gpus 0 --name reconstruct -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/reconstruct.py
$JC --gpus 0 --name figures     -- /SSD/dl_imp_vla/env/bin/python experiments/E-0023/code/fig.py
```

## Environment
Python `/SSD/dl_imp_vla/env/bin/python`; matplotlib (Agg). All inputs are read read-only and content-
pinned in `results/input_manifest.json` (summary mirrored in `results/reconstruction.json →
input_manifest_summary`): `rt_gate/spatial_language_variants.json`,
`baselines/data/spatial_instructions.json`, `task_classification.json`, the
`libero_spatial/*_language_*.bddl` task definitions (500 files, per-file + combined sha256),
`experiments/E-0018/panel_*.json` (the 4 scored selector files), and the
`/SSD/dl_imp_vla/rt/g339/pibcallSp_Langu_*.json` board-rollout dumps (30 files, used for the `desc`
cross-check). Contemporaneous E-0018 run evidence is also pinned: the original evaluator
`rt_gate/analysis/p_canon.py` and the three `experiments/E-0018/results/jobs/*_p_canon.log` logs.
**Not archived** (so the original-choice link is unverifiable): the 1,440 held-out per-item
predictions, and every raw ranking / chooser response / item verdict. No GPU; measured compute 0.0
GPU-h (`results/jobs.jsonl`).

## Known-answer / sanity test (passed, 33/33 checks, 0 failures)
`sanity.py` asserts, per identifier, through the decode + grade path:
- **control** round-trips (A agree_correct, B agree_wrong, C agree_correct) and is invariant under row
  shuffles with ids intact (seeds 0/1/2);
- a **planted wrong candidate index** decodes to the corrupt table entry, is localized at the
  **decode** link, and — **with** the independent original choice — is **one verified false error**
  (historical wrong, corrected right); **withheld**, it is **unresolved** (0 verified) (seeds 0/1/2);
- a **consistent relabel** of the candidate table and the frozen index preserves the decoded command
  and verdict with no broken link (seeds 0/1/2);
- **swapping two scoring keys** yields exactly one false_error (localized at the **source** link) and
  one false_credit with unchanged aggregate historical accuracy **when the independent choice is
  present**, and **unresolved** for both ids when it is withheld;
- a **removed output** yields `unresolved` for that row only;
- a **whitespace/case** change makes the historical grade wrong at the **score** link under the exact
  rule and round-trips under normalization.

## Results (factual)

**Scoring-key / identity verification by stable id (all 390 variants).** identity_confirmed = 390,
key_mismatch = 0, text_mismatch = 0, both_mismatch = 0, unresolved_identity = 0. Variant ids are
unique (390). Panel `text` equals the g339 board rollout instruction (`desc`) 30/30. The variant →
classification numbering offset is **established**: base-from-name matches the stored base at id+1 for
390/390 and at id for 380/390, so +1 is the correct offset (score-preserving; E-0018 never indexes
`task_classification.json`).

**Panel stratum (120 decisions; every verified verdict = unresolved).** E-0018 archived no independent
original choice for any cell, so no verified false error can be confirmed or excluded on the panel.

| Selector | Historical grade (vs E-0018 key, /30) | Saved-string grade (vs true source, /30) | Saved-string flips | Verified false errors | Verified unresolved |
|---|---|---|---|---|---|
| bge-base | 24 | 24 | 0 | 0 | 30 |
| Qwen2.5-7B-Instruct (chooser) | 22 | 22 | 0 | 0 | 30 |
| all-MiniLM-L6-v2 | 22 | 22 | 0 | 0 | 30 |
| gte-Qwen2-7B-instruct | 14 | 14 | 0 | 0 | 30 |

Each selector covers exactly the 30 panel ids; all archived choices are valid catalog commands. The
historical and saved-string-vs-true-source columns coincide because every key is verified correct, so
there is no **key-induced** regrade — but this says nothing about a **decode/saving** defect, which
would change the original choice without changing the saved string and which E-0018 archived no way to
detect. Primary metric **`verified_false_error_count` (group `reconstruction`) = 0**, 0 by
construction. Secondary: `verified_false_credit_count` = 0, panel `saved_string_flip_count` = 0 (the
retained separate key-level count), panel `verified_unresolved` = 120/120.

**Held-out stratum (1440 decisions = 360 × 4).** No per-item selector outputs were archived, so **all
1440 held-out decisions are unresolved**. The 360 held-out keys are identity-confirmed, which bounds
key-induced errors only. Corrected held-out accuracy, its change in percentage points, and any change
to the 0.95 eligibility decision are **undetermined**.

**Coverage.** Of 1560 total decisions: 120 have a saved choice string, **0 original choices are
independently verified**, 1440 are unresolved. Completeness: **incomplete**.

## Decision-rule outcome
Prereg row "Incomplete reconstruction with zero verified false errors, or a failed sanity check" →
**keep C-0036 hypothesized**; report the missing artifacts and affected counts (done above). This goes
to S8 to record the limits; S1 (diagnosis) is the return path only if a specific recoverable artifact
(e.g. a re-dumped held-out prediction set, or a raw ranking, from a re-run of E-0018) could make the
test decisive.

## Deviations from the prereg
None in design. The prereg's "independent output provenance" requirement for the panel cannot be met
from E-0018's archives (only the choice string was saved); this is reported as unresolved, exactly as
the prereg's "mark missing output … as unresolved" instruction and its "incomplete reconstruction" row
require. The round-1 reporting/grader defects the audit flagged are corrected.

## Changed files
All inside `experiments/E-0023/` (`code/recon_lib.py`, `code/reconstruct.py`, `code/sanity.py`,
`code/fig.py`, `results/*`, `exec_report.md`, `poc.md`). No project code outside the experiment was
modified; `rt_gate/analysis/p_canon.py` and the E-0018 artifacts were read only (and hashed).

## Raw outputs
`results/metrics.json` (engine chart), `results/reconstruction.json` (full report incl.
`input_manifest_summary`, `identity`, `key_verification`, `id_offset`, `by_selector`, `heldout`,
`coverage`), `results/input_manifest.json` (every input hashed + E-0018 run evidence + not-archived
list), `results/key_verification.json` (per-variant key+text links by stable id),
`results/panel_per_item.json` (120 panel decisions with historical/saved-string/verified fields),
`results/summary.txt`, `results/figures/{panel_recon,coverage}.png`, `results/figures.yaml`,
`results/jobs.jsonl` (measured compute: three 0-GPU jobs).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0023/results
sanity_test_passed: true
deviations: []
changed_files_outside_experiment: []
summary: "Corrected after audit 1: grader now requires BOTH a documented historical record and an independently decoded original choice to count a verified false error, keeping the key-level saved-string-flip count separate; scoring key + paraphrase verified for all 390 variants by stable id (0 mismatches); 120 panel saved strings reproduce 24/22/22/14 but have no independent original choice, so all 120 are verified-unresolved and 1440 held-out are unarchived; 0 of 1560 original choices independently verified -> verified_false_error_count=0 by construction; full input manifest (incl. 4 selector files) pinned and linked to E-0018 job logs; figures relabelled saved-string-under-two-keys and regenerated; incomplete reconstruction keeps C-0036 hypothesized."
```

~~~brief
**What changed.** We now know the answer key E-0018 scored against was correct, but we **cannot** say
whether bad records inflated its selector errors, because E-0018 never saved the evidence that would
let us check. For all 390 LIBERO-Plus Spatial paraphrases, the command E-0018 compared each selector's
pick against exactly matches the benchmark's own canonical command, checked by tracing each item's
stable id to its exact task definition and reading the command straight from the benchmark files (0
mismatches). Re-grading the 30 saved board-panel picks per selector reproduces E-0018's scores exactly.
But confirming a "false error" (a correct pick scored wrong) needs a second, independent record of what
each selector actually chose, and E-0018 saved none — so the original hypothesis (C-0036, "bad records
inflated the errors") stays open: neither shown nor ruled out.

**What was run.** E-0023 re-checked E-0018's command-selection scoring without re-running any model (0
GPU). It rebuilt the correct answer for every paraphrase from the benchmark task files, compared it to
the answer key E-0018 used, and re-graded the four selectors' saved board-panel picks. To count a
false error it now requires two separate records — how E-0018 scored the item, and an independent
record of the selector's original choice — and marks the item "unresolved" when the second is missing.

**Result.** Answer key correct for 390/390 variants (0 mismatches). Board-panel accuracy reproduces
exactly: bge-base 24/30, Qwen2.5-7B-Instruct 22/30, all-MiniLM-L6-v2 22/30, gte-Qwen2-7B 14/30. Zero
verified false errors — but this zero is "cannot be checked", not "checked and none found": 0 of all
1,560 selector decisions have the independent original-choice record needed, so every one is
unresolved. The prereg predicted that even one verified false error would support the "bad records"
idea; none could be verified either way.

**Checks.** The known-answer test passed (33/33). The decisive new check: a planted correct pick stored
under a corrupted index is counted as exactly one verified false error **when** its independent
original choice is supplied, and as "unresolved" (zero) **when** that choice is withheld — so the
grader no longer credits a false error without the evidence for it.

**Caveats.** This is the key correction from the previous version, which counted and figured the zero
as if it were a demonstrated result. E-0018 saved only the final chosen-command text for the 30 panel
cells — no raw ranking, candidate index, or per-item verdict — and saved nothing for the 360 held-out
cells. So corrected held-out accuracy and whether any selector crosses the 95% deployment bar are
undetermined, and even on the panel a pick that was mis-decoded or misfiled could not be detected. We
can confirm the scoring key is right and reproduce the totals from the current saved files, and we link
those files to E-0018's own run logs, but we cannot prove they are byte-identical to what E-0018 scored
at the time. The one bookkeeping quirk (these tasks are numbered one lower than the LIBERO-Plus
catalog) is established and does not affect any score.
~~~
