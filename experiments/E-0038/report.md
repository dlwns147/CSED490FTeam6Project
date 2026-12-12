status: done        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0038 (probe p1)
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

## Probe p1 summary (full numbers: results/probes/p1.md)
status: probed. (a) float x4dn3 encoder (x4dn3_raw.onnx, the HEF build input) runs on the Pi in the loop via onnxruntime already in hailo-venv, 105 ms/frame vs 8.8 ms HEF; cosine to the build's float reference 1.0. HEF build: optimization_level 2, calibration 1,536 LIBERO frames (suite not stated). (b) 544 replay requests (2,176 images, 68-80 requests per family, init 40): feature cosine min 0.985 (median 0.998); first-chunk action error per family median 0.0155-0.0209 action std (mean-abs), max over requests 0.04-0.17; the registered bound's threshold delta 0.0033. (c) 10 paired episodes x 2 seeds at fixed d=2: HEF 3.4 s/episode vs float 9.3-9.9 s (5 clients, GPU render); Pi busy 1.0 vs 7.8-8.5 s per episode; the client seed changes the first chunk in 10/10 cells in both arms; reset seed was not varied.

## Calls
- 12-13 · exec_p1: probe p1. Changed only inside experiments/E-0038/ (code/, results/, jobs.jsonl, report.md). Nothing outside the experiment folder in the repo. Pi (D-019): added ~/llm_cost/e38/ (onnx, dump, replay files), ~/llm_cost/vla_rt/pi_policy_server38.py, ~/llm_cost/vla_rt/t2_ours_para_t_pi_full.pt; no install, no original file modified. gs09: work/E-0038/.

## Deviations from the prereg
- Dev cells for replay are the panel's tasks at init 40 (the board text table only holds the panel's instructions); the confirmation cells' inits were not given, so "disjoint from confirmation" is by init index only.
- Replay frames come from HEF-arm episodes on the GPU-render screening chain, not the CPU-render reference chain.
- The Hailo HEF build's calibration suite is not recorded in the build files.

## Cleanup
Deleted: Pi ~/llm_cost/e38/ (511 MB), Pi pi_policy_server38.py and t2_ours_para_t_pi_full.pt (copies I made), gs09 /SSD/dl_imp_vla/work/E-0038 (6 MB, after pulling), scratchpad copies. Moved replay_A.npy (82 MB) to /data-store1/leesangjun/dl_imp_vla/E-0038/. First failed capture (36 of 42 episodes died at instruction lookup) kept only in results/raw/gs09/out/dumpA_failed1. No process running (Pi servers checked).
