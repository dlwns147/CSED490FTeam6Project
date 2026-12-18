cells: before 30, after 30, common 30

## A2 success (panel of 30)

| group | n | before success | after success | cells that flip (b->a) | steps median b/a |
|---|---|---|---|---|---|
| Robot | 15 | 12/15 | 11/15 | 3 (2 lost, 1 gained) | 113/110 |
| Langu | 15 | 13/15 | 11/15 | 2 (2 lost, 0 gained) | 100/106 |
| all | 30 | 25/30 | 22/30 | 5 (4 lost, 1 gained) | 104/108 |

## A2 per-decision delay (steps of 50 ms = ceil(NPU-encode + head ms / 50)) and Pi compute ms

| group | arm | decisions | delay mean | delay median | delay p95 | share delay=1 | Pi enc+head ms median | p95 |
|---|---|---|---|---|---|---|---|---|
| Robot | before | 285 | 1.295 | 1 | 2 | 0.705 | 48.1 | 57.9 |
| Robot | after | 291 | 1.275 | 1 | 2 | 0.725 | 46.9 | 57.1 |
| Langu | before | 233 | 1.318 | 1 | 2 | 0.682 | 47.9 | 58.1 |
| Langu | after | 282 | 1.238 | 1 | 2 | 0.762 | 46.5 | 57.1 |
| all | before | 518 | 1.305 | 1 | 2 | 0.695 | 47.9 | 58.0 |
| all | after | 573 | 1.257 | 1 | 2 | 0.743 | 46.6 | 57.1 |

Pi pieces per decision (ms, median over all decisions): npu_now / npu_prev / head, and client round trip
- before: npu_now 15.8, npu_prev 19.2, head 32.2, rtt 75.3 (p95 86.5)
- after: npu_now 15.8, npu_prev 19.2, head 30.9, rtt 73.6 (p95 84.8)

## A3 throughput (30 cells, one episode each)

- before: chain wall 3123.6 s for 30 cells = 104.1 s per episode (throughput); original runner: no in-process stamps
- after: chain wall 2109.4 s for 30 cells = 70.3 s per episode (throughput); in-process time per episode mean 68.9 s (median 60.6, max 104.5)
