# Demo clips, 2026-12-18

Single episodes picked by a fixed rule. They show what can happen, not how often; they are not typical performance.
Robot and scene are simulated (LIBERO-Spatial) in every clip. Playback is real time (20 steps per second), top row third-person view, bottom row wrist camera. A panel that finishes first holds its last frame.
"Our policy" is the current head `t2_ours_para_t`. A unit is (task, init).

| clip | length | task, unit | policies and delay | what happens |
|---|---|---|---|---|
| board_bowl_moving_success.mp4 | 8.2 s | bowl between plate and ramekin; task 0 init 0, seed 13000 | ours on the Raspberry Pi 5 + Hailo-8L, 2 steps (0.1 s); left bowl moving 10 cm/s until grasped, right bowl still | both succeed after 5.1 s |
| board_bowl_moving_failure.mp4 | 63 s | same task; task 0 init 4 | same | left: the bowl is put on the plate 4.7 cm off centre (limit 3 cm) and never corrected, failure at 60 s. Right: success after 4.9 s |
| plate_moving_both_succeed.mp4 | 21.9 s | bowl on the cookie box; task 3 init 31, seed 41331 | ours 2 steps (0.1 s, arm keeps moving); TurboVLA 24 steps (1.2 s, arm waits) | ours 8.2 s, TurboVLA 18.8 s, both including the 3 s check |
| plate_moving_only_ours_succeeds.mp4 | 69 s | same task; task 3 init 34 | same | ours 8.2 s. TurboVLA releases the bowl on the plate, touches it again after 2.8 s, and it ends on the table; failure |
| plate_moving_ours_fails.mp4 | 69 s | bowl in the top drawer; task 4 init 34, seed 41431 | same | ours places the bowl, keeps touching it, and it falls on the table at about 17 s, then leaves the third-person view; failure. TurboVLA 24.5 s |

## Selection rule (written before any rerun or rendering)
Units are ordered by task, then init.
- Bowl moving: first stored success and first of the 9 stored failures of the board runs (E-0040), each beside the same unit at speed 0.
- Plate moving: both policies were rerun on all 20 development units of E-0041 (tasks 3 4 5 7 9, inits 31-34). First unit where both succeed; first where exactly one succeeds; first unused one where ours fails.
- The stored outcomes were already known when the rule was written.

## What was run
- **board_\***: the action chunks and delays recorded on the Raspberry Pi 5 were replayed in the same simulation. All replayed episodes are identical to the stored step traces (difference 0 in every value, 101 / 102 / 1200 / 97 steps). Source: /SSD/dl_imp_vla/work/E-0040/out/full/M2_mov_BOARD_t0_i0 and M2_s0_BOARD_t0_i0 (.json, .act.npy).
- **plate_\***: simulation on a GPU with the delay measured on the board; nothing ran on the board. E-0041 kept no actions, so both policies were rerun, with our delay fixed at 2 steps (E-0041 mostly used 1). The clips replay those reruns, also with difference 0. Source: /SSD/dl_imp_vla/work/demo_1218/out/b (.json, .act.npy).
- Reruns against E-0041 (3 s check): the outcome of both policies is the same on the three units shown. Over the 20 units ours solved 16 (18 in E-0041, at the shorter delay) and TurboVLA 11 (12). These are development units, not a comparison. 17 of 20 TurboVLA traces are identical to E-0041; task 4 init 34 is one of the other three (24.5 s here, 25.0 s there).

## Success checks shown
- Bowl moving: bowl lifted before, within 3 cm of the plate centre, and released for 1 s; limit 60 s.
- Plate moving: after release the bowl stays on the moving plate for 3 s, with one full reversal of the plate, touching neither hand nor table. The green bar counts this and restarts on a touch. There is no limit on tilt or centring, so a leaning bowl can pass. The 3 s must start within 60 s; runs end at 66 s.

Code: /SSD/dl_imp_vla/work/demo_1218/code (demo_eval.py is a copy of E-0041's runner; compose.py is based on demo/make_demo.py).
