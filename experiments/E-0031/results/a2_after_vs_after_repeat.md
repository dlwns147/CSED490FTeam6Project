cells: before 30, after 30, common 30

## A2 success (panel of 30)

| group | n | before success | after success | cells that flip (b->a) | steps median b/a |
|---|---|---|---|---|---|
| Robot | 15 | 12/15 | 11/15 | 1 (1 lost, 0 gained) | 109/109 |
| Langu | 15 | 11/15 | 12/15 | 1 (0 lost, 1 gained) | 105/98 |
| all | 30 | 23/30 | 23/30 | 2 (1 lost, 1 gained) | 108/106 |

## A2 per-decision delay (steps of 50 ms = ceil(NPU-encode + head ms / 50)) and Pi compute ms

| group | arm | decisions | delay mean | delay median | delay p95 | share delay=1 | Pi enc+head ms median | p95 |
|---|---|---|---|---|---|---|---|---|
| Robot | before | 283 | 1.078 | 1 | 2 | 0.922 | 42.0 | 50.7 |
| Robot | after | 292 | 1.062 | 1 | 2 | 0.938 | 42.4 | 50.6 |
| Langu | before | 277 | 1.058 | 1 | 2 | 0.942 | 42.9 | 50.5 |
| Langu | after | 253 | 1.067 | 1 | 2 | 0.933 | 42.7 | 50.3 |
| all | before | 560 | 1.068 | 1 | 2 | 0.932 | 42.4 | 50.7 |
| all | after | 545 | 1.064 | 1 | 2 | 0.936 | 42.5 | 50.5 |

Pi pieces per decision (ms, median over all decisions): npu_now / npu_prev / head, and client round trip
- before: npu_now 15.7, npu_prev 19.2, head 26.7, rtt 70.4 (p95 121.6)
- after: npu_now 15.7, npu_prev 19.2, head 26.7, rtt 70.0 (p95 115.1)

## A3 throughput (30 cells, one episode each)

- before: chain wall 327.9 s for 30 cells = 10.9 s per episode (throughput); in-process time per episode mean 71.4 s (median 63.9, max 112.9)
- after: chain wall 336.3 s for 30 cells = 11.2 s per episode (throughput); in-process time per episode mean 72.0 s (median 63.1, max 113.2)
