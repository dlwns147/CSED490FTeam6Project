# E-0020 smoke

Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, run in experiments/E-0020): 52778fa2dd43e1495b54a062ad6a1da5c4d63c4445b1289362118810b8328a08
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
