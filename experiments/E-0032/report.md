# Report E-0032

status: done

# Call 6 (2026-12-13): chain2 failure causes and chain3
status: running (chain3 helper E-0032/chain3, log process/helpers/E-0032-chain3.log, state results/chain_state.json). Recovery yield table will be at results/recovery_yield.md when replays finish.
- Replay rc 3 on gs09: the pi0.5 teachers on GPU 6 and 7 died with CUDA OOM at load (other processes held ~7.75 GB each on those GPUs at that time; serve_10956/10957.log), so pool.sh timed out with "teachers not ready" (all 8 needed). Now all 8 GPUs idle, all 8 teachers ready (checked).
- Training rc 1 (both arms): `FileNotFoundError /SSD/dl_imp_vla/feat/rn50x4_image.npy` (gs09 lacked feat/rn50x4_image{,2}.npy, 3.4 GB, and turbo_ft/pi05_action_meanstd.npz); copied from gs11. Second bug behind it: code/train_arm.sh lacked the required --out, and --init_ckpt needs the `.pt`; fixed in new code/train_arm2.sh (--out t2_E32_$ARM.pt --dev cuda:GPU --iters 8000 --seed 0). Checked by a 30-iter run (34 s, saved, deleted).
- chain3.py (new): gs09 replays only (80 jobs, 8 GPUs, 16 clients; Slurm third already done) -> build_sets (stale arms/ dir removed first) -> writes results/recovery_yield.md -> train C (GPU 0), R (GPU 1) -> eval C, R on the 105 plus cells only (--only, no std cells, no base re-run) -> pull -> analyze.py.
- Calls: 2026-12-13 call 6 · diagnosed, copied feat npz to gs09 (outside project), wrote code/{chain3.py,train_arm2.sh}, started chain3. Files changed in repo: experiments/E-0032/{report.md,jobs.jsonl,code/chain3.py,code/train_arm2.sh}.


