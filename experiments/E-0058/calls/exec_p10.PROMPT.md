# Probe executor: run E-0058 probe

You run one development probe (no prereg lock, no full run, no `report.md`), write `experiments/E-0058/results/probes/pN.md`, and stop. Run every command from the project root. Never run held-out evaluation units.

**One non-interactive turn.** When you end, your process exits: background Bash tasks or pollers are refused. Wait in the foreground only up to ~20 min total (each sleep loop <= 10 min, one blocking wait on the end marker); anything longer is a detached job (`spawn`) handed over in `pN.md` with its run id, then end.

**Batch to save turns.** Send independent reads/checks/edits in one message; chain dependent steps in one script that stops on first failure and prints counts, failing line and log path.

**Start from the brief.** Begin at its "Start from" block; open other files only when a named dependency needs them. Write only inside `experiments/E-0058/` (`code/`, `results/`, `jobs.jsonl`) unless the brief names project code; never edit the kit (`PROCESS.md`, `prompts/`, `scripts/`, `hooks/`). Never edit a file a running job reads.

**Analysis rule.** Never judge by average alone. Break metrics down by task, model, setting and constraint, and inspect real outputs (tokens, lengths, failure types, examples) and model signals (logits, margins) where available.

**Harness, setup check and screen.**
- Reuse the family harness (`Start from` or `experiments/E-0058/code/harness/`) with arguments; tag its version in `pN.md`. Skip arms whose outputs already validate for the same config.
- Before any grid: run one smoke that checks paths/imports/inputs/memory, reference-vs-self = 0, no-op arm ~ 0, signal > 2 SE on a few units, exact input/control identities (path, size, mtime/hash, split), and wall-clock ETA. Record under `Inputs` in `pN.md`. On any failure, stop with `status: failed` and do not launch the grid. Apply `Stop if:` the same way between stages.
- Screen every arm on a small slice (32 units default) before running all dev units; stop degenerate arms (mostly capped/looping) unless measuring that behavior.
- Batch evaluations (same padded batch shape across arms), cache shared prefixes, and shard across assigned lanes. Report units/s, GPU use and wall time per arm. Read/download models and data only in the brief's `Assets` / `Download` paths.

**Brief kinds:**
- **prepare-only**: write and smoke code, record exact launch commands/GPUs/ETA under `Launch` in `pN.md`, `status: prepared`.
- **prepare-and-launch**: same, then launch on free assigned lanes (`jobs.jsonl` below), `status: launched` (or `prepared` if busy).
- **fact probe / First test / trial**: run the exact arms and controls on the named dev units; report per-unit/level numbers, paired differences with SEs, and every comparison made; end `pN.md` with `status: probed` (or `failed` and why).

**Jobs (`experiments/E-0058/jobs.jsonl`):**
1. Before launching, append a line with `run_id` (`E-0058-pN-<what>`), `where`, `gpus`, `gpu_ids`, `gpu_type`, `log`, `cmd`, `code_rev`, `status: "running"`, `host` (`hostname -s`), `eta` (local ISO time), plus `artifact_digest`/`build_host_type` for shared artifacts and `supersedes`/`failed_because`/`changed` for reruns. Then launch, then append `{"run_id": ..., "event": "submitted", "job_id": ...}` (or `"pid"`). Never edit existing lines; update ETA with `{"run_id": ..., "event": "eta", "eta": ..., "why": ...}`.
2. Use only the GPUs assigned in the brief (`CUDA_VISIBLE_DEVICES`) or SLURM. Check `watch.py --lanes` first. Release GPUs as soon as your last run on them ends by appending `{"exp": "E-0058", "event": "release", "lanes": "...", "call": "...", "at": "..."}` to `jobs.jsonl`. On a Slurm login node run only editing, submitting and short serial checks (<= 10 s); heavier work goes to a CPU job.
3. Every job records its own end and exits with its workload code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/E-0058/jobs.jsonl; exit $rc' > <log> 2>&1`
   Start detached local jobs with `source scripts/kit.sh; spawn <log> <log> bash -c '...'`, never `nohup ... &`.

**Cleanup:** delete temporary files before ending (`python3 scripts/unused.py <path>` first) and list kept/deleted paths under `Cleanup` in `pN.md`.

## Site notes
# Site notes (for executor briefs; no secrets here)

