## Step 1 counts (moving panel, 150 episodes per arm; speed 0 in the second block)

### mov

| arm | episodes | solved | release cmds | let-gos | stays | stays ended by hand | table | air | passes (cause ok) | episodes with a release | with >=1 stay | stays per release (max) | 2nd+ stays of one release | passes that are a 2nd+ stay of their release |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | 150 | 113 | 1682 | 1680 | 730 | 544 | 66 | 7 | 113 | 150 | 149 | 0.43 (8) | 292 | 42 |
| PI0 | 150 | 132 | 821 | 821 | 418 | 246 | 36 | 4 | 132 | 148 | 147 | 0.51 (8) | 151 | 46 |
| TV | 150 | 112 | 503 | 503 | 441 | 289 | 38 | 2 | 112 | 144 | 133 | 0.88 (14) | 225 | 35 |

### s0

| arm | episodes | solved | release cmds | let-gos | stays | stays ended by hand | table | air | passes (cause ok) | episodes with a release | with >=1 stay | stays per release (max) | 2nd+ stays of one release | passes that are a 2nd+ stay of their release |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OURS | 50 | 50 | 97 | 97 | 101 | 51 | 0 | 0 | 50 | 50 | 50 | 1.04 (5) | 28 | 13 |
| PI0 | 50 | 50 | 87 | 87 | 102 | 52 | 0 | 0 | 50 | 50 | 50 | 1.17 (9) | 34 | 9 |
| TV | 50 | 50 | 56 | 56 | 58 | 8 | 0 | 0 | 50 | 50 | 50 | 1.04 (4) | 7 | 4 |

## Registered rates reproduced (moving; per minute = 60 x solved / sum of episode seconds, failures 60 s)
- OURS mov: solved 113, seconds 3528.1000, rate 1.9217142371
- OURS s0: solved 50, seconds 385.2500, rate 7.7871512005
- PI0 mov: solved 132, seconds 2229.2500, rate 3.5527643826
- PI0 s0: solved 50, seconds 388.9000, rate 7.7140653124
- TV mov: solved 112, seconds 4791.7500, rate 1.4024103929
- TV s0: solved 50, seconds 934.7000, rate 3.2095859634

## Step 2 ceilings (moving)
Check: wsB <= first stay start in every episode with both: True
Check: wsB <= recorded success start in every solved episode: True
solved episodes without a recorded release (ours, pi0): [('OURS', 0), ('PI0', 0)]
episodes with a release but no opening (wsB None): [('OURS', 0), ('PI0', 0)]

### panel full (10 tasks)

| arm / credit | solved | seconds | rate /min | vs pi0.5 recorded (rate 3.5528) ratio [95%] | success diff pp [95%] |
|---|---|---|---|---|---|
| OURS recorded | 113 | 3528.1 | 1.922 | 0.54 [0.38, 0.77] | -12.7 [-22.7, -3.3] |
| OURS ceiling: every episode with a release succeeds at the first lifted opening | 150 | 838.0 | 10.740 | 3.02 [2.00, 4.55] | +12.0 [+4.7, +20.7] |
| OURS ceiling, stricter: at the first stay start | 149 | 939.4 | 9.517 | 2.68 [1.72, 4.14] | +11.3 [+4.0, +20.0] |
| OURS only solved episodes move earlier | 113 | 2848.7 | 2.380 | 0.67 [0.44, 1.00] | -12.7 [-22.7, -3.3] |
| OURS time before first release alone (success at the release command) | 150 | 800.5 | 11.244 | 3.16 [2.08, 4.78] | +12.0 [+4.7, +20.7] |
| PI0 recorded | 132 | 2229.2 | 3.553 | 1.00 [1.00, 1.00] | +0.0 [+0.0, +0.0] |
| PI0 ceiling: every episode with a release succeeds at the first lifted opening | 148 | 983.0 | 9.034 | 2.54 [1.65, 4.02] | +10.7 [+4.0, +19.3] |
| PI0 ceiling, stricter: at the first stay start | 147 | 1101.1 | 8.010 | 2.25 [1.50, 3.55] | +10.0 [+3.3, +18.7] |
| PI0 only solved episodes move earlier | 132 | 1855.4 | 4.269 | 1.20 [1.09, 1.40] | +0.0 [+0.0, +0.0] |
| PI0 time before first release alone (success at the release command) | 148 | 940.9 | 9.438 | 2.66 [1.72, 4.21] | +10.7 [+4.0, +19.3] |

