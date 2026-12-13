status: probed         # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0046 — call p2 (probe)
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
- 2026-12-13 · probe p2 (paired closed-loop precision and parity on 30 development cells; no evaluation cell run) · created in experiments/E-0046/: code/{dev_cells.py,dev_cells.json,patch_p2.py,rt_eval_p1.py (copy of E-0045),rt_eval_p2.py,rt_run_p2.sh,pool_p2.sh,gen_p2.py,score.py,fixtures_p2.py,analyze_p2.py,fingerprint_p2.sh}, results/probes/{p2.md,p2_pairs.jsonl,p2_analysis.json,p2_analysis.out,p2_fixtures.json,p2_fingerprints.txt,p2_raw.tar.gz}, jobs.jsonl, report.md. No file outside experiments/E-0046 changed. Code hash (find code -type f | sort | xargs sha256sum | sha256sum, run in experiments/E-0046) f2d3a67933443449... (first 16 hex).

## Breakdown and outputs
Probe call: see results/probes/p2.md (status: probed). Headline facts: parity holds (ident bit-exact 10/10, replay 10/10, 2544/2544 distinct keys, first executed difference only in the gripper command in 29/30 pairs, 1 pair has no differing command); development completion joint 22/30, product 22/30, discordant 2 + 2 (all Background Textures cells); projected precision distance 22.4 pp (WIN side) / 22.3 pp (KILL side) against the 15 pp criterion: NOT met; projected scored run 2.3-3.2 GPU-h. The PI decides.
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
- None for a probe. Facts the PI may want: the runtime is torch 2.7.1+cu126 (site note says 2.5.1+cu121); all 30 development cells are Background Textures; ctrl is logged after env.step, so the arm actuator ctrl differs in the same tick as the first gripper ctrl difference (state and arm command before the step are equal); cell 145's first state difference is 2 ticks after its first ctrl difference.
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
- Deleted: gs09 /SSD/dl_imp_vla/work/E-0046 (14 MB, after pulling cited results; smoke jobs, 80-episode run, solo run), scratchpad smoke copies, results/probes/raw (packed into p2_raw.tar.gz, 9 MB), code/__pycache__.
- Left on purpose: code/, results/probes/*, jobs.jsonl (audit). The p2 development namespace `dev46` keys are not reused by the scored run.
<!-- deleted (paths, size); left on purpose (path, why) -->