- Login node: no GPU, no heavy CPU / disk work here (use a Slurm job or gs09). Codex read-only sandbox works here (plain kit `cx`).
- Slurm: `sbatch -p RTX3090,RTXA5000 --gres=gpu:N -J pi_<E>-<run> cluster/job.sbatch <cmd...>` runs <cmd> inside the Singularity image with /data-store1/leesangjun/dl_imp_vla/ssd bound to /SSD and this checkout bound to /NAS/SJ/POSTECH/dl_imp/project; node scratch /local-data; max 3 days per job; this project's RTX3090 + RTXA5000 GPUs <= 4 in total (D-013, D-014).
- gs09: `ssh gs02-gs09 docker exec -e IS_SANDBOX=1 dlimp bash -lc '<cmd>'`; check the GPU is free (nvidia-smi) before using it: other users share gs09.
- /login2-data quota: 500 GB and a 200k soft file limit (already exceeded): assets and caches go to /data-store1/leesangjun.
- Compute nodes have their own ~/.ssh (not the login node's): ssh from a job uses -F /data-store1/leesangjun/dl_imp_vla/ssh_config (aliases gs02-gs09 etc.).

## Directives for executors
- D-038 · 2026-12-19 · all · merged D-003, D-004, D-006, D-011, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-025, D-026, D-027, D-028, D-029, D-031, D-032, D-033, D-034, D-035, D-036, D-037 — Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC. Analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC. Board steps stay sequential (one Pi); never commit Pi access values; installing on the Pi is allowed; each experiment deletes its unneeded files on the Pi and servers. /data-store1 (90% of 2000 GB): do not ask about clean-up until space is needed; then unimportant files may be deleted, list by size first; files of other projects only after the user names them. Leave the kit scripts in the old public commits as they are; no history rewrite (rejected: rewriting public git history). Fix seeds as much as possible and repeat experiments, but keep experiments fast. Keep speeding up board execution; touching the Pi is allowed; simulation first: develop and compare in simulation with board-measured delays; use the board once at the end to confirm the final comparison, plus short timing measurements a simulation needs; running on the Pi mid-way is allowed if it makes execution faster. At most 2 concurrent model calls of this project on the login node (kit.sh RLOOP_MAX_CALLS_PROJECT=2). Leave the slides alone in this session and keep the experiments going (replaces the PI's wrap-up-only plan of 2026-12-18). Project runs on gsai-login-2 / Slurm with docker actquant (a tar may be in /NAS/SJ). Reflect /login2-data/leesangjun/SJ/ai-research-loop-template/. Report progress and update the template every hour. GPUs: prefer GS09 while available, use Slurm as much as possible, limited to 4 Slurm GPUs (RTX3090, A5000 also allowed); the gs09 session is closed. The CPU partition cpu-max10 may be used for file copies, analyses and tests, no GPU. gsai-login-2 commits may be pushed to the public GitHub repository (Pi user name / port already public). The 4-GPU, GS09-first, Slurm-first and 2-call limits apply on Slurm.

Executor: sonnet — a video from a runner and starts that exist
Probe p10 of E-0058: a short demonstration video of the plate that passes once, for the user, who decides from it. Write results/probes/p10.md (short).
- Plan step: user: "뭔소린진 모르겠는데 시연을 보고 결정해도 됨"
- Plan: the one open fact is how the environment looks; one call; the user says yes (the board registration may use it), or no (another environment is planned)
- Advances: D2 — design
- Contribution: none — a demonstration
- Method: unchanged — our policy in the runner of p8; the number decides nothing, the user sees the environment
- Basis: review process/plans/1219-2136-D2/codex.md
- Follows: none — the user asked to see the environment before deciding on it
- Grounding: none — pictures of runs that were made
- Already measured: p8, starts and outcomes in results/probes/p8_data
- Analysis: the outcomes are known from p8; open is only how it looks
- Derivation: none — no derivation bears on a recording of runs whose outcomes are known
- Feeds: not math — the user's choice of the environment
- Stop if: a replayed start does not give p8's outcome; then take another start and say so.
Another call (p9) uses gs09 GPUs 4 to 7 for the comparison: use one Slurm RTX3090 (or a gs09 GPU of 4 to 7 with over 12 GB free), and do not touch its files.
Start from: demo/make_demo.py and demo/run_demo.sh (look of the earlier videos), experiments/E-0058/code/rt_eval_p8.py, p8_sheet.py, p8_jobs.py.
Make one mp4 (H.264, yuv420p, at most 45 s and 20 MB, plays in a browser), real robot time, left and right side by side on the same start:
1. plate at rest: our policy fast (its native queue) and the same policy slowed to 1.2 s a decision: both place the bowl (the slow one sped up by a marked factor if it is long);
2. plate passing once: fast places it and it rides along; slow arrives when the plate has gone.
Two starts at most. Camera that shows arm, bowl and plate large (an extra render camera is fine; the policy's own pictures stay as they are). Text in Korean, few words, readable (a font that has Hangul): "빠른 정책 0.1초", "늦춘 정책 1.2초", "접시가 한 번만 지나감", "성공", "실패: 접시가 떠남", a running clock. Say in one line at the end: "시뮬레이션 · 같은 정책, 계산 시간만 다름". If left and right differ in more than the time of a decision (the queue), use p8's FAST arm on a start it wins, so that the line is true.
Look at the frames yourself before you hand over: text readable, nothing cut, outcomes as in p8.
Output: demo/videos/2026-12-19/single_pass_demo.mp4 and a still of it (png). Change nothing else in demo/.
Aim for 25 minutes. Budget: 0.5 GPU-h. Every run gets an end line. Commit nothing. End every process you started; delete temporary files.
