# Report E-0032

status: running

## Milestones
- [x] step 1 pipeline: base eval jobs written (code/gen_jobs.py), smoke of eval path, collection and takeover replay done
- [~] step 1 base eval on 105 plus cells + 10x20 std inits: RUNNING (run E-0032-base-eval, gs09 GPUs 4-7, 115 jobs, 16 parallel; started 2026-12-12 ~20:34 KST)
- [~] step 2 data collection (common pool): RUNNING since ~20:44 KST: E-0032-pool-g09b (gs09 GPUs 0-3, 80 of 150 jobs) + E-0032-pool-slurmc (Slurm 4 GPUs, 70 jobs; -slurm and -slurmb failed at start: relative path, then no NVIDIA driver in singularity because renv.sh clobbers LD_LIBRARY_PATH; fixed by Slurm-only copies work/E-0032/pool.sh and rt_run_plus_sl.sh on the Slurm SSD; whether slurmc's teachers came up was not verified before this call ended). 150 jobs = 140 Plus training ids x 2 eps + 10 std tasks x 10 eps (inits 20-29), all disjoint from the 105 eval ids. First attempt (E-0032-pool-g09 / -slurm) failed at once (relative jobs path), nothing ran, relaunched.
- [~] steps 3-4 (recovery, arm sets, train C/R, eval): chain driver code/chain.py running as kit helper `E-0032/chain` (process/helpers/E-0032-chain.log, time limit 10 h, ends 12-13 06:44). It waits for collection, then runs everything below and writes its own jobs.jsonl lines.
- [x] step 5 code/analyze.py (rev 3 decision rule, mechanism table) and results/board_manifest.json (100 cells, frozen before any stage-S scoring) written; analyze.py tested on synthetic jsons only.
- Registered full smoke (rule 7: manifest.md, known-answer contrast on score.py, decision cases): NOT complete, see results/smoke/smoke.md.

## What was found / built (facts)
- Base checkpoint ckpt/t2_l10_dagger3bcall.pt (suite 'ten'); its training mix = turbo_ft/dagger_l10_[12] + dagger_bcall_L10 (train_t2.py --suite ten --tk_filter 0 --task_text_raw 1 --task_text bcall2_text.json, no --init_ckpt in the original; g301_chain.sh). Copied (npz only, 5.7 GB) from gs11 to gs09 /SSD/dl_imp_vla/work/E-0032/old/ plus pi05feat_spatial.npz (665 MB, needed by serve_pi05.py) to /SSD/dl_imp_vla/turbo_ft/ on gs09 (it was missing there).
- Evaluation cells: 105 LIBERO-Plus LIBERO-10 task ids = those of g329.jobs (code/eval_plus_ids.txt), seed 5000, init0 0, 1 ep each; standard: tasks 0-9, 20 eps each (init0 0), seed 5000.
- Training-side cells: the 280 LIBERO-Plus LIBERO-10 ids of the earlier collection g301c (code/train_plus_ids.txt, disjoint from the 105 eval ids; asserted in gen_jobs.py) and standard inits 20-29. Caveat: the base was itself trained on rollouts from those 280 ids (g301c) — they are training inits for it, as the prereg requires, but not new to it.
- Collection time: ~7 min per 2-episode job incl. teacher calls on a loaded GPU. A full collection of 140 plus ids x 2 eps + 10 std tasks x 10 eps = ~380 episodes; at 4 GPUs x 4 parallel that is about 2-3 h (estimate, not measured at scale).
- Takeover replay works as a recovery-segment collector: same seed gives a bit-identical student prefix (max abs diff 0.0 over 100 frames), pi0.5 takes over at the first plan >= K. So the plan for arm R: collect with the student alone (arm C data), list failed episodes from the json rows, replay each failed (task, init, seed) with --takeover K,K for K in {120,240,360} (code/gen_jobs.py recover --fails), keep teacher-successful episodes from the takeover frames on (code/mk_recovery.py). Deviation to flag: prereg step (3) says rewind "K states before the first irreversible event"; replay at fixed K steps is the implemented version.
- Open problem: train_t2.py loads all frames of --dagger files; the takeover files contain the student prefix frames too, mk_recovery.py keeps only tk frames of successful episodes. Matched steps/teacher budget for C vs R not yet fixed in code.
- prereg.md has no predictions block, so scripts/score.py has no win/kill rows; the go rule / C-base / R-C bootstraps must come from a script in code/ (not written yet).

## Chain (what code/chain.py does, in order; state in results/chain_state.json, failure in results/chain_FAILED.md)
1. wait collection ends (gs09 .end file + Slurm jobs.jsonl line); needs >=140 of 150 json files.
2. tar Slurm pool into gs09 work/E-0032/new/pool; code/recover_plan.py: per failed student episode the rev 3 trigger (first close after which the target object does not rise > 2 cm within 40 steps; takeover step = max(trigger-20, 0)); ineligible failures counted per reason (results/recovery/recover_table.md, fails.json). Replay = re-running the same (task, init0+k, seed+k, 1 ep) with --takeover s,s (collection replay was bit-identical in smoke, 0.0 max diff); this replaces the sim-state restore of the prereg text (deviation).
3. replays: gs09 8 GPUs (waits for base eval end) + Slurm 4 GPUs, 2/3 : 1/3 of the jobs.
4. code/build_sets.py: teacher compute unit = pi0.5 label queries = labelled frames (pool frames; recovery: frames from takeover on of every branch, failed ones included). Rc = recovery queries; R = first N-Rc pool frames + accepted recovery segments; C = all N pool frames (the last Rc frames in manifest order are its extra labels). Per-task attempts / successes / frames in results/sets.json. <5 tasks with an accepted segment -> chain_FAILED.md = infeasible.
5. train C, R (code/train_arm.sh: train_t2.py --suite ten --init_ckpt t2_l10_dagger3bcall.pt, old BCall L10 mix + added set weighted 0.5, hist_fix 1, early_w 8,0.5, 8000 iters, seed 0 = g363-style line transposed to suite ten; I did not find the literal g301 line, so these hyperparameters are assumed).
6. eval C (gs09 0-3) and R (4-7) on the same cells / seeds as base; missing cells re-run once.
7. Then, by hand: `bash code/pull_results.sh; python3 code/analyze.py results/eval` (needs base eval end).

## Next call
0. Check process/helpers/E-0032-chain.log and results/chain_state.json first. Stage-S GPU-h projection against the 12 GPU-h cap is NOT yet computed: needs the measured recovery and training wall times; compute from jobs.jsonl start/end x GPUs after the chain ends.
1. When E-0032-base-eval ends (gs09 work/E-0032/base_eval.end, results under work/E-0032/eval/base/), run `python3 code/summarize_eval.py <copied dir>` (per-unit ok, no-lift, closes) and compare with 57.1.
2. Launch collection (gen_jobs.py collect; pool.sh with TEACH=1 starts one pi0.5 server per GPU), then recovery replays, then train C and R (train_t2.py as in the g301 line, --init_ckpt t2_l10_dagger3bcall.pt, --hist_fix 1, same --iters), then eval of both with gen_jobs.py eval --ckpt.

## Breakdown and outputs
None yet (base eval still running). Smoke units only: results/smoke/eval_units.jsonl.

## Calls
2026-12-12 call 2 · read prereg/pipeline; copied old training data + pi05 feature file to gs09 (outside project); wrote code/{gen_jobs.py,pool.sh,sync_code.sh,summarize_eval.py,mk_recovery.py,eval_plus_ids.txt,train_plus_ids.txt}; smoke runs; launched base eval. Files changed: experiments/E-0032/{report.md,jobs.jsonl,code/*,results/smoke/*}. Nothing outside E-0032 changed in the repo.

## Calls (call 3)
2026-12-12 call 3 · launched collection on gs09 0-3 + Slurm 4; wrote code/{recover_plan.py,build_sets.py,train_arm.sh,run_det.sh,chain.py,analyze.py,board_manifest.py,pull_results.sh}, results/board_manifest.json, results/all.jobs; started chain helper. Copied pi05feat_spatial.npz (665 MB) to the Slurm SSD turbo_ft/ (outside project). Nothing else outside E-0032 changed. Smoke (rule 7) still not complete: manifest.md / score.py contrast not done; no predictions block so score.py has no rows.

## Deviations from the prereg
Replay at fixed takeover steps instead of "K states before the first irreversible event" (see above). Smoke not complete per rule 7.

## Cleanup
Call 3: scratchpad test dirs (syn, tp, bs, job lists; tiny) were not deleted (shell access was denied at the end); they are outside the project. Running on purpose: gs09 collection (E-0032-pool-g09b), Slurm job pool-slurmc, chain helper (process/helpers/E-0032-chain.log; the first chain pid 3848806 was killed and restarted after the slurmc relaunch). Left on purpose: Slurm SSD work/E-0032/ (pool.sh, rt_run_plus_sl.sh, jobs, outputs) and turbo_ft/pi05feat_spatial.npz (665 MB) on the Slurm SSD; remove both at experiment close.
Left on purpose (running job / next call needs them): gs09 /SSD/sj_dl_imp/dl_imp_vla/work/E-0032/ (old/ 5.7 GB, eval/, smoke/, code/, jobs files) and /SSD/sj_dl_imp/dl_imp_vla/turbo_ft/pi05feat_spatial.npz (665 MB). Removed: scratchpad job files, teacher server logs. No teacher server is running.

## Note for the PI
notes_for_next_round.md (rev 2 / rev 3, 20:15-20:35) was written after this call's brief; this call followed rev 1. The base eval uses gs09 GPUs 4-7 only (GPUs 0-3 and Slurm lanes were idle per watch.py --lanes and are free for exec_3). Base-eval jobs follow rev 1 cells (105 plus + 10x20 std); lift definition of rev 3 (+2 cm within 40 steps) is not what summarize_eval.py uses (it uses the env's t_lift is None).

## Call 4 (2026-12-12 ~21:25-22:00): stage S on Slurm while gs09 was down
Status stays `running` (collection in progress; smoke per rule 7 still incomplete, see call 3).

**Slurm teacher failures, causes and fixes (3 separate causes, not the first guess):**
1. `pool-slurmc` (rc 3, "teachers not ready"): serve_pi05 died at `torch.cuda.set_device` with "CUDA unknown error" on node **n40** (4 GPUs). A 1-GPU diagnostic on n30 (`code/diag_cuda.sh`, job 1763549) showed CUDA init works with CVD kept or unset, so the failure was node-specific. Fix: relaunch with `--exclude=n40`. TMPDIR /login-scratch warning is harmless (falls back to /tmp).
2. `pool-slurmd` (cancelled): teachers came up, but all 70 clients failed in seconds: `/SSD/dl_imp_vla/feat/x4dn3_pca.npz` missing on the Slurm SSD. Copied the 13 small `feat/*_pca.npz` (~4 MB, from gs11; not the 34 GB .npy) to `/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/feat/`.
3. `pool-slurme` (cancelled): teachers died at the first query: triton `cuda_utils.so: undefined symbol cuModuleGetFunction` (libcuda not linkable inside Singularity). Fix in `code/pool_sl.sh`: `TRITON_LIBCUDA_PATH=/.singularity.d/libs`, fresh per-job `TRITON_CACHE_DIR=/tmp/triton_$$`, plus `/.singularity.d/libs` on LD_LIBRARY_PATH; deleted the bad `~/.triton/cache`.
- Smoke on 1 GPU (job 1763669, `pool_sl.sh` with 1 collection job, port 10950): teacher ready ~1 min, torch-inductor autotune ran on the first query, the client finished episode 0 (`ok True, t_ok 230`) with labels served. This is a launch smoke only (not the rule-7 smoke). Its output was deleted.
- Slurm already had everything else needed: `ckpt/t2_l10_dagger3bcall.pt`, `turbo_ft/pi05feat_spatial.npz`, pi0.5 weights + tokenizer under /SSD/huggingface. Only `feat/*_pca.npz` was missing. Nothing was copied from gs09.

**Running now:** `E-0032-pool-slurmf` (Slurm job 1764386, node n31, 4x RTX3090, 160 GB, `pool_sl.sh pool_slurm.jobs 0,1,2,3 10950 1 8` = 8 clients, 2 per GPU, one pi0.5 teacher per GPU; the 70 Slurm-share collection jobs; outputs in Slurm SSD `work/E-0032/new/pool/`; the job appends its own end line to jobs.jsonl). 8 clients were running 6 min after launch, no errors.

**gs09:** unreachable until ~21:30; at 21:34 `uptime` load 41 on 64 cores, 39 GB free RAM, 32 of our sim clients (16 collection `pool-g09b` + 16 base eval) plus E-0031 jobs. Nothing of ours had died (collection teachers on GPU 0-3 and 105 base-eval jsons were intact). I lowered both xargs from -P 16 to -P 8 with SIGUSR2 (xargs PIDs 205754 collection, 190748 base eval, inside the dlimp container; running jobs untouched, so the cut takes effect as they finish). At 22:05 load was 24. No other user's process was touched.

**Chain helper stopped (PIDs 3875770/3875771) by me.** Reason: `chain.py` waits on `E-0032-pool-slurmc` (already failed) so it would have merged an incomplete Slurm pool, and its Slurm steps use the unfixed `pool.sh`. It must not be edited while it runs (rule 3). A new chain (new file) must: wait for `E-0032-pool-slurmf` (jobs.jsonl end line) and `E-0032-pool-g09b`; submit Slurm jobs with `--exclude=n40 --mem=160G --cpus-per-task=16` and `code/pool_sl.sh` (not `pool.sh`); copy files the Slurm side lacks from gs11 before the replay/train/eval steps (the `feat/` miss shows missing-file risk; training also needs `data/`, `old/` npz and `turbo_ft` sets on the Slurm SSD, not checked here); and the Slurm pool results (`work/E-0032/new/pool/`) must be merged into the gs09 pool as before. Not done in this call.

**Not done:** rule-7 smoke / manifest, launch.sh / finalize.sh, projection of stage-S GPU-h.

## Calls (call 4)
2026-12-12 call 4 · fixed Slurm teacher start (node n40 excluded, Triton libcuda env, feat npz copy), launched `E-0032-pool-slurmf`, reduced gs09 xargs parallelism to 8, stopped chain helper. Files changed: experiments/E-0032/{report.md,jobs.jsonl,code/pool_sl.sh,code/diag_cuda.sh}, process/helpers/E-0032-chain.log (one line). Outside the repo: Slurm SSD `dl_imp_vla/feat/*.npz` (13 files, 4 MB, added), `work/E-0032/{pool_sl.sh,diag_cuda.sh,smoke1.jobs,empty.jobs}`; `~/.triton/cache` removed.

## Cleanup (call 4)
Deleted: smoke output `work/E-0032/new/pool` of the aborted pools (small), `~/.triton/cache` (bad cache). Left on purpose: Slurm SSD `work/E-0032/` (running pool uses it), `feat/*.npz` (4 MB, needed), and `serve_*.log` for the running teachers. Remove at close: Slurm SSD work/E-0032, feat/, turbo_ft/pi05feat_spatial.npz.
