status: blocked        # exec_1: code built; sanity (0), (a), (b), (c-A/R), (c-held) done; (c-P/S/B), (d) and the smoke incomplete: the dlimp container lost GPU access at ~06:22 (NVML "Unknown Error", torch sees 0 GPUs). Full run NOT launched (as briefed).

# Report E-0038 — exec_1 (build, sanity, smoke)

## Milestones
- [x] code built (code hash of code/ at the end of this call: 7a8bdbbcfe83fe05, `find code -type f | sort | xargs sha256sum | sha256sum`)
- [x] sanity (0) clearance dry run -> results/m1_ranges.json (M1 drops task 8)
- [x] sanity (a) M1 motion check (27 OURS episodes); M2 (20 episodes pre-latch code, 6 with the final code)
- [x] sanity (b) v = 0 known answer (27 M1 / 20 M2 episodes)
- [~] sanity (c): known-answer A (release onto the moving plate) and ride test R done; held case done in the runner; P (bumped on without a lift), S (pushed by the plate), B (beside) not completed (first harness had a bug; the fixed run hit the GPU loss)
- [~] sanity (d) M2 grasp hold: 8 moving + 18 static holds with the final code; criterion not met (below)
- [~] smoke: first smoke invalid (gen_jobs bug, all jobs at v = 0; fixed); second smoke 7 of 12 jobs before the GPU loss (M1 moving x 4 arms, M2 moving OURS / N / TV; S0 and M2 PI0 missing). Analyzer runs on it (results/smoke/stage.md).
- [x] TV parity measured: 50 clean LIBERO-Spatial episodes, 44/50 = 88%
- [x] gen_jobs.py + launch.sh + finalize.sh for the full run, ready, not launched
- [ ] full run: not launched (brief); also blocked by the GPU loss

## Blocker (needs the PI / site)
- At ~06:22 (container clock; ~1797575100 epoch) the dlimp container lost GPU access: `nvidia-smi` -> "Failed to initialize NVML: Unknown Error"; a new python process -> `torch.cuda.is_available() == False`, "No CUDA GPUs are available"; robosuite EGL -> "MUJOCO_EGL_DEVICE_ID ... between 0 and -1" (no EGL device). This is the same failure as the 12-18 site note (container restarted then). Jobs already running spun in EGL errors; I killed every process I had started (runners, pools, 12 baseline servers, test_c). Nothing of mine is left running.
- Fix: restart the dlimp container from the host (`docker restart dlimp` on gs09, per process/sites.md). This also ends any session inside the container, so the PI must do it.
- After the restart: `cp`-free resume, all code runs from the NAS checkout; the work dir /SSD/dl_imp_vla/work/E-0038 (gl_nv EGL copy, outputs) survives a restart unless the container is recreated.

