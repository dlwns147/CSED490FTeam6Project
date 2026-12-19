## Answer (computed by code/p5_read.py from the tables below; the rule for "may the switch be used" is mine, not the brief's: delays equal (chi-square p >= 0.05 for both policies) and every cell run gives the same outcome with and without the switch)
- delays (ticks) with vs without the switch: ours: share of 2-tick-or-longer delays draw 0.37, nodraw 0.11, recorded run 0.32, chi-square p 0.000328; outcome equal in every cell run: True
- **the switch may be used under this rule: no**

# E-0059 p5 — tables from the live board session (code/p5_read.py)

## Episodes (one process per episode; seconds: start = python up after the shell started it, policy = policy/model set-up, env = env build, reset, loop, end = after the loop to process exit; plan = seconds inside P.plan (all decisions); nondec = loop - plan)
| policy | cell | class | family | switch | ok (recorded) | acts | ticks (rec) | decisions (rec) | start | policy | env | reset | loop | plan | nondec loop | s/tick nondec | end | total | skipped/ticks stepped | render s | step s | load 1m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 15 | ordinary_success | Backg | draw | 1 (1) | 110 | 112 (76) | 14 (10) | 1.4 | 10.8 | 0.0 | 8.9 | 63.0 | 1.3 | 61.7 | 0.550 | 1.5 | 85.5 | 0/0 | 0.0 | 61.5 | 13.1 |
| ours | 15 | ordinary_success | Backg | nodraw | 1 (1) | 77 | 79 (76) | 10 (10) | 1.4 | 10.9 | 0.0 | 8.9 | 25.1 | 0.9 | 24.2 | 0.306 | 1.4 | 47.7 | 49/79 | 13.1 | 24.1 | 13.8 |
| ours | 95 | ours_fails_to_limit | Backg | draw | 0 (0) | 280 | 282 (282) | 36 (36) | 1.4 | 10.4 | 0.0 | 8.6 | 135.5 | 3.5 | 132.1 | 0.468 | 1.5 | 157.5 | 0/0 | 0.0 | 131.8 | 12.7 |
| ours | 95 | ours_fails_to_limit | Backg | nodraw | 0 (0) | 280 | 282 (282) | 36 (36) | 1.4 | 10.4 | 0.0 | 8.6 | 57.9 | 3.1 | 54.8 | 0.194 | 1.5 | 79.9 | 172/282 | 45.9 | 54.6 | 12.7 |
| ours | 113 | rival_fails_to_limit | Backg | draw | 1 (1) | 109 | 111 (111) | 14 (14) | 1.4 | 10.9 | 0.0 | 8.8 | 65.4 | 1.3 | 64.2 | 0.578 | 1.5 | 88.0 | 0/0 | 0.0 | 64.0 | 13.2 |
| ours | 113 | rival_fails_to_limit | Backg | nodraw | 1 (1) | 109 | 111 (111) | 14 (14) | 1.5 | 10.8 | 0.0 | 8.9 | 33.7 | 1.2 | 32.4 | 0.292 | 1.5 | 56.3 | 68/111 | 19.9 | 32.3 | 13.3 |
| ours | 1397 | sensor | Senso | draw | 1 (1) | 112 | 114 (115) | 14 (15) | 1.4 | 10.7 | 0.0 | 8.8 | 64.5 | 1.4 | 63.2 | 0.554 | 1.6 | 87.0 | 0/0 | 0.0 | 63.0 | 12.4 |
| ours | 1397 | sensor | Senso | nodraw | 1 (1) | 117 | 119 (115) | 15 (15) | 1.5 | 10.8 | 0.0 | 8.8 | 34.0 | 1.3 | 32.6 | 0.274 | 1.6 | 56.6 | 74/119 | 19.5 | 32.5 | 12.2 |

## Per policy and switch: means over the cells run (n episodes each)
| policy | switch | n | total s | loop s | nondec loop s | s per tick (nondec) | decision wall s each | Pi/server ms each | start+policy+env+reset+end s |
|---|---|---|---|---|---|---|---|---|---|
| ours | draw | 4 | 104.5 | 82.1 | 80.3 | 0.538 (max 0.578) | 0.094 | 48.0 | 22.4 |
| ours | nodraw | 4 | 60.1 | 37.7 | 36.0 | 0.267 (max 0.306) | 0.088 | 45.7 | 22.5 |

