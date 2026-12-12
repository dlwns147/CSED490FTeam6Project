# E-0037 anatomy of F3 place failures (measurement; E-0034 F3 v10 traces: 10 tasks x 10 eps per arm, inits 5-14, seed 8000+100*task)

Receptacle pose per step is not in the logs; it was reconstructed exactly from the seeded belt RNG (code/recon.py); validation: reconstructed final offset equals the logged `roff` in 300/300 E-0034 and 80/80 E-0036 episodes (code/val_recon.py); y0 = logged final rec y minus roff, x constant. Receptacle moves along world y at <= 10 cm/s within +-10 cm, random reversals (mean run 1 s), and STOPS for good at the first release after lift (env rule, rt_eval_e36.py:800). Offsets: along = hand_y - rec_y signed by receptacle velocity (+ = hand ahead in its direction of motion), across = hand_x - rec_x.

## 0. Outcomes (60 s)
| arm | task | ok/10 |
|--|--|--|
| OURS | 0 | 4/10 |
| OURS | 1 | 5/10 |
| OURS | 2 | 4/10 |
| OURS | 3 | 7/10 |
| OURS | 4 | 6/10 |
| OURS | 5 | 2/10 |
| OURS | 6 | 9/10 |
| OURS | 7 | 3/10 |
| OURS | 8 | 4/10 |
| OURS | 9 | 6/10 |
| OURS | all | 50/100 |
| PI0 | 0 | 7/10 |
| PI0 | 1 | 9/10 |
| PI0 | 2 | 6/10 |
| PI0 | 3 | 8/10 |
| PI0 | 4 | 9/10 |
| PI0 | 5 | 5/10 |
| PI0 | 6 | 6/10 |
| PI0 | 7 | 6/10 |
| PI0 | 8 | 5/10 |
| PI0 | 9 | 7/10 |
| PI0 | all | 68/100 |
| TV | 0 | 7/10 |
| TV | 1 | 10/10 |
| TV | 2 | 5/10 |
| TV | 3 | 5/10 |
| TV | 4 | 9/10 |
| TV | 5 | 3/10 |
| TV | 6 | 6/10 |
| TV | 7 | 9/10 |
| TV | 8 | 1/10 |
| TV | 9 | 7/10 |
| TV | all | 62/100 |

## 1. Place-phase offset vs receptacle velocity (steps after lift, before first lifted release, receptacle moving; 1 sample per step)
Model: along_off = a + b*vy  (vy = signed receptacle y-velocity, m/s; b in s = lag; b>0: hand trails the receptacle by b s). Also mean |along|, |across|, and mean along when |v|=0.10 m/s.
| arm | n steps | n eps | a (m) | b (s) | corr(along_y, vy) | mean abs y-offset (m) | mean abs x-offset (m) |
|--|--|--|--|--|--|--|--|
| OURS | 4967 | 90 | -0.072 | -0.14 | -0.10 | 0.125 | 0.096 |
| PI0 | 5660 | 90 | -0.069 | -0.17 | -0.10 | 0.122 | 0.083 |
| TV | 16939 | 79 | -0.060 | -0.03 | -0.02 | 0.113 | 0.152 |

Per task, same regression (b in s; n steps):
| arm | t0 | t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|--|--|--|--|--|--|--|--|--|--|--|
| OURS | -0.14 (327) | -0.03 (439) | -0.01 (702) | -0.06 (336) | -0.08 (806) | -0.15 (412) | -0.21 (475) | -0.20 (763) | +0.21 (23) | -0.23 (684) |
| PI0 | -0.09 (352) | -0.09 (608) | -0.01 (833) | -0.12 (495) | -0.11 (891) | -0.64 (498) | -0.21 (536) | -0.08 (781) | -0.03 (45) | -0.16 (621) |
| TV | -0.04 (996) | -0.04 (1530) | -0.01 (5101) | -0.09 (1432) | -0.08 (2222) | -0.03 (418) | -0.05 (1493) | +0.00 (2517) | n/a (0) | -0.04 (1230) |

