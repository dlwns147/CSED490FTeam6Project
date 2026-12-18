status: done (2026-12-19). Stage S run, scored and audited (audit_1.md, pass): **hold, OPEN on both panels**. No board run and no more units follow (registered action). Text below the first two sections is the build log, kept as written.

# Breakdown and outputs
Moving plate, 150 paired units per arm; simulation with delays measured on the board. Source: results/full/stage.md, audit_1.md.

| level | our head | released TurboVLA | pi0.5 (our runtime) |
|---|---|---|---|
| all tasks, solved | 113 (1.92 per min) | 112 (1.40) | 132 (3.55) |
| by task 0-9, of 15 | 9 11 15 9 10 13 12 8 12 14 | 13 14 14 14 11 5 11 10 10 10 | 10 12 15 13 12 13 15 13 14 15 |
| without task 5, of 135 | 100 | 107 | 119 |
| plate at rest, of 50 | 50 (7.79 per min) | 50 (3.21) | 50 (7.71) |
| never lifted / lifted, not released on the plate / did not stay 3 s | 0 / 1 / 36 | 6 / 11 / 21 | 2 / 1 / 15 |

- Verdict contrast, ours against TurboVLA: rate 1.37 times [0.81, 2.47], success +0.7 pp [-16.7, +18.7]; without task 5 1.14 [0.72, 1.82] and -5.2 pp [-20.7, +9.6]. Open on both, and open whichever task is left out. The level totals hide opposite tasks: ours leads by 8 units on task 5 and trails by 4 to 5 on tasks 0, 3.
- At rest (descriptive) ours is 2.43 times faster [1.89, 3.09] at equal success; the lead is gone when the plate moves.
- Against pi0.5 (descriptive) ours trails on the moving plate: -12.7 pp [-22.7, -3.3], rate 0.54 [0.38, 0.77].
- After the run, on the logs (p6, p7; post hoc, one panel): the two heads need the same time up to the first release; our loss is 37 timeouts after it. Release error does not follow the plate's movement since the observation (slope -0.02 [-0.25, 0.19]). Why the placements fail is not established. p6's counts of how stays ended are wrong and replaced by p7's.

# Against published work
TurboVLA, clean LIBERO-Spatial: published 99.2% (arXiv:2607.27205, Table 1), here 44 of 50 (E-0038), -11.2 pp [-23.0, -4.8]: not reproduced; task 5 fails 0 of 5. The moving plate has no published number. pi0.5 and TurboVLA-BC are local variants. Audit scope: "Stage S GPU simulation with Pi-measured delays, fixed bowl and continuously moving plate, registered OURS and released FP32 TurboVLA configurations. Both moving panels are OPEN. No demonstrated throughput win, success noninferiority, board advantage or causal attribution." E-0058 p1 checks both references; a fault found there in our TurboVLA runner would also touch this comparison.

Work dir on gs09: /SSD/dl_imp_vla/work/E-0043/out (`$W`). Paths below are relative to experiments/E-0043 unless absolute.

# Built and checked
| part | result | file |
|---|---|---|
| Clearance | 10 of 10 tasks; 150 moving + 50 speed-0 units per arm. Replaced: task 2 init 18 -> 7, task 8 init 6 -> 7. Smallest plate range used 5.25 cm | results/units.json, ranges.json |
| Scripted gates, tasks 0, 1, 2, 6, 8 (not covered in E-0041) | g1 100/100; g2 pass; g3c 182/182 agree at 3 s, but only 6 of these releases were unstable, so this adds little on rejecting falls | results/gates_scripted.json, g3c.json |
| TurboVLA server, gs09 GPU | both checkpoints within 3.2e-6 of the exported graph; input and output code identical to the official evaluator | results/tv_gpu_check.json |
| TurboVLA-BC on the Pi against GPU | 61 real decisions: largest difference 2.7e-6, 0 of 732 gripper signs differ | results/tv_board_bc.json |
| Analyzer, known-answer tests | stage S and stage B: all pass, incl. incomplete panel, wrong checkpoint, wrong delay, win only because of task 5 | results/test_analyze_S.txt, test_analyze_B.txt |
| launch.sh / finalize.sh | dry run, see below | results/dry, results/dry2 |

