status: probed        # probe call p6 ended 'probed'; full text: results/probes/p6.md


# Probe p6 (exec_p6, 2026-12-19) — status: probed; answer: rules 2-7 pass in run 2, rule 1 (host load < 8) fails; full text: results/probes/p6.md
- **Answer, one line per rule (p6_rules.md v2):** 1 host **fail** (node n57 load 46-53, limit 8; physical GPU id of the reference not logged); 2 reference **pass** (first clean direct start, designated before any chunk was read; an earlier attempt failed at its traces and is logged); 3 repair **run 1 fail** (cache copied to another path: 0 hits, 20 misses) / **run 2 pass** (same path: 20 hits, 0 misses, 21 files before and after, 4 of 4 starts); 4 order **pass**; 5 **run 2 pass**: tensors, noise and 20 of 20 chunks bit-equal in 4 starts (2 direct, 2 served) x 2 passes, both traces equal in applied actions, scorer events and every chunk CRC (8 of 8); run 1: smoke equal, one raw-chunk CRC differs in one trace (decision 3, t9 i10 D1); 6 **no boundary mismatch**; 7 scorer **pass** (17 of 17 cases: 9 p5 fixtures + the review's, arithmetic 1.3333); 8 audit done (diagnostic); 9 n/a.
- Same request twice in the reference process: 20 of 20 bit-equal. Diagnostic: two unseeded default starts on the same node differ from the reference in 20 of 20 chunks (max 3.9e-3, 2.9e-3) with bit-equal inputs, and their traces diverge from decision 1: the p5 spread reproduces and starting from the reference's cache removes it.
- **Audit (E-0043 moving runs, diagnostic):** 679 successes, 17 cannot be judged (another movable object touches the bowl inside the accepted window; the log ends at the old success), fixture contact is not logged at all; completions per minute old to new (lower bound - upper): OURS 1.92 to 1.76-1.92, PI0 3.55 to 3.15-3.55, TV 1.40 to 1.38-1.40, TV0 1.76 to 1.65-1.76, TV7 1.22 to 1.17-1.22, TVX 1.33 to 1.26-1.33; on tasks 2, 6, 8, 9 only task 2 is touched (OURS 1, TV 1, TV7 2 episodes). E-0058 p4's 50 moving episodes cannot be judged (logs deleted).
- Missing for a pass: a quiet node (load < 8) and a rerun of the reference and of run 2's starts there (about 12 GPU-min); latency not measured.


# Probe p4 (exec_p4, 2026-12-19) — status: probed; Part 4 not run
- **Answer (plan 1219-1023-D2 S1): replan.** Unresolved: official openpi pi0.5 does not repeat across server starts (first chunk differs in all 10 cells, outcome same in 9 of 10, up to 4e-3 per chunk between processes) and its timing (median 156.7 ms = 4 steps of 50 ms, p95 165.3 ms) was taken at host load 41 (not quiet; GPU idle). Part 4 not run (precondition), board untouched.
- **Part 1 adapters pass:** pictures bit-equal, state 5e-7, chunks equal to 8e-7 (released) and 6e-7 (BC, against the whole turbo_bcall.pth) when the reference's DINOv3 runs in fp32; against the evaluator's own "fp32" (DINOv3 in bf16 autocast) the gap is 4.2e-3 / 8.5e-3 normalised, a precision definition, not an adapter fault. BC's stored text features equal turbo_bcall.pth's own text encoder (9e-5); the served model alone has the released one (differs 0.25), unused. Ten cells at rest: evaluator and runner agree 20 of 20 (8 of 10 each; both shifted task-8 cells fail on both paths).
- **Part 2 scene passes:** runner poses at the first control step = our settled poses (0.009 cm); inits passing the 1 cm rule: task 2 48/50 (not 18, 27), task 6 50/50, task 8 45/50 (not 3, 4, 33, 46, 47), task 9 50/50. Moving, ten cells, three Pi arms: shifted cells 5 of 9 successes (OURS 2, TV released 1, TV BC 2) against 9 of 9 on the unshifted cells of tasks 2 and 8; controls reproduce E-0043's recorded outcomes 24 of 24. Scripted gates on tasks 2, 6, 8, 9: g1 80/80, g2 pass (max 3.79 mm), g3c gate true.
- **Pending p3 arms:** F2 (3.3.7, OSMesa) 30/30; F3 (torch 2.7.1, OSMesa) 26/29, one unit still running.


# Probe p3 (exec_p3, 2026-12-19) — status: probed (A, B, C, D1 question); D not done; one registered run still going
- **Frozen release run: 197 of 200** (line 179; failed: task 9 inits 0, 16, 18). Against our stack (176): +24 / -3; task 5 20/20 (ours 2/20).
- **A.3:** the renderer does not matter (release env + hardware EGL 29/30 vs 30/30); MuJoCo 3.3.7 in the release env loses nothing (30/30, task 5 10/10); in our stack the 2.3.7 swap loses 11-12 of 30 on tasks 0, 5, 8 and the loss is gone when either torch 2.3.1 + transformers 4.56 (29/30) or numpy 1.26 + opencv 4.6 + scipy 1.13 (27/30) is put back (Pillow alone: 14/30). That arm is unstable (19 then 16 on a rerun).
- **B:** task-5 target bowl settles 3.53 cm apart in all 50 inits between 3.8.1 and 2.3.7 (3.3.7 = 2.3.7, so it is a 3.8.1 change); other tasks: task 8 5 inits, task 2 2 inits, the rest 0. Poses swapped (task 5, inits 0-9): our stack 0/10 -> 9/10 with the release pose; release env 10/10 -> 4/10 with our pose; the same bowl is approached first in 39 of 40, what differs is whether the ramekin is lifted. Moving-plate runner uses the same reset + 10 waits before the belt starts (read in code, not logged).
- **C (shared chain): fails.** E-0041 scripted gates: 3.8.1 100/100, 3.3.7 93/100, 2.3.7 88/100. Our head clean Spatial 50 units: 50/50 (3.8.1), 50/50 (3.3.7), 46/50 (2.3.7). FP32 vs bf16 (released and BC checkpoints, 20 units): in the 2.3.7 stack within 1 unit; in our stack the released checkpoint 9 vs 12 (task 5).
- **D1 question:** on the 18 on-the-ramekin cells of the used 210 the bowl settles 3.72 cm off the ramekin centre in our LIBERO-Plus stack and 1.45 cm in the release env; the two bowl positions differ by 3.53 cm in all 18 cells.
- **Branch (plan 1219-0545-D2 S1):** line met (197 >= 179); shared-chain check not met (gates) and D not done -> replan. Facts for choosing the simulator: p3.md last table. Not chosen.
- **Not done:** D (openpi timing on a quiet GPU, two server starts, Pi rehearsal): host not quiet, openpi files deleted, rehearsal moot before the chain passes. No Pi value written; board untouched.
- Pending: E-0058-p3-a3 (F2, F3 OSMesa arms, 12 processes, GPUs 4-7); read with `python3 code/p3_read_a3.py` on gs09. GPUs 0-3 released.


# Probe p2 (exec_p2, 2026-12-19) — status: launched, results pending
- Release environment built apart from ours (gs09 work/E-0058/relenv; every pin matches except Python 3.9.23 for 3.9.25 and conda-forge Mesa 21.2.5 for 21.2.6; list in results/probes/p2_data/relenv_pip.txt). The unchanged released evaluator runs in it.
- OSMesa is single-threaded: ~15 min per episode, so the frozen 200 is split into 40 processes (10 tasks x 5 inits; one shim: INIT_OFF slices the init list). Run **E-0058-p2-frozen**, GPUs 0-3, eta 07:50 local. Start-scene settle study (CPU, both stacks, 10 tasks x 50 inits) **E-0058-p2-settle** running.
- **No score yet.** Not done: A.3, pose swap, Part C, Part D (the host is saturated; timings would not be quiet-GPU). Details and the next call's steps: results/probes/p2.md. Read-out: `python3 code/p2_read.py` on gs09.
- Release of GPUs 0-3 is NOT yet appended: the frozen run still uses them.

# Probe p5 (exec_p5, 2026-12-19) — status: probed; answer: replan (openpi repeatability fails by rule, scorer fixture fails, release-stack geometry and timing open); full text: results/probes/p5.md

# Report E-0058 — probe p1: qualification of the two references (TurboVLA, pi0.5), repeatability, labels after success

## Answer (plan 1219-0343-D2 S1)
**Not "both qualify -> S2"; replan, with a one-line fix available.**
- **TurboVLA fails the frozen line by 1.2 pp: 176/200 = 88.0% against 89.2%** (released evaluator, paper protocol, 20 per task, our simulator). All of the shortfall is task 5 (2/20); the other nine tasks give 174/180 = 96.7%. The released evaluator itself fails task 5 here, so the gap is **not our runner's**; it is our **simulator version**: MuJoCo 3.8.1 here, 2.3.7 for the release. Under 3.8.1 the bowl that sits on the ramekin in task 5 settles 3.7 cm off-centre and 0.8 cm higher in the 10 wait steps (under 2.3.7: 0.5 cm, seated). The paper's 99.2% is reproduced in neither simulator (my private 2.3.7 copy gives 77% overall, not a faithful stack).
- **pi0.5 qualifies, but as a different model**: our server serves LeRobot's `pi05_libero_finetuned`, not the official openpi `pi05_libero`. Clean Spatial 50/50 (official-like schedule), 48/50 (deployed schedule); the official checkpoint through the official server and client: 49/50 = 98.0% (published 98.8%). Actions of the two on 20 recorded observations differ by 0.025 mean (3.6% of range), as much as the official model differs from itself between two noise draws (0.020).
- **Repeatability:** pi0.5 has two variants of its first chunk (differ by 0.0042 max) depending on the server start; a fresh inductor/triton cache per start gives one variant, bit for bit, in 6 of 6 starts. Outcomes flip in 1 of 20 moving episodes between variants. TurboVLA repeats exactly (10/10 traces, 2 starts). The moving runner reproduces E-0043's rows (stop-if not triggered).
- **Labels after success (12 moving + 6 at rest):** all reached the stay; in the 5 s after it the bowl is still on the plate in 10/12 moving (6/6 at rest); the hand touches the bowl in 8/12, comes back in 9/12 and re-closes the gripper in 9/12 (at rest: stays away, 0 closes). Usable only with a "bowl on plate, no table contact" filter. Our head's training episodes stop at the success (0 chunks after it).
- **Cells frozen**, but scenes cannot be disjoint (tasks 0, 1, 6, 8 have no unused init state): cells are (task, init, plate seed) triples with fresh seeds; collection scenes are disjoint from scoring scenes. Development run not made (A did not pass).
- **Chain (F):** exists on paper in E-0043 stageB (untested end to end); feasible in principle, needs a dry run.

## What the PI decides
1. TurboVLA qualification: (a) accept the nine-task panel (174/180 = 96.7%) and carry task 5 as a stated simulator artifact (E-0043 already has a task-5-excluded panel), or (b) rebuild the release's environment (MuJoCo 2.3.7, Python 3.9, torch 2.3.1, OSMesa) and rerun the 200.
2. Earlier results touched by the simulator fault (not changed): E-0038 parity (44/50), E-0034, E-0041, E-0043 full panels (every TurboVLA number that includes task 5, e.g. 112/150 and R 1.370; without task 5 R 1.142 [0.72, 1.82], OPEN), the D2 plan's baseline line. Sign: TurboVLA's task 5 would rise, so OURS-over-TV on full panels shrinks, possibly reverses. Whether OURS fails task 5 for the same reason is not known.
3. Call the pi0.5 reference "LeRobot pi05_libero_finetuned", or add the official checkpoint (recipe: code/b_openpi_setup.sh).

## Milestones
- [x] code written (experiments/E-0058/code, hash c6f811a0e8a90a45)
- [x] sanity: released evaluator on nine tasks 17/18; our runner vs released on the same units agree on outcomes; moving runner reproduces E-0043 rows (TV 10/10 identical traces)
- [ ] smoke / production scorer / full run: not applicable (probe call, no prereg)
- [x] probe p1 written: results/probes/p1.md

## Against published work
| quantity | published | ours | note |
|---|---|---|---|
| TurboVLA clean Spatial | 99.2% (arXiv:2607.27205, Table 1) | 176/200 = 88.0% (82.8-91.8); without task 5 174/180 = 96.7%; task 5 2/20 | simulator version (A.3); pass line 89.2% not met |
| pi0.5 (official openpi checkpoint) clean Spatial | 98.8% (openpi README) | 49/50 = 98.0%, official server + client unmodified | reproduced |
| pi0.5 (LeRobot checkpoint, in use) | none found | 50/50 official-like, 48/50 deployed schedule | different checkpoint |

## Calls
- 2026-12-19 · exec_p5 · probe p5 (protocol p5_protocol.md, third version): five default openpi starts (not bit-equal: stop), cached-text action check (pass), Pi file identity (pass, files only), scorer fixtures (1 of 9 cases fails: fixture contact credited), release-stack geometry (killed, open), capacity (counts pass); rehearsal and latency not run · files changed: only inside experiments/E-0058 (code/p5_*, code/harness/p5_text.py, results/probes/p5.md, p5_data/, jobs.jsonl, report.md); Pi `~/llm_cost/e43` created then removed; gs09 work/E-0058/p5; nothing committed.
- 2026-12-19 · exec_p1 · probe p1: Parts A-F (released TurboVLA evaluator and variants, our runner on the same units, simulator-version test, official openpi pi05_libero setup and run, pi0.5 timing and repeatability, after-success runs, cells, chain notes) · files changed: only inside experiments/E-0058 (code/, results/, jobs.jsonl, report.md); gs09 /SSD/dl_imp_vla/work/E-0058; no other experiment's file touched, nothing committed.

## Breakdown and outputs
Per task, per arm and per setting: results/probes/p1.md (A.2, A.4, B.3, C.2, D tables). Failure types counted: TurboVLA task 5 under 3.8.1: wrong bowl reached (results/a2/released_t5_ep0_sheet.png); pi0.5 after success: bowl lost 2/12 (t3 i7: 11 table steps, 11 contact steps, 10.4 cm off; t5 i8: 36 table steps, 15 contact steps, 10.8 cm off). Examples: released task 5 init 0 fails (cap 220); pi0.5 t5 i9 touches the bowl 12 steps and re-closes for 55 steps yet the bowl stays on the plate (6.5 cm off-centre); at rest, t9 i30 stays 0.05 m away, 0 closes, bowl on plate (1.2 cm). Contact sheets: results/probes/PI0_mov_t3_i7_e0_sheet.png, t3_i8, t3_i9, t4_i7.

## Deviations from the prereg
None (no prereg). Deviations from the brief: Part E's development run was not made (the brief conditions it on A and B passing; A did not); Part B's "official inference path" was run through the official openpi server and client, not through our server; the MuJoCo 2.3.7 test is a private pip copy (not the release's full stack); P2 (pi0.5 start 2) has 15 of 20 moving episodes because I stopped its server by mistake.

## Audit findings
none yet.

## Problems / what a fix round needs
- A faithful reference environment (MuJoCo 2.3.7 + Python 3.9 + torch 2.3.1 + OSMesa) to settle the TurboVLA task-5 question and to re-state TurboVLA's moving-panel numbers.
- A stageB dry run (Pi policy + pi0.5 GPU server + TurboVLA on one environment clock) before S3/S4.
- pi0.5 servers need a fresh compile cache per start to repeat; the cause of variant B in the shared cache is not established.

## Calls (p6)
- 2026-12-19 · exec_p6 · probe p6 (rules p6_rules.md v2): copy of the openpi environment to the Slurm SSD (checksummed), five starts of the official openpi on one RTX 3090 (reference, 4 repaired with the reference cache, run 1 without hits and run 2 with 20 hits), 2 unseeded diagnostic starts, scorer copy recv_e58.py with 17 fixtures, audit of E-0043 moving runs. Files changed: experiments/E-0058/code/{p6_*.py,p6_*.sh,recv_e58.py,recv58_p6.py,rt_eval_p6.py}, results/probes/p6.md, results/probes/p6_data/, logs/p6-*.log, jobs.jsonl, report.md; none outside E-0058.

## Calls (p4)
- 2026-12-19 · exec_p4 · adapters (harness code/harness/p4h.py v1), ten cells at rest on two paths, poses inside the moving runner (code/rt_eval_e58p4.py), moving ten cells with three Pi arms, scripted gates, official openpi install + server + timing + two starts; files written: code/harness/*, code/p4_*.sh, p4_*.py, serve_openpi58.py, rt_eval_e58p4.py, results/probes/p4.md, results/probes/p4_data/*, jobs.jsonl, report.md; gs09 work/E-0058/{p4, openpi_venv, openpi_data}; no file outside experiments/E-0058; nothing committed.

## Calls (p3)
- 2026-12-19 · exec_p3 · finished p2's parts A.3, B, C and the D1 question, ran the frozen read-out; files written: code/p3_*.sh, p3_*.py, p2_settle2.py; results/probes/p3.md, results/probes/p3_data/*, results/probes/p2.md (PENDING pointers only), jobs.jsonl, report.md; gs09 work/E-0058/{ov, ovo, ovp, c41, pose, p2b/*, rel/p3_*}. No file of another experiment changed.

## Calls (p2)
- 2026-12-19 · exec_p2 · built release env, split the frozen run, started settle study; files written: code/p2_*.sh, p2_rel_run.py, p2_settle.py, p2_read.py, results/probes/p2.md, p2_data/relenv_pip.txt, jobs.jsonl, report.md; gs09 work/E-0058/{relenv,pipcache,condapkgs,libero_cfg_rel,p2b,rel/p2_*}; nothing outside experiments/E-0058; nothing committed.

## Cleanup
- p6: deleted /tmp leftovers and the cache of the failed attempt-0; kept the 20.7 GB copy at /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0058 (needed for the quiet-node rerun) and work/E-0058/p6 (356 MB); details in results/probes/p6.md. No process of mine left; GPU lanes released after each run.
Deleted on gs09 work/E-0058: uv_cache 7.8 GB, uv_boot, openpi_venv 138 MB, openpi_data 12 GB (official checkpoint; re-downloadable by code/b_openpi_setup.sh), gj, c/cache_*, c/*/snaps, c/*/g, d/frames, rel/video; local scratch copy of rollout.py, a temporary tar. Kept on purpose: gs09 work/E-0058/{code, rel, a2_ours, b, c, d, mj237 (14 MB, private MuJoCo 2.3.7 for a rerun), opc, openpi_repo (clone, small)}; local results/ (p1_data 7 MB gz, sheets, cells.json, inventory.json). No process of mine left; GPUs 0-3 of gs09 released in jobs.jsonl.
