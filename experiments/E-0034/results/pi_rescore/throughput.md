# PI re-score under prereg rev 1 (2026-12-13): throughput = successes / minute of env time (60 s cap, holds included)
| family | arm | success@60s | mean episode s | successes/min |
|---|---|---|---|---|
| F2 | OURS | 52/100 | 33.9 | 0.92 |
| F2 | PI0 | 50/100 | 35.4 | 0.85 |
| F2 | TV | 49/100 | 39.3 | 0.75 |
| F3 | OURS | 50/100 | 33.9 | 0.88 |
| F3 | PI0 | 68/100 | 25.4 | 1.61 |
| F3 | TV | 62/100 | 35.1 | 1.06 |

| family | ratio OURS/TV [95% task-cluster CI] | OURS-TV success@60s pp [CI] | rule |
|---|---|---|---|
| F2 | 1.23 [0.82, 1.76] | +3.0 [-9.0, +13.0] | INCONCLUSIVE |
| F3 | 0.83 [0.48, 1.49] | -12.0 [-30.0, +6.0] | INCONCLUSIVE |
