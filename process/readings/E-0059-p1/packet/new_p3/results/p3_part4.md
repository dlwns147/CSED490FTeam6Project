## adapted TurboVLA (rival) (g359): runner args {'policy': 'remote', 'E': 12, 'd': 24, 'mode': 'sync', 'dauto': 1, 'seed': 5000, 'init0': 0, 'eps': 1, 'nfe': 8}
- episodes 210; ok 166; t = acts + holds in 210 of 210; max acts 280; max ticks 883
- successes: acts min/median/max 72/108/264; ticks median 334 (holds median 226); success with acts >= 280: 0; success with t_ok != t: 0
- failures: acts == 280: 44 of 44; ticks min/median/max 878/880/883; failures with acts < 280: 0
- ticks per executed action: mean 3.16; holds per decision (holds/ninf) mean 25.06
- rescored: success = ok and executed actions <= 280: 166 (recorded 166); success = ok and ticks <= 282: 14; ok and ticks <= 880: 166
## ours (g379): runner args {'policy': 'pi', 'E': 8, 'd': 2, 'mode': 'async', 'dauto': 1, 'seed': 5000, 'init0': 0, 'eps': 1, 'nfe': 4}
- episodes 210; ok 187; t = acts + holds in 210 of 210; max acts 280; max ticks 282
- successes: acts min/median/max 72/105/244; ticks median 107 (holds median 2); success with acts >= 280: 0; success with t_ok != t: 0
- failures: acts == 280: 23 of 23; ticks min/median/max 282/282/282; failures with acts < 280: 0
- ticks per executed action: mean 1.02; holds per decision (holds/ninf) mean 0.12
- rescored: success = ok and executed actions <= 280: 187 (recorded 187); success = ok and ticks <= 282: 187; ok and ticks <= 880: 187
- rule "recorded / executed actions <= 280": ours 187, rival 166, both 158, only ours 29, only rival 8, neither 15, lead +10.0 points
- rule "ticks <= 282": ours 187, rival 14, both 14, only ours 173, only rival 0, neither 23, lead +82.4 points
- cells both solve (158): median executed actions ours 100, rival 108; median ticks ours 102, rival 334; median first-success ticks ours 102, rival 334
- g359: decisions per episode median 10; executed actions per decision median 11.7; stored delay (steps) mean 25.00
- g379: decisions per episode median 14; executed actions per decision median 7.7; stored delay (steps) mean 1.45