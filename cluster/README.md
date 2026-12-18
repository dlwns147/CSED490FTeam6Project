# Arriving on the Slurm cluster (gsai-login-2)

For the PI session that takes over there (D-023). Written 2026-12-18 on gs09, from where neither the login node nor Slurm can be reached.
**TESTED** = run on gs09 that day; **UNTESTED** = never run on the cluster in this form, so read its output before relying on it. State and next
action: `RESEARCH.md` Now. Machine facts: `process/sites.md`, `process/site_notes.md`.

Limits: RTX3090 + RTXA5000 only, at most 4 GPUs of this project together (queued ones count), job names `pi_*`, at most 3 days a job. Login node: no heavy CPU or
disk work, at most 2 model calls at once. Assets and outputs go to `/data-store1/leesangjun/dl_imp_vla`, never under the project folder.

## Before the gs09 session ends
These files, `experiments/E-0043/` and `experiments/E-0042/probes_code/` were not in git when this was written. Commit and push them on gs09, or the pull below does not bring them.

## Steps, in order
Run everything from the project root, `/login2-data/leesangjun/SJ/POSTECH/dl_imp/project`.

**1. Pull.** UNTESTED. E-0035 results and the G-9 refresh exist only in this checkout: look first, and commit what is listed before pulling.
```bash
git status --short | head -30
git pull --ff-only
```
Expected: `Fast-forward` or `Already up to date.` If it says `Not possible to fast-forward`, this checkout has its own commits: `git pull --no-rebase` (a merge). Delete nothing to make it pass.

**2. Kit.** UNTESTED. Kit files are not in git; copy them whole (UPGRADING.md step 2).
```bash
K=../../../ai-research-loop-template; git -C $K pull --ff-only
cp -a $K/PROCESS.md $K/prompts $K/templates $K/hooks . && cp $K/scripts/*.py $K/scripts/*.sh scripts/
git status --short scripts; mkdir -p logs; export RLOOP_MAX_CALLS_PROJECT=2
```
Expected: the clone contains the commit on CLAUDE.md's `Kit:` line. `git status` may list `scripts/directives.py` and `session_check.py`. Do not run `bootstrap.sh` here: its Codex override is for hosts where the sandbox fails.

**3. Preflight.** Logic TESTED on gs09 (all-present and all-absent cases); the Slurm, image and ssh lines UNTESTED.
```bash
bash cluster/preflight.sh
```
Expected before step 4: `OK` everywhere except assets marked `(manifest)`. Every `MISSING` line ends with what to do; the last line is `<n> MISSING`. It changes nothing. It compares asset sizes, not checksums.

**4. Assets.** Transfer logic TESTED with a local stand-in for ssh: kill and continue, broken connection, damaged file, missing source, existing file that differs. The ssh route, the partition and the speed are UNTESTED.
```bash
sbatch cluster/sync_assets.sbatch
tail -n 25 logs/pi_sync_assets-<jobid>.out
```
18 files, 5.93 GB; two of them (0.67 GB) should already be there, so about 5.26 GB is fetched. Expected: one `HAVE` or `FETCHED` line per file, then `have 2 fetched 16 replaced 0 differs 0 failed 0` and `EXIT 0`.
- Interrupted or `FAILED`: submit it again; it continues at the last byte.
- `DIFFERS`: the file there has other content and was left alone. Decide, then `sbatch cluster/sync_assets.sbatch --replace` keeps the old one as `<file>.old-<jobid>`.
- /data-store1 was at 90% of its quota on 12-13: check the quota first; the job sees only free disk space.

Then `bash cluster/preflight.sh` again: expected `0 MISSING`.