TurboVLA-BC: the torch checkpoint is no longer on disk; its weights were recovered from its ONNX graph (gs09 /SSD/dl_imp_vla/work/E-0043/tv/bc_weights.pt).

# TurboVLA's time on the Pi (BC checkpoint, FP32, 4 threads)
results/tv_pi_ms.json (what stage S draws from), raw logs results/boardlogs_tv_timing/.
- Steady use, 20 min, 667 decisions, one per 1.8 s: **median 1198 ms**, p5-p95 1194-1219, range 1190-1504. Image and state preparation 4.2 ms, output 0.2 ms, both included. No drift; at most 74.9 C.
- In 50 ms steps: 24 (478 times), 25 (183), 26-31 (6). It varies by more than one step, so arms TV and TVX **draw a measured time per decision**, the same draws in both.
- Back to back, 5 min: median 1225 ms, 81.5 C, and the soft temperature limit flag appeared. Stage S does not use this phase.
- **Only BC was timed on the Pi.** The pilot then chose the released checkpoint: same architecture, so about the same time is expected, but its time and parity on the Pi are not measured.

# Checkpoint pilot (moving, Pi delay, inits 35-37, 30 units each)
results/pilot_tv.json (per unit too), raw episodes results/pilot_raw/, reader code/pilot_read.py.
| checkpoint | solved | completions per min | median s when solved | solved by task 0-9 | failures |
|---|---|---|---|---|---|
| **released (chosen)** | 22/30 | **1.32** | 25.1 | 3 2 3 3 2 0 2 2 2 3 | 3 never lifted, 2 never released on the plate, 3 did not stay 3 s |
| BC | 20/30 | 1.17 | 21.5 | 3 1 3 3 2 1 2 2 2 1 | 1, 3, 6 |

This follows the rule, but 22 against 20 does not show that the released checkpoint is better. results/config.json: released = TV, TV0, TV7; BC = TVX.