## 2. Releases (closed->open gripper command)
lifted = target lifted earlier in the episode (t > t_lift). "1st lifted" = the release that stops the receptacle. Landing: object xy offset to receptacle at release, at contact (first step after release with object z-velocity ~0 and z within 1.5 cm of its minimum over the next 40 steps) and +20 steps.

| arm | episodes | eps with >=1 release | releases/ep mean | lifted releases/ep (mean; among eps with lift) | pre-lift releases (drops) total | eps with >=2 lifted releases |
|--|--|--|--|--|--|--|
| OURS | 100 | 67 | 13.38 | 13.23 | 28 | 56 |
| PI0 | 100 | 56 | 7.73 | 7.71 | 2 | 45 |
| TV | 100 | 49 | 3.26 | 2.99 | 36 | 38 |

Per task: mean releases/episode (all | lifted):
| arm | t0 | t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|--|--|--|--|--|--|--|--|--|--|--|
| OURS | 17.2 \| 17.2 | 9.0 \| 9.0 | 17.3 \| 17.3 | 8.6 \| 8.5 | 6.5 \| 6.5 | 27.9 \| 25.2 | 2.1 \| 2.1 | 15.0 \| 15.0 | 18.2 \| 18.2 | 12.0 \| 12.0 |
| PI0 | 9.9 \| 9.8 | 4.4 \| 4.4 | 8.1 \| 8.0 | 4.3 \| 4.3 | 1.1 \| 1.1 | 17.5 \| 17.5 | 9.6 \| 9.6 | 9.6 \| 9.6 | 10.6 \| 10.6 | 2.2 \| 2.2 |
| TV | 2.6 \| 2.5 | 0.1 \| 0.1 | 1.4 \| 1.4 | 5.2 \| 5.2 | 0.7 \| 0.7 | 6.9 \| 3.4 | 2.9 \| 2.9 | 1.0 \| 1.0 | 9.3 \| 9.3 | 2.5 \| 2.5 |

Receptacle state at each lifted release, by arm (counts; first lifted release is always while moving unless gripper-open happened with receptacle at range end):
| arm | state | n | mean hand-rec offset (m) | mean obj-rec at release (m) | mean obj displacement release->contact (m) | mean obj-rec at contact (m) | mean obj-rec +20 (m) |
|--|--|--|--|--|--|--|--|
| OURS | moving: <=0.5s after reversal | 43 | 0.095 | 0.091 | 0.001 | 0.091 | 0.087 |
| OURS | moving: steady | 13 | 0.166 | 0.155 | 0.001 | 0.155 | 0.147 |
| OURS | rest(after 1st lifted release) | 1254 | 0.192 | 0.196 | 0.001 | 0.196 | 0.196 |
| PI0 | moving: <=0.5s after reversal | 25 | 0.112 | 0.110 | 0.005 | 0.107 | 0.104 |
| PI0 | moving: steady | 24 | 0.115 | 0.120 | 0.003 | 0.120 | 0.113 |
| PI0 | rest(after 1st lifted release) | 722 | 0.234 | 0.247 | 0.001 | 0.247 | 0.247 |
| TV | moving: <=0.5s after reversal | 18 | 0.160 | 0.164 | 0.009 | 0.170 | 0.169 |
| TV | moving: steady | 11 | 0.106 | 0.121 | 0.006 | 0.117 | 0.117 |
| TV | rest(after 1st lifted release) | 261 | 0.172 | 0.272 | 0.000 | 0.271 | 0.272 |

