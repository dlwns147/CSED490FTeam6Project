status: probed         # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0040 (probe p1)
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [ ] code written (files)
- [ ] sanity test (result)
- [ ] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-13 · probe p1 (sonnet): built code/make_e40.py -> rt_eval_e40.py (E-0035 evaluator + in-process snapshot/restore + pi0.5 takeover arm), ran 40 dev cells twice (arms a,b,c; then a,b,c,d) on gs09 GPUs 4-7, wrote results/probes/p1.md. Files: code/*, results/raw/*, results/probes/{p1.md,p1_numbers.txt,p1b_numbers.txt,p1c_numbers.txt}, jobs.jsonl, report.md. Nothing outside experiments/E-0040 changed.
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0040 (code, out, server logs), the 4 pi0.5 servers (stopped by pid list; GPUs 4-7 checked empty). Kept: results/raw (27 MB, raw per-cell json and logs the numbers come from).
<!-- deleted (paths, size); left on purpose (path, why) -->

## Probe result
See results/probes/p1.md: eligible 17/40 cells (12 N failures, 30%, upper 46.5%), replay diverges at the rate of an independent rerun (11/17 exact both ways), projected 200-cell half-width 2-5 pp, ~3 GPU-h; row 'all hold'. status: probed
