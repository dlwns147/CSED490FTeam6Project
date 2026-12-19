## Pi before: nothing running
- preflight (chain 1): uptime/load, processes matching hailo-venv / npu_server / pi_policy / pi_turbovla / python: none listed ; load line: 2 users,  load average: 0.00, 0.00, 0.00
- listing of ~/llm_cost, vla_rt, hefs before vs after chain 1 (sizes, mtimes), lines that differ apart from the two directory entries `.` and `..`: ['-total 1144', '+total 1148', '--rw-r--r--  1 team6 team6 691756 1797650727 hailort.log', '+-rw-r--r--  1 team6 team6 695213 1797672590 hailort.log']
- same for chain 2 (new-server requests + ours c15 with harness v2): ['-total 1148', '+total 1152', '--rw-r--r--  1 team6 team6 695213 1797672590 hailort.log', '+-rw-r--r--  1 team6 team6 698670 1797673494 hailort.log']
- and the whole session, chain 1 before -> chain 2 after: ['-total 1144', '+total 1152', '--rw-r--r--  1 team6 team6 691756 1797650727 hailort.log', '+-rw-r--r--  1 team6 team6 698670 1797673494 hailort.log'] (hailort.log is the chip runtime's own log in ~/llm_cost; it grows whenever the chip server runs and is not ours to delete)
- Pi state pi_state_before: governor ondemand, cur kHz cpu0 2400000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=2400023808, temp=49.4'C
- Pi state pi_state_after_old: governor ondemand, cur kHz cpu0 2400000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=2400027136, temp=51.6'C
- Pi state pi_state_before_eps: governor ondemand, cur kHz cpu0 1700000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600017024, temp=49.9'C
- Pi state pi_state_after_ours_c15: governor ondemand, cur kHz cpu0 1600000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600020224, temp=48.3'C
- Pi state pi_state_after_ours_c95: governor ondemand, cur kHz cpu0 1700000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600020224, temp=48.3'C
- Pi state pi_state_before_riv: governor ondemand, cur kHz cpu0 1600000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600017024, temp=52.1'C
- Pi state pi_state_after_riv_c15: governor ondemand, cur kHz cpu0 1600000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600013696, temp=46.1'C
- Pi state pi_state_after_riv_c95: governor ondemand, cur kHz cpu0 1600000 (min 1500000 max 2400000), throttled=0x80000, frequency(0)=1600017024, temp=46.1'C

## What the chain loaded (sha256 on the Pi against the local file)
- t2_ours_para_t_pi_full_530.pt: Pi 45a3bad9a6df0b69, local 45a3bad9a6df0b69, equal: True
- pi_policy_server_p7.py: Pi 6b5927bb320ecfa5, local 6b5927bb320ecfa5, equal: True
- noise_rule.py: Pi 38bfd77db7ce8cfe, local 38bfd77db7ce8cfe, equal: True
- running processes at the ours stage: ['PID 3065199 ~/hailo-venv/bin/python npu_server.py x4dn3', 'PID 3065785 ~/hailo-venv/bin/python pi_policy_server_p7.py t2_ours_para_t_pi_full_530.pt']
- chip file x4dn3.hef ['e68560fc574f8286'] (p5 preflight: e68560fc…); npu_server.py ['4ee55768e81aa1f1']
- rival stage: ['PID 3066944 ~/hailo-venv/bin/python pi_turbovla_server.py', 'lrwx------ 1 team6 team6 64 Dec 19 18:34 3 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db', 'lrwx------ 1 team6 team6 64 Dec 19 18:34 4 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db-wal', 'lrwx------ 1 team6 team6 64 Dec 19 18:34 5 -> ~/.cache/Microsoft/DeveloperTools/.onnxruntime/onnxruntime.db-shm', 'PID 3066998 bash -c for p in $(pgrep -f "hailo-venv/bin/python pi_turbovla_server"); do echo PID $p $(tr "\\0" " " < /proc/$p/cmdline | sed "s#~/]*/#~/', '7c55fc2678445bec4af17181e86bcc0d5c524123342132e795472ba495a06de2  turbovla_decision_text.onnx', 'dadf101ae35d0ae12e912b65be65f1a6a8d3fa7a04a8348534340c9f64dbbd76  pi_turbovla_server.py']

## Episodes on the Pi (every picture drawn, used cells 15 and 95)
- ours c15 (chain 1, harness v1): ok True, ticks 76, acts 74, holds 2, decisions 10, first-success tick 76, hold_terminal False, score14 1, score280 1, hit cap False, aborted False, waits before loop 0, env step at success 76, pre-reset flag True, harness p8-v1; delays (ticks): {1: 6, 2: 4}; episode wall 66.1 s
- ours c95 (chain 1, v1): ok False, ticks 282, acts 280, holds 2, decisions 36, first-success tick None, hold_terminal None, score14 0, score280 0, hit cap True, aborted False, waits before loop 0, env step at success None, pre-reset flag None, harness p8-v1; delays (ticks): {1: 23, 2: 13}; episode wall 154.7 s
- ours c15 (chain 2, harness v2): ok True, ticks 76, acts 74, holds 2, decisions 10, first-success tick 76, hold_terminal False, score14 1, score280 1, hit cap False, aborted False, waits before loop 0, env step at success 76, pre-reset flag True, harness p8-v2; delays (ticks): {1: 8, 2: 2}; episode wall 64.9 s
- rival c15 (chain 1, v1): ok True, ticks 509, acts 164, holds 345, decisions 14, first-success tick 509, hold_terminal False, score14 0, score280 1, hit cap False, aborted False, waits before loop 0, env step at success 509, pre-reset flag True, harness p8-v1; delays (ticks): {24: 5, 25: 9}; episode wall 283.4 s
- rival c95 (chain 1, v1): ok True, ticks 439, acts 142, holds 297, decisions 12, first-success tick 439, hold_terminal False, score14 0, score280 1, hit cap False, aborted False, waits before loop 0, env step at success 439, pre-reset flag True, harness p8-v1; delays (ticks): {24: 3, 25: 9}; episode wall 272.5 s

## Ours: seed, position, clock frequency, arrival log, delays
- ours c15 (chain 1, harness v1): decisions 10; echoed seed equals cell seed 5000001500: True; positions are 0..9 in order: True; arrival times strictly increasing: True; clock kHz per decision {1500000: 5, 2400000: 5}
  - at 1500 MHz: n 5, encode-now + head mean 53.2 ms, share of 2-tick delays 0.80
  - at 2400 MHz: n 5, encode-now + head mean 46.4 ms, share of 2-tick delays 0.00
  - delay recorded = ceil((encode-now + head)/50 ms) in 10 of 10; = ceil(wall plan()/50) in 4 of 10
- ours c95 (chain 1, v1): decisions 36; echoed seed equals cell seed 5000009500: True; positions are 0..35 in order: True; arrival times strictly increasing: True; clock kHz per decision {1500000: 18, 2400000: 18}
  - at 1500 MHz: n 18, encode-now + head mean 53.6 ms, share of 2-tick delays 0.72
  - at 2400 MHz: n 18, encode-now + head mean 43.5 ms, share of 2-tick delays 0.00
  - delay recorded = ceil((encode-now + head)/50 ms) in 36 of 36; = ceil(wall plan()/50) in 13 of 36
- ours c15 (chain 2, harness v2): decisions 10; echoed seed equals cell seed 5000001500: True; positions are 0..9 in order: True; arrival times strictly increasing: True; clock kHz per decision {1500000: 5, 2400000: 5}
  - at 1500 MHz: n 5, encode-now + head mean 51.5 ms, share of 2-tick delays 0.40
  - at 2400 MHz: n 5, encode-now + head mean 42.7 ms, share of 2-tick delays 0.00
  - delay recorded = ceil((encode-now + head)/50 ms) in 10 of 10; = ceil(wall plan()/50) in 2 of 10
- Pi server log (chain 1, new server): 86 lines = 40 stored requests (part 4) + decisions of the two episodes (46); seeds in the log {0: 40, 5000001500: 10, 5000009500: 36}; log arrival times increasing True
- recorded board run g379 cell 15: delays {1: 7, 2: 3}, ticks 76, ok True
- recorded board run g379 cell 95: delays {1: 25, 2: 11}, ticks 282, ok False
- recorded board run g359 (rival) cell 15: ok True, t_ok 516, ticks 516, delays {25: 14}
- recorded board run g359 (rival) cell 95: ok True, t_ok 444, ticks 444, delays {25: 12}

## Old server against the new one on the same 40 stored requests (real chip)
- chunks bit-equal old vs new: 40 of 40 (seed 0, position k = the old server's k-th block); largest abs difference 0
- encode now ms: old median 15.74 (mean 15.75), new median 15.77 (mean 15.78); paired difference median 0.03
- encode previous ms: old median 19.23 (mean 19.23), new median 19.23 (mean 19.23); paired difference median -0.00
- head ms: old median 37.12 (mean 37.85), new median 37.37 (mean 37.94); paired difference median -0.07
- encode-now + head (the delay is ceil of this / 50): old 53.60 ms, new 53.72; paired difference mean 0.12 (sd 5.93); share over 50 ms: old 0.68, new 0.68
- wall time per request at the client (through the tunnel): old median 88.0 ms, new 88.2; new clock kHz {2400000: 39, 1900000: 1}
- new server chunk against the host torch head with the same noise block and the chip features (normalised units, chunk scale 1.162): max abs 5.72e-06, mean of means 3.85e-07 (p5 part 3, old server, fp32 features: see p5)

## Rival on the Pi
- Pi onnx decision graph on the 20 stored inputs against the host fp32 graph: max abs 1.31e-05, mean 1.92e-07, within 1e-3: 20 of 20 (chunk scale 0.345); Pi onnx ms mean 1194
- rival c15: delays {24: 5, 25: 9}
- rival c95: delays {24: 3, 25: 9}

## Time: episodes (seconds, wall incl. start-up) {'ours_c15': 69.0, 'ours_c95': 157.5, 'riv_c15': 286.2, 'riv_c95': 275.5}
- chain 1 wall 896 s from mark chain_start to chain_end