First lifted release of each episode (receptacle moving or at end, n per arm): landing displacement relative to receptacle motion. `disp_along` = object y displacement release->contact, signed by receptacle direction (+ = object travels with receptacle direction); receptacle itself stops at release.
| arm | n | hand-rec offset (m) | along offset (m) | across (m) | obj-rec at release | obj-rec at contact | obj displacement (m) | disp_along mean (m) | corr(obj-rec at contact, speed) |
|--|--|--|--|--|--|--|--|--|--|
| OURS | 64 | 0.124 | +0.012 | 0.069 | 0.150 | 0.150 | 0.002 | -0.000 | -0.59 |
| PI0 | 55 | 0.130 | +0.009 | 0.082 | 0.162 | 0.161 | 0.004 | +0.000 | -0.52 |
| TV | 45 | 0.138 | +0.027 | 0.103 | 0.207 | 0.208 | 0.005 | +0.001 | -0.38 |

## 3-4. Successes and failures by receptacle state at the first lifted release; opportunity
Failure = not ok at 60 s. Rest after first lifted release = receptacle is stationary from then on (env rule), so "the receptacle rested" in a failure equals "the head released once while holding the lifted object" and had the remaining steps with a motionless receptacle.

| arm | outcome | eps | with a lifted release | 1st lifted release state moving (steady / <=0.5s after reversal / at range end) | median steps from 1st lifted release to end | eps with a closed-gripper again after release (re-grasp attempt) | eps never lifted |
|--|--|--|--|--|--|--|--|
| OURS | success | 50 | 16 | 7 / 9 / 0 | 94 | 10 | 0 |
| OURS | fail | 50 | 49 | 11 / 38 / 0 | 1093 | 48 | 1 |
| PI0 | success | 68 | 27 | 16 / 11 / 0 | 96 | 20 | 0 |
| PI0 | fail | 32 | 32 | 14 / 18 / 0 | 1090 | 31 | 0 |
| TV | success | 62 | 13 | 4 / 9 / 0 | 250 | 12 | 0 |
| TV | fail | 38 | 34 | 17 / 17 / 0 | 885 | 33 | 3 |

Success/failure by task and arm: (success with release while receptacle moving / total success) and failure tallies:
| arm | task | ok | fail | fail: lifted+released (receptacle then at rest) | fail: lifted, never released (held to timeout) | fail: never lifted | fail: >=2 lifted releases |
|--|--|--|--|--|--|--|--|
| OURS | 0 | 4 | 6 | 6 | 0 | 0 | 6 |
| OURS | 1 | 5 | 5 | 5 | 0 | 0 | 5 |
| OURS | 2 | 4 | 6 | 6 | 0 | 0 | 6 |
| OURS | 3 | 7 | 3 | 3 | 0 | 0 | 3 |
| OURS | 4 | 6 | 4 | 4 | 0 | 0 | 3 |
| OURS | 5 | 2 | 8 | 7 | 0 | 1 | 7 |
| OURS | 6 | 9 | 1 | 1 | 0 | 0 | 1 |
| OURS | 7 | 3 | 7 | 7 | 0 | 0 | 7 |
| OURS | 8 | 4 | 6 | 6 | 0 | 0 | 6 |
| OURS | 9 | 6 | 4 | 4 | 0 | 0 | 4 |
| PI0 | 0 | 7 | 3 | 3 | 0 | 0 | 3 |
| PI0 | 1 | 9 | 1 | 1 | 0 | 0 | 1 |
| PI0 | 2 | 6 | 4 | 4 | 0 | 0 | 4 |
| PI0 | 3 | 8 | 2 | 2 | 0 | 0 | 2 |
| PI0 | 4 | 9 | 1 | 1 | 0 | 0 | 1 |
| PI0 | 5 | 5 | 5 | 5 | 0 | 0 | 5 |
| PI0 | 6 | 6 | 4 | 4 | 0 | 0 | 4 |
| PI0 | 7 | 6 | 4 | 4 | 0 | 0 | 4 |
| PI0 | 8 | 5 | 5 | 5 | 0 | 0 | 5 |
| PI0 | 9 | 7 | 3 | 3 | 0 | 0 | 2 |
| TV | 0 | 7 | 3 | 3 | 0 | 0 | 3 |
| TV | 1 | 10 | 0 | 0 | 0 | 0 | 0 |
| TV | 2 | 5 | 5 | 4 | 1 | 0 | 3 |
| TV | 3 | 5 | 5 | 5 | 0 | 0 | 5 |
| TV | 4 | 9 | 1 | 1 | 0 | 0 | 1 |
| TV | 5 | 3 | 7 | 4 | 0 | 3 | 4 |
| TV | 6 | 6 | 4 | 4 | 0 | 0 | 4 |
| TV | 7 | 9 | 1 | 1 | 0 | 0 | 1 |
| TV | 8 | 1 | 9 | 9 | 0 | 0 | 9 |
| TV | 9 | 7 | 3 | 3 | 0 | 0 | 2 |

