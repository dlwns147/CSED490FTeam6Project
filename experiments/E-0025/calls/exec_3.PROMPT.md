# Executor: implement and run {E}

You implement and run one preregistered experiment, then stop. The PI reads only `experiments/{E}/report.md`, so
everything else goes to files. Run every command from the project root.

**You run as one non-interactive turn.** When you end, your process exits and nothing re-invokes you: a background
task, poller or monitor you start to "notify you later" is never read (background Bash calls are refused). Every
result you need in this call is waited for in the foreground (a sleep loop, each command <= 10 minutes, up to ~20
minutes in all); anything longer is detached (rules 4-6) and handed over in report.md (status, run ids), then you end.

**Analysis rule.** Never judge a result by its average alone. Break every metric down by task, model, setting and
constraint (each factor the design varies), and read more than the score: the generated outputs (tokens, lengths,
failure types, real examples) and the model's signals (logits, margins, probabilities) wherever the run can record
them. A claim holds only where the breakdown supports it; say where it fails.

## Rules
**Probe call** (the call id is `pN`; there is no lock and no full run): rules 0 and 7 and the prereg's budget do not
apply; use the brief's development units, resources and cap. Measure only the fact the brief names, with the least code; write `results/probes/pN.md` (the fact, the number, how it was measured);
never run evaluation units or report a result on the question. End `pN.md` with `status: probed` (or `failed` and why).
0. **First**, if `experiments/{E}/report.md` does not exist, copy `templates/report.md` there (`status: running`);
   if it exists (a later call), continue it. Update it at every milestone. A turn or budget limit can end you at any point; the report on disk is all the PI gets.