Paired by cell (same cell, the two arms): draw -> nodraw
| policy | cell | class | total s draw | total s nodraw | saved s | s/tick draw | s/tick nodraw | ratio | ok draw/nodraw | ticks draw/nodraw | decisions draw/nodraw |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ours | 15 | ordinary_success | 85.5 | 47.7 | 37.7 | 0.550 | 0.306 | 0.56 | 1/1 | 112/79 | 14/10 |
| ours | 95 | ours_fails_to_limit | 157.5 | 79.9 | 77.6 | 0.468 | 0.194 | 0.42 | 0/0 | 282/282 | 36/36 |
| ours | 113 | rival_fails_to_limit | 88.0 | 56.3 | 31.7 | 0.578 | 0.292 | 0.51 | 1/1 | 111/111 | 14/14 |
| ours | 1397 | sensor | 87.0 | 56.6 | 30.4 | 0.554 | 0.274 | 0.49 | 1/1 | 114/119 | 14/15 |

## Delays (ticks per decision), with and without the switch
- **ours**: draw n 79 median 1 p95 2 mean 1.367; nodraw n 75 median 1 p95 2 mean 1.107; recorded board run (same cells, g379) n 75 median 1 p95 2 mean 1.320
  - count per tick value (draw / nodraw / recorded): 1: 50/67/51, 2: 29/8/24
  - difference of means (nodraw - draw) -0.260 ticks; permutation p (decisions pooled, not independent within an episode) 0.000; chi-square p on the count table 0.000
  - cell 15: draw dd [2, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1] | nodraw dd [2, 1, 1, 1, 1, 1, 1, 1, 1, 1] | recorded [2, 1, 2, 1, 1, 1, 1, 1, 2, 1]
  - cell 95: draw dd [2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1] | nodraw dd [2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] | recorded [2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 2, 1, 2, 1, 1, 1]
  - cell 113: draw dd [2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1] | nodraw dd [2, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1] | recorded [2, 1, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 1]
  - cell 1397: draw dd [2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2] | nodraw dd [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] | recorded [2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 2, 1, 2]

## Pi decision time with and without the switch (ms; ours: encode now / encode previous / head / wall incl. link; rival: Pi onnx ms and plan() wall incl. host relay)
- ours draw: enc-now 15.8, enc-prev 19.2, head 32.2, wall 76.6 ms; per episode: 15: 75.8, 1397: 75.9, 113: 74.0, 95: 80.7
- ours nodraw: enc-now 15.8, enc-prev 19.2, head 29.9, wall 72.2 ms; per episode: 15: 72.5, 1397: 72.8, 113: 72.4, 95: 71.3

## Server swaps (seconds, each timed once)
- ours_up_to_npu_ready: 0.4 s
- ours_npu_ready_to_server_ready: 2.8 s
- ours_up_total_incl_tunnel: 7.2 s
- ours_down: 0.3 s
- riv_files_in: 4.1 s
- riv_server_ready: 4.2 s
- riv_up_total_incl_tunnel: 12.3 s
- riv_relay_start: n/a
- riv_down: n/a

## Part 3 — the chip
- **ours (A)** chip-check: 512 stored frames, chip features vs stored fp32 student `x4dn3_test_ref.npy`: max 4.57, mean 0.136, cosine mean 0.9982 (min 0.9955), err/var 0.0035, n 512, feature scale mean abs 1.79 max 36.7
- ours (D) my host fp32 student (enc_sweep trunk + PCA as SpP.feat) vs that stored reference, 40 frames: max 0.062, mean 0.00145, cosine mean 1.0000 (min 1.0000), err/var 0.0000, n 40, feature scale mean abs 1.82 max 36.3
- **ours (B)** 20 stored raw observations (40 frames; round trip of de-normalising ref.npz max deviation from an integer pixel 3.1e-05): chip features vs host fp32 student: max 3.6, mean 0.138, cosine mean 0.9981 (min 0.9956), err/var 0.0036, n 40, feature scale mean abs 1.80 max 35.9
  - per camera: image: max 2.25, mean 0.128, cosine mean 0.9987 (min 0.9985), err/var 0.0026, n 20, feature scale mean abs 1.94 max 34.2; image2: max 3.6, mean 0.147, cosine mean 0.9976 (min 0.9956), err/var 0.0047, n 20, feature scale mean abs 1.67 max 35.9
  - the same against the fp32 student fed the uint8 224 frames the chip got: max 3.53, mean 0.138, cosine mean 0.9982 (min 0.9958), err/var 0.0035, n 40, feature scale mean abs 1.80 max 35.9; fp32 student float vs uint8 input: max 0.611, mean 0.0101, cosine mean 1.0000 (min 0.9999), err/var 0.0000, n 40, feature scale mean abs 1.80 max 35.9