## What was built (experiments/E-0038/code/)
- `mfam.py` — the two families, shared by the runner and the sanity scripts:
  - `Contacts`: per-step contact flags from MuJoCo contacts (bowl-plate, bowl-gripper, bowl-table, left / right finger, plate-gripper, plate-other, bowl-any-support), memoised per env step.
  - `make_carriage` (M1): the plate floats on an invisible frictionless carriage: no plate-table contact (collision bit 2 for the plate, bit 2 added to every other colliding non-table geom; visual geoms untouched), gravity compensation by an upward xfrc_applied = m g each step (runtime body_gravcomp is ignored by MuJoCo 3.8: ngravcomp is compile-time), mass and inertia x20. Contacts with bowls, other objects and the robot stay physical. Needed because the E-0033 qpos-write belt neither carries a bowl resting on the plate (friction velocity dies within a step) nor survives a grasped bowl on its path (dev run: plate launched to z = 1.40 m, bowl thrown 1.5 m).
  - `Belt`: random reversal (prob dt/tau per step, tau = 1 s), reflect at the range ends. M1 (carriage): each step re-pins the plate pose (start x, z, orientation; y = start + offset) and sets its velocity to 10 cm/s along y, so the physics step carries the plate and what rests on it. M2: E-0033 qpos write + velocity on the bowl.
  - `Success` (replaces the env latch for M1 and M2; patches `R._check_success` and the wrapper's `check_success`, so the episode ends only when the custom check passes; counted once per env step): M1 rest = bowl-plate contact, bowl origin not > 1 cm below the plate origin, no bowl-gripper contact (any gripper geom), no bowl-table contact, AND provenance "lifted" = bowl >= 3 cm above its start height, or carried 5 steps in a two-finger grasp touching nothing else (needed: bowls in tasks 3, 4, 5, 7, 9 start above the plate on the cookie box / drawer / ramekin / stove / cabinet). M2 rest = LIBERO goal predicate On(bowl, plate) AND no bowl-gripper contact AND no bowl-table contact. Success = 20 consecutive rest steps (1.0 s); t_ok = last step of the window (time to success includes the 1 s).
  - `free_range`: clearance sweep (sanity 0).
- `make_runner.py` -> `rt_eval_e38.py` (E-0034 rt_eval_e34.py + string patches; defaults unchanged). New flags: `--m1 1` / `--m2 1`, `--m1_ranges` (per-task range json), `--m2_on table|rest`, `--m_hold 20`, `--m_lift 0.03`, `--mtrace 1` (per-step row: bowl pose, plate pose, ee position + rotation matrix, executed gripper, belt velocities, 7 contact flags, rest counter, lift flag), `--m_test held|hold24` (sanity hooks). M2 belt: drives the bowl only while it touches the table (`--m2_on table`), is not grasped, and is < 3 cm above its start height. Grasp = latch: set by a two-finger contact, held while either finger still touches the bowl (a plain two-finger test flickered during closing and let the belt drag a grasped bowl 4-11 cm: pre-latch (d) data). Per-episode `rows[].m`: events (first contacts, closes, releases + bowl-plate offset at each release, plate-other contact steps, plate-target contacts before lift, grasp-suspended steps, driven steps, bowl launches > 0.5 m/s, max displacement of every non-target object), decision arrivals `arr` (obs step, arrival step) and `dd` delays, success stats (t_goal, steps the LIBERO goal held while gripped, rest steps).
- `clearance.py` (0), `test_c.py` (c scripted), `sanity_jobs.py` + `sanity.py` ((a), (b), (c-held), (d)), `analyze.py` (estimand + rule of the revised prereg, breakdown, per_unit.jsonl, missing -> 60 s failure), `gen_jobs.py`, `pool.sh`, `servers.sh`, `run_stage.sh`, `run_job.sh`, `env.sh`, `run_smoke.sh`, `launch.sh`, `finalize.sh`.

## Sanity results
- (0) Clearance (results/m1_ranges.json; plate on the carriage, 2.5 mm steps, stop at plate contact / any other object moved > 3 mm, back off 7.5 mm, cap 10 cm, inits 0-9 intersected): lo / hi (m) per task 0-9: (-0.0475, 0.10), (-0.04, 0.10), (-0.05, 0.0), (-0.045, 0.10), (-0.045, 0.10), (-0.04, 0.10), (-0.0475, 0.10), (-0.0375, 0.10), (-0.04, 0.0), (-0.0475, 0.10). The -y side is limited by the cookie box (pushed at ~4-5 cm), +y by the second bowl in tasks 2 and 8. Dropped: task 8 (span 4.0 cm). Task 2 span is exactly 5.0 cm (kept: not < 5); tasks 2 and 8 can move only toward -y. A per-seed rule would drop only seeds (8,0), (8,6) (written in the json as `per_seed_alternative`).
- (a) Motion (pass for M1): M1, 27 OURS episodes: plate speed > 0.5 cm/s in 4922/4922 steps after first contact and 3248/3248 after first release (100%); median 10.0 cm/s, p10 10.0. M2: pre-latch 20 episodes 181/182 driven steps after first contact (99.5%) and 204/204 after the first release moved; final code 6 episodes (tasks 0-2) 54/54. Measured bowl speed median 11 cm/s, p10 7.8-9.0.
  - Fact for the PI: in M2 the belt drives the bowl in only 5-8% of the steps after first contact, and **never in tasks 3, 4, 5, 7, 9** (n_drive = 0 in all their episodes): their bowl starts on the cookie box / drawer / ramekin / stove / cabinet, not on the table, so under the prereg's "rides while it is on the table" it is static unless dropped on the table. M2 motion is mostly during the approach of tasks 0, 1, 2, 6, 8. `--m2_on rest` (drive wherever it rests, < 3 cm above start) exists but is untested.
- (b) v = 0 known answer (pass): M1 at v = 0 vs plain static LIBERO on the same 27 seeds: 100% vs 100% (0 pp); M2: 20 seeds, 100% vs 100%. (OURS succeeds on all of these seeds; the test confirms the custom check does not lose static successes, it cannot show a stricter-than-LIBERO effect here.)
- (c) Success detector, scripted (results/ of test_c2, same detector code as the runner; log /SSD/dl_imp_vla/work/E-0038/out/test_c.log was overwritten by the failed rerun; numbers copied here): A release onto the moving plate: 10/10 success (t_ok 32-42 steps; bowl-plate xy offset <= 1.1 cm while riding). R ride test: 10/10 drops rest on the moving plate for 78 steps (3.9 s, the whole test window) with 77/78 bowl-plate contact steps (criterion >= 3 s in >= 9/10: pass). P / S / B: the first harness did not gravity-compensate the plate during its settle steps and placed the S bowl overlapping, so those 30 cases were invalid; the fixed harness (task-major, one env at a time) started but hit the GPU loss with 0 cases. Not done.
  - Held (runner, M1 moving, gripper forced closed after the lift): final code 1 episode: 0 successes although the LIBERO goal predicate was true for 50 steps while gripped. Earlier run (same detector, 9 episodes): goal-while-gripped in 9/9 episodes (168 steps), 1 success; in that episode the bowl had slipped out of the closed gripper (no finger contact for the whole window, resting on the plate), so it is a valid rest, not a held success.
- (d) M2 grasp hold (gripper closed, arm still, 24 steps, belt running): final code: the belt drove the bowl in 0 of 200 hold steps (latch works); bowl-hand offset change max over the hold: moving 0.19-3.94 cm (6/8 over 1 cm; from hold step 5: max 3.7 cm), static v = 0 control 0.16-1.61 cm (4/18 over 1 cm; from step 5: max 0.89 cm). Prereg criterion (< 1 cm) not met. The excess on tasks 1-2 comes with a marginal grasp (two-finger contact in only 8-18 of 25 steps): the bowl keeps the belt's last velocity (10 cm/s) when the belt stops at the first two-finger contact and slides 1-4 cm in the closing fingers. Options for the PI: zero the bowl's belt velocity when the belt suspends, or measure (d) from a settled grasp. Pre-latch run: belt drove 42 steps during holds, up to 11.4 cm.

## Smoke (results/smoke/stage.md; task 1, init 0-1, seed 12100; 8 workers on GPUs 4-7 with 8 TV + 4 pi0.5 servers)
- Valid jobs (7 of 12): M1 moving: OURS 1/2 (one place failure at 60 s after 17 releases), N 1/2, TV 2/2 (21.4 s), PI0 2/2 (7.7 s). M2 moving (pre-latch code): OURS 1/2, N 1/2, TV 0/2 (transport failures), PI0 missing. S0 jobs missing. The analyzer handles missing units (scored as 60 s failures, listed).
- First smoke (all 12 jobs, but every job ran at v = 0 because of a gen_jobs loop-variable bug, now fixed) works as an S0 smoke: all arms 2/2; OURS / N 6.6-6.7 s, PI0 6.8-6.9 s, TV 19.5-19.6 s per success.
- Production scorer: not run (`scripts/score.py` needs the full run; metrics.json carries `motion_interaction_I_M1/M2`, the predictions' metric).

## Per-episode wall time (measured, 8 concurrent workers + servers on 4 GPUs)
- OURS / N: ~29 s per 1000 env steps + ~13 s job setup; a 7 s success (~140 steps) ~5 s, a 60 s failure (1200 steps) ~35 s.
- TV (stop-and-think 1.2 s): ~24-35 s per 1000 env steps + ~7 s setup; 60 s failure ~35-40 s.
- PI0 (pi0.5 served, 120.7 ms async): ~170-190 s per 1000 env steps; 60 s failure ~3.5 min.
- Full-run estimate (114 jobs: M1 9 tasks + M2 10 tasks; mov 4 arms + S0 OURS/TV; 10 episodes each; 16 workers on GPUs 0-7, PI0 on 8 of them): ~12 worker-hours, dominated by PI0 (~6 h over 8 workers); ~1-1.5 h wall, ~8-12 GPU-h (budget 40).

## TV parity (prereg: cite or measure)
- No parity number is recorded in E-0034 (its report does not give one). Measured here: TurboVLA official checkpoint, official stats (serve_turbovla2.py), 12-action chunk, zero added delay, clean LIBERO-Spatial, 280-step cap, tasks 0-9 x init 40-44: **44/50 = 88%**; task 5 ("bowl on the ramekin") 0/5, task 8 4/5, all other tasks 5/5. Paper Table 1 Spatial (97.0%, as review_1 states): gap 9 pp, inside the 10 pp tolerance. Outputs results/parity/TVclean_t*.json.

## Deviations from the prereg
- M1 plate on a frictionless gravity-compensated carriage (pose re-pinned every step), not a qpos-written plate on the table: without it the plate does not carry a resting bowl and penetration launches objects. Also used at v = 0 (S0).
- M1 lift provenance: ">= 3 cm above start" OR "carried 5 steps in a two-finger grasp touching nothing else" (bowls that start above the plate).
- M1 "bowl on the plate": bowl-plate contact + bowl origin not > 1 cm below the plate origin (resting bowl origin sits ~0.1 mm below the plate origin, so the literal "above" test fails).
- M2 grasp = latch (two-finger contact sets it, either finger keeps it); prereg says "while both fingers contact it".
- M2 rides only on the table (prereg wording); 5 of 10 tasks therefore have no target motion (see (a)). Flag for the PI.
- Clearance: range intersected over inits 0-9 per task; drop rule applied to the span hi - lo (task 2 kept at exactly 5.0 cm).
- TV parity measured with zero added delay and the 280-step cap (no parity record existed).

## Problems
- GPU loss (blocker, above).
- (c) P/S/B and (d) incomplete; (d) fails its 1 cm criterion as specified (mechanism above).
- M2 smoke outputs predate the grasp latch; smoke must be re-run after the restart.

## To finish after the container restart (inside dlimp, from the project root)
1. `python3 experiments/E-0038/code/sanity_jobs.py /SSD/dl_imp_vla/work/E-0038/out/sanity.jobs --out-dir /SSD/dl_imp_vla/work/E-0038/out/sanity && bash experiments/E-0038/code/pool.sh /SSD/dl_imp_vla/work/E-0038/out/sanity.jobs` (re-runs only missing outputs), then `python3 experiments/E-0038/code/sanity.py /SSD/dl_imp_vla/work/E-0038/out/sanity experiments/E-0038/results/sanity_abd.json`.
2. `(. experiments/E-0038/code/env.sh; cd /tmp; MUJOCO_EGL_DEVICE_ID=0 $PY -W ignore $C/test_c.py $C/../results/m1_ranges.json $C/../results/sanity_c.json)`.
3. `rm -rf /SSD/dl_imp_vla/work/E-0038/out/smoke/M2_* && bash experiments/E-0038/code/run_smoke.sh "4 5 6 7" 2` (parity outputs are skipped if present).
4. Full run (after the prereg lock and the PI's decisions on M2 exposure and (d)): `bash experiments/E-0038/code/launch.sh` (writes the jobs.jsonl line, runs `code/run_stage.sh full "0 1 2 3 4 5 6 7" 2` detached; end = EXIT line in /SSD/dl_imp_vla/work/E-0038/out/full.log), then `bash experiments/E-0038/code/finalize.sh` (copies jsons to results/raw, `analyze.py results/raw results/full`).

## Calls
- 2026-12-18 · exec_1: built code/, clearance, sanity (a)(b)(c-A/R/held)(d partial), smoke (partial), TV parity; stopped by the container's GPU loss · files changed: experiments/E-0038/{code/*, results/{m1_ranges.json, sanity_abd.json, sanity_abd_prelatch.json, smoke/, parity/}, jobs.jsonl, report.md}; nothing else in the repo. Work dir /SSD/dl_imp_vla/work/E-0038/.

## Cleanup
- Killed all my processes after the GPU loss (runners, pools, 8+4+... baseline servers via servers.sh stop, test_c). None left.
- Deleted: work/E-0038/out/{dev, smoke_bad, parity_keep}, code/__pycache__, scratchpad files.
- Left on purpose: /SSD/dl_imp_vla/work/E-0038/{gl_nv (92 MB, NVIDIA EGL copy with its vendor json pointing here; needed by every run), out/sanity (7.7 MB), out/sanity_old (pre-latch, 7.8 MB, source of results/sanity_abd_prelatch.json), out/smoke (4.1 MB), out/parity (0.1 MB, copied to results/parity)}. Remove with process/site_cleanup.sh at close.
- Note: /SSD/dl_imp_vla/work/E-0034/gl_nv/vendor/10_nvidia.json points to the missing work/E-0031 path (E-0034's runner would fail EGL now); not touched (other experiment).