## Milestones
- [x] step 1 pipeline: base eval jobs written (code/gen_jobs.py), smoke of eval path, collection and takeover replay done
- [~] step 1 base eval on 105 plus cells + 10x20 std inits: RUNNING (run E-0032-base-eval, gs09 GPUs 4-7, 115 jobs, 16 parallel; started 2026-12-12 ~20:34 KST)
- [~] step 2 data collection (common pool): RUNNING since ~20:44 KST: E-0032-pool-g09b (gs09 GPUs 0-3, 80 of 150 jobs) + E-0032-pool-slurmc (Slurm 4 GPUs, 70 jobs; -slurm and -slurmb failed at start: relative path, then no NVIDIA driver in singularity because renv.sh clobbers LD_LIBRARY_PATH; fixed by Slurm-only copies work/E-0032/pool.sh and rt_run_plus_sl.sh on the Slurm SSD; whether slurmc's teachers came up was not verified before this call ended). 150 jobs = 140 Plus training ids x 2 eps + 10 std tasks x 10 eps (inits 20-29), all disjoint from the 105 eval ids. First attempt (E-0032-pool-g09 / -slurm) failed at once (relative jobs path), nothing ran, relaunched.
- [~] steps 3-4 (recovery, arm sets, train C/R, eval): chain driver **code/chain2.py** running as kit helper `E-0032/chain2` (pid 4018031, log process/helpers/E-0032-chain2.log, limit 14 h, ends 12-13 12:08; started 22:08, state results/chain_state.json, failure results/chain_FAILED.md). chain.py is superseded (stopped in call 4; must not run). The old helper description below ("Chain" section) still applies in order, with the changes listed under Call 5.
- [x] step 5 code/analyze.py (rev 3 decision rule, mechanism table) and results/board_manifest.json (100 cells, frozen before any stage-S scoring) written; analyze.py tested on synthetic jsons only.
- Rule-7 smoke: analysis side done in call 5 (results/smoke/manifest.md, smoke_analyze.md 17/17 pass, smoke.md addendum); sim side (recover_plan on a real failure, build_sets, train) not smoked separately; launch.sh / finalize.sh not written (chain2 runs the stage directly, as the brief asked).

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

## Call 5 (2026-12-12 22:00-22:25): chain2 driver, analysis smoke, GPU-h projection
Status stays `running`.

**chain2.py (running, helper E-0032/chain2, started 22:08):** differences to chain.py: (1) every gs09 ssh uses `-o ControlPath=none` + ServerAlive + 5 retries (also pull_results.sh); (2) waits on the real end files `pool_g09b.end`, `base_eval.end` (chain.py looked for `E-0032-pool-g09b.end`, which never exists) and on the `E-0032-pool-slurmf` line in jobs.jsonl; (3) Slurm replays: `sbatch --exclude=n40 --mem=160G --cpus-per-task=16` running `pool_sl.sh` (not pool.sh), 4 GPUs, 8 clients; gs09 replays: 8 GPUs, 16 clients (<= 8 per 4 GPUs), one teacher per GPU; evals of C and R: 8 clients per 4 GPUs (was 16); (4) missing-cell re-run once per arm as before; (5) at the end `pull_results.sh` and `analyze.py results/eval` (output results/analyze.out). Steps: wait collection (needs >= 140 of 150 jsons) -> merge Slurm pool into gs09 -> recover_plan (rev 3 trigger; replay split 2/3 gs09 : 1/3 Slurm) -> replays -> build_sets (<5 tasks with an accepted segment -> chain_FAILED.md infeasible) -> train C (gs09 GPU 0), R (GPU 1) -> eval C (GPU 0-3), R (GPU 4-7) -> re-run -> pull -> analyze. Code was copied to gs09 work/E-0032/code with tar in the container (rsync to the host path is denied). Not checked: the Slurm-side files pool_sl.sh / rt_run_plus_sl.sh used for replays are the ones from call 4 (replay `--takeover` flag path through rt_run_plus_sl.sh not yet exercised on Slurm), Slurm needs nothing else for replays.

**Collection state at 22:10:** gs09 pool-g09b 44 of 80 jsons (started ~20:44, 8 clients since 21:34 load cut); Slurm slurmf running on n31 since ~22:00, 8 clients, no end line yet. Base eval finished: 115 jobs, 1.40 h on 4 GPUs (rc 0). Ending in this call: nothing waited for; chain2 carries on.

**Analysis smoke (results/smoke/smoke_analyze.md, code/smoke_analyze.py):** synthetic jsons on the 105 real Plus ids; known-answer contrast C = base + 30 gained cells: diff_C +28.571 pp (expected 30/105), diff_R 0, R-C -28.571, GO / C; FUTILE, INCONCLUSIVE (gains in one task: point 9.52 pp, lo 0), 5 missing R cells (100 used, 5 dropped), R absent (no decision), tie -> C: 17/17 PASS. Not covered: real-output parsing beyond the fields used (ok, t, tr), recover_plan / build_sets on real failures.

**Stage-S GPU-h projection (from measured times, rough; every number below is a measurement or an extrapolation of one):**
- base eval: measured 1.40 h x 4 GPUs = 5.6 GPU-h (115 jobs: 105 Plus + 10 std tasks x 20 eps), with gs09 load 20-40 on 64 cores.
- collection gs09: 44 of 80 jobs in ~1.45 h on 4 GPUs -> ~2.7 h x 4 = ~10.8 GPU-h; Slurm 70 jobs, 8 clients on 4 GPUs: not measured yet, extrapolated from ~7 min per job: ~1.2 h x 4 = ~5 GPU-h. Collection total ~16 GPU-h.
- recovery replays: ~7 min each; number of eligible failures unknown (if ~40% of ~380 episodes fail: ~150 replays -> ~17 client-hours; with 24 clients on 12 GPUs ~0.7 h x 12 = ~9 GPU-h).
- training C and R: not measured (8000 iters each; assume ~1 GPU-h each = ~2).
- eval C and R: each as base eval 5.6 -> 11.2 GPU-h.
- **Projected stage S total ~44 GPU-h (base 5.6 + collection ~16 + recovery ~9 + train ~2 + eval ~11), against the 12 GPU-h cap: > 12 GPU-h.** Even the evals alone (3 x 5.6 = 16.8) exceed the cap. Per the brief the run continues; the PI must ask the user. Exact figure after the chain: sum of (end - start) x gpus over jobs.jsonl.

## Calls (call 5)
2026-12-12 call 5 · wrote code/chain2.py (+ started it), code/smoke_analyze.py, results/smoke/{manifest.md,smoke_analyze.md,smoke.md addendum}, edited code/pull_results.sh (ControlPath=none), report.md; copied code/ to gs09 work/E-0032/code. Nothing outside E-0032 changed except process/helpers/E-0032-chain2.log and process/helpers.txt (kit bg line).

## Cleanup (call 5)
Deleted: scratchpad dir sa (synthetic analyzer jsons, ~1 MB), code/__pycache__. Left on purpose: everything of call 4 (running pool jobs), gs09 work/E-0032/code (chain2 uses it), the helper chain2. Slurm SSD work/E-0032, feat/*.npz, turbo_ft/pi05feat_spatial.npz still to be removed at close.

## Cleanup (call 6)
Deleted: gs09 stale arms/ dir (old sets), gs09 smoke ckpt t2_E32_smoke.pt, old serve_*.log. Left on purpose: running chain3 helper + replays (E-0032-rec-g09b, gs09 GPUs 0-7), gs09 feat/rn50x4_image{,2}.npy (3.4 GB) and turbo_ft/pi05_action_meanstd.npz (needed for training; remove at close), Slurm SSD work/E-0032 and feat/ (as before).
Status at end of call 6: replays running (about 17 of 80 done 12 min in); nothing past replays has run, so there is no yield table, training or eval result yet. Next: read results/recovery_yield.md, chain_state.json, and process/helpers/E-0032-chain3.log.

## Call 7 (2026-12-13 ~02:30-02:45): chain3 failure diagnosis, fix, chain4
status: running (training C and R running on gs09 GPU 0 / 1 since 02:40; helper E-0032/chain4, pid 446522, log process/helpers/E-0032-chain4.log, state results/chain4_state.json, ends by 10:41)

**1. Diagnosis (counts, first error)**
- Replays: 117 planned (79 gs09 + 38 Slurm third; 39 eligible failures x K in {120,240,360}-style takeover steps). Slurm third: all done earlier. gs09: 78 of 79 produced output; 1 failed (`r_t4_i0_s600004`, rc 1): `torch.OutOfMemoryError ... GPU 4 ... 12.69 MiB free, other processes 7.75 GB` (another user's processes on GPU 4 at that time). xargs rc 123 = that one failed command. No other error kind in the 119 replay logs.
- Training (both arms, rc 1, 22 s): `AssertionError: group_w must split the pool` (baselines/train_t2.py:271). Cause: `results/chain_state.json` already held `sets` from chain2's run, so chain3 skipped build_sets; the stale `arms/` dir had been deleted in call 6, so the added set (`dagger_E32_{C,R}/*.npz`) was empty. Therefore the earlier `sets.json` and any yield table used the pre-replay sets. Not the feature files (copied in call 6).
**2. Yield** (`results/recovery_yield.md`, after rerunning the missing replay and rebuilding sets): 119 replay branches, 48 successful, 10,375 accepted frames, 43,072 teacher queries in recovery (every frame from takeover on, incl. failed branches); accepted segments on 29 tasks (per-task table in the file; the 10 standard tasks 1,2,4,6,7,8 have branches; tasks 0,3,5,9 had no failures). Sets: pool 129,398 frames in 150 files; R = common 86,326 + accepted recovery; C = all pool (see results/sets.json).
**3. Fix.** Rerun of the one missing replay on gs09 GPU 0 (run E-0032-rec-g09c, rc 0). New `code/chain4.py` (always rebuilds sets, deletes `arms/` first, 30-iter train smoke of both arms before the real training: passed, group_w line `group files 165`, ckpt saved, deleted). Trainings launched by chain4 (E-0032-train-C GPU 0, E-0032-train-R GPU 1, 8000 iters, `code/train_arm2.sh`, matched teacher-query cap per build_sets). Slip: the first chain4 start read stale chain3 `.end` files and wrote two spurious `failed` lines for train-C/-R into jobs.jsonl (a note line follows them); the trainings themselves were running. I deleted the stale .end files, set `train_launched` in the state file and restarted the helper, which now waits for the real end.
**Next (chain4, automatic):** wait train C, R -> eval both on the 105 plus cells (gs09 GPUs 0-3 / 4-7, --only, no std cells, no base re-run; E-0035 uses 4-7: check before the eval step! chain4 uses 4-7 for R as in chain3 and does NOT check E-0035 -- see note) -> missing-cell rerun -> pull -> analyze.py.
**GPU note:** E-0035 holds gs09 GPUs 4-7, so chain4 (edited before any eval started, helper restarted) evaluates C on gs09 GPUs 0-1 and R on GPUs 2-3 (4 clients each), never 4-7. Training uses GPUs 0 and 1.
Calls: 2026-12-13 call 7 · diagnosed chain3 failures, reran 1 replay, rebuilt sets + yield table, wrote code/chain4.py, started trainings + helper chain4. Files changed: experiments/E-0032/{report.md,jobs.jsonl,code/chain4.py,results/{recovery_yield.md,sets.json,chain4_state.json,chain4_pre.log}}; removed results/chain_FAILED.md (stale).
Cleanup (call 7): deleted gs09 smoke ckpts t2_E32_smoke_{C,R}.pt and stale train .end files. Left on purpose: running trainings + helper, gs09 work/E-0032, feat/ npz, Slurm SSD work/E-0032 (remove at close).

## Call 8 (2026-12-13 02:58-03:10): what actually ran
status: running (evals of C and R in progress on gs09; chain4 helper pid 446522 alive, waiting on them)
- Training finished for both arms: E-0032-train-C / -R rc 0, 8000 iterations each (3.5 min, val L1 0.1137 for C at it 7999), ckpts t2_E32_C.pt / t2_E32_R.pt saved. The "FAILED training failed rc [1, 1]" in process/helpers/E-0032-chain4.log is the stale line from the first chain4 start (stale chain3 .end files, see call 7); the restarted helper does not log it.
- Evals are real progress, not hung: at 02:58 gs09 had 16 of 105 jsons for C (GPUs 0,1) and 16 for R (GPUs 2,3) after ~15 min, 4 clients each, processes using t2_E32_{C,R}.pt. nvidia-smi 0% is a sample between simulation steps. Projected ~1.5 h more for both. Nothing killed; no dead runs besides the two spurious train lines already noted in jobs.jsonl.
- GPUs: evals on 0-3 only; E-0035 uses 4-7 and was not touched.
- Failure handling: chain4 stops with results/chain_FAILED.md on a failed step (training rc, replays missing, pull, analyze). Added code/abort.sh (new file, used by nobody running): kills the E-0032 eval pools by exact pid from jobs.jsonl, writes failed end lines, writes chain_FAILED.md. Not exercised. Not changed: the running chain4 does not itself abort a hung eval pool (it only has the 8 h helper timeout); an eval rc is not checked, missing cells are re-run once and then analyze.py drops them (as registered).
- Next: when chain4.log shows CHAIN DONE, results/analyze.out holds the decision; if it shows FAILED or no progress, run `bash experiments/E-0032/code/abort.sh "<reason>"`.
Calls: 2026-12-13 call 8 · inspected state, wrote code/abort.sh, edited report.md. No other files changed.
Cleanup (call 8): nothing created besides abort.sh; left on purpose: running evals, helper, gs09 work/E-0032, feat npz.


# Call 9 (2026-12-13): final scoring, status scored
## Result (registered rule, code/analyze.py rev 3; scripts/score.py has no predictions block, so no win/kill rows; verdict.json is score.py's empty-rows output, results/verdict.json holds the analyze.py decision)
105/105 Plus L10 cells, no dropped cells. Success: base 58.1%, C 60.0%, R 58.1%.
C - base +1.9 pp [-6.1, +10.0]; R - base 0.0 [-7.8, +8.9]; R - C -1.9 [-10.7, +7.1] (task-cluster bootstrap, 20k, seed 20261201). Decision: **INCONCLUSIVE** (neither arm reaches +8 pp with lower bound > 0; upper bounds 10.0 / 8.9 are not < +5, so not FUTILE). No board candidate. Secondary standard panel: base only (78.5%); C and R were not run on it (chain4 evaluated the 105 plus cells only), so it is not paired.

## Breakdown and outputs (code/breakdown.py -> results/breakdown.md, results/breakdown.json; per-unit outputs: results/outputs.jsonl, results/per_unit.jsonl)
cells 105

## success % per arm x task (plus panel, paired cells)
| task | n | base | C | R | base->C win/loss | C->R win/loss | base->R win/loss |
|--|--|--|--|--|--|--|--|
| 0 | 11 | 72.7 | 54.5 | 54.5 | 1/3 | 0/0 | 1/3 |
| 1 | 13 | 69.2 | 76.9 | 53.8 | 2/1 | 0/3 | 0/2 |
| 2 | 14 | 92.9 | 78.6 | 85.7 | 1/3 | 2/1 | 1/2 |
| 3 | 7 | 14.3 | 0.0 | 28.6 | 0/1 | 2/0 | 1/0 |
| 4 | 8 | 50.0 | 62.5 | 50.0 | 1/0 | 0/1 | 0/0 |
| 5 | 9 | 77.8 | 88.9 | 66.7 | 1/0 | 0/2 | 0/1 |
| 6 | 10 | 80.0 | 90.0 | 90.0 | 1/0 | 0/0 | 1/0 |
| 7 | 7 | 14.3 | 42.9 | 42.9 | 2/0 | 1/1 | 2/0 |
| 8 | 12 | 41.7 | 41.7 | 58.3 | 1/1 | 2/0 | 2/0 |
| 9 | 14 | 35.7 | 42.9 | 35.7 | 2/1 | 1/2 | 2/2 |
| all | 105 | 58.1 | 60.0 | 58.1 | 12/10 | 8/10 | 10/10 |

## success % per arm x perturbation dimension (LIBERO-Plus family)
| family | n | base | C | R | base->C w/l | C->R w/l |
|--|--|--|--|--|--|--|
| Background Textures | 15 | 46.7 | 46.7 | 53.3 | 2/2 | 2/1 |
| Camera Viewpoints | 15 | 33.3 | 40.0 | 33.3 | 2/1 | 0/1 |
| Language Instructions | 15 | 46.7 | 66.7 | 60.0 | 3/0 | 2/3 |
| Light Conditions | 15 | 86.7 | 73.3 | 80.0 | 1/3 | 1/0 |
| Objects Layout | 15 | 86.7 | 80.0 | 80.0 | 1/2 | 1/1 |
| Robot Initial States | 15 | 46.7 | 53.3 | 53.3 | 2/1 | 1/1 |
| Sensor Noise | 15 | 60.0 | 60.0 | 46.7 | 1/1 | 1/3 |

## recovery data per LIBERO-10 task (accepted segments in R, files / frames; std-init segments are keyed by std task, plus-id segments by task_classification)
| task | segments | frames |
|--|--|--|
| 0 | 3 | 585 |
| 1 | 4 | 490 |
| 2 | 6 | 1203 |
| 3 | 7 | 2278 |
| 4 | 1 | 225 |
| 5 | 1 | 264 |
| 6 | 3 | 625 |
| 7 | 10 | 2089 |
| 8 | 12 | 2463 |
| 9 | 1 | 153 |

## R - C by recovery group (cells; point estimate pp, paired; no CI, descriptive)
- tasks WITH accepted recovery (tasks [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 105 cells): base 58.1, C 60.0, R 58.1; R-C -1.9; R-base +0.0; C-base +1.9; C->R win/loss (8, 10)
- R-C bootstrap 95% (with, 10 task clusters): [-10.9, 7.1]

All 10 tasks have >= 1 accepted segment, so the registered with/without split is empty. Post-hoc descriptive split (not registered): HIGH = tasks with >= 1000 accepted recovery frames, LOW = fewer.
- HIGH (tasks [2, 3, 7, 8], 40 cells, 8033 recovery frames): base 50.0, C 47.5, R 60.0; R-C +12.5 (boot95 [4.8,21.4]); R-base +10.0; C-base -2.5; C->R win/loss (7, 2)
- LOW (tasks [0, 1, 4, 5, 6, 9], 65 cells, 2342 recovery frames): base 63.1, C 67.7, R 56.9; R-C -10.8 (boot95 [-18.6,-3.2]); R-base -6.2; C-base +4.6; C->R win/loss (1, 8)

## failure types per arm (plus panel, all 105)
| arm | fails | no_lift | lifted_not_completed | closes/ep | closes per no_lift fail | mean steps |
|--|--|--|--|--|--|--|
| base | 44 | 37 | 7 | 5.93 | 11.24 | 367 |
| C | 42 | 27 | 15 | 5.30 | 10.48 | 362 |
| R | 44 | 32 | 12 | 5.97 | 12.09 | 367 |

## no-lift failures per arm x task (n of base/C/R)
| task | base | C | R |
|--|--|--|--|
| 0 | 3 | 5 | 5 |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 5 | 4 | 5 |
| 4 | 3 | 1 | 2 |
| 5 | 2 | 1 | 2 |
| 6 | 2 | 0 | 1 |
| 7 | 6 | 4 | 4 |
| 8 | 7 | 6 | 5 |
| 9 | 9 | 6 | 8 |

## outcome patterns (base,C,R) -> cells
(False, False, False): 28; (False, False, True): 4; (False, True, False): 6; (False, True, True): 6; (True, False, False): 6; (True, False, True): 4; (True, True, False): 4; (True, True, True): 47

## example cells (quoted from outputs.jsonl; task, family)
- R win (base fail, R ok): p1266 (task 7, Language Instructions): base: ok=False t=522 closes=6 lifts=0 phase=no_lift | C: ok=True t=214 closes=2 lifts=0 phase=success | R: ok=True t=239 closes=3 lifts=0 phase=success
- R win (base fail, R ok): p128 (task 3, Background Textures): base: ok=False t=522 closes=8 lifts=2 phase=lifted_not_completed | C: ok=False t=522 closes=12 lifts=2 phase=lifted_not_completed | R: ok=True t=394 closes=6 lifts=2 phase=success
- R win (base fail, R ok): p1317 (task 9, Language Instructions): base: ok=False t=522 closes=12 lifts=0 phase=no_lift | C: ok=False t=522 closes=9 lifts=2 phase=lifted_not_completed | R: ok=True t=255 closes=2 lifts=1 phase=success
- R loss (base ok, R fail): p1229 (task 1, Language Instructions): base: ok=True t=438 closes=3 lifts=2 phase=success | C: ok=True t=222 closes=1 lifts=1 phase=success | R: ok=False t=522 closes=4 lifts=1 phase=lifted_not_completed
- R loss (base ok, R fail): p1519 (task 5, Sensor Noise): base: ok=True t=264 closes=4 lifts=1 phase=success | C: ok=True t=295 closes=6 lifts=2 phase=success | R: ok=False t=522 closes=15 lifts=4 phase=lifted_not_completed
- R loss (base ok, R fail): p1734 (task 9, Sensor Noise): base: ok=True t=198 closes=2 lifts=2 phase=success | C: ok=True t=230 closes=2 lifts=2 phase=success | R: ok=False t=522 closes=6 lifts=4 phase=lifted_not_completed
- C win: p1266 (task 7, Language Instructions): base: ok=False t=522 closes=6 lifts=0 phase=no_lift | C: ok=True t=214 closes=2 lifts=0 phase=success | R: ok=True t=239 closes=3 lifts=0 phase=success
- C win: p1282 (task 7, Language Instructions): base: ok=False t=522 closes=2 lifts=0 phase=no_lift | C: ok=True t=218 closes=2 lifts=0 phase=success | R: ok=False t=522 closes=6 lifts=0 phase=no_lift
- C loss: p100 (task 2, Background Textures): base: ok=True t=248 closes=2 lifts=1 phase=success | C: ok=False t=522 closes=3 lifts=1 phase=lifted_not_completed | R: ok=True t=242 closes=2 lifts=1 phase=success
- C loss: p1907 (task 2, Sensor Noise): base: ok=True t=266 closes=3 lifts=2 phase=success | C: ok=False t=522 closes=2 lifts=2 phase=lifted_not_completed | R: ok=True t=235 closes=2 lifts=2 phase=success

## Training logs
Both trainings: 8000 iters, seed 0, ~188-211 s each, init from t2_l10_dagger3bcall.pt (logs on gs09 work/E-0032/E-0032-train-{C,R}.log).
- C: train loss 0.0668 (iter 0) -> 0.0573 (iter 7999); val L1 0.1228 -> 0.1137. C group = 150 pool files, group weight 0.5 (total DAgger frames not logged for C).
- R: train loss 0.0664 -> 0.0582; val L1 0.1231 -> 0.1133. DAgger frames 561,543; group = 165 files (117 pool, 48 recovery), group weight 0.5 total, file-balanced (train_t2.py:269-279), so each file gets 0.5/165 and **recovery files carry 48/165 x 0.5 = 14.5% of the DAgger draws** (computed from the weighting code, not logged; in terms of frames: 10,375 recovery frames of 96,701 group frames = 10.7% of group frames). The share of all batches also depends on the demo/DAgger mix in train_t2.py, not checked. Only the iter-0 and last-iter lines are logged (no loss curve).
- Sets: C 129,398 labels, R 96,701 labels (common 86,326 + 10,375 accepted recovery frames); recovery 119 replay branches, 48 accepted (40%), 43,072 teacher queries. R's supervised frames are fewer than C's by design (matched teacher compute, rev 3).

## Reading (facts only)
- Overall: no difference between arms and base is distinguishable (all intervals contain 0, width ~15-17 pp). Discordant cells base vs C 12 gains / 10 losses; base vs R 10 / 10; C vs R 8 / 10.
- Per task the signs are mixed (tasks 0,2 fall under both arms; 7 rises under both; 3, 8 rise only under R; 1, 5 fall under R only). Cell counts per task are 7-14, so per-task rates move by 7-14 pp per cell.
- Registered with/without-recovery split is empty: all 10 tasks have accepted segments (counting standard-init segments). Post-hoc split (not registered, descriptive) by recovery frames: HIGH tasks 2,3,7,8 (>=1000 frames, 40 cells) R - C +12.5 pp (bootstrap over 4 task clusters [4.8, 21.4]); LOW tasks 0,1,4,5,6,9 (65 cells) R - C -10.8 pp ([-18.6, -3.2]). The two groups were chosen after seeing recovery counts, only 4 / 6 clusters, and the groups differ in base rate (50.0 vs 63.1); this is a pattern in the data, not a registered or powered result. Failure phases: no-lift failures base 37 / C 27 / R 32; lifted-not-completed 7 / 15 / 12 (both arms trade no-lift for lifted-but-not-completed failures); closes per no-lift failure 11.2 / 10.5 / 12.1.
- Mapping caveat: recovery segments r_t<id>_i<init> with init >= 20 were assigned to standard task = id; others by task_classification (the analyze.py convention task_of[id]); not independently verified.

## Deviations from the prereg (call 9 additions to the earlier list)
- Standard secondary panel not run for C and R; base only.
- Recovery implemented as fixed-step takeover replay (see earlier), not sim-state restore; rule-7 smoke / launch.sh / finalize.sh were never completed as the rule describes (chain4 drove the stage directly).
- E-0032-train-C/-R "failed" lines at 02:40:57 in jobs.jsonl are spurious (chain4 read stale chain3 .end files, noted there); the real end lines are done rc 0.
- Training hyperparameters (8000 iters, group weight 0.5, early_w 8,0.5) were assumed, not recovered from the original run (call 3 note).

## Cleanup (call 9)
Deleted: gs09 work/E-0032/{old (5.7 GB), arms (2.8 GB), smoke (18 MB)}; Slurm SSD work/E-0032 (1.2 GB: pool/rec copies of data already merged on gs09, logs, scripts). No teacher server, helper or job of E-0032 is running (checked ps on gs09, squeue shows only E-0035). Left on purpose: gs09 work/E-0032/{new (2.3 GB pool + recovery rollouts), eval (27 MB), code} as raw data for the audit; gs09 ckpt t2_E32_C.pt, t2_E32_R.pt (small); Slurm SSD turbo_ft/pi05feat_spatial.npz (635 MB, not deleted because another experiment may use it; PI decides); feat npz copied to gs09 in call 6 (shared). Local copies results/recovery_frames_by_file.json, results/breakdown.*.
Calls: 2026-12-13 call 9 · scoring and breakdown, cleanup; files changed in experiments/E-0032: report.md, verdict.json, results/{verdict.json,per_unit.jsonl,outputs.jsonl,breakdown.md,breakdown.json,recovery_frames_by_file.json}, code/breakdown.py. Nothing outside E-0032 changed.

## PI close (2026-12-13 04:55)
- Audit_1 (Codex astra) pass: HOLD. 105 Plus LIBERO-10 cells: base 58.1, C 60.0, R 58.1; R - C -1.9 [-10.7, +7.1]; neither GO nor FUTILE; no board stage. Scope per audit: no conclusion about matched-compute recovery, standard LIBERO-10, board success or latency; recorded GPU allocations exceeded the registered cap.
- Against published work: TILDE v2 Table 6 rows are not comparable (different student, prior training and panel).
- Post-hoc only (unregistered, 4 vs 6 task clusters): R - C +12.5 pp on the tasks with the most recovery frames (2, 3, 7, 8) and -10.8 pp on the rest; recovery was 14.5% of R's draws. Not a claim.