What the head did in failures after the receptacle stopped (steps after 1st lifted release): fraction of steps gripper closed, mean hand-rec xy distance at the end of the first 40 steps (2 s) and at episode end, fraction of eps where object ends within 0.08 m of rec but not ok.
| arm | fail eps with lifted release | steps at rest (median) | frac steps gripper closed | hand-rec dist @2 s (m) | hand-rec dist @end (m) | obj-rec dist @end (m) | eps obj within 0.08 of rec at end |
|--|--|--|--|--|--|--|--|
| OURS | 49 | 1092 | 0.36 | 0.136 | 0.216 | 0.185 | 18 |
| PI0 | 32 | 1090 | 0.28 | 0.184 | 0.226 | 0.242 | 14 |
| TV | 34 | 884 | 0.50 | 0.189 | 0.148 | 0.235 | 11 |

Success release geometry (the release that precedes t_ok; receptacle state at that release):
| arm | n success | released while moving (<= at 1st lifted release) | at rest (a later release) | mean speed of receptacle at release (m/s) | mean hand-rec offset (m) | mean along (m) | mean obj-rec at release (m) | mean obj displacement (m) | t_ok-t_lift median (steps) |
|--|--|--|--|--|--|--|--|--|--|
| OURS | 50 | 6 | 9 | 0.040 | 0.063 | +0.026 | 0.049 | 0.001 | 63 |
| PI0 | 68 | 9 | 14 | 0.039 | 0.069 | -0.002 | 0.047 | 0.001 | 68 |
| TV | 62 | 4 | 7 | 0.036 | 0.074 | +0.034 | 0.084 | 0.001 | 190 |

Success moment (step t_ok): gripper command at t_ok, whether the receptacle was still moving (no lifted release yet), hand-rec and obj-rec offsets at t_ok, speed of receptacle:
| arm | n success | success with gripper closed (held) & receptacle moving | gripper open, receptacle moving (release at t_ok-ish) | gripper open after earlier release (receptacle at rest) | closed, receptacle at rest | mean obj-rec at t_ok (m) | mean hand-rec at t_ok (m) |
|--|--|--|--|--|--|--|--|
| OURS | 50 | 34 | 0 | 9 | 7 | 0.022 | 0.048 |
| PI0 | 68 | 41 | 0 | 17 | 10 | 0.024 | 0.051 |
| TV | 62 | 49 | 0 | 4 | 9 | 0.025 | 0.042 |

Success moment by task (held-and-moving / released-moving / rest-open / rest-closed):
| arm | t0 | t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|--|--|--|--|--|--|--|--|--|--|--|
| OURS | 3/0/1/0 | 3/0/2/0 | 3/0/0/1 | 5/0/0/2 | 4/0/1/1 | 2/0/0/0 | 6/0/3/0 | 2/0/0/1 | 1/0/1/2 | 5/0/1/0 |
| PI0 | 5/0/1/1 | 4/0/4/1 | 6/0/0/0 | 7/0/1/0 | 8/0/1/0 | 3/0/1/1 | 3/0/2/1 | 1/0/4/1 | 0/0/1/4 | 4/0/2/1 |
| TV | 7/0/0/0 | 9/0/0/1 | 4/0/0/1 | 5/0/0/0 | 8/0/0/1 | 2/0/0/1 | 5/0/0/1 | 7/0/0/2 | 0/0/0/1 | 2/0/4/1 |

