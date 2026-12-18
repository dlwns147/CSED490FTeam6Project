## g359: episode seconds from consecutive output times (all-inclusive) mean 206.8, median 154.5; harness-printed episode loop seconds mean 194.4; per-episode overhead outside the loop (gap - loop): median 12.0 s, mean 12.5 s; whole run 12.07 h
- success: n 166, gap mean 168.5 s (median 146.0), ticks mean 349, decisions mean 9.5
- failure: n 44, gap mean 351.6 s (median 300.5), ticks mean 880, decisions mean 24.0
- (poorly identified: acts and holds are nearly collinear in the rival, holds are about constant in ours; R2 below; do not read the split) loop seconds = a + b*executed actions (incl. 1/E of a decision) + c*hold ticks: a 35.8+-15.9, b 0.230+-2.207 s/action, c 0.397+-1.043 s/hold tick; R2 0.424
- (same caveat) share of the loop time (fit): actions 17%, holds 64%, const 18%
## g379: episode seconds from consecutive output times (all-inclusive) mean 112.8, median 93.4; harness-printed episode loop seconds mean 97.1; per-episode overhead outside the loop (gap - loop): median 14.6 s, mean 15.7 s; whole run 6.58 h
- success: n 187, gap mean 106.2 s (median 90.7), ticks mean 108, decisions mean 13.7
- failure: n 23, gap mean 166.9 s (median 163.6), ticks mean 282, decisions mean 35.8
- (poorly identified: acts and holds are nearly collinear in the rival, holds are about constant in ours; R2 below; do not read the split) loop seconds = a + b*executed actions (incl. 1/E of a decision) + c*hold ticks: a 10.3+-1.3, b 0.366+-0.048 s/action, c 20.592+-2.645 s/hold tick; R2 0.219
- (same caveat) share of the loop time (fit): actions 47%, holds 42%, const 11%
- rival: stored delays sum to 15.9 s of Pi time per episode (decision time ceil(ms/50)*50 ms; mean 1250 ms per decision), i.e. 8% of its loop seconds
- ours: per decision the four recorded timings (ms) mean [15.8, 19.2, 33.5, 76.9] (the last is the wall time of plan() incl. link); per episode 1.3 s of 97 s loop seconds

## board hours, pairs of cells, one run per policy per cell, swaps 2 x 2 min per stage (stages of at most 4 h, swaps counted: two per stage), 20,000 resamples of cells (seed 20261219)
| pairs | mean h | median h | 2.5-97.5% | stages | without swaps (mean) | at medians of ours/rival (h) | two runs per cell (mean h) |
|---|---|---|---|---|---|---|---|
| 70 | 6.4 | 6.3 | 5.7-7.1 | 2 | 6.2 | 4.8 | 12.7 |
| 140 | 12.7 | 12.7 | 11.7-13.7 | 3 | 12.4 | 9.6 | 25.3 |
| 210 | 19.0 | 19.0 | 17.8-20.3 | 5 | 18.6 | 14.5 | 38.0 |

- time attributed to hold ticks (fit): rival 7.3 h of 12.1 h (210 cells), ours 2.4 h of 6.6 h; per-episode overhead outside the loop: rival 0.2 min x 210 = 0.7 h, ours 0.9 h