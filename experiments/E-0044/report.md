status: probed (probe p1; see results/probes/p1.md)

# Report E-0044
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
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
<!-- deleted (paths, size); left on purpose (path, why) -->

- 2026-12-13 · probe call p1: wrote code/{make_e44.py,rt_eval_e44.py,run44.sh,gen_jobs44.py,native.sh,native.jobs,census44.py,summ44.py,fid44.sh,fid.cells,fid_cmp44.py}; ran the 105 C cells natively with logging (E-0044-p1-native, rc 0), 8-cell replay fidelity (E-0044-p1-fid, rc 0), smoke cell (E-0044-p1-smoke); results/probes/{p1.md,p1/*}; jobs.jsonl. Nothing outside experiments/E-0044 changed.

## Probe p1 result (see results/probes/p1.md)
f (strict, prereg) = 8 in 3 tasks, optimistic V-H = +6.67 pp [0.00, +16.28]; direct-only f = 11 in 4 tasks, [+1.71, +18.39]; replay bit-identical on 8/8; probe cost about 2.2 GPU-h (cap 2).

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0044 (code copy, out/, logs; raw per-tick logs pulled to results/probes/p1/ptrace_native_C.tar.gz), scratchpad copies. Left: nothing running.
