status: running        # round 2 in progress (see Round 2); round-1 note:  infrastructure; steps 1-3 finished, A1 and A3 pass, A2 delay passes, A2 success is partly outside the registered band (see A2)

# Report E-0031 — board throughput and seed determinism

Code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, inside experiments/E-0031): e2a1471fdcd4a9a1 (first 16 hex).
No smoke / score.py / verdict.json: infrastructure experiment, no registered win/kill rows (prereg). Budget used: ~1.3 board-h (of 6), 0 GPU-h (the sim runs use CPU software EGL on gs09; the policy runs on CPU).

## Milestones
- [x] (1) profile one board episode end to end (5 cells + cProfile of one)
- [x] (2) seed: client seed + decision index to the Pi server; deterministic flags; A1 on 20 cells in sim
- [x] (3) speed cuts behind flags; A2 / A3 on the 30-cell panel (before, after, after repeat)

## (1) Time breakdown per board episode (before = original runner + deployed server, 5 cells, one process per job)
Mean seconds per episode (results/prof5_breakdown.md has all 5 cells): total 80.0 = process start/imports 1.5 + lerobot import and env build 10.4 + env.reset 8.7 + episode loop 59.4 + json write 0.0 (rest ~0). Inside the loop: **env.step 58.1 s** (physics + two camera renders per step; ~110 steps x 0.53 s), policy pre-processing 0.0, `P.plan` 1.2 s in total (client resize/bytes 0.2, round trip 1.0 = Pi NPU-now 0.2 + NPU-prev 0.2 + head 0.4 + network/other 0.1), other loop code 0.1.
cProfile of one episode (results/ none kept; read in the call): of 78 s, `mjr_readPixels` 30.9 s and `mjr_render` 21.8 s (software EGL, 240 renders), reset 17.5 s (two resets in the profiled process), imports 11.7 s. gs09 load average 22-42 (other users); the render is CPU-bound there.
The claim "Pi compute ~30 s per episode" (prereg) does not match: Pi compute (NPU + head) is ~1 s per episode here (~13 decisions x ~70 ms); a decision is made every ~8 steps, not every step. The 80-105 s is ~75% simulator rendering, ~25% per-job start-up (imports, env build, reset).
Original 30-cell panel pass (30 jobs one after another): chain wall 2932.5 s = **97.8 s per episode**.

