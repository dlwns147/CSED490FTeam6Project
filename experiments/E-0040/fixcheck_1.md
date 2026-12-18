ok_to_lock: true
sha256(prereg.md): 30138249f8565ca32201ff2e6370610260756e45dd4951b09770c9ccea472392

- Issue 1 (delay rule, parallel clients): closed. The clause fixes one client and the formula; the runner computes exactly that (below).
- Issue 2 (unmatched comparator): closed. SIM is rerun on all 97 units at both speeds with the same runner, flags, renderer, grouping and noise key; stored rows are drift only.
- Issue 3 (attribution, missing parity record): closed. BOARD-MIX separates features from delay; the feature check was done on 144 moving-episode frames (results/parity.json). It has no pass threshold, by a stated decision; the review asked only for a report.
- Issue 4 (HOLDS and GAP both true): closed. The outcomes are exclusive and ordered; the review's example (-8.2, -1.0) now gives only SMALL LOSS.
- Issue 5 (claim too wide): closed. Wording is limited, and first-grasp and throughput statements have their own gates. The label is E-0039's instead of the 4 s window the review proposed, with a stated reason; a dropped first grasp that is later recovered still fails the gate.

## Code against the document: no mismatch that could change the verdict
- analyze.py: outcome order and bounds (lines 14-16) match. Resampling is within task, 20k, seed 20261201 (line 42). The gates (line 50) need the whole interval inside (-10, +10) pp and (0.8, 1.25); the prereg does not say "interval" there, but this is the review's definition and the stricter reading. Missing, extra or double units stop the analysis (lines 28, 41).
- gen_jobs.py: I generated the registered lists: BOARD 194, BOARD-MIX 97, SIM 194 episodes; 18/20/19/20/20 units for tasks 0/1/2/6/8; one board client; seeds 13000+100*task+init0. In the dry-run jsons for task 1 moving, the environment and control arguments equal E-0038's stored OURS arguments.
- rt_eval_e40.py: line 349 is server total - previous-frame encoding + 11.8 ms; the server total starts after the queue lock, so network and queue wait are out. Line 742 applies max(1, ceil(ms / 50)). In the four dry BOARD files, every delay used equals the formula on the logged time (148 of 148 decisions).
- Dry run: re-analysing the raw dry files gives an identical stage.json. The analyzer's known-answer tests, re-run here, all pass. Units were off-panel (inits 45-46).

## Not blocking
- The 2-step delay rests on the 11.8 ms constant (report.md: any constant above about 11.4 ms gives 2 steps; 7.5 ms would give 55-66% one-step). It is registered and disclosed; a BOARD result should be quoted with it.
- The original Actions, Rule and Sanity lines still show the old text, but the revision states that it overrides them.

```fix_check
issues:
- {issue: 1, status: closed, clause: "the primary BOARD arm runs one client. Steps = max(1, ceil((NPU-now + head + on-board pre/post-processing) / 50 ms)), with the two-camera resize on the Pi measured once and added as a constant"}
- {issue: 2, status: closed, clause: "SIM is rerun on all 97 units, moving and speed 0, with the merged runner: same renderer, flags and job grouping as BOARD, flow noise from the board server's key ... This is the comparator; the stored E-0038 rows are a drift report only"}
- {issue: 3, status: closed, clause: "BOARD-MIX - SIM = features and on-board arithmetic; BOARD - BOARD-MIX = delay; both secondary, with intervals. The feature check is >= 50 stored frames of moving episodes through the board and the float encoder"}
- {issue: 4, status: closed, clause: "OUTCOMES, exclusive, in this order: GAP if the upper bound of B < 0 and the lower bound <= -10 pp; SMALL LOSS if the upper bound < 0 and the lower bound > -10 pp; HOLDS if the interval lies inside (-10, +10) pp and contains 0; else OPEN"}
- {issue: 5, status: closed, clause: "Sim may stand in for first-grasp or throughput statements only if those agree too: first-grasp difference inside (-10, +10) pp and BOARD / SIM throughput ratio inside (0.8, 1.25)"}
ok_to_lock: true
```
