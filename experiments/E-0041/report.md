status: running        # full run E-0041-full launched on gs09, finalize.sh pending

# Report E-0041
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written: code/make_e41.py (builds rt_eval_e41.py from E-0040 rt_eval_e40.py), rt_eval_e41.py, score41.py, gen_jobs41.py, jobs_smoke.txt, jobs_full.txt, pool.sh, run_job.sh, servers.sh, launch.sh, finalize.sh, build_outputs.py, ref_run.sh
- [x] sanity test: 7/7 fixtures pass (results/fixtures.txt); E-0040 dev re-score b - c = 0/40 (results/e40_rescore/)
- [x] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs; problems []; results/smoke/smoke.md, manifest.md; code hash bc4f85946bba66f39ecd22c611371749ec1a1f055be47d0e22b5fa71eb42936f)
- [x] full run launched: E-0041-full (pid 688467 on gs09 in dlimp, 20 jobs, 4 lanes on GPUs 4-7, started 2026-12-13 ~09:50 host time epoch 1797122987); pi0.5 servers E-0041-servers (pids in gs09 /SSD/dl_imp_vla/work/E-0041/out/servers.pids)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-13 · call 1: copied E-0040 code, wrote make_e41.py (episode index = init state so seeds are E-0035's 8000+100*task; branch-state check at the first request after restore for b and c; per-request delay log; snapshot info), score41.py (analyzer of record), job lists, launch/finalize scripts; ran fixtures, E-0040 re-score, smoke (12 cells) and the N reference run, launched the 200-cell run detached. Changed files: only under experiments/E-0041/ (code/, results/, jobs.jsonl, report.md). Nothing outside it changed; no kit, project code or shared helper edited.
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs
Not yet: the full run is in progress (smoke numbers only, see results/smoke/smoke.md: 12 smoke cells, 4 eligible, b - c = -1/12; these are not a result).
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
- Status for the PI: the full run outlives this call. When gs09 lanes finish (expected ~35-45 min after start; `ls /SSD/dl_imp_vla/work/E-0041/out/full.done` inside dlimp; the pool also stops the pi0.5 servers), run from the project root: `bash experiments/E-0041/code/finalize.sh` (pulls raw JSONs to results/rawjson, writes results/per_unit.jsonl, metrics.json, verdict_record.json, secondary.json, outputs.jsonl, finalize.done and the E-0041-full end line), then `python scripts/score.py experiments/E-0041 --out experiments/E-0041/verdict.json`. The decision of record is results/verdict_record.json (score41.py).
- Not done in this call: report Breakdown by task, the teacher-only / N-only rescue list (results/secondary.json), gross teacher-only rescues; these come from finalize.sh outputs. Pool skips finished outputs, so a rerun of code/pool.sh jobs_full.txt (same files) resumes after a crash.
- gs09 cannot write this jobs.jsonl: the E-0041-servers end line and the smoke / smokeref end lines were added by hand; the E-0041-full end line is added by finalize.sh.
- Smoke covered the runner as it is launched (rt_eval_e41.py unchanged since). Arm b has no separate unmodified whole-episode pi0.5 reference run (see smoke.md).

## Cleanup
- Deleted: scratchpad copy of E-0040 raw (small), gs09 /SSD/dl_imp_vla/work/E-0041/ref (reference-run copy of rt_eval_e35.py and its output, copied into results/smoke/ref_t7.json).
- Left on purpose: gs09 /SSD/dl_imp_vla/work/E-0041/ (code, out/, smoke/: used by the running job; the PI removes with process/site_cleanup.sh after finalize), pi0.5 servers (stopped by the pool job itself at its end; if the job dies, stop pids in out/servers.pids).
<!-- deleted (paths, size); left on purpose (path, why) -->