## Changes (all behind flags; defaults unchanged)
Files outside experiments/E-0031/: none changed in the project. The PI must copy `code/rt_eval_exp31.py` to rt_gate/ if kept (it is generated from rt_gate/rt_eval_exp.py by code/patch_client.py; sha of the base 65599bd0ba0a = the gs09 checkout's) and `code/pi_policy_server31.py` (generated from rt_gate/pi_policy_server.py by code/patch_server.py).
Client (`rt_eval_exp31.py`):
- `E31_SEED=1`: the request carries (seed*1000003+episode, decision index) after the usual message, steps field has bit 0x10000 set; the reply carries 4 extra floats (server queue/pre-NPU ms, NPU-to-head ms, total ms, queue wait ms). Without the flag the message and reply are the old ones.
- `E31_DET=1`: python `random` seeded, `torch.use_deterministic_algorithms(True, warn_only=True)`, cudnn deterministic, benchmark off. (torch/numpy per-episode seeds were already set by the runner.)
- `E31_LAZY=1`: `sim.render` (installed again after every reset) is skipped on steps whose observation no decision can read: a render happens when `t+1 >= nxt - hgap - 1` or t < 4, else the cached image is returned. `E31_LAZY=poison` returns constant grey instead of the cache, to prove the skipped frames are never read.
- `E31_PROF=1`, `E31_ACTS=1`: timestamps per episode/decision in the json (`prof`, `prof_dec`), every 16x7 chunk saved to `*.act.npy`.
- helper imports (camframe, cf_query) point to /NAS/.../rt_gate (needed because the file runs from the work dir).
Pi (no existing Pi file modified; originals untouched, so no backup needed): added `~/llm_cost/vla_rt/pi_policy_server31.py` (sha256 19ac2424e918...). It is pi_policy_server.py plus: head noise `default_rng([seed, decision])` when the extended message arrives (else the old shared `default_rng(0)`), server timings in the reply, a threaded accept loop where decisions run one at a time under a lock (so each decision's measured NPU/head time is solitary compute; queue wait is reported separately), env overrides for port/checkpoint dir/fake NPU (sim only). The deployed pi_policy_server.py on the Pi differs from rt_gate/pi_policy_server.py (no TSA branch; same maths for this head); the new file is built from the rt_gate one.
Chain (`board_chain31.sh`): one Pi server pair per chain, `E31_PAR` parallel simulator clients (default 1), per-job start/end stamps, Pi head file copied and removed per chain (as g380.sh), hash check against the frozen head / HEF (8ecc2aec..., e68560fc... verified in every chain's manifest).
Incident: the first "after" launch ran 8 clients against a Pi that still held an earlier single-threaded copy of the new server; 7 clients starved for 20 min. I killed that chain (my pids only), copied the threaded file, deleted its output and relaunched (jobs.jsonl: board-after failed, after2). No result from it is used.

## A1 seeded determinism (simulation, 20 cells = the first 20 of the panel, seed 5101; fake deterministic NPU stand-in for the Hailo encoder, the real flow head and the board client code path, `--dd_mix 0.5` for delays)
| comparison | cells | same outcome and steps | same #decisions | same delays | max abs diff of all 16x7 chunks |
|---|---|---|---|---|---|
| run 1 vs run 2, same seed | 20 | 20 | 20 | 20 | **0** (threshold 1e-5) |
| seed 5101 vs seed 5207 | 20 | 20 | 20 | 0 | 2.33 (the noise changes; delays change because `dd_mix` is also seeded) |
(results/a1_repeat_same_seed.md, a1_other_seed.md). Caveats: with the fake encoder all 20 episodes run to the step cap (0/20 success), so the traces cover failing episodes of 36 decisions; the real Hailo encoder was not in this check. A1 passes on the registered terms (identical outcomes and traces, max diff 0 <= 1e-5).
On the board the measured delays are real and vary, so board traces are not reproducible by design; the noise per decision is keyed.

## (3) A3 throughput and A2 equivalence (30-cell panel = 15 Robot-init + 15 Language of E-0025's frozen cells, seed 5101, one episode each, same cells in every pass)
Before = original runner + deployed server, 1 job at a time. After = seeded threaded server + lazy render (E31_LAZY=1) + 8 parallel clients on gs09 (the Pi still serves one decision at a time).
| pass | chain wall | s / episode | 
|---|---|---|
| before | 2932.5 s | 97.8 |
| after (run A) | 327.9 s | **10.9** |
| after (repeat B, identical) | 336.3 s | 11.2 |
Speed-up 8.9x. In-process time per episode in the after runs is 71.4 s (8 clients share the CPU; env.step 46.6 s per episode, start/imports 1.8, env build 12.0, reset 9.0), so the cut is mostly parallelism; lazy render cuts env.step by 44% in the sim check (133.2 -> 73.9 s per 282-step episode, 250 of 564 renders skipped), parallelism hides the rest.

A2 (results/a2_a3.md, a2_after_vs_after_repeat.md):
| group | n | before | after A | after B | flips before->A | flips A->B |
|---|---|---|---|---|---|---|
| Robot-init | 15 | 13 | 12 | 11 | 1 (1 lost) | 1 (1 lost) |
| Language | 15 | 12 | 11 | 12 | 3 (2 lost, 1 gained) | 1 (1 gained) |
| all | 30 | 25 | 23 | 23 | 4 (13%; 3 lost, 1 gained) | 2 (7%) |
Registered reversal bands (E-0025): Language 3-10%, Robot-init 10-17%. Before->after: Robot 1/15 = 7% (below band), **Language 3/15 = 20% (above the 3-10% band)**, pooled 13%; after A->B (same code, board noise only): Language 1/15, Robot 1/15. n = 15 per group, so one cell = 6.7 points; success differences are 1 cell (Robot) and 1 cell (Language) in net terms. I do not call the Language flip rate equivalent; it exceeds the band with a small n.
Per-decision delay (50 ms steps; delay = ceil((NPU-now + head ms)/50)), all 30 cells:
| arm | decisions | mean | median | p95 | share delay 1 | Pi NPU+head ms median / p95 |
|---|---|---|---|---|---|---|
| before | 519 | 1.303 | 1 | 2 | 0.697 | 48.1 / 59.2 |
| after A | 560 | 1.068 | 1 | 2 | 0.932 | 42.4 / 50.7 |
| after B | 545 | 1.064 | 1 | 2 | 0.936 | 42.5 / 50.5 |
Median and p95 steps are not worse (1 and 2 in all). The delay distribution is however different: the head's median time fell from 32.2 ms (before) to 26.7 ms (after A and B, identical), so the share of 1-step delays rose from 0.70 to 0.93. Cause not established; changes between the arms on the Pi are the threaded server (head runs in a worker thread) and time of day (before ran ~1 h earlier). Because the after arm sees shorter delays, it is not the same protocol condition as the E-0025 board runs; the 3 lost / 1 gained cells above cannot be attributed to noise keying alone. Breakdown by task/cell: results/outputs.jsonl (per cell and arm: ok, steps, every decision's delay); network round trip median 75 -> 70 ms (p95 87 -> 116-122 ms in the after arm, from queueing among 8 clients; queue wait is excluded from the delay).

## What is kept / recommended
- Kept (A1 and A3 pass): `E31_SEED`, `E31_DET`, `E31_LAZY`, threaded Pi server, chain with `E31_PAR`. Lazy render is proven read-free by the poison run (20 cells: identical outcome, steps, delays and all action chunks to the non-lazy run, max diff 0).
- Open before using the fast chain for a result that must match E-0025: A2 success on Language is outside the registered band and the Pi head time dropped 5 ms between arms (unexplained). A cheap next test: run the "before" configuration (original runner, deployed server) once more on the panel to see whether its head time is 32 ms again, and the new server with `E31_PAR=1`.
- Parallel clients leave the per-decision measured delay unchanged only because decisions are serialised on the Pi; with a real robot there is one client.

## Remaining bottleneck
gs09 CPU software rendering of two cameras per sim step (~0.5 s per step under load 20-40) = 70% of episode time even after skipping ~44% of renders; then env build + reset ~20 s per job (persistent env per chain not implemented, would save ~20 s per episode but needs a reset path that matches `--reset-seed`; not done). Pi compute is ~1 s per episode and is not a bottleneck.

## Calls
- 12-12 · exec_1: profile (prof5, cprof), seed/det/lazy patches, A1 sim, lazy-render proof, before/after/after-repeat board passes · changed only inside experiments/E-0031/ (code/, results/, jobs.jsonl, report.md); added ~/llm_cost/vla_rt/pi_policy_server31.py on the Pi; created /SSD/dl_imp_vla/work/E-0031/ on gs09.

## Breakdown and outputs
Tables above; results/outputs.jsonl has per cell and arm (before / after) ok, steps and every decision's delay. Failure types were not classified (infrastructure run; the 7 lost/gained cells are in a2_a3.md as counts only). No quoted examples.

## Deviations from the prereg
- A1 used a fake deterministic NPU encoder in sim (the Hailo encoder exists only on the Pi) and all 20 episodes ended at the step cap.
- A2 compares one board pass per arm (plus one repeat of "after"), not the board-vs-board distribution of E-0025.

## Problems / what a fix round needs
See "Open" above. The prereg's statement that Pi compute is ~30 s per episode is not what was measured (~1 s).

## Cleanup
Deleted: gs09 /SSD/dl_imp_vla/work/E-0031/out (20 MB: sim and board outputs, logs, act.npy), sim logs, scratchpad copies; Pi: head checkpoint copy and chain logs (done by the chain). Left on purpose: gs09 work/E-0031/code (+ *.env, chain logs) for the PI's launch of further passes; Pi `pi_policy_server31.py` (new file, 6 KB); no process left running (checked on gs09 and the Pi).

## PI close of round 1 (2026-12-12 21:00)
- Kept: fast chain (rt_gate/rt_eval_exp31.py, pi_policy_server31.py, board_chain31.sh committed from code/). Any board comparison from now on runs every arm on the same chain; old board numbers (slow chain, 1-step delay share 0.70) are not directly comparable with fast-chain numbers (0.93).
- Round 2 (exec_2): explain the head-time shift (re-run the before configuration), GPU EGL rendering instead of CPU software rendering, persistent env per job group; acceptance as the prereg.


# Round 2 (exec_2, 2026-12-12)
status: running (detached jobs; nothing in this section is a result yet except the facts marked "measured")

## Facts measured so far
- **GPU EGL works in the dlimp container.** The container has no NVIDIA EGL library (the NVIDIA runtime exposes compute only; /usr/share/glvnd is absent). I copied the host's 535.309.01 libs (libEGL_nvidia, libnvidia-eglcore / glcore / glsi / tls, libGLESv2_nvidia, libGLX_nvidia; driver version equals the kernel's, 93 MB tar) to /SSD/dl_imp_vla/work/E-0031/gl_nv/lib with a vendor json; `E31_GLGPU=<id>` in code/run_plus31b.sh unsets the software-render variables, points `__EGL_VENDOR_LIBRARY_DIRS` there and sets `MUJOCO_EGL_DEVICE_ID`. A mujoco.Renderer test renders on both paths (0.070 s CPU vs 0.030 s GPU for a trivial scene).
- **GPU render is near-identical, not identical, to the CPU render** (results/r2_imgcmp.txt; 3 tasks 531 / 1208 / 463, reset seed 5000, zero actions, agentview `image` and wrist `image2` at steps 0, 5, 20): max abs pixel diff 74-111 (of 255), mean abs diff 0.71-1.02, 45-54% of pixels differ. The diff is the same at step 0 and 20, so it is the rasteriser (llvmpipe vs NVIDIA), not the dynamics. Whether chunks stay identical is decided by the sim run below (10 cells, fake NPU).
- **Persistent env per job group: the panel gives no env reuse.** The 30 cells are 30 different tasks (LIBERO builds one env per task), so an env cannot be reused across cells; what a persistent process saves is python / torch / lerobot / robosuite import (~1.8 s per job) and the GL context. `code/rt_multi31.py` runs the lines of a jobs file in ONE process with runpy (the runner's own `env.reset(seed=reset_seed+ep)` is untouched, so `--reset-seed` semantics are the runner's; each cell closes its env). The identity check against separate processes is in the sim run below.
- ssh to gs09 hung for ~10 min because the ControlMaster socket under ~/.ssh/cm was stale; all my later calls use `-o ControlPath=none -o ControlMaster=no` (the stale socket was left, not mine to delete).

## Jobs (all detached on gs09; ids in jobs.jsonl; logs gs09:/SSD/dl_imp_vla/work/E-0031/)
1. `E-0031-r2-before2` then `E-0031-r2-par1` (driver r2_step1.sh, pid 236506): step 1, original runner + deployed server (1 client) and fast chain with E31_PAR=1, 30-cell panel each; outputs out/before2, out/par1 (Pi cleans up its files at each chain end).
2. `E-0031-r2-simgl` (driver pid 254158): imgdump (done) then sim_r2.sh: 10 cells, fake NPU, seed 5101, variants cpu_sep / gpu_sep / gpu_multi (GPU 0; renders only, < 1 GB), outputs out/sim/*; compare with `a1_compare.py` (action chunks) and wall.txt (s per episode).
3. `E-0031-r2-gpumulti` (driver pid 256531, waits for 1 and 2 to end): step 4, board_chain31b.sh gpumulti: 8 persistent workers, EGL on GPUs 0-3 (two workers per GPU), lazy render, seeded Pi server; output out/gpumulti.
Next call: `bash code/r2_pull.sh <dir>` then the a2_analyze.py / a1_compare.py commands in its comments, fill A2 / A3 and the delay-share tables per group, and clean up (gs09 work/E-0031/out, gl_nv, egltest files; Pi files are removed by each chain).
GPU rendering competes with E-0032's processes on GPUs 0-3 for compute (the render needs < 1 GB; I did not touch others' processes). My sim runs and the board chain share gs09's CPU with each other (the box load is ~40 from other users), so the s/episode of simultaneous runs are not clean timings; the step-4 chain starts only after steps 1 and 2 have ended.

## Calls (round 2)
- 12-12 · exec_2 (call 1): launched the three jobs above; render check; changed only inside experiments/E-0031/ (new: code/run_plus31b.sh, rt_multi31.py, sim_variant2.sh, sim_r2.sh, imgdump.py / .sh, imgcmp.py, board_chain31b.sh, gpumulti.env, r2_step4.sh, r2_pull.sh; jobs.jsonl, report.md); on gs09 work/E-0031/{gl_nv, code additions, r2_step1.sh, par1.env, before2.env, egltest.*, out/*}. Files outside E-0031: none. Pi: no change this call.

## Cleanup (call 1)
Deleted: local scratchpad copies (nvgl.tar 93 MB, helper scripts). Left on purpose (running or needed by the next call): the three detached jobs above, gs09 work/E-0031/{out, gl_nv (93 MB), code, *.env}, the stale ssh ControlMaster socket (not mine). No Pi files from me remain between chains.