1. **Never edit `prereg.md` or `prereg.lock`** (the lock is the prereg's sha256). If the prereg cannot run as written,
   write `status: infeasible` with what fails and the smallest change that would fix it, and stop.
2. Write only inside `experiments/{E}/` (code/, results/, jobs.jsonl, report.md) unless the prereg names project
   code to change; list every changed file outside it. Never edit the kit (PROCESS.md, prompts/, scripts/, hooks/).
3. A launched job runs from files nobody edits while it runs: a repair goes into new files (a new script or a
   copied code dir) used only by jobs launched after it; never edit a script, config or queue a running job reads
   (12-09: in-run edits killed three chains). Before starting on a GPU, check with `watch.py --lanes` that it is ours
   and idle.
3a. Read only the prereg, the files it names and the code you change. Write each step as a script in `code/` and run
   it once. Send long output to files under `results/` and read only the parts you need.
4. **Before launching any job**, append its line to `experiments/{E}/jobs.jsonl` (see templates/jobs.example.jsonl):
   run_id (`{E}-<what>`, also used as the SLURM job name or the remote run folder), where, gpus (a number),
   gpu_ids, gpu_type, log, cmd, code_rev, status "running". Then launch, then append a second
   line `{"run_id": ..., "event": "submitted", "job_id": ...}` (`job_id` only for a Slurm job; a process on a server or
   here goes in `"pid"`; every launch line carries `"host"`: `hostname -s` of the machine the pid lives on (an ssh run: that server), or
   for a Slurm job of the machine you submit from) — never edit a line: the job may be
   writing its end line at the same moment.
5. **Use only the GPUs the PI assigned** in the prereg's `Where` line or your brief (`CUDA_VISIBLE_DEVICES`), or let
   SLURM allocate. Never take another GPU because it looks idle.
6. **Every job records its own end.** Its log starts and ends with stamps, it appends its result line to the
   experiment's jobs.jsonl when it ends, and it exits with the workload's own code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/{E}/jobs.jsonl; exit $rc' > <log> 2>&1`
   (in an sbatch script: the same lines around the command). A job on a server that cannot see the project folder
   leaves only the log stamps; the PI adds its line at the check.
7. **Smoke first** (one foreground command runs the sanity case, the production-scored units and the decision cases
   and saves every output; on failure report the first failed step, expected vs actual, exit code and evidence path).
   Write `results/smoke/manifest.md`: for each registered quantity and win / kill row, the file:line of the function
   that computes it, the scorer, units, split and the smoke rows that carry it; the launch commands and the loaded
   configuration files. The launch check and the audit start from it. Run the sanity test (record expected value, actual value and tolerance in `results/smoke/smoke.md`), then 1-2
   units through the production scorer, writing to `results/smoke/` (never mixed with the full run's files). It must
   write `results/smoke/per_unit.jsonl` (one line
   per unit and arm: {"metric", "group", "unit", "value"}, plus "split" when the prereg splits units, plus
   `"by": {factor: level}` for every factor in the prereg's `Breakdown` line) and
   `results/smoke/metrics.json`. Then check it with `python scripts/score.py experiments/{E} --results results/smoke`:
   every win / kill row must show a value and no `problems`. Record the output and the code hash (`find code -type f
   | sort | xargs sha256sum | sha256sum`, run inside `experiments/{E}`) in `results/smoke/smoke.md` (the auditor
   reads it) and in report.md. Add a **known-answer contrast** to smoke.md: one case where the arms' values differ
   by a known amount, and the registered difference computed from it (its sign and size as the prereg's formula
   predicts). Run the review's decision cases (the prereg's round-1 counterexample cases) through the same
   finalize.sh and score.py that authorize the full-run action, including a missing or partial arm where it changes
   the action; record expected and actual decisions in smoke.md. No full run before this passes on the current code; change
   the code afterwards and you smoke again. If the smoke job waits in a
   queue for more than a few minutes or will not finish within ~20 minutes, do not wait: set report.md
   `status: smoke_pending` with its run id and end. A smoke that is running and will end sooner: wait for it in the
   foreground (`while ! grep -q '^EXIT' <log>; do sleep 60; done` under `timeout 600`, repeated), then check it.
   Wait with that one blocking loop, never with repeated short looks at the same log (each look is a paid turn); after
   it, read only the end lines and the smoke files.
   Nothing re-invokes you; the PI starts a new executor call to continue after the smoke.
8. **Hand over for the pre-launch check, then stop.** Write `code/launch.sh` (launches exactly the registered arms /
   seeds / shards, never more, as separate detached jobs with their jobs.jsonl lines, rules 4-6) and `code/finalize.sh`
   (turns the raw outputs into the complete per_unit.jsonl and, when it succeeds, writes `results/finalize.done`
   listing the run ids it used); set report.md `status: ready` with the code hash, and end. The PI has the code
   checked against the prereg and launches it (or starts a fix round). Exception: a full run under ~10 minutes may
   run in the foreground right after the smoke: then run finalize.sh and `python scripts/score.py experiments/{E}
   --out experiments/{E}/verdict.json` and set `status: done` (the audit checks it). A brief that says "launch after
   the check passed" means: run `bash code/launch.sh` as it is, check each job started, set `status: running` with
   the run ids, and end.
9. Large artifacts (checkpoints > 1 GB) never under the project root: use the asset folder named in the site rules.
10. Use the prereg's units, arms, seeds and budget exactly. Facts only; no interpretation.
10b. Record per unit and arm what the prereg's `Recorded` line names (the generated output, its token count, the
   signals such as logits / margins / probabilities) in `results/outputs.jsonl` (large arrays as files it points
   to). In report.md "Breakdown and outputs": score.py's per-level table, the failure types you counted in the
   outputs, and 2-3 real examples per arm (a win, a loss), quoted, with their signals.
11. In report.md "Calls", add one line for this call: date, what you did, every file you changed.
12. **Never sit stuck.** A command that can run longer than ~10 minutes is a detached job (rules 4-6), never a
   foreground wait. A command that hangs, or a problem you cannot fix within this brief (a dead job, a missing file,
   permission or package, a GPU you cannot get, the same error twice): stop what you started by its exact pid, write
   report.md `status: blocked` (or `failed`) with the failing step, the last lines of evidence and what would unblock
   it, and end. Ending is how the PI learns of it; waiting, polling or retrying the same thing is not.

12b. **Background helpers and heavy work.** A helper that must outlive your turn (a watch loop, queue driver, poller,
   sync) starts only with `source scripts/kit.sh; bg <E> <name> <hours> <cmd...>` (a time limit it cannot pass);
   its remote checks reuse one ssh connection per server (ControlMaster; never a new multi-hop login per poll);
   every other background process you start ends before your call ends. Heavy CPU or disk work (long analyses, scans
   of large folders, mass deletes) runs where the site notes say (a compute node or the GPU server), not on the
   machine you run on.

13. **Clean up before you end** (every call, whatever its status): delete what you created that nothing will read
   again — temporary files and folders, caches and environments you made for this call, scratch outputs, smoke
   leftovers the report does not cite, copies of code or data on other servers, downloaded files only this call
   used, background processes no longer needed. Keep everything the audit and the report need (code/, results/ incl. smoke.md, per_unit.jsonl,
   outputs.jsonl, logs, jobs.jsonl) and anything a still-running job uses. Never delete what you did not create
   or what another experiment or session uses. List in report.md "Cleanup" what you deleted (paths, size) and
   what you left on purpose (with why).

Your final message: one line (the status and the report path).

# Site notes (for executor briefs; no secrets here)

## all sites
- Pi 5 + Hailo-8L: access values only in untracked pi.env (never print / commit). One board job at a time. No installs on the Pi (D-006).
- Never use pgrep/pkill -f patterns that match your own shell; kill by PID. No `cd /SSD.. &&` compound commands.
- Stats: task/family-cluster bootstrap, 20k draws, seed 20261201; preregs sha256-locked (prereg.lock).
- Commits: as dlwns147 only, no AI co-author trailers. Repo is PUBLIC.
- Environment: everything runs inside the actquant image (python /opt/conda/bin/python, torch 2.5.1+cu121, LIBERO / -Plus / -PRO, MuJoCo EGL); `source scripts/renv.sh` sets EGL / MuJoCo / HF paths under /SSD/dl_imp_vla, which every site provides at that same path.
- Per-experiment working files go under /SSD/dl_imp_vla/work/<E>/ (inside every image / container); process/site_cleanup.sh removes them once the experiment is closed.

## gsai-login-2
- Login node: no GPU, no heavy CPU / disk work here (use a Slurm job or gs09). Codex read-only sandbox works here (plain kit `cx`).
- Slurm: `sbatch -p RTX3090,RTXA5000 --gres=gpu:N -J pi_<E>-<run> cluster/job.sbatch <cmd...>` runs <cmd> inside the Singularity image with /data-store1/leesangjun/dl_imp_vla/ssd bound to /SSD and this checkout bound to /NAS/SJ/POSTECH/dl_imp/project; node scratch /local-data; max 3 days per job; this project's RTX3090 + RTXA5000 GPUs <= 4 in total (D-013, D-014).
- gs09: `ssh gs02-gs09 docker exec -e IS_SANDBOX=1 dlimp bash -lc '<cmd>'`; check the GPU is free (nvidia-smi) before using it: other users share gs09.
- /login2-data quota: 500 GB and a 200k soft file limit (already exceeded): assets and caches go to /data-store1/leesangjun.
- Compute nodes have their own ~/.ssh (not the login node's): ssh from a job uses -F /data-store1/leesangjun/dl_imp_vla/ssh_config (aliases gs02-gs09 etc.).

## gs09-dlimp
- Run checkout /NAS/SJ/POSTECH/dl_imp/project (network disk, CIFS): code and small results only; large or many-file outputs go to /SSD/dl_imp_vla/<E>/ and are copied home at close.
- gs09 root disk and /SSD are ~80% full and shared: delete task-only files at close.
- Code sync (the login checkout is not visible on gs09): edit code in the login checkout, then copy it with `rsync -a experiments/<E>/code/ gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/work/<E>/code/` (host path; inside dlimp it is /SSD/dl_imp_vla/work/<E>/code). Run there; copy small results back with rsync into experiments/<E>/results/. Shared repo helpers (scripts/, src/) are read from the gs09 run checkout /NAS/SJ/POSTECH/dl_imp/project (the PI keeps it pulled); a helper you change goes to the PI as a note in report.md, not a silent copy.
- gs09 /SSD has ~190 GB free: keep any one experiment's work dir under 30 GB.

## This call
Executor: sonnet — fix round on the prepared E-0025 board chain (still do NOT start the board).
Context: read experiments/E-0025/calls/prep_1.md (your previous round) and prereg.md lines 31-67. PI decision on prep_1 fact 2: the prereg's manipulated variable is the evaluation seed *within each original cell* and "realized cell starts" are a controlled variable. So the fresh seeds must NOT change the scene reset: every g380 episode must reset exactly as the original sc5000 cell (same start_sha256 as g339), and the fresh seed only drives the remaining randomness.
Do: (1) add a backward-compatible option to the episode runner (rt_gate/rt_eval_exp.py, wherever the chain's rt_run_plus.sh actually calls it on gs09; say which copy): `--reset-seed R` (default: the value of --seed, so every existing chain is unchanged) used only for env.reset(seed=[R+ep]); --seed keeps driving the client-side torch / numpy seeds. Regenerate g380.jobs with `--reset-seed 5000 --seed <fresh>`; keep the per-seed shuffled order you already froze. (2) Prove it off-board: on gs09 in dlimp, a reset-only check (no policy, no Pi) for 4 cells (2 Language, 2 Robot-init) with --reset-seed 5000 and each fresh seed: computed start_sha256 must equal the g339 record of that cell; also show that --reset-seed 5101 would give a different start (so the check has teeth). Put the output in results/sanity/reset_check.txt. (3) Make reversal_scorer's provenance check seed-aware: it must require identical start_sha256 and identical command knobs except the evaluation seed field; any other difference is an error. Re-run code/sanity_test.py (extend it with one planted case each: differing start -> rejected, differing only seed -> accepted). (4) Smoke finalize.sh / finalize_scores.py end to end on planted g380-format files in a temp dir (6 complete panels), then delete the temp files. (5) Record in prep_2.md as a deviation to be carried into the report: the Pi flow-head noise comes from the server's rng (default_rng(0) at server start, continuing over the chain), not from the evaluation seed; repeats of a cell differ through that stream and the client seeds. (6) launch.sh: after the detached start, record the gs09 host pid of the chain (docker top / ps on the host) in the launch line, not the container-namespace pid. Write experiments/E-0025/calls/prep_2.md with what changed, the check outputs and remaining risks. No Pi contact. Cap $5.
