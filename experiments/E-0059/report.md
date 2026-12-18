status: probing

# Report E-0059 — overall LIBERO-Plus Spatial success (D1)
<!-- the PI reads only this page -->
Plan 1219-0509-D1. S1 = probe p1 (inventory, paired outcomes, precision, runtime); no prereg yet.

## Calls
- 2026-12-19 · exec p1 (probe, 0 GPU-h): inventory, paired outcomes, precision simulation, cost; result `results/probes/p1.md` (status: probed; branch: replan). Files written: `experiments/E-0059/code/*.py`, `results/probes/*`, `jobs.jsonl`. No file outside experiments/E-0059 changed.
- 2026-12-19 · exec p3 (probe, 2 lane-GPU-h on gs09 4-7, GPU work < 0.1 GPU-h): recovered checkpoint verified (md5, text 2.2e-5, pairs 0.0, weights), 20-cell replay at recorded delays (rival 17/20, ours 16/20), identities from gs11 files, drift-corrected panel rebuilt (cells_d1.json sha256 ef4c52a9…), one action count, text tables, board hours 6.4 / 12.7 / 19.0 h for 70 / 140 / 210 pairs; result `results/probes/p3.md` (status: probed; branch: artifact verified -> S2). Files written: `experiments/E-0059/code/p3_*, rt_eval_replay.py`, `results/probes/p3*`, `results/cells_d1.json` (rebuilt), `jobs.jsonl`; gs09 `turbo_ft/turbo_bcall.pth` copied. No file outside experiments/E-0059 changed.
