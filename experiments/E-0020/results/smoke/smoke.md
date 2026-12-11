# Call 5 re-smoke note
## Call 5 (fix round 3, launch_3 issue; code hash 975f589828af3b50e2a9ab3bcf33aaf8c71181946ec961a2f64766b92e8d3b59)
Fix: `code/namewin.py:26 capture_id` now hashes both object names (A, B), ee, posA, posB (planar float64) together with the images, states, RNG state, t_req and i. `code/finalize.py:15 check_rec` recomputes the id from those fields and also requires sidecar A, B, ee, posA, posB to equal the learner record (atol 1e-9); `code/expert_gate.py` recomputes the id with the same fields before scoring (assert). `code/rt_eval_probe2.py` unchanged (its sidecar already held the fields; the id is computed by `capture_id`).
- Planted case added (test_finalize.py): sidecar of task 0 (layout0) with only posA/posB swapped, capture id stored unchanged: records of task 0 rejected (45 of 50 eligible), layout0 action pending (gate open), no finalize.done. test_finalize.out: 40 rows, ALL PASS (the swapped-pose row included).
- The id changed what the capture writes, so the 3-episode GPU smoke was re-run on gs09 GPUs 4, 5 (job E-0020-smoke7 = smoke_run.sh; capture EXIT 0, expert gate EXIT 0). record_check.jsonl: 22 of 22 records valid; 6 of 6 np/nl sidecars pass the recomputed id plus name/pose equality. Launch-free finalize on the smoke: rc 2, no finalize.done by design (smoke panel has 1 task); score.py: no problems.

# (superseded header) E-0020 smoke (call 4, fix round 2 after launch_2; supersedes the call-3 text below where it differs)

## Call 4 re-smoke (code hash 9807b7ae44760d0558c4e30b0ad4fa69c8fd2dc492a4fdc6b97efc6c8f3d6ead)
Capture code changed (pre-close eligibility from the factual first executable action; capture id and request time in every sidecar and record), so the 3-episode GPU smoke was re-run on gs09 GPUs 4, 5 (jobs E-0020-smoke6 = smoke_run.sh; its step lines are logged as E-0020-smoke5 / -expert): capture rc 0, expert gate rc 0, smoke finalize + score.py: problems only the by-design incomplete layout1 panel (1 of 2 episodes), score.py problems [], checks [] / verdict none (prereg rows carry no role; unchanged).
- record_check.jsonl: 22 of 22 records valid (replay max abs difference in the controller-input space 0.0, tolerance 1e-5; pre_close_ok all True; sidecar capture id recomputed = record id, request time, index and seeds equal, 6 of 6 np/nl sidecars).
- Eligible decisions per episode in the re-smoke: 3 and 4 (layout0, 2 episodes), 6 (layout1, 1 episode); call-3 smoke had 4 / 4 / 6 under the old eligibility.
- Known-answer contrast and decision cases, planted: results/smoke/test_finalize.out, 38 rows, 38 PASS, 0 FAIL, incl. the five launch_2 fixes: (1) wrong-reset panel: all four layout1 actions "open: panel ..." and layout0 above 0.50; (2) matched expert rows, first-decision gate supplied as last gate, duplicate row, other seeds, index 0, sidecar with other restored inputs; (3) closure on the first returned action (disp1 switch 1.0, chunk-sum switch 0.0, expected from the formula), factual first action closing -> record rejected; (4) replay pair 0.95 vs 0.99 above the production training bound 0.9375 -> rejected, 1.2 vs 1.5 (both execute as 1.0) -> accepted; (5) 50 captured episodes with one all-ineligible: 49 kept, 1 lost. Controls in score_nameprobe.py (test_scorer.out) 9 of 9.

# (call 3 text follows)

Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, run in experiments/E-0020): 9807b7ae44760d0558c4e30b0ad4fa69c8fd2dc492a4fdc6b97efc6c8f3d6ead
Smoked code: rt_eval_probe2.py, namewin.py, score_nameprobe.py, finalize.py, expert_gate.py, serve_pi05_e20.py, finalize.sh (smoke mode), test_finalize.py. launch.sh / cap_worker.sh / expert_driver.sh / expert_run.sh unchanged from call 2 (launch.sh not executed in the smoke).

## Sanity test (planted controls, score_nameprobe.py:37; results/smoke/test_scorer.out)
| control | expected | actual | tolerance |
|---|---|---|---|
| slotward queued prefix (chunk idx 0,1) + opposed directed post-prefix commands, through namewin.select_window at i=2 | switch 1 (1 and 8 actions) | 1.0 | exact |
| same chunks scored from index 0 (a runner that scores a queued action) | switch 0 (sensitivity) | 0.0 | exact |
| same command under both names | 0 | 0.0 | exact |
| 1.5 mm command | non-hit | 0.0 | exact |
| env action 1.7 (controller clip) | 50 mm | 50.0 mm | 1e-12 |
| closure at action 3 of 8 | 30 mm | 30.0 mm | 1e-12 |
| production bounds: env 0.6 | 30 mm (superseded checkpoint-inversion transform: 31.5 mm) | 30.0 / 31.5 | 1e-3 apart |

