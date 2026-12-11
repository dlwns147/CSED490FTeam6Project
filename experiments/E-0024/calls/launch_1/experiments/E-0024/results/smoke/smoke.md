# E-0024 smoke (gs09, 2026-12-12) — code hash 40f3bcd7b44459bbab5e5bc8ce893e2c4d66cd8c003baff9e71ee50df71ccd65
Run ids E-0024-smoke (failed: gs09 lacked /SSD/dl_imp_vla/feat/x4dn3_pca.npz; copied from gs11, 17 KB) and E-0024-smoke2 (ok). Logs: smoke.log, smoke_attempt1.log.
## Sanity tests (expected / actual / tolerance)
- test_scorer.py (short-tracked vs truncated, mirror sign, base key, bootstrap): all 4 pass (test_scorer.out).
- No-op replay, same code and draw (pert t270 n0, gs09 vs gs09): expected max|diff| = 0 through the 8th executed action and whole trace, tol 0; actual 0.0 / 0.0 (smoke_check.out). PASS.
- Cross-site (gs09 vs gs11 earlier rollout, same cell/draw): first 8 actions max|diff| 1e-4, whole trace 0.03 (trace units), same outcome ok=True, length 81. Not bit-exact; recorded, not a registered test.
- **Normal tracking on a successful nominal trace: FAIL.** Nominal t270 n0 (ok): commanded 383 mm (0.05 m/unit convention), realized 82 mm in 8 steps, ratio 0.21 -> classify_motion = execution_limited (threshold 0.4). Same ~0.2 ratio in every successful trace checked (nom t270 n1, pert t270 n0, pert t291 n0). The 0.05 m/unit scale or the classifier thresholds are not calibrated against this controller; calibration tolerances are not frozen. Mechanism rows are not valid until calibrated. Placement metric is unaffected.
- ncon_max = 87 in every opening (sim.data.ncon counts all scene contacts), so it carries no contact signal; the posture signature uses joint margin only.
## Production-scorer units
finalize.py on 1 cell (t270, nom+pert, draw 0): per_unit.jsonl, outputs.jsonl, metrics.json written; both arms ok, difference 0. score.py (results/smoke): verdict none, problems [], checks [] (no win/kill rows in the prereg); see score.out.
## Known-answer contrast (code/test_finalize.py, test_finalize.out)
Synthetic 3 cells x 3 draws, nominal always ok, perturbed ok only in cell 1: registered difference expected +66.67 pp, actual +66.67 pp; rescue cells expected [2,3], actual [2,3].
## Decision cases through finalize.py
Missing perturbed draw: expected exit 1, no finalize.done, cell dropped; actual same. --partial-ok: exit 0, no finalize.done; actual same. (The prereg lists no round-1 counterexample cases.)
