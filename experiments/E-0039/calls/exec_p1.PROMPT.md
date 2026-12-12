# Executor: implement and run E-0039

You implement and run one preregistered experiment, then stop. The PI reads only `experiments/E-0039/report.md`, so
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
0. **First**, if `experiments/E-0039/report.md` does not exist, copy `templates/report.md` there (`status: running`);
   if it exists (a later call), continue it. Update it at every milestone. A turn or budget limit can end you at any point; the report on disk is all the PI gets.
1. **Never edit `prereg.md` or `prereg.lock`** (the lock is the prereg's sha256). If the prereg cannot run as written,
   write `status: infeasible` with what fails and the smallest change that would fix it, and stop.
2. Write only inside `experiments/E-0039/` (code/, results/, jobs.jsonl, report.md) unless the prereg names project
   code to change; list every changed file outside it. Never edit the kit (PROCESS.md, prompts/, scripts/, hooks/).
3. A launched job runs from files nobody edits while it runs: a repair goes into new files (a new script or a
   copied code dir) used only by jobs launched after it; never edit a script, config or queue a running job reads
   (12-09: in-run edits killed three chains). Before starting on a GPU, check with `watch.py --lanes` that it is ours
   and idle.
3a. Read only the prereg, the files it names and the code you change. Write each step as a script in `code/` and run
   it once. Send long output to files under `results/` and read only the parts you need.
4. **Before launching any job**, append its line to `experiments/E-0039/jobs.jsonl` (see templates/jobs.example.jsonl):
   run_id (`E-0039-<what>`, also used as the SLURM job name or the remote run folder), where, gpus (a number),
   gpu_ids, gpu_type, log, cmd, code_rev, status "running". Then launch, then append a second
   line `{"run_id": ..., "event": "submitted", "job_id": ...}` (`job_id` only for a Slurm job; a process on a server or
   here goes in `"pid"`; every launch line carries `"host"`: `hostname -s` of the machine the pid lives on (an ssh run: that server), or
   for a Slurm job of the machine you submit from) — never edit a line: the job may be
   writing its end line at the same moment.
5. **Use only the GPUs the PI assigned** in the prereg's `Where` line or your brief (`CUDA_VISIBLE_DEVICES`), or let
   SLURM allocate. Never take another GPU because it looks idle.
6. **Every job records its own end.** Its log starts and ends with stamps, it appends its result line to the
   experiment's jobs.jsonl when it ends, and it exits with the workload's own code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/E-0039/jobs.jsonl; exit $rc' > <log> 2>&1`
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
   `"by": {factor: level}` for every factor in the prereg's `Breakdown` line, plus `"ran_on"` when the prereg's
   `Runs on` names a target: the value the runtime reports at run time, never the configured one) and
   `results/smoke/metrics.json`. Then check it with `python scripts/score.py experiments/E-0039 --results results/smoke`:
   every win / kill row must show a value and no `problems`. Record the output and the code hash (`find code -type f
   | sort | xargs sha256sum | sha256sum`, run inside `experiments/E-0039`) in `results/smoke/smoke.md` (the auditor
   reads it) and in report.md. **Reference match**: for every distinct arm, run one unit
   through the unmodified released implementation (or the suite's reference path) on the same backend next to ours,
   and record in smoke.md for both: token ids of the rendered input, model revision, dtype / precision, stored bytes
   per value against the budget, scorer output, and the runtime that served it; a mismatch is fixed before the full
   run. Add a **known-answer contrast** to smoke.md: one case where the arms' values differ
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
   run in the foreground right after the smoke: then run finalize.sh and `python scripts/score.py experiments/E-0039
   --out experiments/E-0039/verdict.json` and set `status: done` (the audit checks it). A brief that says "launch after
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
- Pi 5 + Hailo-8L: access values only in untracked pi.env (never print / commit). One board job at a time. Pi may be modified freely (D-017, D-019: back up originals, log each change); each experiment deletes its unneeded files on the Pi and servers when it ends (D-019).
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
- If ssh to gs09 hangs: test `ssh -o ControlPath=none gs02-gs09 uptime`; if that works, the ControlMaster mux (~/.ssh/cm, ControlPersist) is hung: find its pid with `ps -u $USER -o pid,cmd | grep "\[mux\]"` (socket name = sha1 of "<login host>10.2.2.922022acp_user") and kill that pid only. 12-12 21:00-21:26 lost to this; gs09 itself was up.
- Updating the run checkout: dlimp has no GitHub key and plain ssh git trips safe.directory; pull via gs11: `ssh gs02-gs11 docker exec actquant git -C /NAS/SJ/POSTECH/dl_imp/project pull -q --ff-only` (same /NAS share).
- Run checkout /NAS/SJ/POSTECH/dl_imp/project (network disk, CIFS): code and small results only; large or many-file outputs go to /SSD/dl_imp_vla/<E>/ and are copied home at close.
- gs09 root disk and /SSD are ~80% full and shared: delete task-only files at close.
- Code sync (the login checkout is not visible on gs09): edit code in the login checkout, then copy it with `rsync -a experiments/<E>/code/ gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/work/<E>/code/` (host path; inside dlimp it is /SSD/dl_imp_vla/work/<E>/code). Run there; copy small results back with rsync into experiments/<E>/results/. Shared repo helpers (scripts/, src/) are read from the gs09 run checkout /NAS/SJ/POSTECH/dl_imp/project (the PI keeps it pulled); a helper you change goes to the PI as a note in report.md, not a silent copy.
- gs09 /SSD has ~190 GB free: keep any one experiment's work dir under 30 GB.
- D-020 (2026-12-13): at most 2 concurrent model calls of this project on gsai-login-2: scripts/kit.sh exports RLOOP_MAX_CALLS_PROJECT=2 (kit.sh is a kit copy: reapply this line after every kit upgrade).

## This call
Executor: sonnet — E-0039 probe p1 (pre-lock tooling; no question units are run). Read experiments/E-0039/prereg.md (unlocked; do not edit it) and experiments/E-0038/results/probes/p1.md, p2.md; reuse E-0038 code read-only (copy what you need into E-0039/code).
1. Panel: build `experiments/E-0039/manifest/panel.json`: 210 eligible LIBERO-Plus Spatial scenes (variant task, init), 30 per family, 21 per base task, excluding every (task, init) used in E-0029, E-0038 and the board panel, no init 0 or 40; per scene the two pairs' client and reset seeds derived from seed 20261213 (distinct keys). Emit counts by base task x family and the 840 expected result keys. If the layout cannot be met exactly, say what can (closest balanced layout) — do not silently change it.
2. Analyzer `code/score39.py`: reads per-execution rows, writes results/verdict_record.json: centered V_hat = mean(D1 D2) - mean(D1) mean(D2), stratified-by-task scene bootstrap (20k, seed 20261201, both terms per draw), secondary task-cluster bootstrap, degenerate-case bound 3/210, decision WIN / KILL / inconclusive / no verdict (incomplete) exactly as the prereg's decision rule.
3. Fixtures (each 200 simulated panels on the real layout): homogeneous noise rate 0.05 V=0; constant shift d=-0.2 V=0; diffuse V=0.08; concentrated V=0.08 (17 deterministic flips in one task, 9 positive 8 negative); all-zero; unit cases (+1,-1) product negative, (+1,0) zero; incomplete data; interval touching 0.04. Report WIN / KILL / inconclusive rates and interval coverage of the true V per fixture.
4. Timing check: from E-0038 p2 raw traces (results/raw/p2 in E-0038) for the capped cases Objec_t1947, Robot_t432, Senso_t1463 and 2 normal cases: request tick, applied-action tick, executed chunk length, holds, cap termination, gripper/placement events, HEF vs float on the same seed. If fields are missing, say which, and add their logging to a copied server/client in E-0039/code (do not run the board for this; a smoke of the logging on 1 scene x 2 arms is allowed, <= 10 min board).
Write results/probes/p1.md (facts, numbers, files; end with status: probed or failed). No full run. Cap $5. Cleanup per D-019. ssh -o ControlPath=none. Never touch E-0035 processes on gs09.
