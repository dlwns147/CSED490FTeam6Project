# E-0038 — Continuous-motion dynamic benchmark: on-board head vs TurboVLA and pi0.5 when the world keeps moving (project track, G-7/G-10)

- Id: E-0038
- Track: project (G-5/G-6/G-7/G-10). Revises the task families of E-0033/E-0034 (not their data). Supersedes E-0035's evaluation panel (E-0035 outputs were lost at the site move; its trained head N is an arm here).
- Gap: E-0033/E-0034 found "speed alone does not win" on F2/F3, but in those families motion stops after first contact: the release belt lets go at a lift, the F3 receptacle stops when the gripper opens, success needs a 2 s resting endpoint, F2 is one contact-gated teleport. E-0037: 1254 of our 1310 lifted releases happened after the receptacle had stopped, so the episodes were mostly static retries (G-10). Whether a 40 ms on-board policy beats a 1.2 s stop-and-think policy when motion continues to the success check is untested.
- Estimand: per family, throughput ratio OURS / TV (successes per minute of robot time on one environment clock, holds counted), paired by seed, 10 task clusters.
- Hypothesis: with continuous motion a stale observation costs every decision, so TV (1.2 s pauses, 12-action open-loop chunks) loses more than OURS (async, ~40 ms): ratio > 1.25 on at least one family.
- Rival mechanism: our head's placing inaccuracy (E-0037: first release lands 10-16 cm off after a reversal) dominates; then continuous motion hurts OURS as much as TV (or more, because static retries no longer rescue it) and the ratio stays <= 1.1; PI0 - OURS success gap widens versus E-0034.
- Families (LIBERO-Spatial scenes, built on rt_eval_e33b.py / rt_eval_e34.py; new flags, defaults unchanged):
  - M1 continuous receptacle: receptacle on the random-reversal belt (10 cm/s, +-10 cm, mean run 1 s) for the whole episode; it never stops on lift, release or contact. Success = the target object inside the receptacle (contained, not on the table) for 1.0 s continuously while the receptacle keeps moving. 60 s cap.
  - M2 continuous moving target: the target object rides the random-reversal belt (10 cm/s, +-10 cm) until it is lifted off it (>= 3 cm above its rest height: physically off the belt); touching or pushing does not stop the belt; if it is dropped back it rides again. Success = the original LIBERO-Spatial goal (object on plate). 60 s cap.
- Arms (all on the same code and chain): OURS = t2_ours_para_t (method in use), async E8, board delay mix (E-0035 flags: --d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4). N = t2_ours_E35_N (E-0035 head: pi0.5 labels on F2/F3 student states), same flags. TV = TurboVLA official checkpoint in E-0034's parity-checked deployment (stop-and-think 1.2 s, 12-action chunk). PI0 = pi0.5 async at measured 120.7 ms (reference; cannot run on the Pi).
- Code change: new (Opus executor)
- Inputs: /SSD/dl_imp_vla/ckpt/t2_ours_para_t.pt, /SSD/dl_imp_vla/ckpt/t2_ours_E35_N.pt, experiments/E-0033/code/rt_eval_e33b.py, experiments/E-0034/code/* (TV / PI0 runners, analyze.py throughput), E-0034 prereg/report for TV parity config.
- Units: seed = (family, task 0-9, init 0-9), new seeds (base seed 12000 + 100*task), paired across arms. Units per arm: 100 per family.
- Scorer: code/analyze.py (from E-0034's throughput analyzer), task-cluster bootstrap 20k, seed 20261201, two-sided 95%, inclusive bounds.
- Rule (per family; same as E-0034 for comparability): GO to board if OURS/TV throughput ratio lower bound > 1.25 on at least one family and OURS - TV success@60 s lower bound > -10 pp on that family; FUTILE if the ratio upper bound < 1.10 on both families; else INCONCLUSIVE. A missing seed is re-run once, then a failure for that arm.
- Secondary (reported, no decision): N - OURS success@60 s and throughput per family (does E-0035's recipe help when motion continues?); PI0 rows; the same contrasts for N vs TV.
- Breakdown: per family x task x arm: success@20/30/60 s, time to success, failure phase (approach / grasp / transport / place), releases per episode and object-receptacle offset at first release (M1), number of re-grasps (M2), receptacle / target speed at success.
- Recorded: per episode trace (gripper, ee pose, target and receptacle pose per step, decision times and delays), json rows as E-0034.
- Sanity test (before any arm run): (a) motion check: in 20 OURS episodes per family, receptacle (M1) / unlifted target (M2) speed after the first contact and after the first release is > 0 in >= 95% of logged steps where it should move (the G-10 property); (b) v = 0 known answer: M1/M2 with belt speed 0 reproduce static success of OURS within 10 pp on 20 episodes; (c) success detector: a scripted placement into the moving receptacle counts as success, an object on the table next to it does not.
- Threshold basis: as E-0034 (1.25 = 25% more completions per minute; SE at 100 paired seeds about 0.15-0.2 in log ratio).
- Budget: <= 30 GPU-h on gs09; executor $ cap 25.
- Where: gs09 dlimp GPUs 0-7 (all free 12-18 05:40); released when the chain ends.
- Actions: GO -> board stage prereg (OURS on Pi + Hailo fast chain, TV on Pi 5 CPU, new seeds) and this becomes the final-presentation dynamic result; FUTILE -> report "the speed advantage does not carry even with continuous motion; the bottleneck is placing accuracy" and stop D2; INCONCLUSIVE -> report the intervals and per-task split, no board.
- Review: no Codex on this site (sites.md 12-18); review_1 by a Claude Opus subagent (deviation from D-004's cross-model review, user wrap-up timeline).

```predictions
- {role: win, metric: throughput_ratio, group: OURS, vs: TV, direction: above, threshold: 1.25}
- {role: kill, metric: throughput_ratio, group: OURS, vs: TV, direction: below, threshold: 1.10}
```