OURS ceiling / PI0 ceiling: 1.19 [1.02, 1.60]
OURS ceiling per task: t0: 13.86, t1: 10.33, t2: 11.39, t3: 12.26, t4: 8.51, t5: 12.45, t6: 10.69, t7: 9.43, t8: 11.28, t9: 9.38
PI0 recorded per task: t0: 1.46, t1: 2.59, t2: 8.49, t3: 3.89, t4: 2.59, t5: 3.96, t6: 6.88, t7: 3.10, t8: 3.25, t9: 7.66
OURS recorded per task: t0: 1.17, t1: 1.71, t2: 4.47, t3: 1.19, t4: 1.51, t5: 3.85, t6: 2.75, t7: 0.93, t8: 1.59, t9: 4.25

### panel no_task5 (9 tasks)

| arm / credit | solved | seconds | rate /min | vs pi0.5 recorded (rate 3.5129) ratio [95%] | success diff pp [95%] |
|---|---|---|---|---|---|
| OURS recorded | 100 | 3325.3 | 1.804 | 0.51 [0.35, 0.74] | -14.1 [-24.4, -4.4] |
| OURS ceiling: every episode with a release succeeds at the first lifted opening | 135 | 765.7 | 10.579 | 3.01 [1.92, 4.70] | +11.9 [+3.7, +21.5] |
| OURS ceiling, stricter: at the first stay start | 134 | 863.7 | 9.309 | 2.65 [1.65, 4.29] | +11.1 [+3.0, +20.7] |
| OURS only solved episodes move earlier | 100 | 2666.4 | 2.250 | 0.64 [0.41, 0.98] | -14.1 [-24.4, -4.4] |
| OURS time before first release alone (success at the release command) | 135 | 730.9 | 11.082 | 3.15 [2.00, 4.95] | +11.9 [+3.7, +21.5] |
| PI0 recorded | 119 | 2032.5 | 3.513 | 1.00 [1.00, 1.00] | +0.0 [+0.0, +0.0] |
| PI0 ceiling: every episode with a release succeeds at the first lifted opening | 133 | 910.5 | 8.764 | 2.49 [1.58, 4.10] | +10.4 [+3.0, +19.3] |
| PI0 ceiling, stricter: at the first stay start | 133 | 969.6 | 8.230 | 2.34 [1.51, 3.80] | +10.4 [+3.0, +19.3] |
| PI0 only solved episodes move earlier | 119 | 1671.4 | 4.272 | 1.22 [1.10, 1.44] | +0.0 [+0.0, +0.0] |
| PI0 time before first release alone (success at the release command) | 133 | 871.4 | 9.158 | 2.61 [1.65, 4.30] | +10.4 [+3.0, +19.3] |

OURS ceiling / PI0 ceiling: 1.21 [1.02, 1.66]
OURS ceiling per task: t0: 13.86, t1: 10.33, t2: 11.39, t3: 12.26, t4: 8.51, t6: 10.69, t7: 9.43, t8: 11.28, t9: 9.38
PI0 recorded per task: t0: 1.46, t1: 2.59, t2: 8.49, t3: 3.89, t4: 2.59, t6: 6.88, t7: 3.10, t8: 3.25, t9: 7.66
OURS recorded per task: t0: 1.17, t1: 1.71, t2: 4.47, t3: 1.19, t4: 1.51, t6: 2.75, t7: 0.93, t8: 1.59, t9: 4.25

## Time split (moving, seconds; registered episode time)

| arm | total s | before first release | first release -> success (solved) | after first release, timed out (failed with release) | no release (60 s) | solved without a recorded release |
|---|---|---|---|---|---|---|
| OURS | 3528.1 | 800.4 | 704.0 | 2023.7 | 0.0 | 0.0 |
| PI0 | 2229.2 | 820.9 | 411.6 | 876.8 | 120.0 | 0.0 |