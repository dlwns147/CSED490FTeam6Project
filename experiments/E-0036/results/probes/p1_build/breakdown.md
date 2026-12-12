# E-0036 breakdown (descriptive; numbers computed by code/analyze.py)


## F3

| task | n E8 | succ E8 | n RC | succ RC | diff |
|--|--|--|--|--|--|
| 0 | 4 | 0.75 | 4 | 0.50 | -0.25 |
| 1 | 4 | 0.25 | 4 | 0.25 | +0.00 |
| 2 | 4 | 0.50 | 4 | 0.50 | +0.00 |
| 3 | 4 | 1.00 | 4 | 0.75 | -0.25 |
| 4 | 4 | 0.00 | 4 | 0.00 | +0.00 |
| 5 | 4 | 0.50 | 4 | 0.50 | +0.00 |
| 6 | 4 | 0.25 | 4 | 0.25 | +0.00 |
| 7 | 4 | 0.25 | 4 | 0.50 | +0.25 |
| 8 | 4 | 0.75 | 4 | 0.75 | +0.00 |
| 9 | 4 | 0.75 | 4 | 0.75 | +0.00 |

| arm | n | success | failure phase (grasp/carry/place) | decisions/ep | decisions with open postponed by E8 / ep | extended / ep | mean exec prefix | releases/ep | releases lifted | release off20>0.08 m | median off(tgt,rec) at release |
|--|--|--|--|--|--|--|--|--|--|--|--|
| E8 | 40 | 0.500 | 0/0/20 | 86.8 | 3.77 | 0.00 | 9.07 | 15.80 | 631 | 409/614 | 0.123 |
| RC | 40 | 0.475 | 0/0/21 | 89.8 | 3.67 | 3.67 | 9.21 | 17.65 | 705 | 438/686 | 0.108 |
