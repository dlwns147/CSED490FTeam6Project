status: done           # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0029
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (code/score.py)
- [ ] sanity test (result)
- [ ] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [x] done: scoring only (no new rollouts; smoke/launch not applicable, run was done by chain rt/g379.sh, run id E-0029-board-1212); results/metrics.json, results/per_unit.jsonl written

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
2026-12-12 · copied g379/g339/g378 json+log (no videos) to results/g379, results/ref_g339, results/ref_g378; wrote code/score.py; wrote results/metrics.json, per_unit.jsonl, score_out.txt, report.md. Nothing outside experiments/E-0029/ changed. scripts/score.py was not run (no registered win/kill table in a smoke format; the prereg rule is implemented in code/score.py).
<!-- one line per executor call: date · what it did · files changed -->

## Breakdown and outputs

**Coverage:** all 210 cells present exactly once in g379 and in g339, identical keys (family, task, seed 5000); 30 per family; every cell has 1 episode with an ok flag; no duplicates, none missing. Copied: g379 210 json + 210 log, g339 210+210, g378 90 json + 90 log (bc/pc/pt x 30 Language cells) + manifests. Logs were not found to carry Pi host/user/port/key strings (grep).

**Verdict (code/score.py, family-stratified paired bootstrap, 20k draws, seed 20261201):** equal-family success difference new - BCall = **+7.14 points**, 95% interval [+2.86, +11.90] (lower bound 2.86; one-sided 5% bound 3.33). Lower bound > -5 and no non-Language family lost >= 4 cells net (worst: Backg -1) -> **deployable = True**. Lower bound > 0 -> **improved = True**. Total 187/210 vs 172/210. (The prereg does not say two- or one-sided; both bounds are > 0.)

| family | new | BCall | net cells | new-only cells | BCall-only cells |
|---|---|---|---|---|---|
| Backg | 24 | 25 | -1 | - | t167 |
| Camer | 27 | 25 | +2 | t627 t650 t861 | t919 |
| Langu | 29 | 22 | +7 | t1033 t1053 t1172 t1182 t1189 t1297 t1372 | - |
| Light | 30 | 29 | +1 | t2122 | - |
| Objec | 28 | 26 | +2 | t1947 t1953 t2003 | t2081 |
| Robot | 21 | 20 | +1 | t411 t432 t556 | t423 t551 |
| Senso | 28 | 25 | +3 | t1419 t1577 t1715 | - |

Discordant cells: 20 favour new, 5 favour BCall (listed above); 185 concordant. With 30 cells per family, per-family differences other than Language (+7) are within a few cells (+3 or less) and are not individually tested.

**Language:** g379 29/30 = E-0019's 29/30 reference (same count; cell-level overlap with E-0019 not checked). Contemporaneous g378 Language: pt (new head) 29/30, bc (BCall) 23/30, pc not scored here.

**Failures before vs after lift** (lift = `t_lift` set in the episode row; a failure with no lift never grasped/raised the object):
| family | new before / after | BCall before / after |
|---|---|---|
| Backg | 3 / 3 | 1 / 4 |
| Camer | 0 / 3 | 0 / 5 |
| Langu | 0 / 1 | 2 / 6 |
| Light | 0 / 0 | 0 / 1 |
| Objec | 1 / 1 | 0 / 4 |
| Robot | 3 / 6 | 2 / 8 |
| Senso | 1 / 1 | 0 / 5 |
| all | 8 / 15 | 5 / 33 |
Failures before lift rose from 5 to 8 (Backg +2, Objec +1, Senso +1, Robot +1, Langu -2); failures after lift fell from 33 to 15.

**Decision latency** (4th column of `pi_ms`, wall ms per policy call, all calls of all 210 cells): new median 76.4 ms, p95 88.0 ms (n=3418 calls); BCall median 78.8 ms, p95 123.4 ms (n=3752).

**Outputs / signals:** no logits or margins are recorded by this run (rows hold ok, t_ok, t_lift, dd delays, ninf, dmin, final object poses); per-cell raw outputs are in results/g379/*.json. Per-cell rows with both arms: results/per_unit.jsonl. Examples: Langu t1033, t1053 (new succeeds, BCall fails); Backg t167 (BCall succeeds, new fails). Not quoted further; no signal values beyond the fields above were examined.
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
None found. Interval convention (two-sided 95% percentile) chosen by me where the prereg is silent; flagged above.
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs

## Cleanup
Deleted nothing. Left: results/ (19 MB: g379, ref_g339, ref_g378 json/log copies, needed by audit).
<!-- deleted (paths, size); left on purpose (path, why) -->

## PI close (2026-12-12)
- Verdict: PROMOTE (audit_1 pass: true, verdict promote, full run verified). Scope (audit): on the 210 registered LIBERO-Plus Spatial cells (init 0, seed 5000) the E-0019 paraphrase-trained board head improved success over retained g339 BCall, 187 vs 172, and met the per-family loss limit; Language is the only individually resolved gain.
- Equal-family paired gain +7.14 pts, 95% [+2.86, +11.90] (audit exact [+2.86, +11.43]); 20 new-only vs 5 BCall-only cells. Per family net cells: Language +7 [+3,+12], Sensor +3 [0,+7], Camera +2, Object +2, Lighting +1, Robot +1, Background -1 [-3,0] (t167 alone).
- Mechanism hint: post-lift failures 33 -> 15, pre-lift 5 -> 8; Robot-init stays hardest for both heads (21 vs 20).
- Contemporaneous Language check g378: 29/30 vs 23/30 (6/0), reproducing E-0019's 29/30 incl. the same failure (t1349).
- Latency (pooled policy calls): median 76.4 vs 78.8 ms, p95 88.0 vs 123.4 ms (not recomputed by audit).
- Caveat (audit): the baseline is retained g339 BCall = 172/210, not the charter's rounded 84.8% (178/210); against that the gain would be +4.29 pts with unknown paired uncertainty. Record the gain against g339 only. g339 is not contemporaneous (run 12-02).
- Decision: t2_ours_para_t becomes the method in use (board-confirmed, audited).