First lifted release: obj-rec offset at contact (m) by outcome:
| arm | outcome | n | mean | median | frac <=0.04 | frac >0.08 |
|--|--|--|--|--|--|--|
| OURS | success | 15 | 0.058 | 0.048 | 0.27 | 0.13 |
| OURS | fail | 49 | 0.178 | 0.118 | 0.04 | 0.59 |
| PI0 | success | 23 | 0.059 | 0.045 | 0.43 | 0.22 |
| PI0 | fail | 32 | 0.234 | 0.095 | 0.16 | 0.56 |
| TV | success | 11 | 0.099 | 0.083 | 0.27 | 0.55 |
| TV | fail | 34 | 0.244 | 0.159 | 0.06 | 0.76 |

## 5. Example timelines (every 10 steps = 0.5 s from lift to 40 steps after 1st release; along/across hand-rec offset in m, vy receptacle m/s, g gripper command)

### OURS: fail, released while moving: task 5 ep 0 ok=False t_lift=45 first lifted release step=92 T=1200
`t | along | across | vy | g | obj-rec(m)`
`45 | -0.055 | -0.267 | +0.10 | +1.0 | 0.234`
`55 | -0.111 | -0.233 | +0.10 | +1.0 | 0.216`
`65 | +0.048 | -0.149 | -0.10 | +1.0 | 0.113`
`75 | +0.005 | -0.028 | -0.10 | +1.0 | 0.019`
`85 | -0.046 | +0.018 | +0.10 | +1.0 | 0.066`
`95 | -0.071 | -0.017 | +0.00 | -1.0 | 0.056`
`105 | -0.061 | -0.005 | +0.00 | -1.0 | 0.051`
`115 | -0.072 | -0.001 | +0.00 | -1.0 | 0.051`
`125 | -0.086 | +0.004 | +0.00 | -1.0 | 0.051`

### OURS: success: task 6 ep 1 ok=True t_lift=63 first lifted release step=140 T=154
`t | along | across | vy | g | obj-rec(m)`
`63 | -0.301 | +0.048 | +0.10 | +1.0 | 0.343`
`73 | +0.304 | +0.034 | -0.10 | +1.0 | 0.350`
`83 | +0.159 | -0.003 | -0.10 | +1.0 | 0.206`
`93 | +0.007 | -0.018 | -0.10 | +1.0 | 0.057`
`103 | -0.094 | -0.007 | -0.10 | +1.0 | 0.050`
`113 | +0.094 | -0.015 | +0.10 | +1.0 | 0.056`
`123 | +0.083 | -0.014 | +0.10 | +1.0 | 0.050`
`133 | -0.003 | +0.009 | +0.10 | +1.0 | 0.043`
`143 | -0.021 | +0.010 | +0.00 | -0.9 | 0.061`

### OURS: fail, never released / never lifted: task 5 ep 5 ok=False t_lift=None first lifted release step=None T=1200
`t | along | across | vy | g | obj-rec(m)`
`0 | +0.214 | +0.015 | -0.10 | -1.0 | 0.036`
`10 | +0.102 | +0.065 | -0.10 | -1.0 | 0.008`
`20 | -0.015 | +0.117 | -0.10 | -1.0 | 0.055`
`30 | -0.026 | +0.064 | +0.10 | -1.0 | 0.008`
`40 | +0.045 | +0.034 | -0.10 | +1.0 | 0.027`
`50 | -0.012 | +0.036 | -0.10 | +1.0 | 0.086`
`60 | +0.005 | +0.037 | +0.10 | -0.9 | 0.080`
`70 | +0.020 | -0.023 | +0.10 | +0.9 | 0.092`
`80 | -0.021 | -0.023 | +0.10 | +1.0 | 0.103`
`90 | -0.011 | +0.001 | -0.10 | +1.0 | 0.107`
`100 | +0.037 | +0.068 | +0.10 | +1.0 | 0.119`
`110 | -0.050 | +0.169 | -0.10 | +1.0 | 0.119`
`120 | +0.014 | +0.281 | +0.10 | +1.0 | 0.107`
`130 | +0.012 | +0.296 | -0.10 | +1.0 | 0.105`
`140 | +0.005 | +0.249 | +0.10 | -1.0 | 0.110`
`150 | -0.042 | +0.253 | +0.10 | -1.0 | 0.103`

