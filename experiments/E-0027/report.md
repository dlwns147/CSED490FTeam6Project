status: blocked        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0027
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/run_teacher.py, sync_gs09.sh, pull_gs09.sh, smoke_run.sh); launch.sh / finalize.* / manifest not written (blocked)
- [ ] sanity test (result)
- [ ] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Status: blocked before smoke
- **g360 is complete**: 210/210 rollouts + `g360.done` (2026-12-02 04:07 UTC) under /SSD/dl_imp_vla/rt/g360 on gs09; 1 draw per cell (seed 5000, init0 0, E5 d0 sync), not 3. Robot-init subset copied to results/ref/g360 (30/30 valid). Teacher fails 5/30 perturbed cells (412,431,432,551,562); 4 of the 10 g339 board failures (412,431,432,562) in that single draw. Perturbed arm therefore needs draws 1,2 (new); nominal arm 3 draws (new): 150 rollouts planned, code written for exactly these.
- **Failing step**: smoke on gs09 GPU 7 (cells 412, 270): `serve_pi05.py` dies at start, `ValueError ... tokenizer_processor ... Repo id must be in the form ...` (evidence: results/smoke/logs/serve_10737.log, results/smoke/smoke.log). Cause: the tokenizer dir `/SSD/huggingface/local/paligemma-tokenizer` (hard-coded in baselines/serve_pi05.py) does not exist on gs09; `/SSD/huggingface/local` is absent. pi0.5 weights themselves are staged (/SSD/huggingface/lerobot/pi05_libero_finetuned). The Hub copy google/paligemma-3b-pt-224 is gated (HTTP 401 from gs09, no token).
- **What unblocks**: copy `paligemma-tokenizer` (from gs11 /SSD/huggingface/local/ or wherever it was staged; same for the Slurm asset copy under /data-store1/leesangjun/dl_imp_vla/ssd/huggingface/local/) to gs09 /SSD/huggingface/local/paligemma-tokenizer. Then rerun: `bash experiments/E-0027/code/sync_gs09.sh; ssh gs02-gs09 'docker exec dlimp bash -lc "cd /NAS/SJ/POSTECH/dl_imp/project; bash experiments/E-0027/code/smoke_run.sh"'`.
- Slurm: /data-store1/leesangjun/dl_imp_vla/img/ is empty (image not built yet), so launch.sh for Slurm cannot be tested either.
- Also still to write after unblocking: finalize.py/sh (per_unit with majority-failure per cell, correlation from E-0024 BCall nominal+perturbed pairs, g338 cross-check), manifest.md, launch.sh (2 Slurm jobs, 1 GPU each, 15 cells each).

## Calls
- 2026-12-12 · exec_1: read prereg, checked g360, wrote the runner, smoke failed on the missing tokenizer, no GPU job completed, nothing launched · experiments/E-0027/{report.md, code/*, results/ref/, results/smoke/}; no files outside E-0027 changed
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
- Left on purpose: results/ref (g339/g360/g338 Robot-init reference JSONs, small), results/smoke logs (failure evidence). Smoke server process exited on its own; no processes left on gs09. Background find task stopped.
<!-- deleted (paths, size); left on purpose (path, why) -->
