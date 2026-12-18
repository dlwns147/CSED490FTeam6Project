status: failed         # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report {id}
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
- 2026-12-19 · call p1 (probe): built the catalog, exclusion list and manifest builder; the manifest quota cannot be filled, so stopped before any episode (no GPU used). Files: code/{catalog,exclusions,std_ref,manifest}.py, code/{sync,g09}.sh, results/{catalog_raw,exclusions,manifest_report}.json, results/probes/p1.md.
- 2026-12-19 · call p2 (probe, status probed): froze both manifests (208+100 verdict, 140+40 development), built the native runner, ran 360 development episodes on gs09 GPUs 4-7 (28.7 min, 1.9 GPU-h), repeats, sheets, precision projection. Registered-bootstrap separations 15.2 pp (primary, needs <13) and 18.0 pp (nominal, needs <10): not met; registered run projected 3.1 GPU-h. Details: results/probes/p2.md. Files: code/{manifest,audit_manifest,scene57,policy57,phases,run_native,run_native_frames,nrun,dev_job,extra_job,sanity_native,check_dispatch,collect_dev,analyze_dev,compare_runs,make_sheets,p4_replay,p4_replay_cmp,rg}.*, results/{manifest,dev_manifest}.json etc., results/probes/p2.md, jobs.jsonl.

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Audit findings
<!-- - Audit N finding k: rerun | corrected estimate <old -> new> | scope narrowed <how> | caveat | rejected — why -->

## Problems / what a fix round needs
Manifest quota failure (see results/probes/p1.md): (1) Objects Layout variants have 1 init state each, so indices 6-19 do not exist (10 of 70 strata); (2) task 7 Background has 2 fresh variants and task 7 Light has 4 variants in total, short of 3 verdict + 2 development. Smallest fixes are listed in p1.md. Steps 2-5 (runner, 360 development episodes, precision projection, timing) were not started.

## Cleanup
Deleted temporary files in /tmp on the login node and on gs09 (small). Kept: code/, results/ files above, gs09 /SSD/dl_imp_vla/work/E-0057 (small, reused next call). No jobs or processes left running.
<!-- deleted (paths, size); left on purpose (path, why) -->
