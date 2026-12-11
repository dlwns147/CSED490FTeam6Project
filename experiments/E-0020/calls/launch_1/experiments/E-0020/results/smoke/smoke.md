# E-0020 smoke

Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, run in experiments/E-0020): 817aad63ecce32fbd349fcfbe785da9f83ecb843070e609acfafbe99ecd3e923
(the launch / finalize shell wrappers were written after the smoke and are not exercised by it except `bash -n`; rt_eval_probe2.py, finalize.py, expert_gate.py, score_nameprobe.py, test_finalize.py are the smoked code.)

## Sanity test (planted controls, code/score_nameprobe.py:26; output results/smoke/test_scorer.out)
| control | expected | actual | tolerance |
|---|---|---|---|
| opposed directed commands (A->0.6x, B->0.6y) | switch = 1 | 1.0 | exact |
| same command under both names | switch = 0 | 0.0 | exact |
| sub-floor command (1 mm) | non-hit = 0 | 0.0 | exact |

## Production units (gs09, GPUs 4, 5; resets 60, 61 layout s0B task 0; reset 60 layout s1A task 0)
- Capture log results/smoke/logs/smoke_cap.log (EXIT 0). Both layouts yielded an eligible moving replan in every episode (3/3): t_req 8, t_arr 10, i = 2 = the async delay; prefix length 2.
- Record check (results/smoke/record_check.jsonl, tolerance 1e-5 in clipped normalised units): the factual chunk re-queried from the saved pre-plan flow-noise state matches the recorded factual chunk with max abs difference 0.0 in all 6 records (3 moving, 3 reset); index check, prefix check and sidecar contents (both views, previous frames, states, ee / object poses, RNG states) pass for the 3 moving records.
- Probe does not perturb the rollout: v1 capture (original code, results/smoke/cap_v1_unreplayed) vs final capture, same ep: t_ok, t_lift, qA / qB / fact of the moving and reset records identical (2 of 2 episodes, s0B).
- Production scorer path: finalize.py -> per_unit.jsonl (12 rows), metrics.json, outputs.jsonl (3 rows). `python scripts/score.py experiments/E-0020 --results results/smoke` (results/smoke/score.out): problems [], lock_ok true, **checks [] and verdict "none"**, because the locked prereg's two prediction rows have no `role: win|kill`; the values are in per_unit.jsonl / metrics.json: first_action_switch_fraction = 0.0 (layout0, 1 task, 2 episodes), 0.0 (layout1, 1 task, 1 episode). Smoke only; no result.
- ExpertP smoke (results/smoke/expert_gate.json, 3 states, cap 1 task per layout): pipeline runs end to end; qualification false (needs >= 8 tasks), by construction not a finding. First pi0.5 query compiles for ~10 min; a later call took ~100 s total.

## Known-answer contrast (results/smoke/test_finalize.out, synthetic captures through the same finalize.py and score.py)
Layout0 = all tasks opposed-directed commands, layout1 = all tasks one command duplicated under both names. Predicted by the formula: switch fractions 1.0 and 0.0, difference +1.0. Actual: 1.0 and 0.0, difference 1.0 (PASS). Decisions: above 0.50 / below 0.50 with finalize.done written.

## Decision cases (same finalize.py + --done; 9 rows, all PASS)
Interval spanning 0.50 -> unresolved; expert not run -> pending, no finalize.done; expert fails in layout1 -> open for layout1, layout0 unaffected; layout1 arm missing -> rc 2, no finalize.done, action "open: no eligible record"; layout1 7 of 10 tasks -> rc 2, no finalize.done; factual replay off by 1e-3 -> records rejected, no finalize.done; all first actions sub-floor -> switch 0, below 0.50. Table in results/smoke/test_finalize.out.


## Call 2 (fix round): last eligible pre-close decision + per-decision series
Code hash after this call: `817aad63ecce32fbd349fcfbe785da9f83ecb843070e609acfafbe99ecd3e923`. Smoke re-run on this code (jobs E-0020-smoke4 capture GPUs 4, 5; E-0020-smoke4-expert GPU 4), 3 episodes (s0B task 0 resets 60, 61; s1A task 0 reset 60).
- Capture (rt_eval_probe2.py:602, :739-757): every plan arrival before first closure and before lift is a decision; eligible = >= 2 mm from reset and object bearings >= 15 deg (same rule as the first moving decision). Each eligible decision gets the full dual-name record (`_mk`: factual chunk, factual replay from the saved pre-plan noise state, queued prefix, qA / qB at 4 noise draws); the last one is kept as `nl` (sidecar `expL_*.npz`, overwritten at each later eligible decision); all decisions go to `ser` (ordinal, t_req, bearing, displacement, eligible flag, record).
- Eligible decisions per episode: s0B ep0 4, s0B ep1 4, s1A ep0 6 (decisions t_req 8, 16, 24, 32 [, 40, 48]); last = t_req 32 / 32 / 48. First == last in 0 of 3.
- Factual replay exact at every captured decision: record_check.jsonl, max abs diff 0.0 (tolerance 1e-5) in all 23 records (np, nr, nl, 15 series); queue index i = t_arr - t_req = 2 and prefix length 2 at all.
- Rollout identical to the previous smoke code (cap_v1_unreplayed): ok, first_lift, np / nr qA, qB, fact equal in 2 of 2 s0B episodes. The new `_mk` calls at later decisions restore the RNG, so they do not perturb it.
- finalize.py on smoke: problems [], new metrics in per_unit.jsonl: last_first_action_switch_fraction, last_minus_first_switch, last_minus_reset_switch, first_equals_last_fraction; series in results/smoke/series.jsonl; trend table `horizon_trend_by_J` in finalize_summary.json (episodes kept / lost per J). score.py: problems [], checks [] (prereg rows have no role; unchanged).
- ExpertP smoke on both sidecar sets (expert_gate.json = first decision, expert_gate_last.json = last decision): runs end to end; not a qualification (1 task).
- Known-answer contrast for the last decision (test_finalize.out): layout0 first decision switch (1.0), last duplicated command (0.0): last 0.0, last_minus_first -1.0, first_equals_last 0.0; layout1 single decision: last 1.0, first_equals_last 1.0 (PASS). Horizon trend of the planted 1,0,0 series: J=3 50 of 50 episodes kept, mean by ordinal [1,0,0] (PASS).
- Decision cases for the last horizon (PASS): last expert gate fails in layout1 -> last action open, first-horizon action unaffected; last expert gate not run -> pending, no finalize.done; layout1 last records missing -> last action "open: no eligible last-decision record", first horizon unaffected; factual replay off by 1e-3 at the last decision -> records rejected (n_last_record_ok 0), no finalize.done. Test total: 17 rows ALL PASS.
- Not exercised by the smoke: launch.sh / finalize.sh shell wrappers (only the new pull of expert_gate_last.json and `--expert_last` flag were added to finalize.sh); `bash -n` checked.
