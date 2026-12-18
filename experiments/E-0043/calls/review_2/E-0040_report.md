status: done

# Report E-0040 — exec_1 (prereg "Revision after review_1" and the decisions after the interim report)

## Milestones
- [x] merged runner, board servers script, job lists, resumable launcher, analyzer with known-answer tests
- [x] sanity: determinism, features, static episodes, M2 episodes
- [x] latency by client count (gs09 free of E-0039 runs; an auditor used a few CPU threads)
- [x] dry run of launch.sh and finalize.sh on off-panel units
- [ ] full run: waits for prereg.lock and the PI's launch

## Correction to the interim report
I wrote that "the Pi runs slower when requests are spread out". That is true only of the resize (7.5 ms back to back, 11.8 ms at 0.4 s spacing). The policy server is the other way round: one client, back to back, is **slower** than at robot spacing (head 34.7 against 26.2 ms median; decision 62.6 against 54.0 ms). Cause not established. Prereg decision (2) quotes my wrong sentence as its reason. The choice itself (robot spacing for BOARD) is still the realistic one, and no setting changed the number of delay steps.

## Sanity
| check | result | status |
|---|---|---|
| same message and noise key twice | 72 decisions, max difference 0; also 0 on a new connection (20) and against the chunk of the original episode (72) | pass |
| other noise key | chunks differ (max 2.11) | pass |
| features, board int8 against float encoder | 144 current frames of moving episodes: cosine per frame median 0.9986, min 0.9947 (agentview mean 0.9988, wrist 0.9977); correlation 0.9983; error sd 5.9% of feature sd. The project's earlier HEF check gave 0.998 and 6% (docs/QUEUE.md, P-QAT step 1) | no threshold registered |
| chunk, board against sim, equal noise | first 8 actions, xyz: mean abs difference 0.0071, p95 0.021 (two noise draws: 0.040, 0.118); gripper sign differs in 0.35% of actions (noise: 1.2%); largest single difference 0.83 | no threshold registered |
| head arithmetic, same int8 features | max difference 1.1e-5, so the whole chunk difference comes from the features | pass |
| static plain Spatial, tasks 3, 4, 5, 7, 9, init 45 | board 5/5, sim 5/5, success steps within 1 | pass |
| M2 task 1, inits 45-46 | BOARD 2/2 moving, 2/2 speed 0; BOARD-MIX 2/2 moving; SIM 2/2 and 2/2 | pass |
| merged runner with the old torch noise against E-0038 smoke4 | 3 of 4 episodes identical step by step; the fourth departs at step 30 and succeeds at the same step (E-0039 saw 39 of 40 identical) | note |
Files: results/parity.json, results/sanity/.

Side note, PIL bicubic (no decision): changes 10% of pixel values on the 144 frames, max 9 levels; int8 features against the client resize: cosine median 0.9990, min 0.9981, error 4.7% of feature sd (results/pil_note.json).

## Decision time, one client at robot spacing
All 284 decisions of the BOARD episodes so far (sanity + dry run), ms:
| part | median | p95 | max | in the delay |
|---|---|---|---|---|
| resize of two cameras on the Pi (constant, measured once) | 11.8 | - | - | yes |
| encoder, current two frames | 15.7 | 15.9 | 16.2 | yes |
| flow head | 26.3 | 35.4 | 45.3 | yes |
| server pre + post | 0.3 | 0.4 | 0.4 | yes |
| **decision time** | **54.2** | **63.3** | **73.2** | |
| encoder, previous two frames | 19.2 | 19.3 | 19.8 | no |
| network (SSH tunnel) | 6.5 | 9.2 | 157.3 | no |
| queue wait | 0 | 0 | 0 | no |
| round trip measured by the client (without the resize) | 68.5 | 78.3 | 219.2 | no |

Delay steps on these 284 decisions: registered formula **284 of 284 take 2 steps**; NPU + head only (the E-0031 rule) 261 one-step, 23 two-step (92% / 8%); full round trip 282 two-step, 2 five-step. The simulated mix is 93% one-step.