## Production units (gs09 GPUs 4, 5; jobs E-0020-smoke5 and E-0020-smoke5-expert, both EXIT 0)
- s0B task 0 resets 60, 61; s1A task 0 reset 60 (same flags as the full capture). Logs results/smoke/logs/smoke_cap.log, expert_run.log.
- Record check (record_check.jsonl, 23 records: 3 np, 3 nr, 3 nl, 14 series): all record_ok. Factual replay vs recorded chunk over all seven clipped components of the 8-action window: max abs 0.0 (tol 1e-5). Queued prefix vs the commands env.step actually received at those steps (new EXE log): max abs 0.0, length 2 = d. Index i = t_arr - t_req = 2 everywhere. Sidecars carry both views, previous views, states, poses, RNG states, i, noise seeds.
- Rollout unchanged by the new capture code: vs results/smoke/cap_v1_unreplayed, ok / t_ok / t_lift / np qA, qB, fact / nr qA identical in 2 of 2 s0B episodes.
- Scorer values (smoke, not a result): moving switch 1-action 0 / 0 / 0 (layout0 two episodes, layout1 one), 8-action 0 / 0 / 0; matched reset switch 1.0 (1-action) and 0.5 (8-action) in all 3; closure truncation 0 of 8-action windows (n_exec 8.0); last decision 1-action 0, 8-action 0 / 0.25 / 0. Commanded planar 35-44 mm, bearing 59-110 deg.
- Horizon trend keyed by decision index k = 1..4 (layout0, 2 episodes kept of 2, 0 lost) and k = 1..6 (layout1, 1 of 1).
- ExpertP (fake-server test aside) smoke on the real pi0.5, shared seeds 7000-7003, scored from i = 2: first decision layout0 single-prompt hit 0.5, paired switch 0.0, 8-action hit 1.0, switch 1.0; layout1 0.625 / 0.25 / 1.0 / 1.0; last decision layout0 0.25 / 0.125; layout1 0 / 0. qualifies false in all (1 task, needs 8): by construction not a finding.
- Launch-free finalize on the smoke: `SUB=results/smoke TASKS=1 EPS=2 bash code/finalize.sh` ran pull -> finalize.py -> score.py, rc 2 and no finalize.done by design (smoke panel: layout0 2 of 10 key rows, layout1 1; problem recorded "panel key set invalid ... missing 1" for layout1 at eps 2). `python scripts/score.py experiments/E-0020 --results results/smoke` (results/smoke/score.out): problems [], lock_ok true, checks [] and verdict none (the locked prereg rows have no `role`; values in per_unit.jsonl / metrics.json).

## Known-answer contrast (test_finalize.out, synthetic captures through finalize.py and score.py)
- Layout0 opposed-directed (with a conflicting slotward prefix) vs layout1 duplicate command: predicted switch fractions 1.0 and 0.0, difference +1.0; actual 1.0, 0.0, +1.0 (PASS).
- Production window vs queued-action scoring, same chunks: layout0 (executable window) 1.0, layout1 (window taken from index 0) 0.0, difference +1.0 (PASS).
- Closure at action 3 with opposed post-closure commands: 1- and 8-action switch 1.0 for moving and reset; moving-minus-reset 0.0 (PASS).

