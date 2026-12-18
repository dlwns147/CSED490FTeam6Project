status: done; g1, g2, g4 pass, g3 FAILED twice (16/20, then 17/20), so stopped as the brief says. The plate keeps moving with sound physics; the success check still accepts some unstable placements.

# Report E-0041: a plate that keeps moving until success is judged

## Gates
| gate | asked | result | verdict |
|---|---|---|---|
| g1 physics | >= 95% of placed bowls stay 10 s, no launch (> 0.5 m/s), penetration <= 2 mm | run 1: dropped by script 60/60, placed by the hand 35/40, pooled 95/100. Run 2 (hand placements repeated, lower release): 40/40, so 100/100. All 100 bowls of either run stayed on. Final maxima: 0.33 m/s, 1.3 mm | pass after one correction of the placing script |
| g2 motion | within 5 mm of the commanded path before, during, after contact | 0 steps over 5 mm, checked every 2 ms. Scripted: 0.24 mm untouched, 2.1 mm with the hand pressing the bowl down, 3.0 mm with the hand pushing the plate (peak 468 N). 80 policy episodes: at most 1.24 mm | pass |
| g3 check | agrees with a reader on 20 outcomes incl. near misses | check 1: 16/20 (reader: me). Check 2: 17/20 (reader: a fresh agent that saw only images). In all 7 disagreements the check says success and the reader does not | **fail, fail** |
| g4 range | our head >= 80% at speed 0; moving, no arm at 0% or 100% | check 2: our head 20/20 at speed 0, 14/20 moving; TurboVLA 17/20 and 10/20 | pass |

g4 counts only show that the task is in a usable range. They are not a comparison of the policies.

### g1, the two readings
My gate code asked for 95% in each group, the brief only for 95% of trials. Run 1 passes the brief's wording exactly (95/100) and fails mine (hand 35/40). Cause, from the logs: in the 5 failures the script let go 1.9-2.1 cm above the resting height. The bowl fell at 0.51-0.62 m/s, below free-fall speed for that height (0.61-0.65), and never moved up. These are falls, not launches. Only the script changed (it lowers the bowl to about 0.5 cm first). The stage did not.

### g3, what is wrong
- Check 1 errors (4): open fingers left around the rim (2), a bowl leaning over the plate edge at 18 degrees (1), a bowl that passed for 1 s at 5.8 cm off centre and did not hold it (1).
- Check 2 added "the hand has left the bowl" (grip point 2 cm above the rim or 5 cm outside it) and cut the tilt limit from 20 to 12 degrees. New scenes were used. Errors left (3):
  1. **A real error of the check (case 14).** A bowl released 6.8 cm off centre balanced on the plate edge, tipped slowly, passed the 1 s window at under 12 degrees, and was off the plate about 2.5 s after that. The check limits the bowl's sliding speed but not its tipping.
  2. Cases 00 and 13: the hand is close above the bowl and the reader saw fingers in it. The logs put the fingertips 2-5 cm above the collision rim, with no contact. This may be an image-reading error, but I count it as a disagreement. Case 13 is a policy success (our head, task 7).
- In g4 with check 2, one of 61 successes shows the tipping sign (our head, moving, task 3 init 34: 7.0 cm off centre, tilt growing 4.5 degrees in the last 0.5 s). Nobody knows whether that bowl would have stayed, because the episode ends at success.
- The 12 degree limit sits exactly where a bowl rests stably about 4 cm off centre (measured tilt 12.0), so such a bowl flickers in and out. It also rejects stable bowls further out: in task 5 init 31 our head's bowl rode the plate for 1067 steps at 5.5 cm and counts as a failure.
- The result depends on the check. Moving, check 1 -> check 2: our head 17 -> 14, TurboVLA 13 -> 10. Speed 0: 20 -> 20 and 18 -> 17. LIBERO's own rule (centre within 3 cm) held at the last step in 10 of our 14 and 6 of TurboVLA's 10 moving successes.
- Suggestion, not tested and not built (a third variant needs your decision): require a steady tilt over the window (change < 1 degree) instead of a low tilt, plus a fixed maximum distance from the plate centre, and judge on more near misses with closer cameras.

