# K1 design repair with data (read-only; no new runs)

## Verdict
**Yes, within 12 board-h.** Counting g339 as the first independent board draw, **one fresh board pass (k=1) plus ≥8 fresh sim draws per cell** gives a projected upper 95% endpoint of **0.013 (median)**, below 0.03 in **~95%** of simulated replications. **Two fresh passes (k=2, board draws total 3)** give **0.008–0.010**, below 0.03 in **~97–99.7%**. Board cost: **4.7 h/pass at g339 pace, 6.9 h/pass at g380 pace** (see 1c). So k=1 takes 4.7–6.9 h. k=2 takes 9.3 h at g339 pace and fits; it takes 13.8 h at g380 pace and does not fit. With one board draw only (nothing fresh) no unbiased estimate of S exists.
These numbers assume zero true shift and a variance model fitted on 60 Language/Robot cells (see caveats).

## 1. Audit of C-0028 (files: archived json/log of rt/g338 sim, rt/g339 board, rt/g380 board, copied read-only from gs09 to scratch; experiments/E-0029/results/ref_g339 identical set; rt_gate/rt_eval_exp.py lines 455-467, 1033; knowledge/claims.jsonl C-0028; docs/QUEUE.md 5434, 5691)
- 210 cells, 30 per family, 1 episode each (ep 0). The 28/210 disagreement reproduces: 13 board-only, 15 sim-only (board 81.9 vs sim 82.9 family-weighted). Disagreements by family: Backg 1, Camer 8, Langu 7, Light 1, Objec 3, Robot 5, Senso 3.
- **Seeds consumed per cell:** g338 (sim) and g339 (board) both use `--seed 5000`, `--eps 1`, `--init0 0`. So env.reset(seed=[5000+0]), init_state_id=0, and client torch/numpy seed 5000 are identical in sim and board (code lines 460-467). The board's flow-noise rng is `default_rng(0)` at Pi server start, not client-seeded (g380.sh header). g380 uses `--reset-seed 5000` (same scene reset) and `--seed 5101/5207/5349` (client streams differ). **A new sim pass must use new `--seed` values, or it may replay g338's client noise.**
- **Identical resets:** robot start state `tr[0]` (12 values) is identical in 210/210 sim-vs-board cells and 133/133 g380-vs-g339 cells; z0 and the target object are identical (210/210). `poi` is not a start hash: it is the end-of-episode object pose (line 1033, written after the episode). It differs in 54/210 sim-vs-board cells and 45/133 board-vs-board cells, so it carries no reset information. **No start-object-pose hash was recorded.** Identity of the object start rests on the identical seed, init_state_id and robot start.
- **Elapsed per board episode** (last number on the episode line of each log, assumed seconds):

| run | n | median s | p90 s | mean s | wall/episode incl. env build (mtime span / n) |
|---|---|---|---|---|---|
| g339 board, all 210 | 210 | 51.5 | 109.0 | 66.8 | 79.8 s |
| g339 board, the 60 Language/Robot cells | 60 | 48.0 | 91.4 | 58.7 | - |
| g380 board, finished rows (133 of 180) | 133 | 73.0 | 151.0 | 91.5 | 104.4 s |
| g338 sim (GPU), all 210 | 210 | 49.0 | 96.2 | 62.8 | - |

  On the same 60 cells g380 episodes are ~1.56x slower than g339's (mean 91.5 vs 58.7 s). Cause not examined.

## 2. Variance evidence (per-cell outcome noise; g380 rows read as finished: 133 of 180; 5349 is partial, 13 cells)
- Board-vs-board flips (g339 vs g380 draws on the same cell): **19/133 = 0.143**. Sim (g338) vs g380 board draw: **20/133 = 0.150**. g338 vs g339 on all 210: **28/210 = 0.133**. The three rates agree within ~0.02; no cross-system excess over within-system flipping is visible. (Descriptive; no test run.)
- Pooling all draws (sim + board) on the 60 Language/Robot cells (mean 4.2 draws/cell), unbiased: E[2p(1-p)] = 0.141 and E[(2p(1-p))²] = 0.253/6 = 0.042 (4-draw U-statistic: 4·C(k,2)C(n-k,2)/(6·C(n,4))). Cells outside Language/Robot have only 2 draws; the rate 0.133 over all 210 stands in for them.
- Fitted per-cell p model (for the projection only): 10% of cells with p in {0,1}, the rest p ~ Beta(0.2, 0.2). It gives E[2p(1-p)] 0.128 and E[(2p(1-p))²] 0.045.
- Per-cell estimator: Ŝ_c = U_b − 2·b̄·f̄ + U_f, with U = k(k−1)/(n(n−1)) over the successes k of n draws, unbiased for (p_b−p_f)². It needs ≥2 draws per side. Under zero shift its per-cell SD is 2p(1−p), and the mean over 210 cells is Ŝ.

