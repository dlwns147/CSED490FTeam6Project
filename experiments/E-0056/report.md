status: infeasible         # running | smoke_pending | ready | done | failed | infeasible | blocked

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


# Call p3 (probe, 2026-12-14)
Result: `results/probes/p3.md`. 116 dev cells (2 per occupied stratum, 58 strata), 232 episodes. Joint 68/116, product 63/116, joint-only 10, product-only 5. Projection max distance 14.13 pp (WIN side 13.72, KILL side 14.13) < 15 pp; coverage, parity and budget checks pass (about 5.3 GPU-h, estimated: unstamped pool). Rests on 15 discordant pairs (14 strata nonzero).
## Calls
- 2026-12-14 p3: ran roster and 232 rollouts on gs09 GPUs 0-5, analysis. Files: code/{select_p3.py,gen_p3.py,analyze_p3.py,p3_cells.json,dev_cells_p3.json}, results/probes/{p3.md,p3_pairs.jsonl,p3_analysis.json,p3_analysis.out,p3_raw.tar.gz}, jobs.jsonl. No file outside experiments/E-0046.
## Cleanup
Deleted gs09 /SSD/dl_imp_vla/work/E-0046 and scratchpad raw copies; kept p3_raw.tar.gz (28 MB) for audit.

# Call p4 (probe, 2026-12-14)
Result: `results/probes/p4.md`. CPU only. P3 projection reproduced exactly. Four scenarios, 20,000 replicates, seed 20261201. Max distance (pp): A fitted 13.49, A stress 17.55, B fitted 13.91, B stress 17.69. Check 1 (all < 15 pp): FAIL. P(U<0.15) at delta 0.0431 / 0.0535: 0.604/0.517, 0.393/0.321, 0.568/0.481, 0.389/0.322. Check 2 (>= 0.80 everywhere): FAIL. Numbers meet Actions row 1 (fails either authorization check). The PI decides. status: probed
## Calls
- 2026-12-14 p4: wrote and ran `code/p4.py`; wrote `results/probes/{p4.md,p4_analysis.json,p4_analysis.out}`. No file outside experiments/E-0046. 
## Cleanup
Deleted code/__pycache__. Nothing else created.

## PI close (2026-12-14 01:00)
Closed by the prereg's Actions row 1 (P4 fails both authorization checks: stress-scenario precision 17.6-17.7 pp > 15; P(U<0.15) at pilot-like effects 0.32-0.60 < 0.80). The 105 evaluation cells were never run. C-0059 stays unresolved on the registered panel. Development evidence (not audited): P3 116 disjoint pairs over 58 task-by-family strata, joint 68 vs product 63, +4.3 pp [-1.9,+10.8]; P2 30 pairs 22 vs 22. GPU-h spent about 6.2 (P2 0.95, P3 5.3).
