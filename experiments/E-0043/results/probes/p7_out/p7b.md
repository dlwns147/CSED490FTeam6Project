## Step 3 (OURS, moving panel; post hoc)
Steady limits (95th percentile over 5650 0.5 s windows of 113 passing stays, fixed before counting): relative speed max <= 0.013 m/s, tilt max <= 23.1 deg, centre offset max <= 6.27 cm. Plate radius is not logged; offset at the last on-plate step of the 66 table-ended stays: median 9.9 cm (p10 6.9, p90 12.0); 'distance to rim' = that median minus the offset.
Share of passing-stay windows steady by these limits: 89.5%.
Hand-ended stays: 544; with a full 0.5 s window before the contact 341; shorter (stay < 0.5 s): 203.
Full-window contacts 341: matched 306, no match 35. Matching rule: other stay not ended by the hand (ok, or table/air with the window ending >= 0.5 s before the end), same plate phase at the window end (cruise / ramp; for cruise time to next turn within 10 steps), age since the stay start within 10 steps, let-go (stay-start) offset within 1 cm, tilt within 5 deg, relative speed within 0.05 m/s; up to 5 nearest, other episodes or other stays only.
Overlap: median matches per matched contact 5; control windows in the pool 5722 from 119 stays; contacts by phase: cruise 257, ramp 49.

| feature (0.5 s window before the contact) | contact, median | matched controls, median | contact steady share | control steady share |
|---|---|---|---|---|
| max relative speed m/s | 0.000 | 0.000 | 91.5% | 93.1% |
| mean relative speed m/s | 0.000 | 0.000 | 91.5% | 93.1% |
| max tilt deg | 6.020 | 5.571 | 91.5% | 93.1% |
| max centre offset cm | 2.436 | 2.384 | 91.5% | 93.1% |

Distance to rim (cm, from the rim estimate 9.9): contact windows 7.5, matched controls 7.5.
Steady share, contact minus matched control: -1.6 pp, task bootstrap 95% [-3.5, +0.2].
- contacts in failed episodes (matched 83): steady 89.2% vs controls 89.6%; max rel speed median 0.000 vs 0.000; tilt 8.5 vs 9.0; offset 3.34 vs 3.37
- contacts in solved episodes (matched 223): steady 92.4% vs controls 94.3%; max rel speed median 0.000 vs 0.000; tilt 5.1 vs 5.1; offset 2.19 vs 2.13

Per task (matched contacts): task: n, steady contact share / control share
t0: 15, 100%/95%, t1: 45, 93%/92%, t2: 52, 87%/91%, t3: 32, 84%/89%, t4: 20, 90%/91%, t5: 2, 50%/100%, t6: 11, 91%/91%, t7: 31, 87%/88%, t8: 89, 97%/98%, t9: 9, 100%/100%
Contacts not steady (matched): 26; by the limit exceeded: speed 17, tilt 6, offset 10.

First touch (first hand-ended stay) exists in 109 of 150 episodes; no touch: 41 (solved 33).

### Ceiling crediting only episodes whose first touch came while steady (and solved episodes with no touch); the rest keep their recorded outcome and time

| panel | credit time | stay < 0.5 s | credited episodes | solved | seconds | rate /min | vs pi0.5 recorded ratio [95%] | success diff pp [95%] |
|---|---|---|---|---|---|---|---|---|
| full | first lifted opening | not steady | 91 | 129 | 2255.6 | 3.432 | 0.97 [0.62, 1.48] | -2.0 [-11.3, +7.3] |
| full | first lifted opening | judged by features | 101 | 132 | 2058.6 | 3.847 | 1.08 [0.68, 1.72] | +0.0 [-9.3, +9.3] |
| full | start of the touched stay | not steady | 91 | 129 | 2271.8 | 3.407 | 0.96 [0.62, 1.47] | -2.0 [-11.3, +7.3] |
| full | start of the touched stay | judged by features | 101 | 132 | 2080.6 | 3.807 | 1.07 [0.68, 1.70] | +0.0 [-9.3, +9.3] |
| no_task5 | first lifted opening | not steady | 82 | 116 | 2063.8 | 3.373 | 0.96 [0.60, 1.54] | -2.2 [-12.6, +8.1] |
| no_task5 | first lifted opening | judged by features | 92 | 119 | 1866.8 | 3.825 | 1.09 [0.66, 1.82] | +0.0 [-10.4, +10.4] |
| no_task5 | start of the touched stay | not steady | 82 | 116 | 2080.0 | 3.346 | 0.95 [0.60, 1.52] | -2.2 [-12.6, +8.1] |
| no_task5 | start of the touched stay | judged by features | 92 | 119 | 1888.7 | 3.780 | 1.08 [0.66, 1.79] | +0.0 [-10.4, +10.4] |
- sensitivity, limit percentile 90 (speed 0.001, tilt 21.3, offset 5.82): credited episodes 81
- sensitivity, limit percentile 99 (speed 0.055, tilt 40.9, offset 7.98): credited episodes 100
- credited episodes by group at the 95th-percentile limit (full panel): solved with no touch 33, steady first touch and solved 42, steady first touch and failed 16; not steady / short first touch: 51