### PI0: fail, released while moving: task 6 ep 4 ok=False t_lift=62 first lifted release step=106 T=1200
`t | along | across | vy | g | obj-rec(m)`
`62 | +0.259 | +0.061 | -0.10 | +1.0 | 0.304`
`72 | +0.158 | +0.051 | -0.10 | +1.0 | 0.205`
`82 | -0.028 | +0.025 | +0.10 | +1.0 | 0.077`
`92 | +0.006 | +0.024 | +0.10 | +1.0 | 0.043`
`102 | -0.048 | +0.005 | +0.10 | +1.0 | 0.102`
`112 | -0.054 | +0.007 | +0.00 | -1.0 | 0.112`
`122 | -0.031 | +0.008 | +0.00 | +1.0 | 0.090`
`132 | -0.018 | +0.005 | +0.00 | -1.0 | 0.087`
`142 | -0.021 | +0.003 | +0.00 | -1.0 | 0.087`

### PI0: success: task 6 ep 5 ok=True t_lift=61 first lifted release step=112 T=208
`t | along | across | vy | g | obj-rec(m)`
`61 | -0.306 | +0.064 | +0.10 | +1.0 | 0.345`
`71 | +0.241 | +0.056 | -0.10 | +1.0 | 0.289`
`81 | +0.098 | +0.033 | -0.10 | +1.0 | 0.146`
`91 | -0.023 | +0.014 | +0.10 | +1.0 | 0.070`
`101 | -0.086 | +0.018 | -0.10 | +1.0 | 0.055`
`111 | -0.137 | +0.003 | -0.10 | +1.0 | 0.093`
`121 | +0.125 | +0.002 | +0.00 | -1.0 | 0.083`
`131 | +0.119 | +0.001 | +0.00 | -1.0 | 0.082`
`141 | +0.103 | +0.006 | +0.00 | -1.0 | 0.082`
`151 | +0.098 | +0.007 | +0.00 | -1.0 | 0.082`

### PI0: fail, never released / never lifted: none

### TV: fail, released while moving: task 6 ep 0 ok=False t_lift=209 first lifted release step=355 T=1200
`t | along | across | vy | g | obj-rec(m)`
`209 | -0.331 | +0.028 | +0.10 | +1.0 | 0.372`
`219 | +0.362 | +0.026 | -0.10 | +1.0 | 0.404`
`229 | -0.359 | +0.031 | +0.10 | +1.0 | 0.402`
`239 | +0.339 | +0.033 | -0.10 | +1.0 | 0.382`
`249 | +0.224 | +0.027 | -0.10 | +1.0 | 0.269`
`259 | -0.232 | +0.019 | +0.10 | +1.0 | 0.278`
`269 | +0.232 | +0.019 | -0.10 | +1.0 | 0.278`
`279 | +0.161 | +0.013 | -0.10 | +1.0 | 0.206`
`289 | +0.009 | -0.012 | -0.10 | +1.0 | 0.055`
`299 | -0.053 | -0.015 | +0.10 | +1.0 | 0.099`
`309 | -0.103 | -0.015 | +0.10 | +1.0 | 0.148`
`319 | +0.050 | -0.010 | -0.10 | +1.0 | 0.095`
`329 | -0.009 | -0.007 | -0.10 | +1.0 | 0.035`
`339 | -0.062 | -0.002 | -0.10 | +1.0 | 0.019`
`349 | +0.105 | -0.002 | +0.10 | +1.0 | 0.062`
`359 | +0.098 | -0.013 | +0.00 | -1.0 | 0.055`

