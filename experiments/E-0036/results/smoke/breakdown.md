# E-0036 breakdown (descriptive; numbers computed by code/analyze.py)


## F3

| task | n E8 | succ E8 | n RC | succ RC | diff |
|--|--|--|--|--|--|
| 0 | 2 | 0.50 | 2 | 0.50 | +0.00 |

| arm | n | success | failure phase (grasp/carry/place) | decisions/ep | decisions with open postponed by E8 / ep | extended / ep | mean exec prefix | releases/ep | releases lifted | release off20>0.08 m | median off(tgt,rec) at release |
|--|--|--|--|--|--|--|--|--|--|--|--|
| E8 | 2 | 0.500 | 0/0/1 | 97.5 | 7.00 | 0.00 | 9.08 | 19.00 | 38 | 33/36 | 0.133 |
| RC | 2 | 0.500 | 0/0/1 | 87.0 | 5.50 | 5.50 | 9.27 | 14.50 | 29 | 23/29 | 0.088 |

## static

| task | n E8 | succ E8 | n RC | succ RC | diff |
|--|--|--|--|--|--|
| 0 | 5 | 1.00 | 5 | 1.00 | +0.00 |

| arm | n | success | failure phase (grasp/carry/place) | decisions/ep | decisions with open postponed by E8 / ep | extended / ep | mean exec prefix | releases/ep | releases lifted | release off20>0.08 m | median off(tgt,rec) at release |
|--|--|--|--|--|--|--|--|--|--|--|--|
| E8 | 5 | 1.000 | 0/0/0 | 9.6 | 0.80 | 0.00 | 9.09 | 0.00 | 0 | 0/0 | nan |
| RC | 5 | 1.000 | 0/0/0 | 9.6 | 0.80 | 0.80 | 9.09 | 0.00 | 0 | 0/0 | nan |