## 3. Projection, zero true shift (MC 1500 reps, seed 20261201; code/mc.py, output code/mc_out.json)
Endpoint = Ŝ + 1.645·SE, with SE from a bootstrap over cells (task-level) or over the 7 families. n_b counts g339 as one draw.

| fresh board passes k | n_b | n_f (sim) | SD of Ŝ | median upper endpoint (cell / 7-family boot) | P(endpoint < 0.03) (cell / family) |
|---|---|---|---|---|---|
| 1 | 2 | 2 | 0.0128 | 0.0202 / 0.0175 | 0.74 / 0.78 |
| 1 | 2 | 4 | 0.0096 | 0.0148 / 0.0130 | 0.91 / 0.93 |
| 1 | 2 | 8 | 0.0086 | 0.0130 / 0.0115 | 0.95 / 0.95 |
| 2 | 3 | 3 | 0.0078 | 0.0125 / 0.0104 | 0.96 / 0.96 |
| 2 | 3 | 8 | 0.0054 | 0.0082 / 0.0072 | 0.997 / 0.997 |
| 3 | 4 | 4 | 0.0056 | 0.0083 / 0.0076 | 0.995 / 0.993 |
| 3 | 4 | 8 | 0.0041 | 0.0064 / 0.0056 | 1.00 / 1.00 |
| 4 | 5 | 5 | 0.0047 | 0.0069 / 0.0060 | 0.998 / 0.999 |

Board-hours: k × 210 × 79.8 s = **4.7 h per pass** (g339 pace) or 210 × 79.8 × 1.56 ≈ **6.9 h per pass** (g380 pace, scaled). Sim passes run on GPU, not on the board, and cost no board time.
- k=1: 4.7–6.9 h. k=2: 9.3–13.8 h. k=3: 14.0–20.7 h (does not fit).
- If g339 is not reused as a draw, 12 board-h buys 2.6 passes at g339 pace (2 usable) and 1.7 at g380 pace (1 usable). One pass alone gives n_b=1, so no unbiased estimate: the gate's "k passes" then needs k≥2, which fits only at g339 pace.

## Caveats
- Zero true shift is assumed. A real S of 0.01 adds ~0.01 to the endpoint; a real S near 0.03 cannot be retired.
- The variance model is fitted on Language/Robot cells (the hardest families); other families' p-distribution is extrapolated from the all-cell 0.133 rate. Light (30/30 sim) probably has less noise, so the projection is conservative there.
- The 7-family bootstrap with 7 clusters is optimistic; its endpoints should be read as the lower of the two columns. The cell-level column treats each LIBERO-Plus variant as its own task.
- g339 is assumed an independent draw relative to fresh passes. Flip rates support this but no formal test was run.
- g380 is still running (133/180 rows); the 2-draw counts above will change slightly when it finishes.

## Files
Read: scouts/261212-1535-G4b6/regate_2.md, knowledge/claims.jsonl, docs/QUEUE.md (lines ~5434, 5691), rt_gate/rt_eval_exp.py, experiments/E-0025/{jobs.jsonl}, experiments/E-0029/results/{g379,ref_g339}(listing); gs09 rt/{g338,g339,g380}/*.json,*.log, rt/g380.sh, rt/g380.jobs (read-only via ssh). Wrote: this file, code/audit.py, code/mc.py, code/mc_out.json. Nothing else changed; g380 chain untouched.
Cost: ~$0.45 of $4.

status: done