## Decision cases (same finalize.py + --done; 27 rows, ALL PASS; includes missing / partial arm, duplicate panel rows, wrong reset, invalid reset replay, gripper-only replay error, prefix mismatch, expert on different states, 8-action not qualified, trend with a hole at k=2, ExpertP through a fake server)
| case | expected | actual | result |
|---|---|---|---|
| contrast: layout0 opposed-directed vs layout1 duplicate | layout0=1.0, layout1=0.0, difference=+1.0 (per_unit) | layout0=1.0, layout1=0.0, diff=1.0 | PASS |
| contrast: decisions | layout0 above 0.50; layout1 below 0.50; finalize.done written | above 0.50: record majority steering (C-0025) | below 0.50: record infrequent switching | done=True | PASS |
| interval spans 0.50 (5 of 10 tasks switch) | unresolved; layout1 above | interval spans 0.50: unresolved | PASS |
| expert gate not run | pending; no finalize.done (require_expert) | pending: expert gate (first decision) not run or not on the same restored decisions | done=False | PASS |
| expert fails in layout1 | layout1 action = open (horizon left open); layout0 unaffected | open: expert gate (first decision) failed or not qualified | PASS |
| layout1 arm missing entirely | no finalize.done (rc 2); layout1 action = open: no eligible record | rc=2, done=False, open: no eligible record | PASS |
| layout1 only 7 of 10 tasks captured | no finalize.done (rc 2) | rc=2, done=False, complete_panel=False | PASS |
| factual replay differs by 1e-3 in layout0 (> 1e-5 tolerance) | records rejected: layout0 eligible=0, no finalize.done | eligible=0, problems=152, done=False | PASS |
| all first actions below 2 mm floor | switch=0 (sub-floor counts as non-switch) -> below 0.50 | below 0.50: record infrequent switching | PASS |
| last-decision contrast layout0 (first switch=1, last duplicate=0) | last=0.0, last_minus_first=-1.0, first_equals_last=0.0; layout1 last=1.0, first_equals_last=1.0 | L0 last=0.0 diff=-1.0 same=0.0; L1 last=1.0 same=1.0; done=True | PASS |
| horizon trend (layout0 series = 1,0,0 over captured decision indices 1,2,3) | J=3 (k=1,2,3): 50 episodes kept, 0 lost, mean by index [1,0,0]; J=2 [1,0]; layout1 single decision: no J>=2 | {'2': (50, 0, [1.0, 0.0]), '3': (50, 0, [1.0, 0.0, 0.0])} | PASS |
| last-horizon decision (layout0 last=0) | last_action below 0.50; layout1 above | below 0.50: record infrequent switching at the last pre-close decision | PASS |
| last-decision expert fails in layout1 | layout1 last_action open; first-horizon action unaffected | open: expert gate (last-decision) failed or not qualified | PASS |
| last-decision expert gate not run | pending; no finalize.done | pending: expert gate (last-decision) not run or not on the same restored decisions done=False | PASS |
| layout1 last records missing entirely | layout1 last_action open: no eligible last-decision record; first horizon unaffected; layout0 fine | open: no eligible last-decision record | PASS |
| last-decision factual replay off by 1e-3 in layout0 | last records rejected (n_last_record_ok=0), problems>0, no finalize.done | n_last_ok=0, problems=51, done=False | PASS |
| (7) slotward queued prefix + opposed post-prefix commands, production window (layout0) vs the queued actions scored (layout1) | layout0 switch 1.0 (executable window); layout1 0.0 (queued action scored: reversed); difference +1.0 | layout0=1.0, layout1=0.0 | PASS |
| (5) closure at action 3 of 8 (post-closure commands opposed): both horizons score the pre-closure actions only | switch_1act 1.0, switch_8act 1.0 (without cutoff the 8-action sum would be reversed); closure_truncated 1.0; matched reset 8-action result emitted (1.0), moving-minus-reset 0.0 | 1act=1.0 8act=1.0 trunc=1.0 reset8=1.0 diff8=0.0 done=True | PASS |
| (5) eight-action horizon not qualified in layout1 only | layout1 action_8act = open (not qualified), layout0 action_8act reported; 1-action actions unaffected | above 0.50: record majority steering | open: expert gate (8-action) failed or not qualified | below 0.50: record infrequent switching | PASS |
| (4) expert states differ from the learner's restored decisions (one s1A state missing) | layout1 gate not counted: action pending, problem recorded, no finalize.done; layout0 unaffected | pending: expert gate (first decision) not run or not on the same restored decisions done=False | PASS |
| (3) replay differs only in the gripper component (dim 6) by 1e-3 in layout0 | records rejected (eligible 0), no finalize.done | eligible=0 done=False | PASS |
| (3) queued prefix has the right length but differs from the actually executed commands (layout0) | records rejected (eligible 0), no finalize.done | eligible=0 done=False | PASS |
| (3) one reset replay invalid in layout0 (task 2, ep 1) | layout0 moving-minus-reset left open (None, no reset rows in per_unit), first-action interval still reported; layout1 paired interval reported | L0 diff=None open=True pairs_failed=[[2, 1]]; L1 diff=[0.0, [0.0, 0.0], 10] | PASS |
| (8) layout0 task 9 replaced by a copy of task 8 (50 episode rows, wrong key set) | complete_panel False, duplicates reported, no finalize.done | complete=False dup=5 missing=5 done=False | PASS |
| (8) layout1 task 0 captured at resets 61-65 instead of 60-64 | key set invalid (reset 60 missing, reset 65 extra: 1 missing, 1 extra), no finalize.done | missing=1 extra=1 done=False | PASS |
| (6) episodes eligible at k=1 and k=3 but not k=2 (10 of 50) | J=3 (k=1,2,3): 40 kept, 10 lost, mean by index [1,0,0] (k=3 never enters as second observation); J=2 (k=1,2): 40 kept, 10 lost | {'2': ([1, 2], 40, 10, [1.0, 0.0]), '3': ([1, 2, 3], 40, 10, [1.0, 0.0, 0.0])} | PASS |
| (4) ExpertP gate through a fake pi0.5 server (slotward prefix at chunk indices 0,1; directed commands from index 2) | 4 shared-noise draws per state, A and B queried with the same seed; scored from recorded index 2: single-prompt hit 1.0, switch 1.0, qualifies (8 tasks), 8-action qualifies; chunk index 0 would give 0 | rc=0 shared_noise=True calls=128 H=[1.0, [1.0, 1.0], 8] sw=[1.0, [1.0, 1.0], 8] q=True q8=True i=[2] | PASS |
ALL PASS: True

