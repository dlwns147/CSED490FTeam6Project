status: done        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0045
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/{rt_eval_p1.py,patch_p1.py,analyze_p1.py,gen_p1.py,pool_p1.sh,rt_run_p1.sh}
- [ ] sanity test (result)
- [x] smoke (probe: rule 7 n/a) through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-13 · probe p1: instrumented copy of rt_eval_exp.py, 3-cell smoke, 105-cell run on gs09 GPUs 0-3 (1454 s), analysis; result in results/probes/p1.md (status: probed). Files: experiments/E-0045/{code/*,results/{probes/p1.md,p1_*.json*,base_ok.json,raw/,smoke_raw/},jobs.jsonl,report.md}. Outside E-0045: none. Code hash (code/): 30c8f4fb3d86139d3cd6d7a6b48d67ee0740115297ed60dafa4724d9fea0144d
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
Probe call: see results/probes/p1.md (per-task table, phases, identity, timing). 61/61 native successes exposed in 10/10 task clusters; raw per-cell outputs in results/raw/, per-cell summary results/p1_cells.jsonl.
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0045 (code copy, eval logs, smoke_eval; results pulled). Left: results/raw (6.5 MB), results/smoke_raw (cited smoke outputs).
<!-- deleted (paths, size); left on purpose (path, why) -->
