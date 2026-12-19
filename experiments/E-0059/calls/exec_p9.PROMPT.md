# Probe executor: run E-0059 probe

You run one development probe (no prereg lock, no full run, no `report.md`), write `experiments/E-0059/results/probes/pN.md`, and stop. Run every command from the project root. Never run held-out evaluation units.

**One non-interactive turn.** When you end, your process exits: background Bash tasks or pollers are refused. Wait in the foreground only up to ~20 min total (each sleep loop <= 10 min, one blocking wait on the end marker); anything longer is a detached job (`spawn`) handed over in `pN.md` with its run id, then end.

**Batch to save turns.** Send independent reads/checks/edits in one message; chain dependent steps in one script that stops on first failure and prints counts, failing line and log path.

**Start from the brief.** Begin at its "Start from" block; open other files only when a named dependency needs them. Write only inside `experiments/E-0059/` (`code/`, `results/`, `jobs.jsonl`) unless the brief names project code; never edit the kit (`PROCESS.md`, `prompts/`, `scripts/`, `hooks/`). Never edit a file a running job reads.

**Analysis rule.** Never judge by average alone. Break metrics down by task, model, setting and constraint, and inspect real outputs (tokens, lengths, failure types, examples) and model signals (logits, margins) where available.

**Harness, setup check and screen.**
- Reuse the family harness (`Start from` or `experiments/E-0059/code/harness/`) with arguments; tag its version in `pN.md`. Skip arms whose outputs already validate for the same config.
- Before any grid: run one smoke that checks paths/imports/inputs/memory, reference-vs-self = 0, no-op arm ~ 0, signal > 2 SE on a few units, exact input/control identities (path, size, mtime/hash, split), and wall-clock ETA. Record under `Inputs` in `pN.md`. On any failure, stop with `status: failed` and do not launch the grid. Apply `Stop if:` the same way between stages.
- Screen every arm on a small slice (32 units default) before running all dev units; stop degenerate arms (mostly capped/looping) unless measuring that behavior.
- Batch evaluations (same padded batch shape across arms), cache shared prefixes, and shard across assigned lanes. Report units/s, GPU use and wall time per arm. Read/download models and data only in the brief's `Assets` / `Download` paths.

**Brief kinds:**
- **prepare-only**: write and smoke code, record exact launch commands/GPUs/ETA under `Launch` in `pN.md`, `status: prepared`.
- **prepare-and-launch**: same, then launch on free assigned lanes (`jobs.jsonl` below), `status: launched` (or `prepared` if busy).
- **fact probe / First test / trial**: run the exact arms and controls on the named dev units; report per-unit/level numbers, paired differences with SEs, and every comparison made; end `pN.md` with `status: probed` (or `failed` and why).

**Jobs (`experiments/E-0059/jobs.jsonl`):**
1. Before launching, append a line with `run_id` (`E-0059-pN-<what>`), `where`, `gpus`, `gpu_ids`, `gpu_type`, `log`, `cmd`, `code_rev`, `status: "running"`, `host` (`hostname -s`), `eta` (local ISO time), plus `artifact_digest`/`build_host_type` for shared artifacts and `supersedes`/`failed_because`/`changed` for reruns. Then launch, then append `{"run_id": ..., "event": "submitted", "job_id": ...}` (or `"pid"`). Never edit existing lines; update ETA with `{"run_id": ..., "event": "eta", "eta": ..., "why": ...}`.
2. Use only the GPUs assigned in the brief (`CUDA_VISIBLE_DEVICES`) or SLURM. Check `watch.py --lanes` first. Release GPUs as soon as your last run on them ends by appending `{"exp": "E-0059", "event": "release", "lanes": "...", "call": "...", "at": "..."}` to `jobs.jsonl`. On a Slurm login node run only editing, submitting and short serial checks (<= 10 s); heavier work goes to a CPU job.
3. Every job records its own end and exits with its workload code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/E-0059/jobs.jsonl; exit $rc' > <log> 2>&1`
   Start detached local jobs with `source scripts/kit.sh; spawn <log> <log> bash -c '...'`, never `nohup ... &`.

