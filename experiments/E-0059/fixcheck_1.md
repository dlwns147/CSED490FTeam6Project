The fix check is done, and all three issues are closed. I found no new conflict, so the prereg can be locked.

- **Issue 1 (the accepted claim):** closed. The body Claim now says "A throughput win leaves success noninferiority and the contribution of better action choices unresolved." The S3 decision-table row says "Success noninferiority remains unresolved, including when the estimate is negative and the veto is inactive." The verdict record sets `static_pi_throughput_win_no_demonstrated_success_loss=1` and records success noninferiority as unresolved. A throughput win with a negative but unvetoed success estimate can no longer be read as plain "D1 accepted".
- **Issue 2 (what drives the speed gain):** closed. The Breakdown defines a split of the log rate ratio into success fraction `p`, actions per success `a` and ticks per action `k`. It evaluates `log(60p/(0.05pak+60(1−p)))` and swaps the rival's values for ours in the order `p`, `a`, `k`. It reports each increment so the three terms sum to the log rate ratio. It reports the split as undefined if either arm has no successes. It uses existing rows only, with no new runs. The Claim also says the gain is not shown to come from better action choices.
- **Issue 3 (power at 70 pairs):** closed by the p9 result. The Sample size text matches `p9.md`: 80% win chance at a true ratio of about 1.64, 30% at 1.3, 98% at 2.0 and 100% at 2.62. The 5th percentile of the smaller lower bound is 1.43 at the archived ratio.

I found no contradiction. The Hypothesis, Claim, decision table and verdict rules agree. `reject_d1` fires only on a valid S3 success veto or confirmed non-superiority, in both the table and the verdict record.

```fix_check
issues:
- {issue: 1, status: closed, clause: "Claim: Higher completion throughput under the static Pi contract, with no demonstrated loss in 280-action success. A throughput win leaves success noninferiority and the contribution of better action choices unresolved. / Decision table: Success noninferiority remains unresolved, including when the estimate is negative and the veto is inactive. / Verdict of record: Give the accepted claim that same scope in the verdict JSON and record success noninferiority as unresolved."}
- {issue: 2, status: closed, clause: "Breakdown: Also split the log rate ratio into descriptive contributions from success fraction, actions per success and ticks per action. ... Evaluate log(60p / (0.05pak + 60(1−p))), replacing the rival's values with ours in the order p, a, k. Report each increment so the three terms sum to the log rate ratio with the 60 s failure charge."}
- {issue: 3, status: closed, clause: "Sample size: P9 resampled 70 archived pairs ... both lower bounds exceed 1 in 80% of panels at a true ratio of about 1.64 (30% at 1.3, 98% at 2.0, 100% at the archived 2.62, where the 5th percentile of the smaller lower bound is 1.43)."}
ok_to_lock: true
```
