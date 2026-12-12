# K1 screen: roster, board time, projected simultaneous half-width (read-only on archived runs; no new runs)

**Verdict: NO. Not attainable within 12 board-h.** The largest N that fits is 16 cells/task (160 cells/arm, 480 episodes, ~11.6 h). Its projected simultaneous half-width is ~9.3 pp in the best case and ~21 pp at the discordance of near-equal heads. Half-width ≤ 6 pp needs ≥ 39 cells/task (390 cells/arm, ~28 board-h median, ~52 at p90) even in the best case. That is more than the 50 init states per task allow once training inits are removed. At the observed between-task spread, ≤ 6 pp is not reachable with 10 task clusters at any N.

## 1. Roster (files: rt_gate/gen_jobs.py:6, g254/g266 args, g255c.jobs on gs09)
- Plain board L10 = 10 tasks × 50 LIBERO init states. All archived board L10 pairs (Q-Pi18/21/23/24/29) used inits 0-9 (`--init0 0` and `--init0 5`, 5 eps each, seeds 5000/6000) = 100 cells per arm, 10 task clusters.
- Archived L10 DAgger collections used inits 20-29 (g255c.jobs: `--init0 20 --eps 10`). I did not find which inits the E-0029 head's training used; assumption: inits 0-9 were board evaluation only and 20-29 were used for training.
- Free for a disjoint eval: **inits 0-19 = 200 cells (20/task, 10 tasks)** (≤ 30/task, 300 cells, if 20-29 turn out not to be training data for this head). The new K1 arms must collect on inits ≥ 30 (≤ 20/task), which also caps eval at 30/task. Clusters stay at 10 tasks.
- Roster ceiling: 10 tasks, 20 cells/task (conservative) to 30 cells/task.

## 2. Board episode wall time (json mtime differences in serial chains; g254, g266, g275, g280, g291; 5-episode jobs, includes per-job startup)
- Plain L10: median job 417-548 s → **~87 s/episode median (435 s/5)**; p90 job 682-809 s → **~160 s/episode**. Mean control steps ≈ 370-510 per episode (more for failures).
- LIBERO-Plus L10 (g311, 1 episode/job): median 84 s, p90 179 s (consistent).
- Board-hours = 3 arms × 10 tasks × m × 87 s / 3600 = **0.725·m** h at median (1.33·m at p90). m = 10: 7.2 h (13.3 p90); m = 16: 11.6 h; m = 20: 14.5 h.

## 3. Paired discordance (cells joined on (task, init); 100 cells each; scripts analysis.py, extract_cells.py; data cells_archived.json)
| pair (same cells) | Δ | discordant cells | within-task var of cell diff | between-task var τ² | observed Holm-3 half-width, t(9) / bootstrap, 10 tasks × 10 |
|---|---|---|---|---|---|
| lr − d2 (Q-Pi18) | +18 | 38% | 0.376 | 0 | 9.6 / 7.5 pp |
| vp − d2 (Q-Pi21) | +55 | 59% | 0.208 | 0.091 | 31.0 / 23.5 |
| bcvp − vp (Q-Pi24 vs 21) | +5 | 35% | 0.354 | 0 | 16.5 / 12.5 |
| mix − d2, 30° | +41 | 43% | 0.161 | 0.114 | 33.4 / 25.5 |
| mix − lr, 8 cm | −16 | 36% | 0.327 | 0.012 | 19.7 / 15.0 |
| hyb − lr, 8 cm | −20 | 34% | 0.322 | 0 | 9.8 / 7.5 |
| hyb − mix, 30° | +14 | 28% | 0.231 | 0.035 | 22.4 / 17.0 |
| mix − vp, 30° | −14 | 32% | 0.236 | 0.075 | 29.1 / 21.5 |
- Discordance 28-59%; near-equal pairs (bcvp − vp, hyb − mix, mix − vp) 28-35%. K1's arms start from one head and differ little, so they resemble these.
- Projection model (assumption: K1 contrasts have the discordance and between-task spread of these pairs): half-width = t(9, 1−0.05/6) · sqrt((τ² + σ²_w/m)/10), with m cells/task, τ² the between-task variance of the true task-level difference and σ²_w the within-task variance of the cell difference; Holm over 3 is bounded by α = 0.05/3. τ² is estimated by ANOVA (negative values set to 0), so it is noisy with 10 tasks.

| m (cells/task) | N/arm | board-h (median / p90) | hw, low (σ²_w .16, τ² 0) | hw, near-equal pairs (σ²_w .27, τ² .037) | hw, high (σ²_w .38, τ² .114) |
|---|---|---|---|---|---|
| 10 | 100 | 7.2 / 13.3 | 11.8 | 23.5 | 36.1 |
| 16 | 160 | 11.6 / 21 | 9.3 | 21.5 | 34.4 |
| 20 | 200 | 14.5 / 26.7 | 8.3 | 20.8 | 33.8 |
| 30 | 300 | 21.8 / 40 | 6.8 | 19.8 | 33.0 |
| 40 | 400 | 29.0 / 53 | 5.9 | 19.3 | 32.6 |

## 4. Answers
- Largest N in 12 board-h (median time): **m = 16 → 160 cells/arm, 480 episodes**; at p90 time m = 9 (hw 12.4 pp best case). Best-case half-width 9.3 pp, near-equal-pair estimate 21 pp; neither is below 7 pp.
- N for ≤ 6 pp: best case m = 39 (390 cells/arm, 1170 episodes, **28.3 board-h median / 52 p90**), above the 20-30 free inits/task. With the near-equal-pair τ² the floor is ~17.7 pp as m → ∞ (between-task spread dominates; 10 task clusters limit it).
- Caveats: 10 clusters make τ² and the t(9) quantile dominate; the bootstrap at 10 clusters is ~20% narrower than t(9) but has poor coverage with so few clusters. The unclustered pooled estimate would be narrower, but the contrast asks for task-clustered. K1's true discordance is unknown until arms exist.
- Aside (not the registered estimand): using the 105 LIBERO-Plus L10 variants as clusters (g311, 84 s/episode) would give ~±9 pp at 210 cells/arm and ≤ 6 pp near 470 cells/arm (~33 board-h, assuming 28% discordance and no between-cluster spread). That changes the population and still exceeds 12 h.

**One line: attainable within 12 board-h? NO. About 28 board-h (median; ~52 at p90) would be needed for ≤ 6 pp, and only if between-task spread is ~0 and 39 free inits/task existed; the free roster has 20-30.**
