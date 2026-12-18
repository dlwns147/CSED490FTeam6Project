cells: before 30, after 30, common 30

## A2 success (panel of 30)

| group | n | before success | after success | cells that flip (b->a) | steps median b/a |
|---|---|---|---|---|---|
| Robot | 15 | 11/15 | 12/15 | 1 (0 lost, 1 gained) | 110/113 |
| Langu | 15 | 11/15 | 13/15 | 2 (0 lost, 2 gained) | 106/100 |
| all | 30 | 22/30 | 25/30 | 3 (0 lost, 3 gained) | 108/106 |

## A2 per-decision delay (steps of 50 ms = ceil(NPU-encode + head ms / 50)) and Pi compute ms

| group | arm | decisions | delay mean | delay median | delay p95 | share delay=1 | Pi enc+head ms median | p95 |
|---|---|---|---|---|---|---|---|---|
| Robot | before | 291 | 1.275 | 1 | 2 | 0.725 | 46.9 | 57.1 |
| Robot | after | 290 | 1.021 | 1 | 1 | 0.979 | 42.3 | 48.1 |
| Langu | before | 282 | 1.238 | 1 | 2 | 0.762 | 46.5 | 57.1 |
| Langu | after | 243 | 1.025 | 1 | 1 | 0.975 | 42.9 | 48.3 |
| all | before | 573 | 1.257 | 1 | 2 | 0.743 | 46.6 | 57.1 |
| all | after | 533 | 1.023 | 1 | 1 | 0.977 | 42.5 | 48.2 |

Pi pieces per decision (ms, median over all decisions): npu_now / npu_prev / head, and client round trip
- before: npu_now 15.8, npu_prev 19.2, head 30.9, rtt 73.6 (p95 84.8)
- after: npu_now 15.8, npu_prev 19.2, head 26.6, rtt 142.5 (p95 336.9)

## A3 throughput (30 cells, one episode each)

- before: chain wall 2109.4 s for 30 cells = 70.3 s per episode (throughput); in-process time per episode mean 68.9 s (median 60.6, max 104.5)
- after: chain wall 66.1 s for 30 cells = 2.2 s per episode (throughput); in-process time per episode mean 13.0 s (median 9.7, max 25.4)
