# E-0058 p2 frozen run, final table (code/p2_read.py, read 2026-12-19 09:13; results only)

Released TurboVLA, released evaluator, release environment (p2.md A.1), ten tasks, inits 0-19, seed 7, bf16, 220 steps; 40 processes of 5 inits (one shim: the init offset). Denominator 200, every task 20.
```
task | release env (done/20, succ) | p1 ours 3.8.1 | p1 bare 2.3.7 | paired vs 3.8.1: lost/gained | vs bare 2.3.7: lost/gained
0 | 20/20, 20 | 19/20 | 10/20 | -0/+1 | -0/+10
1 | 20/20, 20 | 20/20 | 20/20 | -0/+0 | -0/+0
2 | 20/20, 20 | 18/20 | 16/20 | -0/+2 | -0/+4
3 | 20/20, 20 | 20/20 | 17/20 | -0/+0 | -0/+3
4 | 20/20, 20 | 20/20 | 18/20 | -0/+0 | -0/+2
5 | 20/20, 20 | 2/20 | 12/20 | -0/+18 | -0/+8
6 | 20/20, 20 | 20/20 | 20/20 | -0/+0 | -0/+0
7 | 20/20, 20 | 19/20 | 16/20 | -0/+1 | -0/+4
8 | 20/20, 20 | 18/20 | 8/20 | -0/+2 | -0/+12
9 | 20/20, 17 | 20/20 | 17/20 | -3/+0 | -2/+2
total release env 197 of 200 | p1 ours 3.8.1 total 176 | line: 179 of 200
2026-12-18 22:07:50,787 [INFO] task=9 episode=0 success=False running=0/1 0.0%
2026-12-18 22:33:17,930 [INFO] task=9 episode=1 success=False running=1/2 50.0%
2026-12-18 23:36:15,474 [INFO] task=9 episode=3 success=False running=2/4 50.0%
2026-12-18 23:58:33,138 [INFO] task=9 success_rate=0.6000 (3/5)
2026-12-18 23:58:33,139 [INFO] Final success rate: 0.6000 (3/5)
2026-12-18 23:58:33,139 [INFO] Saved result json: /SSD/dl_imp_vla/work/E-0058/rel/p2_f_t9_o15.json
```
Failures: task 9, slice of inits 15-19, episodes 0, 1 and 3 = inits 15, 16, 18; all three were successes in p1 under our stack. The run under the bare 2.3.7 swap and p1 used the same units. The pose study, what in the environment matters, and the shared path are in p3 (running).