**Cleanup:** delete temporary files before ending (`python3 scripts/unused.py <path>` first) and list kept/deleted paths under `Cleanup` in `pN.md`.

## Site notes
# Site notes (for executor briefs; no secrets here)

- Login node: no GPU, no heavy CPU / disk work here (use a Slurm job or gs09). Codex read-only sandbox works here (plain kit `cx`).
- Slurm: `sbatch -p RTX3090,RTXA5000 --gres=gpu:N -J pi_<E>-<run> cluster/job.sbatch <cmd...>` runs <cmd> inside the Singularity image with /data-store1/leesangjun/dl_imp_vla/ssd bound to /SSD and this checkout bound to /NAS/SJ/POSTECH/dl_imp/project; node scratch /local-data; max 3 days per job; this project's RTX3090 + RTXA5000 GPUs <= 4 in total (D-013, D-014).
- gs09: `ssh gs02-gs09 docker exec -e IS_SANDBOX=1 dlimp bash -lc '<cmd>'`; check the GPU is free (nvidia-smi) before using it: other users share gs09.
- /login2-data quota: 500 GB and a 200k soft file limit (already exceeded): assets and caches go to /data-store1/leesangjun.
- Compute nodes have their own ~/.ssh (not the login node's): ssh from a job uses -F /data-store1/leesangjun/dl_imp_vla/ssh_config (aliases gs02-gs09 etc.).

## Charter limits
## 2. Scope
- In scope: on-board policy behaviour and timing (LIBERO, LIBERO-Plus, LIBERO-PRO; moving / perturbed tasks),
  distillation data and objectives, instruction grounding, deadline / delay control, proper baselines (π0.5 teacher,
  TurboVLA, SmolVLA, BC on teacher rollouts), theory behind each PoC.
- Contributions: both explanations and methods; a method derived from a measured finding, tested on the board
  against the strongest baseline at matched on-board cost (latency, energy), counts (pending user confirmation, Q-004).
- Out of scope (never propose): heuristic, incremental or superficial ideas (PROCESS.md proposal rule);
  Pi ↔ server hybrid execution (closed by the PI); quantisation studies for their own sake; anything that needs
  installs on the Pi.

## 2b. Weak for this project
<!-- pending the user (Q-004); from our own records so far: -->
- An off-board canonicalizer / rewriter in front of the policy (E-0018: none reached 0.95; also breaks "fully on the Pi").
- An auxiliary loss added without a mechanism it targets (E-0014: aux target loss inert).

## 4. Resources
- Compute: gs09 (8× RTX 3090, ssh, actquant container; dedicated) and Slurm partitions RTX3090 + RTXA5000 (shared, at
  most 4 GPUs of ours at once), per process/sites.md (D-011, D-013, D-014); one Raspberry Pi 5 + Hailo-8L, one board job at a time.
- Cycle: 4 h (each run returns a readable result within 4 h wall clock; longer studies are staged; kit e2889b2).
- Per-experiment cap: ≤ 12 GPU-h sim and ≤ 12 board-hours unless the user approves more (approved G-16: about 23 board-hours for D1's final comparison of 210 pairs, blocks ≤ 4 h). No total budget (G-3).
- Security: public repository — never commit Pi host / user / port / key material; Codex sees only packets.


## Directives for executors
- D-038 · 2026-12-19 · all · merged D-003, D-004, D-006, D-011, D-013, D-014, D-015, D-016, D-017, D-018, D-019, D-020, D-021, D-022, D-023, D-025, D-026, D-027, D-028, D-029, D-031, D-032, D-033, D-034, D-035, D-036, D-037 — Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC. Analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC. Board steps stay sequential (one Pi); never commit Pi access values; installing on the Pi is allowed; each experiment deletes its unneeded files on the Pi and servers. /data-store1 (90% of 2000 GB): do not ask about clean-up until space is needed; then unimportant files may be deleted, list by size first; files of other projects only after the user names them. Leave the kit scripts in the old public commits as they are; no history rewrite (rejected: rewriting public git history). Fix seeds as much as possible and repeat experiments, but keep experiments fast. Keep speeding up board execution; touching the Pi is allowed; simulation first: develop and compare in simulation with board-measured delays; use the board once at the end to confirm the final comparison, plus short timing measurements a simulation needs; running on the Pi mid-way is allowed if it makes execution faster. At most 2 concurrent model calls of this project on the login node (kit.sh RLOOP_MAX_CALLS_PROJECT=2). Leave the slides alone in this session and keep the experiments going (replaces the PI's wrap-up-only plan of 2026-12-18). Project runs on gsai-login-2 / Slurm with docker actquant (a tar may be in /NAS/SJ). Reflect /login2-data/leesangjun/SJ/ai-research-loop-template/. Report progress and update the template every hour. GPUs: prefer GS09 while available, use Slurm as much as possible, limited to 4 Slurm GPUs (RTX3090, A5000 also allowed); the gs09 session is closed. The CPU partition cpu-max10 may be used for file copies, analyses and tests, no GPU. gsai-login-2 commits may be pushed to the public GitHub repository (Pi user name / port already public). The 4-GPU, GS09-first, Slurm-first and 2-call limits apply on Slurm.

Executor: sonnet — an analyzer from a written registration, its fixtures, and launch scripts that exist already
Probe p9 of E-0059 (prepare-only): the analyzer of the final run and everything ready to launch. Write results/probes/p9.md.
- Plan step: 1219-1914-D1 S1
- Plan: process/plans/1219-1914-D1/plan.md
- Advances: D1 — design
- Method: unchanged — the two policies and the harness of p8; the number decides nothing, it makes the registered run ready
- Basis: reading process/readings/E-0059-p8
- Follows: next
- Already measured: archived pairs give a ratio of 2.62 [2.09, 3.34] with a failure charged 60 s and 4.09 [3.60, 4.69] charged its own end (PI's calculation): your analyzer must give the same on results/probes/inputs/p3_ext_g359_g379.json, or say why not.
- Stop if: the registration cannot be turned into code without a choice it does not make. Then list the choices, take the most literal one, mark it, go on.
Start from: prereg.md (the registration, being reviewed now; do not edit it), code/analyze_e0059_p8.py, code/test_analyze_p8.py, code/rt_eval_p8v2.py, results/probes/p7/dev70_jobs.txt and dev70_delays_*.json, the board chain used in p8.
Part 1: code/analyze_e0059_throughput.py and its fixtures exactly as "Scorer", "Test", "Decision table" and "Verdict of record" say; run on the archived pairs (equal family weight and cell weight); the chance, from the archive by the same resampling, that 70 pairs give both lower bounds above 1 for a true ratio of 1.3, 1.6, 2.0 and the archived one.
Part 2: the 70 cells with slot 0, five blocks, arm order, written to results/panel70_schedule.json with its hash; check the strata, do not open any outcome.
Part 3: the dev70 screen ready to launch with one command: on Slurm (RTX3090, at most 4 GPUs, names pi_*) and, as the other choice, on gs09 GPUs 4 to 7 (another call uses them now; do not touch them); a smoke of two used cells per arm on Slurm through to the analyzer; episodes per GPU side by side as far as memory and cores allow; the wall time of the 140 episodes measured from the smoke.
Part 4: the board chain ready to launch block by block with one command, with the preflight and the broken-block check of the registration; a dry run without the Pi (stub). Do not touch the Pi. Pi access only through pi.env in the existing scripts; never write its address, port or key into any file.
Answer first: one line per part, and the two launch commands.
Never run a policy on a cell of panel210 or dev70.
Where: cpu-max10 (-q nogpu) for parts 1, 2, 4; Slurm GPU for the smoke. Nothing heavy on the login node. Parts side by side. Aim for the whole answer within 45 minutes.
Budget: 1 GPU-h. Every run gets an end line. Change no file of another experiment. Commit nothing. End every process you started; delete temporary files.