### TV: success: task 7 ep 5 ok=True t_lift=171 first lifted release step=386 T=1002
`t | along | across | vy | g | obj-rec(m)`
`171 | +0.373 | -0.324 | -0.10 | +1.0 | 0.520`
`181 | +0.319 | -0.298 | -0.10 | +1.0 | 0.463`
`191 | +0.317 | -0.293 | -0.10 | +1.0 | 0.465`
`201 | +0.337 | -0.293 | -0.10 | +1.0 | 0.480`
`211 | +0.248 | -0.256 | -0.10 | +1.0 | 0.389`
`221 | +0.153 | -0.199 | -0.10 | +1.0 | 0.282`
`231 | -0.163 | -0.193 | +0.10 | +1.0 | 0.284`
`241 | -0.209 | -0.190 | +0.10 | +1.0 | 0.316`
`251 | +0.081 | -0.121 | -0.10 | +1.0 | 0.173`
`261 | -0.071 | -0.094 | +0.10 | +1.0 | 0.147`
`271 | -0.080 | -0.092 | +0.10 | +1.0 | 0.153`
`281 | -0.096 | -0.068 | +0.10 | +1.0 | 0.152`
`291 | -0.054 | -0.015 | +0.10 | +1.0 | 0.094`
`301 | +0.008 | -0.004 | -0.10 | +1.0 | 0.046`
`311 | +0.038 | -0.004 | -0.10 | +1.0 | 0.075`
`321 | -0.070 | +0.007 | -0.10 | +1.0 | 0.035`

### TV: fail, never released / never lifted: task 5 ep 3 ok=False t_lift=None first lifted release step=None T=1200
`t | along | across | vy | g | obj-rec(m)`
`0 | +0.181 | -0.270 | -0.10 | -1.0 | 0.291`
`10 | +0.171 | -0.270 | -0.10 | -1.0 | 0.290`
`20 | +0.130 | -0.270 | -0.10 | -1.0 | 0.292`
`30 | -0.078 | -0.253 | +0.10 | -1.0 | 0.297`
`40 | -0.077 | -0.195 | +0.10 | -1.0 | 0.290`
`50 | -0.125 | -0.189 | +0.10 | -1.0 | 0.292`
`60 | -0.175 | -0.189 | +0.10 | -1.0 | 0.303`
`70 | -0.167 | -0.153 | +0.10 | -1.0 | 0.313`
`80 | -0.122 | -0.161 | +0.10 | -1.0 | 0.300`
`90 | +0.152 | -0.163 | -0.10 | -1.0 | 0.309`
`100 | +0.095 | -0.175 | -0.10 | -1.0 | 0.295`
`110 | +0.041 | -0.236 | -0.10 | -1.0 | 0.292`
`120 | -0.009 | -0.246 | -0.10 | -1.0 | 0.296`
`130 | +0.020 | -0.247 | +0.10 | -1.0 | 0.297`
`140 | -0.022 | -0.265 | +0.10 | +1.0 | 0.309`
`150 | +0.011 | -0.264 | -0.10 | +1.0 | 0.309`

## 6. Data gaps
- Per-step receptacle pose was never logged; it is reconstructed (exact for offset; y0 from final position, which can differ from the start if the receptacle was pushed after release; no effect before the first release).
- Receptacle yaw/z, hand orientation, per-decision logits/margins not in these traces (no signals for pi0.5 at the decision level beyond the gripper command).
- Contact time is estimated from object z (no contact flags logged).
- E-0034 traces: inits 5-14 (10 per task); no E-0035 F3 base traces used.
- No re-run was needed for items 1-4.