# Dry runs (tasks 1 and 6, inits 40 and 41, all arms, 48 episodes, gs09 GPUs 1-3, 7 clients per GPU)
- dry: interrupted after 5 finished jobs (8 result files on disk). The same command resumed and kept all 8 files. A second launch while running and changed arguments were refused. finalize then stopped on a bug in analyze.py (it did not expect our arm's decision log); fixed, tests rerun, dry finalized.
- dry2, fresh, with the code as it is now (code_rev 56ba2ad694d39403): 24 jobs in 112 s, servers about 2 min, continuations 50 s. With one result file moved away finalize refused ("INCOMPLETE PANEL"); the same launch refilled it with identical episodes.
- `full` is refused without a lock; another name is refused without --dry or --pilot.
- dry2 solved, moving / speed 0, of 4: OURS 4/4, TV 4/4, TV0 3/3, TV7 4/3, TVX 3/4, PI0 4/4. The printed "SIM-WIN" is from 4 units on 2 tasks and only shows that the code runs. It is not evidence.

# Do traces repeat?
- TurboVLA arms: 32 of 32 episodes identical between dry and dry2 (results/trace_check_dry_dry2.json), and 16 of 16 between 1 and 7 clients per GPU (results/trace_check.json, earlier server code).
- OURS: 7 of 8 identical. The NVIDIA renderer is not bit-exact: redrawing one state 20 times gave a difference in 4-12 of 120 states, at most 3 pixels by 1 level of 255 (results/render_check.json). This can change an episode now and then, in any arm; one outcome changed in earlier tests.
- PI0: 0 of 8 identical, 1 outcome changed, because its server changed between dry (not compiled, 606 ms a call) and dry2 (compiled, 127 ms). Two compiled servers agree exactly or differ by up to 0.003 in an action (modes compared in results/pi05_compile_modes.txt). **Its episodes were not repeated with the final server.** PI0 is not in the verdict.

# Projected wall time of stage S (1200 episodes, 240 jobs)
gs09, 3 GPUs, 21 clients: **about 30-50 min, 1.5-2.5 GPU-h** (budget 20). Slurm, 4 GPUs with 8 CPUs each: about the same; 1 GPU: about 2-3 h. Extrapolated from the pilot and dry2 (30-90 s start per job, 6-20 s per episode); nothing has been timed on Slurm.

# Must decide before the lock
1. (settled by p2) TV now draws from the released checkpoint's own Pi times (results/tv_pi_ms_rel.json: median 1191.9 ms, 90.6 % at 24 steps, 9.4 % at 25; parity 61 decisions, 1.5e-06, 0 of 732 gripper signs). The text above this line about BC's time describes BC; TVX keeps BC's file.
2. PI0 delay: constant 3 steps (120.7 ms, sd 0.5, E-0033, rounded up like the other arms). E-0038 mixed 2 and 3 steps.
3. Sanity "5 plain Spatial episodes per board arm succeed" was not run. The nearest evidence is dry2 at speed 0, 4/4 for OURS and TV, with the 3 s check and not the plain one. Run it or drop it for stage S.
4. Readings used: speed-0 units are inits 10-14; an episode ends at 1200 steps unless a 3 s window is running; pilot inits avoid 31-34, whose results are known.

To state in any result: our head was trained on moving bowls; BC on pi0.5 rollouts plus demonstrations; text features of both policies come from outside the board; TurboVLA solved 0/5 of task 5 at zero delay (E-0038) and 0/3 here; for TurboVLA, board-against-sim support is parity and timing only.

# Untested
- Everything on Slurm: the image, rendering with the node's driver, server start, speed, A5000 cards.
- Stage B (code/stageB): never run; its chunks must be changed to those of code/gen_jobs.py.
- Reading of the two rule rows of per_unit.jsonl by the kit's score.py.
- 8 clients per GPU (7 is the measured value).

# Next session, before the lock
1. Commit and push experiments/E-0043 on gs09 first: it is not in git, and the cluster checkout will not have it otherwise.
2. Follow cluster/README.md: copy the assets in cluster/assets_manifest.tsv (incl. work/E-0043/tv/: bc_weights.pt, aux_rel.npz, aux_bc.npz). The work/E-0043/out folder is not needed.
3. Smoke: `sbatch -p RTX3090 -J pi_E-0043-sl1 cluster/exp.sbatch E-0043 sl1 --dry 1 --tasks 1 --arms PI0,OURS,TV --conds mov`. Check the rendering, and compare TV with dry2: task 1 init 40 and 41 should give the same outcomes; exact traces may differ on another driver.
4. Full dry with all arms twice under two names (`--dry 1 --tasks 1,6`), finalize each, then code/trace_check.py on both, for PI0 above all.
5. Run score.py on a temporary copy with the dry per_unit.jsonl; settle the four decisions; fix check; lock; then `cluster/exp.sbatch E-0043 full`.

# Changes for cluster/exp.sbatch
- cluster/exp_run.sh already has an E-0043 block. It replaces launch.sh, which names GPUs 1-3 and CPUs 40-63, repeats its checks and calls gen_jobs.py and run_stage.sh unchanged. I read it but did not test it.
- code/run_stage.sh starts up to 20 continuation processes whatever the CPU count: make it follow the granted CPUs (slow on 8 CPUs, still correct). This changes the code hash: do it before the dry runs.
- code/servers.sh waits at most 10 min for the servers; on gs09 the start took 2 to 5 min because pi0.5 compiles. Raise it if a node is slower.
- Ports are fixed (10600-10602 + 10 x GPU) and there is one server list: never two E-0043 jobs at once, and a port clash with another user's job on a shared node is possible.
- finalize.sh must run inside the image (it uses /SSD paths). Keep one GPU type per run.

# Clean-up
- Pi: my servers are stopped and the folder ~/llm_cost/e43 is gone (checked again at the end): idle, 3199 MB free as before. Nothing was installed. The Hailo library's own logs in the home folder were written to and left, because I did not create them. The flag 0x80000 (soft temperature limit occurred) stays until a reboot.
- gs09: none of my processes is left, GPUs 1-3 are free, test folders are deleted. Kept in `$W`: clear, gate, g3c, pilot, dry, dry2, boardlogs, srv.
- jobs.jsonl: every run has an end line. No access value was found in my files (address, user, port, key name searched).

# p2 (2026-12-18): released checkpoint on the Pi, delay files, verdict rule, smoke
See results/probes/p2.md. Code hash bba7de7fed095e8b37d6827c9955edb4a0f05d5d01579ab22406de8e79bf4f55 (login node and gs09 checkout). Smoke: results/smoke/smoke.md, manifest.md. Tests: results/test_analyze_S.txt, _B.txt (ALL PASS, incl. review_2's counterexample -> OPEN). prereg.md still says "BC timing", "same draws" and the old cause wording: not edited here.

# Calls
- 2026-12-18 p2: timed the released checkpoint on the Pi (20 min, parity 61 decisions), built results/tv_pi_ms_rel.json; TV / TVX use their own delay files (make_runner.py, rt_eval_e43.py, gen_jobs.py, launch.sh); analyze.py ordered verdict on both panels, cause sentence removed; test_analyze.py extended; smoke dry4 + smoke.md / manifest.md. Changed: code/{analyze,gen_jobs,launch,make_runner,rt_eval_e43,test_analyze}.py|sh, new code/{smoke.sh,smoke_report.py,build_tv_ms_rel.py,gx.sh}; results/{tv_pi_ms_rel,tv_board_rel,tv_rel_vs_bc}.json, boardlogs_tv_rel/, smoke/, dry4/, test_analyze_*.txt, probes/p2.md; jobs.jsonl.
- 2026-12-19 p3: runtime identity logging (rtid.py; serve_tv43, serve_pi05_43, rt_eval_e43 via make_runner), analyzer refusals + claim flag + per-row runtime / inputs, end-to-end decision fixtures (fixtures.py), manifest and reference rows, dry5 + trace check + diagnostic. Changed: code/{rtid,fixtures}.py (new), code/{analyze,test_analyze,serve_tv43,serve_pi05_43,make_runner,rt_eval_e43}.py, code/{smoke.sh,smoke_report.py}; results/{smoke/,dry5/,test_analyze_S.txt,test_analyze_B.txt,probes/p3.md,probes/p3_diag.txt}; jobs.jsonl.
- 2026-12-19 p4: launch_2 points closed (no unit, no GPU): smoke.sh (--from-dry, end status, repeatability reported not gated), new code/rescore.sh + rescore.py, analyze.py claim wording (released TurboVLA only, TVX descriptive), smoke_report.py per-file digests, fixtures.py (hashes, exact wording), finalize.sh (PY from env); regenerated results/smoke/*, results/dry5/stage.*; added results/probes/p4.md, p4_test_analyze_S.txt, results/smoke/{rescore.json,fixtures_before_p4.json}. Code hash 2c6b91306bf09a23ae37d0bb7c52df89a1d50a11e320ec0755bb759d1a8fe8f5 on login and gs09.
- 2026-12-19 p5: closed launch_3's two points (no unit, no GPU): smoke_report.py takes the real-folder score and lock status from score.out and fails on a missing code locator; `LC_ALL=C sort` in the code hash. Changed code/smoke_report.py, code/rescore.py, code/fixtures.py; regenerated results/smoke/*; smoke --from-dry PASS on gs09, rescore OK; code hash d2805ea6…e6 on both hosts (results/probes/p5.md).