**5. First job: a smoke on one GPU** (E-0042's smoke cells, not registered units). The container half is TESTED on gs09 GPU 0; `sbatch`, the image, the binds and the requeue are UNTESTED.
```bash
sbatch -p RTX3090 -J pi_E-0042-sl1 cluster/exp.sbatch E-0042 sl1 --cells 72,817 --inits 10 --seed 7000
squeue -u $USER -o '%i %j %T %R'; tail logs/pi_E-0042-sl1-<jobid>.out
```
Expected, in a few minutes (12 episodes took about 5 minutes of running on gs09 with 8 CPU threads, over three starts):
```
plan: E-0042 sl1 job <id> node <n> gpus 0 (RTX 3090, 1 visible) cpus 8 mem 65536 MB clients/gpu 5
2 jobs 8 episodes
start E-0042-sl1: 0 of 8 episodes present, log /SSD/dl_imp_vla/work/E-0042/out/sl1.log
EXIT 0: 8 of 8 episodes
```
and two new lines in `experiments/E-0042/jobs.jsonl`. `/SSD/...` is `/data-store1/leesangjun/dl_imp_vla/ssd/...` outside the image. Episode lengths on gs09, the same for its launcher and this wrapper: cell 72 PP 210, PC 204, CP 221; cell 817 PP 334, PC 217, CP 313 (`t` in the json files). Other lengths on the cluster mean its numbers must not be pooled with gs09's.

**6. Second smoke: E-0043**, which also needs NVIDIA rendering and three model servers.
```bash
sbatch -p RTX3090 -J pi_E-0043-sl1 cluster/exp.sbatch E-0043 sl1 --dry 1 --tasks 1 --arms PI0,OURS,TV --conds mov
```
The pi0.5 server compiles itself at each start; on gs09 the servers took up to 5 minutes, and the limit is 10. Expected: `servers ready 3` in `work/E-0043/out/sl1.log`, then `EXIT 0: 3 of 3 jobs`. Rendering with the node's own driver is UNTESTED and the likeliest thing to fail (`no libEGL_nvidia.so.0`, or an EGL error in `out/sl1/*.log`).

**7. Then** what RESEARCH.md Now says. A registered run of E-0043 would be
```bash
sbatch -p RTX3090 --gres=gpu:4 --cpus-per-task=32 --mem=256G --time=3-00:00:00 -J pi_E-0043-full cluster/exp.sbatch E-0043 full
```
Only after its lock and launch check: the kit's launch guard watches `launch.sh`, not this wrapper. The wrapper itself checks only that `prereg.lock` matches `prereg.md` and that the run is not finalized.

## The wrapper (exp.sbatch, exp_run.sh, renv_slurm.sh)
The experiments' `launch.sh` cannot be used: it names gs09's GPUs, CPU numbers and host. The wrapper repeats its checks and code hash, then runs the experiment's own `gen_jobs.py` with `pool.py` (E-0042) or `run_stage.sh` (E-0043), unchanged.
- **GPUs:** numbers 0 to n-1 if Slurm hides the others, else the numbers Slurm gave. It refuses a GPU that already holds 1.5 GB. Mapping TESTED with a fake `nvidia-smi`.
- **Clients per GPU:** from the granted CPUs and memory, at most gs09's value (E-0042 5, E-0043 7). With 8 CPUs and 64 GB a GPU: 5 and 6. Override: `EXP_K=3 sbatch ...`.
- **Resume:** the same command. Finished episodes are kept, running ones are lost. TESTED with a full kill, a stop, a requeue with the same job id and a new job id. Five minutes before the time limit the job stops itself (exit 75) and is requeued, at most 5 times; Slurm's own signal and `scontrol requeue` are UNTESTED. If it is not requeued, submit it again.
- **One at a time:** the same `-J` name never runs twice at once, and a lock in the output folder holds across nodes. Never run two E-0043 jobs together.
- **Records:** start and end lines with `job_id`, `host` (the login node, as `watch.py` needs) and `node`. A killed job's missing end line is written by the next start (rc 137).
- **Libraries:** `renv_slurm.sh` is bound over the assets' `renv.sh`, because that file drops the NVIDIA library folder. UNTESTED.
- **Exits:** 0 done · 2 refused · 3 GPU or CUDA problem · 4 GPU lost · 5 jobs failed twice · 6 outputs missing · 75 stopped, run again.

Changes to experiment code that would be needed; none was made:
- E-0042 `finalize.sh` runs its image probe on `cuda:4`: use `cuda:${E42_GPU:-4}` to finalize on the cluster (its full run is already finalized on gs09).
- E-0043 `run_stage.sh` starts up to 20 continuation processes whatever the CPUs: slower on 8 CPUs, still correct. A variable instead of 20 would fix it.
- Another experiment needs a block in `exp_run.sh` ("adapters").

## Other commands
- Any single command in the image: `sbatch -J pi_<name> cluster/job.sbatch <command...>` (worked 2026-12-12). It does not bind `renv_slurm.sh`: a script that sources the assets' `renv.sh` loses CUDA there.
- Training, LIBERO-10: `baselines/train_t2.py --feat ours --suite ten` has the demonstrations, features and base head after step 4. The labelled rollouts behind `t2_l10_dagger3bcall.pt` (`dagger_l10_1`, `dagger_l10_2`, `dagger_bcall_L10`, `bcall2_text.json`, 5.7 GB) were deleted on gs09 when E-0032 closed. They came from `gs11:/SSD/dl_imp_vla/turbo_ft`; whether they are still there was not checked.
- `fetch_assets.sbatch image` rebuilds the image (add `--mem=100G`). Its `assets` step no longer works: the stage folder is gone. This folder's `assets_manifest.tsv` replaces it; `assets_raw_only.tsv` lists 9.3 GB left on gs09 on purpose.

## What may keep running on gs09
- E-0042's probe p1, and E-0043's build, Pi timing and, if already started there, its stage S. Let them end there; their output folders are not copied.
- Never the same run name on both machines. A run with an open gs09 line in `jobs.jsonl` is refused here (`EXP_FORCE=1` overrides).
- The Pi takes one job at a time from all machines together (D-006). `pi.env` is copied by hand, never by git.
- One PI: the gs09 session commits, pushes and ends before this one acts. Results that finish later are committed on gs09 and pulled here.
