# Facts (each with its file; gs09 simulation unless "board")
Goal D2 criterion: board-measured head-to-head on dynamic tasks against TurboVLA and pi0.5 at their deployment timing: throughput and success at 60 s, task-cluster intervals, all arms on one chain. Not met. No dynamic number exists from the board.
Goal D1 criterion: board-measured success above the incumbent on a harder benchmark, with an audited sim screen. Not met. Incumbent: t2_ours_para_t, 187/210 on the board LIBERO-Plus cells (predecessor 172/210; E-0029).
Goal D3 criterion: one novel idea, mechanism audited, board-confirmed. Not met; scout batches 1-11 adopted none. Math target: none.
User direction G-10: target motion should continue until the success check. Not met by the present belt (a touched bowl moves about 1 cm/s).

- E-0033 (no audit): without a deadline a 1.2 s stop-and-think copy of our head matches or beats the 50 ms one on displaced / moving-receptacle tasks; with a 20 s deadline ours leads.
- E-0034 (no audit): throughput ratio ours / TurboVLA 1.23 [0.82, 1.76] and 0.83 [0.48, 1.49].
- E-0036 (probe, dropped): releases are off target (about 1/3 within 8 cm of the moving receptacle); postponing them changed nothing.
- E-0038 (audit pass, 97 units, 5 tasks, bowl moves 10 cm/s with random reversals until touched): success moving OURS 89, TurboVLA 80, pi0.5 91; at speed 0 OURS 97, TurboVLA 95. Motion effect difference +6.7 pp [-28.0, +41.5], carried by one task. Throughput ratio ours / TurboVLA 3.17 [2.69, 3.74] at speed 0, 2.71 [0.98, 7.68] moving.
- E-0038: head N, trained with pi0.5 labels on dynamic states, vs the incumbent, moving: +1.1 pp [-7.1, +9.2].
- E-0039 (audit pass, 150 units): removing the 1.2 s hold does not restore moving first grasps: A = -13.3 pp [-24.0, -2.7] ours, -6.0 [-16.0, +3.3] TurboVLA. First grasps moving vs still: ours async 110 vs 150, TurboVLA paused 87 vs 133 of 150. 60 s success hardly differs between timings.
- E-0039 audit section 4 (post hoc): hands follow a partial average of past bowl positions (our weights over the last 5 observations sum to about 0.55; 1 = full tracking). Rough model, not a test: full tracking of the last observation would raise our async first grasps from 73 to 77%, hitting it exactly to 86%.
- E-0040 (board, unfinished sanity): our head on the board with the simulated moving bowl, median decision 54-63 ms, so 2 control steps per decision against 1 step in 93% of sim decisions; 2/2 moving and 2/2 still episodes succeeded.
- TurboVLA on the Pi CPU takes about 1.2 s per decision (README). pi0.5 does not run on the Pi; its timing is 120.7 ms on an RTX 3090 (E-0033 results/latency).
- E-0032 (audited hold): LIBERO-10 recovery data, -1.9 pp [-10.7, +7.1] against the control fine-tune.
- E-0027 (audited hold): pi0.5 solves 5 of 8 board Robot-init failures of the predecessor head.
- E-0021 (audited promote): with object positions crossed, named first lift pi0.5 22/100, our earlier head 5/100, TurboVLA 0/100.
Ruled out: the pause as the cause of missed moving grasps (E-0039); release postponement (E-0036); auxiliary target-position loss (E-0014).