- **ours (C)** Pi server's whole path, 4 flow steps, noise default_rng(0) in request order, 20 observations, chunk in normalised units (mean abs of the host chunk 1.179): Pi vs host head on fp32-student features: max abs 0.014, mean of per-input means 0.00108; Pi vs host head on the chip's own features (head only): max abs 5.7e-06; Pi ms (enc now, enc prev, head) 15.7, 19.2, 29.4; wall 71.1 ms
  - per input (max abs, normalised units, Pi vs host fp32 features / host on chip features vs host fp32): 0: 0.007 / 0.007; 1: 0.004 / 0.004; 2: 0.005 / 0.005; 3: 0.001 / 0.001; 4: 0.005 / 0.005; 5: 0.002 / 0.002; 6: 0.006 / 0.006; 7: 0.003 / 0.003; 8: 0.012 / 0.012; 9: 0.001 / 0.001; 10: 0.002 / 0.002; 11: 0.004 / 0.004; 12: 0.014 / 0.014; 13: 0.003 / 0.003; 14: 0.006 / 0.006; 15: 0.004 / 0.004; 16: 0.008 / 0.008; 17: 0.003 / 0.003; 18: 0.002 / 0.002; 19: 0.007 / 0.007
- rival: no file

### pi_loaded_ours.txt
```
PID 3061139 ~/hailo-venv/bin/python npu_server.py x4dn3
PID 3061169 ~/hailo-venv/bin/python pi_policy_server.py t2_ours_para_t_pi_full.pt
6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac  vla_rt/t2_ours_para_t_pi_full.pt
e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79  hefs/x4dn3.hef
4ee55768e81aa1f14caa75a0f24ac82e1cc7ae78a2d126fe2eb5936281aa3aaa  npu_server.py
a0531461e37340b53480e4c73b4e9076b161693858cc9fbb5fe5d2a6c7d0dfa5  vla_rt/pi_policy_server.py
d82f605c6d73a768ded58aaee5c56a8a4983b137f8519b50a5e377849b95b0aa  vla_rt/common.py
b9511b169cc52fc3173f0d28c89d40361237f0f57760ea7543eba6ca4fb42015  vla_rt/npu_client.py
```

### pi_loaded_rival.txt
```
PID 3064303 ~/hailo-venv/bin/python pi_turbovla_server.py
lrwx------ 1 team6 team6 64 Dec 19 12:37 3 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db
lrwx------ 1 team6 team6 64 Dec 19 12:37 4 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db-wal
lrwx------ 1 team6 team6 64 Dec 19 12:37 5 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db-shm
PID 3064358 bash -c for p in $(pgrep -f "hailo-venv/bin/python pi_turbovla_server"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#~/]*/#~/#g"); ls -l /proc/$p/fd 2>/dev/null | grep -E "\.onnx" | sed "s#~/]*/#~/#g"; done; cd ~/llm_cost/q_pi9_bc; sha256sum turbovla_decision_text.onnx pi_turbovla_server.py
7c55fc2678445bec4af17181e86bcc0d5c524123342132e795472ba495a06de2  turbovla_decision_text.onnx
dadf101ae35d0ae12e912b65be65f1a6a8d3fa7a04a8348534340c9f64dbbd76  pi_turbovla_server.py
```

### pi_preflight.txt
```
12:25:21 up 36 days, 16:11,  2 users,  load average: 0.00, 0.03, 0.01
ls: cannot access '/home/team6/llm_cost/q_pi9_bc': No such file or directory
6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac  vla_rt/t2_ours_para_t_pi_full.pt
e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79  hefs/x4dn3.hef
4ee55768e81aa1f14caa75a0f24ac82e1cc7ae78a2d126fe2eb5936281aa3aaa  npu_server.py
a0531461e37340b53480e4c73b4e9076b161693858cc9fbb5fe5d2a6c7d0dfa5  vla_rt/pi_policy_server.py
d82f605c6d73a768ded58aaee5c56a8a4983b137f8519b50a5e377849b95b0aa  vla_rt/common.py
b9511b169cc52fc3173f0d28c89d40361237f0f57760ea7543eba6ca4fb42015  vla_rt/npu_client.py
```

## Part 4 — board hours (model: per episode = fixed + ticks x s/tick(nondecision) + decisions x decision seconds; recorded ticks / decisions per cell and policy; bootstrap over cells, 20,000 resamples, seed 20261219)
- swap seconds per stage (ours up incl. tunnel + ours down + rival files + up + relay + down, measured once each): 20 s
| pairs | switch | mean h | 2.5-97.5% | upper (95th pct of bootstrap, slowest measured s/tick everywhere) | fits 12 h (mean / upper) | model check: mean per-cell seconds on the 4 cells run vs measured |
|---|---|---|---|---|---|---|

Model check on the cells run (predicted vs measured total seconds, same arm): ours 15 dr: 64 vs 85; ours 15 nd: 43 vs 48; ours 1397 nd: 55 vs 57; ours 1397 dr: 87 vs 87; ours 113 dr: 83 vs 88; ours 113 nd: 53 vs 56; ours 95 nd: 100 vs 80; ours 95 dr: 176 vs 157
Seconds saved per pair at the recorded ticks (mean over the 210 cells; model, mean s/tick): n/a