## Latency by number of clients (replayed decisions, results/latency.json)
Median / p95 / max in ms. Load average of gs09 during the test 8.6-14.9 of 64 threads.
| clients | spacing per client | n | decision time | head | queue wait | round trip | 1-step share, formula | 1-step share, NPU + head |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.4 s (robot) | 200 | 54.0 / 61.8 / 68.8 | 26.2 / 33.8 / 40.8 | 0 / 0 / 0 | 68.4 / 75.9 / 83.2 | 0 | 0.965 |
| 1 | 0.4 s (repeat) | 200 | 53.7 / 61.1 / 66.9 | 25.9 / 33.1 / 39.0 | 0 / 0 / 0 | 67.7 / 76.2 / 220.8 | 0 | 0.970 |
| 1 | 0.25 s | 150 | 53.7 / 59.9 / 67.5 | 25.9 / 32.0 / 39.5 | 0 / 0 / 0 | 67.9 / 75.9 / 263.9 | 0 | 0.973 |
| 1 | back to back | 150 | 62.6 / 71.0 / 72.8 | 34.7 / 43.1 / 44.9 | 0 / 0 / 0 | 77.1 / 86.1 / 262.6 | 0 | 0.460 |
| 1 | 2 s | 40 | 55.9 / 67.9 / 68.5 | 28.0 / 39.8 / 40.5 | 0 / 0 / 0 | 70.3 / 82.4 / 82.9 | 0 | 0.750 |
| 2 | 0.4 s | 300 | 53.4 / 55.3 / 58.7 | 25.6 / 27.5 / 30.9 | 0 / 0 / 54.4 | 67.3 / 70.5 / 298.4 | 0 | 1.000 |
| 3 | 0.4 s | 300 | 53.4 / 54.0 / 59.4 | 25.7 / 26.2 / 31.7 | 0 / 0 / 57.6 | 67.4 / 68.6 / 198.2 | 0 | 1.000 |
| 4 | 0.4 s | 400 | 53.6 / 54.3 / 61.9 | 25.8 / 26.5 / 34.1 | 0 / 0 / 104.8 | 67.6 / 71.6 / 291.9 | 0 | 1.000 |
| 8 | 0.4 s | 400 | 53.9 / 56.9 / 65.2 | 26.0 / 28.9 / 37.3 | 426 / 432 / 434 | 494 / 501 / 620 | 0 | 0.995 |
- In steps, the delay is the same (always 2) at 1, 2, 3, 4 and 8 clients. In ms, only one client keeps the single-robot distribution: from 2 clients on the p95 falls by 5-8 ms. Two one-client runs also differ by a KS test (p = 2e-4), so the KS test alone separates nothing here. BOARD stays at one client as registered.
- The result rests on the resize constant: the smallest decision time seen in this test is 52.5 ms, so the delay is 2 steps for any constant above about 11.4 ms. On the one-client robot-spacing decisions, a 7.5 ms constant would give 55-66% one-step and 4.7 ms 64-71%.

## Board path against sim path
| | BOARD | BOARD-MIX | SIM |
|---|---|---|---|
| image | 256 -> 224 torch bicubic on gs09, rounded to 8 bits | same | same resize on the GPU, not rounded |
| encoder | x4dn3 int8 on the Hailo-8L | same | x4dn3 float on the GPU |
| head | same weights, NumPy on the Pi CPU, 4 flow steps | same | same weights, torch on the GPU, 4 flow steps |
| flow noise | default_rng([seed*1000003 + episode, decision]) | same | same draw |
| history | previous control step, encoded again on the board (time not counted) | same | same step, encoded again |
| delay | measured time + 11.8 ms, rounded up to 50 ms steps | drawn, 7% two-step | the same draws |
| request pacing | one client, at least 50 ms per control step since its last request | none, 4 clients | none |
Environment, belt, success check, renderer (NVIDIA EGL), flags, seeds and job grouping are the same in all arms.

