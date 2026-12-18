ok_to_lock: false
sha256 of the prereg read: abe4ea6694c8b26a91328f7a825d06979d26031ff769cfca788c7cd7eb4ccf85

# Review 1 of E-0043 (before the build; read only)

The measure, the order of the rule and the moving-plate family are sound. Issues 1-3 can make a WIN unfair and must be fixed before the lock. Issue 4 concerns the stated reason for the lead, 5 the chance of OPEN, 6 the board time, 7 the wording of the claim.

## 1. The TurboVLA checkpoint is not named, and a probably stronger one exists (blocking)
**Problem.** "TurboVLA (216M, FP32)" does not say which weights. E-0038 and E-0041 used the released checkpoint, trained on LIBERO demonstrations. This project also has TurboVLA-BC, fine-tuned on the pi0.5 rollouts that our head learned from, and it already ran on the Pi.

| evidence (docs/PI_RESULTS.md; docs/QUEUE.md, P-DYN) | released | TurboVLA-BC | our BCall head |
|---|---|---|---|
| LIBERO-Plus Spatial, 105 tasks, sim | 57.1 | 85.7 | 82.9 |
| 210 fresh LIBERO-Plus Spatial cells, on the Pi | not run | 79.0 | 81.9 |
| Spatial with a moving bowl, 10 cm/s, sim, 25-step pause for TurboVLA | not in this run | 61.0 | 64.5 (+3.5 [-4.0, +11.5]) |

Our head's data (stream settings in the job files g134, g297c) include pi0.5 labels on bowls moving at 0, 5 and 10 cm/s. The released TurboVLA saw no motion. Neither policy was trained on a moving plate, as far as the records show. Which TurboVLA is better on this family is not known.

**Wrong conclusion.** "Our head beats TurboVLA on the same board", when the success gap comes from training data that TurboVLA-BC also has.

**Fix, ready to paste:**
> TV checkpoint: chosen before the lock by a GPU pilot at the Pi's delay, moving plate, off-panel inits 30-39, 3 units per task, the released checkpoint against TurboVLA-BC. The one with more completions per minute runs on the board. The other runs on the GPU at the same delay on the full panel and is reported beside it. The training data of each policy is stated in the report, including that our head was trained on moving bowls.

Practical note: the BC checkpoint file (turbo_bcall.pth) is not on this machine, but its FP32 ONNX export with the ten Spatial instructions is, in /SSD/dl_imp_vla/q_pi9_bc. The pilot can use that. If the pilot is not done, the claim must say "the released TurboVLA checkpoint".

## 2. TurboVLA fails task 5 before any motion or delay (blocking)
**Problem.** E-0038's parity test, clean scenes and zero delay: 44/50, with task 5 at 0/5 and the other tasks at 49/50. The paper reports about 97% on Spatial. In E-0041 task 5 was 0/4 moving and 2/4 at speed 0: TurboVLA lifts the ramekin, not the bowl. The cause (our setup or the policy) is not known.

**Wrong conclusion.** With 10 equal tasks, task 5 alone can add up to 10 pp to the success difference and 600 s of failures to TurboVLA's time. That can turn OPEN into WIN without any effect of deployment.

**Fix, ready to paste:**
> Task 5 stays in the panel, because the panel is fixed by clearance. A WIN also requires that the WIN rule holds with task 5 left out; otherwise the verdict is OPEN. Every leave-one-task-out result is reported. The report states TurboVLA's clean result on task 5 (0/5 at zero delay).

## 3. The initial states are not fixed, and some were used to train our head (blocking)
**Problem.** The prereg says "10 initial states per task" without naming them. Our head's training rollouts start from inits 20-29 (clean scenes) and 0-1 (LIBERO-Plus variants). E-0041's clearance and smoke units (31-38) are outside that, but 31-34 have known outcomes for both policies. Fully unused states no longer exist in tasks 0, 1, 2, 6 and 8 (E-0041).

**Wrong conclusion.** A builder who picks inits 20-29 gives our head scenes it was trained on, with the same start layouts.

**Fix, ready to paste:**
> Units: inits 10-19 of every task; a unit without clearance is replaced by the next of inits 2-9, in order. Plate seeds are new. Inits 0-1 and 20-29 are excluded because our head was trained on them, 31-34 because both policies' results there are known. Disclosed: in tasks 0, 1, 2, 6 and 8 these states were used in E-0038 with a moving bowl and a still plate.

## 4. The prediction does not separate "decision time" from "speed helps with motion"
**Problem.**
- The ratio moving over the ratio at speed 0 is pulled below 1 by failures alone, since a failure costs 60 s in both arms. If motion costs both policies the same 10 pp (98 to 88% and 90 to 80%), I get a ratio of ratios of about 0.57 and an interval of about [0.31, 1.08]. The interval is so wide that "contains 1" passes in most cases.
- In the other direction, if TurboVLA loses 30 pp to motion for any reason, the median is 0.95 and the interval contains 1 in 98% of runs. So the rival would go unseen. If it were seen, it would not point to speed: E-0039 found that removing the pause does not restore moving grasps.
- "Its only working deployment on this board" rests on two failed int8 attempts. The project's own computed figure for vision on the Hailo is 0.34 s per decision, if accuracy could be kept.

**Wrong conclusion.** "The lead is decision time, not handling of motion", from a test that would pass either way.