## Why the motion used to stop, and what carries the bowl now
- E-0033 code: the plate was shifted 5 mm by a position write every 50 ms, and a flag stopped it at the first release after a lift. The records give no reason for the flag. E-0038 recorded the mechanism that fits: such a plate does not carry a bowl, because the velocity given once per step dies by table friction within the step.
- E-0038's moving-plate family (M1) already kept the plate moving, but failed on launches (6/20 episodes per arm). Cause reproduced here with scripts (2 trials per case, results/old_belt_check.txt): the plate weighed 0.23 kg, floated freely between writes, was pushed up to 62 mm off its path by a pressing hand, and was then put back by the next write. This gave up to 15 mm penetration, 1862 N, and a bowl at 6.7 m/s. With the new stage the same scenes give 2.3 mm, 0.65 mm and 465 N; the pressed bowl still reached 0.63 m/s.
- New stage (code/recv.py): the plate is bolted to a 20 kg carriage, pulled along the path by a critically damped spring force updated every 2 ms. No position or velocity of the plate or bowl is ever written. The bowl is carried by friction alone.
- Path: 10 cm/s along y, random reversals (mean run 1 s, as in E-0038), limited by a per-unit clearance range (results/ranges.json, 13.8 to 19 cm). A reversal takes 0.2 s at 1 m/s2.
- Friction by hand: coefficient 0.95 gives 9.3 m/s2 available. The reversal needs 1 m/s2, 11% of it. A sudden reversal would slide the bowl about 2 mm, so it would hold too; the smooth one was kept. Measured: 100 bowls survived about 1,800 reversals with at most 6 mm of drift.
- Success (check 2): for 20 steps in a row (1.0 s) the bowl is supported by the plate only, no gripper contact, gripper commanded open and > 2 cm, hand away, tilt < 12 degrees, speed relative to the plate < 2 cm/s, bowl lifted before, and the plate travelled >= 7 cm in that second.
- Does it keep moving? In the 40 moving policy episodes the median plate speed is 10 cm/s before contact, while the hand touches the bowl and after release. It moves faster than 2 cm/s in at least 94% of steps in every phase of every episode (the rest are reversals). In the last second of every success it travelled at least 8 cm.
- In g4 no untouched bowl moved upward faster than 0.23 m/s. The free bowl speeds above 0.5 m/s (11 of 40 moving episodes, at most 0.98) are falls.

## Known limits
- g3 above: "success" is not settled, so no policy comparison should use this family yet.
- **Units.** E-0038 and E-0039 together used every initial state of tasks 0, 1, 2, 6, 8. Only tasks 3, 4, 5, 7, 9 (inits 31-38, seeds 41000+) were free. A later comparison has few unused states per task.
- Only the plate moves. The bowl stands still until grasped, so nothing here covers a moving object to pick up. Motion is one axis, one speed.
- The plate is a strong machine: it does not yield to the hand (a real tray would), and it slides over the table without touching it. Objects pushed into its path are shoved (1870 contact steps in the moving episodes with check 2).
- Task 5 (bowl on the ramekin): 0/4 moving for both policies. TurboVLA is 2/4 there at speed 0.
- The scripted drops beyond 5 cm in the first g3 set started inside the raised plate rim and were thrown by that overlap (up to 4.6 m/s). It was a script error, fixed for the second set. g1 drops are within 3 cm.
- n is small: 4 units per task, 20 per cell.

## Deviations and mistakes
- My first g3 reading was made with scenes I had built myself, so the second reading went to a fresh agent. I had also seen the check's printed verdicts of the second set before making its sheets.
- The first g3 key showed the 3 policy successes as failures (a counter overwritten when the simulator resets). The key was corrected from the episode results after the reading; without that, the count would be lower.
- The episode verdict (did the check ever pass) is compared with the reader, because that is what ends a real episode. Comparing the last frame instead gives 17/20 both times.
- The first g4 launch stopped before any episode (undefined name), and the first g3b start failed on an indentation error.

## Files
- code/: recv.py (stage, check), scripted.py, clearance.py, gate_scripted.sh, gate_scripted_hand2.sh, gates.py, g3_scenes.sh, g3_sheets.py, g4_jobs.py, g4.sh, g4_read.py, make_runner.py -> rt_eval_e41.py (E-0040's runner plus --stage 1).
- results/: gates_scripted_run1.json, gates_scripted.json, g3_run1/, g3.json and g3_sheet_*.png (second reading), g4_check1.json, g4.json, ranges.json, old_belt_check.txt.

## Calls
- 2026-12-18 exec_1: all of the above. Files changed: experiments/E-0041/{code, results, jobs.jsonl, report.md}. Nothing committed, prereg.md untouched.

## Cleanup
- Raw outputs stay in /SSD/dl_imp_vla/work/E-0041/out (gate, gate2, g3, g3b, g4, g4b) with gl_nv, which reruns need. Temporary and development files are deleted, and no process of mine is left.
- GPUs 1-3 only, under 2 GPU-hours (estimated from wall time). The board and E-0040 were not touched.