## Dry run (tasks 1, 6 x inits 45, 46, seeds 15145 / 15645 on; 10 jobs, 20 episodes; results/dry/; a plumbing check, not a result)
- launch.sh: refused while servers were up (rc 3), refused a second start (rc 1), refused changed arguments (rc 1); then EXIT 0, 10 of 10 files, board cleaned by the script. Stages: BOARD 153 s, BOARD-MIX 65 s, SIM 104 s.
- One SIM file removed: finalize.sh refused (rc 3), the same launch command re-ran only that job with identical traces.
- Success moving: BOARD 4/4, MIX 3/4, SIM 3/4; speed 0: 4/4 and 4/4. One BOARD episode has a bowl launch. MIX and SIM fail the same unit (task 6, init 46).
- `launch.sh full` was not run. Its lock condition was tested on its own: refuses without a lock and with a wrong hash, accepts the right one.

## Full run: 485 episodes
| stage | episodes | estimate |
|---|---|---|
| BOARD, one client, paced | 194 | about 45 min |
| BOARD-MIX, 4 clients | 97 | 6-10 min (19 min if it behaved like one client) |
| SIM, 2 workers, board free | 194 | about 17 min |
**Board time about 1 h**, against a 3 h budget; GPU about 1.3 h on one card, against 2 h. Basis: 33,980 control steps in the stored E-0038 OURS rows, 59 ms per paced step, 36 ms unpaced, 1.2 s per reset, 20 s per job. Every extra 60 s failure in BOARD adds about 70 s; 20 more would add 24 min. The BOARD length comes from the 20 Hz pacing.

After the lock, from the project root in dlimp: `bash experiments/E-0040/code/launch.sh full` (GPU 0; `--gpu G` for another). Log and end file: /SSD/dl_imp_vla/work/E-0040/out/full.{log,end}. The same command resumes. After EXIT 0: `bash experiments/E-0040/code/finalize.sh full`. Do not change code/ after the first launch: resume then refuses.

## Analyzer
Known-answer tests pass (code/test_analyze.py): the four outcomes, 10 boundary intervals, the first-grasp and throughput gates, both attribution contrasts, refusal of a missing job, a missing unit, the wrong noise and a drawn delay in BOARD. Intervals are checked against a second bootstrap. The verdict is the outcome in stage.json / stage.md; one rule_holds and one rule_gap row per group are written, and scripts/score.py is not used.
- Choices the prereg leaves open: B is the mean over the 97 units (the equal-task mean is in stage.json); missing units stop the analysis, they are not scored as failures.
- Expect the throughput gate to fail often: on stored E-0038 rows, OURS against N gives a ratio interval of [0.71, 1.49] with a success difference of [-5.2, +7.2] pp.

## Deviations from prereg.md
None in the registered arms, formula, units or rule. Notes:
- "Added as a constant": the resize ran on the Pi alone, not inside the server.
- --pace 1 means at least 50 ms per control step since the last request, so about 400 ms between decisions (measured median 400.1).
- The first sanity run was stopped after one episode when the prereg was revised, and its output deleted.

## Calls
- 2026-12-18 · exec_1: all of the above · files changed: experiments/E-0040/{code/*, results/*, jobs.jsonl, report.md}. Nothing else in the repo, nothing committed.

## Cleanup
- Board: servers and tunnel stopped, folder ~/llm_cost/e40 removed, 3199 MB free as before. Nothing was copied to it. The full run uses files that were already there (head t2_ours_para_t_pi_full.pt, x4dn3.hef, pi_policy_server31.py, npu_server.py); launch.sh checks the hashes of the first three and starts the servers itself. HailoRT appended to its own existing log in the home folder.
- gs09, /SSD/dl_imp_vla/work/E-0040/: gl_nv (93 MB, needed by every run), out/dump (103 MB, stored frames behind parity.json), out/sanity, out/dry, logs. No process of mine is left.

## Full run (PI, 2026-12-18)
EXIT 0, 485/485 episodes. HOLDS (results/full/stage.md), audit pass. Correction from the audit: all board decisions take 2 steps for any resize constant from 9.3 to 35.5 ms, not only above 11.4 ms as written above; at 7.5 ms 46% of moving decisions would take one step.

## Breakdown and outputs
By cell, task and delay part: results/full/stage.md and audit.md. Board-only failures (moving): task 0 unit 9, task 2 units 2 and 10.

## Against published work
Not compared: no published board-in-the-loop result on this task family.

## Cleanup (full run)
Board: servers stopped, nothing added. gs09 work/E-0040/out/full kept (cited by the audit). The board's own server logs were deleted at stop; the next board run keeps them.