**Fix, ready to paste:**
> Two more reference arms on the GPU, same units, TV checkpoint as on the board, moving and speed 0: TV at zero delay and TV at 7 steps (0.34 s, float weights: an upper bound for a Hailo deployment). They do not enter the verdict. "The lead is decision time" may be written only if, moving, the interval of T(OURS) / T(TV at zero delay) contains 1 and that of T(TV at zero delay) / T(TV on the Pi) lies above 1. The ratio of ratios is reported without a conclusion. TurboVLA's mode is described as "the only deployment we could make work on this board".

The choice of stop-and-think is right: with a 24-step delay and 12-action chunks, asynchronous mode executes nothing (docs/QUEUE.md, g90), and starting late chunks from their beginning nearly failed already at 8 steps (docs/CRITIQUE.md, C20).

## 5. Chance of WIN, OPEN and LOSS
**From stored units** (E-0041 rerun, W = 3, 5 tasks x 4 units, the released checkpoint):

| | solved | mean time when solved | completions / min | share of robot time spent in failures |
|---|---|---|---|---|
| ours, moving | 18/20 | 9.5 s | 3.70 | 41% |
| TurboVLA, moving | 12/20 | 23.5 s | 0.94 | 63% |
| ours, speed 0 | 20/20 | 6.4 s | 9.37 | 0% |
| TurboVLA, speed 0 | 18/20 | 18.8 s | 2.36 | 26% |

Ratio moving 3.9 [1.5, 13.7], success difference +30 pp [0, +65]. So the moving ratio depends on failures at least as much as on speed, and its interval will be wide.

**Simulated verdicts** (my model: 10 tasks, 400 runs per row, time when solved about 13 s for ours and 24-27 s for TurboVLA, tasks vary in difficulty; treat as +-5 points):

| true success ours / TurboVLA | WIN | OPEN | LOSS | WIN with 15 units per task |
|---|---|---|---|---|
| 90 / 60 (as in E-0041) | 99% | 1% | 0% | not run |
| 85 / 75 | 60% | 40% | 0% | 77% |
| 85 / 80 | 44% | 56% | 0% | 56% |
| 85 / 85 | 23% | 77% | 0% | 32% |
| 80 / 85 | 6% | 88% | 7% | 8% |
| 65 / 85 | 0% | 43% | 57% | not run |
| 70 / 85, ours very fast (8 s) | 0% | 61% | 39% | not run |

- **Quick but unreliable cannot win.** The success condition stops it (last row). Throughput alone would not: 70% at 8 s gives 1.78 per minute, 85% at 24 s gives 1.73.
- **OPEN is likely if TurboVLA is about as reliable as our head**, which is the case for TurboVLA-BC on the older moving task. The cause is the success margin, not the ratio: with 100 units the interval of the difference is about +-14 pp.

**Smallest change that helps, ready to paste:**
> 15 units per task moving and 5 per task at speed 0, instead of 10 and 10. The verdict uses only the moving units. Inits: 10-19 and then 2-6 moving; 10-14 at speed 0; replacements from the remaining inits 2-19.

This is optional. Without it, state the OPEN probability above in the prereg.

## 6. Five board-hours are probably not enough
My estimate from E-0041's episode lengths, 36 ms per unpaced step and 59 ms per paced step (E-0040), 1.25 s per TurboVLA decision (about 25 per moving episode):

| per 100 episodes | moving | speed 0 |
|---|---|---|
| ours | 0.9 h | 0.4 h |
| TurboVLA | 1.8 h | 1.4 h |

- As written: 4.6 h, plus 0.4-0.7 h of job starts, plus parity and sanity: about 5.3 h. With 15 and 5 units: about 6 h.
- The old figure of 8 h per 100 TurboVLA episodes (docs/QUEUE.md) came from the slow renderer and does not apply.

**Wrong conclusion.** If the run stops at 5 h, TurboVLA's last tasks are missing and the panel is no longer the registered one.

**Fix, ready to paste:**
> Budget <= 8 board-h. Both board arms are run in blocks of one task (ours, then TurboVLA). No verdict is computed from an incomplete panel. The TurboVLA server's lifetime is set above the run time (its default is 4 h).

## 7. Wording of a WIN
**Problem.** The rule allows a true loss of up to 10 pp, while the question says "without losing success". And G-10 asks that motion goes on until success is judged. This family meets that for the plate: gate g2 held, and the plate moves before, during and after release. It does not cover the user's original complaint about the object that is touched, because the bowl stands still until it is grasped.

**Wrong conclusion.** "Faster at equal success on moving objects."

**Fix, ready to paste:**
> A WIN is worded: "more completions per minute, with a success loss of 10 pp or more ruled out, when the plate moves until success is judged; the object to grasp stands still". "Equal success" and "moving objects" are not used.

## Checked, no change needed
- **Delay rule:** the same inclusions for all arms, as point 1 of the E-0040 audit asks. The existing TurboVLA server times only the network itself and preprocesses on gs09, so image and state preparation must be timed on the Pi. The total lies near 1.2 s, so 24 or 25 steps may result; this does not affect the verdict. Both policies get their text features from outside the board; say so once.
- **Precision:** FP32 on 4 threads for TurboVLA, int8 encoder for ours; each is what runs on this board.
- **Success time at the start of the window:** if the 3 s were charged, the stored ratio would go from 3.9 to 3.5. Report it as a secondary number.
- **Rule order:** LOSS before WIN is right.

Sources: my own calculations used only stored results (E-0041 g4c, E-0038, E-0039, g310) on 2 CPU threads. The intervals in section 5 are model results, not measurements.
