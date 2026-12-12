# E-0035 smoke (prereg revision 1), 2026-12-13
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0035): see the line at the end of this file (computed at write time).

## Sanity test
- Teacher serving: serve_pi05_mt.py (one model thread, one connection thread per client; the original serve_pi05.py serves one client at a time and a threaded version with a lock crashed in torch cudagraphs: `already recording to mempool_id`, smoke run E-0035-smoke2). Expected: 8 concurrent clients on 4 teachers all finish; actual: 8/8 collection jobs exit 0 with npz (run E-0035-smoke7).
- Student rollouts, not teacher rollouts: expected `tk` all False and `rows == env steps`; actual tk any False in all 8 npz. (smoke1-5 had used `--takeover 0,0`, which makes the teacher drive: removed.)
- One label per decision point: expected labelled states = student decisions (`ninf`); actual: F2 t0 40/40, t1 18/18, t2 150/150, t3 150/150; F3 t0 10/10, t1 14/14, t2 150/150, t3 21/21 (tolerance 0). Labels finite in all npz.
- Training: 30 iterations from t2_ours_para_t.pt on old mix + smoke set: rc 0, `E35 labelled rows in group 553 of 4405`, group_w 0.5 on 8 files, 182870 DAgger frames, checkpoint saved. Sampling of unlabelled rows: weight 0 (train_t2_e35.py:277).
- Eval of the smoke checkpoint and of base through the same jobs: F3 init0 0, F2 init0 5, static init0 0, 2 episodes, task 0: all rc 0, json written.

## Production scorer
`python code/analyze2.py rawbase rawN results/smoke --smoke` writes per_unit.jsonl (metric success_60s / success_static_220; by = family, setting, arm, task, init, phase), verdict_record.json, descriptive.json, metrics.json: decision KILL on the 2 smoke cells (F3 N - base -0.5), as the formula gives (base 1/2, N 0/2; not a result).
`python scripts/score.py experiments/E-0035 --results results/smoke`: verdict `none`, problems: "no ```predictions block with rows in prereg.md" and "prereg.lock missing or not the sha256 of prereg.md" (prereg.md revision 1 has no predictions block and the lock file is now prereg.r1.lock only: PI side; the registered rule is applied by analyze2.py). Output: results/smoke/score.out.

## Known-answer contrast and decision cases (results/smoke/known_answer/, run through the same analyze2.py)
Construction: base = E-0034 OURS rows on F3 (each task's 10 episodes doubled to 20, init0 0), N = E-0034 PI0 rows doubled the same way; E-0034 gives F3 OURS 50% vs PI0 68%, so N - base = +18 pp predicted. Static: both arms identical (OURS rows, t_ok capped at 200).
| case | expected | actual |
|---|---|---|
| WIN (N = PI0 rows) | F3 +0.18; lower bound > 0; regression 0 -> WIN | +0.180 [+0.050, +0.280]; static +0.000 -> WIN |
| null (N = base rows) | point 0, hi < +0.10 -> KILL | +0.000 [+0.000, +0.000] -> KILL |
| static regression failing (N = PI0 rows; the first 3 of 10 static episodes per task forced to failure, 30 episodes) | static = minus the successes among those 30 episodes (13 in the OURS static rows -> -0.13), lo <= -0.10 and point < 0 -> KILL even though F3 is +0.18 | static -0.130 [-0.190, -0.080] -> KILL |
| partial arm (N without F3 tasks 0-4) | missing cells scored as failure, listed | 100 missing F3 cells for N, point -0.210 [-0.430, +0.020] -> KILL (hi < +0.10) |
INCONCLUSIVE case not constructed from data (rule branch: not WIN, not KILL).
202b046910dc84a96a81005a329b16ed90c2e7f0e7d5d021fe3b2da554d852a6  -
