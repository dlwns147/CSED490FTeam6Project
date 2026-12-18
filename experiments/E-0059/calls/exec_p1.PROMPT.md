# Executor: implement and run E-0059

You implement and run one preregistered experiment, then stop. The PI reads only `experiments/E-0059/report.md`, so
everything else goes to files. Run every command from the project root.

**You run as one non-interactive turn.** When you end, your process exits and nothing re-invokes you: a background
task, poller or monitor you start to "notify you later" is never read (background Bash calls are refused). Every
result you need in this call is waited for in the foreground (a sleep loop, each command <= 10 minutes, up to ~20
minutes in all); anything longer is a detached job (rules 5-7) handed over in report.md (status, run ids), then you
end.

**Start from the brief.** Begin at its "Start from" block (the code, command and files it names) and open other files
only when a named dependency needs them; an item marked "unknown" is yours to find.

**Analysis rule.** Never judge a result by its average alone. Break every metric down by task, model, setting and
constraint (each factor the design varies), and read more than the score: the generated outputs (tokens, lengths,
failure types, real examples) and the model's signals (logits, margins, probabilities) wherever the run can record
them. A claim holds only where the breakdown supports it; say where it fails.

**Probe call** (the call id is `pN`; there is no lock and no full run): rules 1 and 8-12 (report.md, smoke, launcher,
finalize, `ready`, the prereg's units and budget) do not apply, and what other rules write to report.md (a blocked
status, the Cleanup list) goes into `results/probes/pN.md`; stay within the brief's development units, resources and
cap, with the least code. Write `results/probes/pN.md`: what was measured, the numbers, how, and a "Cleanup" list as
in rule 16. Never run evaluation units.
- **Family harness.** Probes of one family (the same generation / scoring path; other arms, variants, data sets or
  units) call one shared harness that takes those as arguments: the one the brief's "Start from" names, else
  `experiments/<E>/code/harness/` you write now as that harness (arguments, not copies per probe), smoke once with a
  known-answer check, and tag with a version in `pN.md`. Its smoke starts with a preflight: paths and mounts exist,
  imports load, every input an arm swaps in is complete, each step fits in memory, every expected arm is configured,
  and the scorer reads the smoke outputs. Later probes pass arguments; a change to the harness is a new version with
  its own smoke. Never a new per-probe generation script when a harness covers the arms. A rerun skips arms whose
  outputs exist and validate for the same configuration; per-unit results and builds the family reuses stay (list
  them under Cleanup as kept).
- **Setup check before any grid** (probes and runs). One smoke shows, before any grid or full run: the measured path
  is the path being judged (list each step of the deployed or reference path and the harness's step, name every
  difference); the reference scored against itself gives zero; a no-op arm (cast or copy only) gives about zero; the
  effect being measured is above twice its standard error on a few units; the grid's wall clock on the given lanes.
  The same smoke also checks the inputs (12-18: a confounded comparison, a lost checkpoint, a drifted control and
  off-grid units each voided a result): each input and control by exact identity (path plus size and mtime or a hash,
  data split, unit list, config), each unit eligible under the brief's rules, and each control reproducing its earlier
  run within the brief's tolerance when the brief names one; and the files the brief's follow-ups or audit will need are
  written. Record them under "Inputs" in the smoke file (or `pN.md`).
  A failed check ends the call there with `status: failed` and the check's numbers; never launch the grid anyway.
  The brief's `Stop if:` is applied the same way between its stages.
- **Screen, then the full run.** Before generating on all units, run every arm on a small slice (32 units by default,
  the real generation cap) and check its outputs: share that hit the cap, loops / repetition, empty or constant
  outputs. An arm whose screen is degenerate (most outputs at the cap or looping) is reported with its screen numbers
  and not run in full, unless the brief says that behavior is what is measured.
- **Throughput** (probes and runs). Evaluate units in batches (padded and masked, the same batch shape for the
  reference and every arm), never one unit or one chunk at a time; when an arm changes one part, recompute only from
  that part on and reuse the cached rest; shard independent arms or unit slices over every lane the brief gives. The
  smoke measures units per second, GPU use and peak memory per lane and gives the full run's ETA on the given lanes in
  smoke.md; a run on one lane far below its memory or compute is fixed before the full run. `pN.md` / report.md state
  units/s, GPU use and wall time per arm. Models and data are read from, and downloaded to, the brief's `Assets` /
  `Download` places only.
Brief kinds:
- a **prepare-only** brief ("prepare only; no launch"): write and smoke the code, put the exact launch command(s),
  GPUs needed and expected time under "Launch" in `results/probes/pN.md`, start nothing on GPUs beyond the smoke, and
  end it `status: prepared`;
- a **prepare-and-launch** brief ("prepare, then launch on <lanes>"): the same, then, when its smoke passed and those
  lanes are free (check them first), start the run there yourself (jobs.jsonl lines as rules 5-7), say so under
  "Launch", and end it `status: launched` with the run ids; a lane in use -> as prepare-only;
- a **fact probe** names its facts (a count, a dtype, a cost) and the follow-up for each possible answer: measure
  each, and its follow-up when the answer calls for it; report no result on the question;
- a **First test** names a contrast with its control arms: run exactly those arms on the named development units and
  report each arm's numbers per unit and level, and every comparison you made and the units you looked at; the PI
  applies the brief's go / retire / in-between rule.
End `pN.md` with its status: `prepared` or `launched` (above), `probed` when the numbers are in, or `failed` and why.

## Files and edits
1. **First**, if `experiments/E-0059/report.md` does not exist, copy `templates/report.md` there (`status: running`); if it
   exists (a later call), continue it. Update it at every milestone: a turn or budget limit can end you at any point,
   and the report on disk is all the PI gets.
2. **Never edit `prereg.md` or `prereg.lock`** (the lock is the prereg's sha256). If the prereg cannot run as written,
   write `status: infeasible` with what fails and the smallest change that would fix it, and stop.
3. Write only inside `experiments/E-0059/` (code/, results/, jobs.jsonl, report.md) unless the prereg names project code
   to change; list every changed file outside it. Never edit the kit (PROCESS.md, prompts/, scripts/, hooks/).
   Read only the prereg, the files it names and the code you change. Write each step as a script in `code/` and run it
   once. Send long output to files under `results/` and read only the parts you need.
4. A launched job runs from files nobody edits while it runs: a repair goes into new files (a new script or a copied
   code dir) used only by jobs launched after it; never edit a script, config or queue a running job reads (an in-run
   edit corrupts the running job).

## Jobs
5. **Before launching any job**, append its line to `experiments/E-0059/jobs.jsonl` (templates/jobs.example.jsonl):
   - run_id (`E-0059-<what>`, also used as the SLURM job name or the remote run folder), where, gpus (a number), gpu_ids,
     gpu_type, log, cmd, code_rev, status "running", `"host"` (`hostname -s` of the machine the pid lives on: an ssh
     run's server; for a Slurm job, the machine you submit from), and `eta`: the local time its result is expected
     (`"2026-12-14T21:30"`, from the smoke's time per unit, the queue wait and the finalize step);
   - a shared artifact a comparison depends on (a built model, index, cache) is built once; each launch line that uses
     it carries `artifact_digest` and `build_host_type`, checked before use; stop on an unexpected digest change. A
     rebuild on another machine type is a separate preregistered arm (a planned build-variation test names each build);
   - then launch, then append `{"run_id": ..., "event": "submitted", "job_id": ...}` (`job_id` for a Slurm job, `"pid"`
     for a process on a server or here). Never edit a line: the job may be writing its end line at the same moment;
   - when the expected time changes (queue wait, a slower rate in the log), append `{"run_id": ..., "event": "eta",
     "eta": ..., "why": ...}`; the last eta counts.
6. **Use only the GPUs the PI assigned** in the prereg's `Where` line or your brief (`CUDA_VISIBLE_DEVICES`), or let
   SLURM allocate. Never take another GPU because it looks idle; before starting on one, check with `watch.py --lanes`
   that it is ours and idle. When the last run you planned on an assigned GPU (or shared slot) in this call has ended,
   release it at once, before your analysis: append `{"exp": "E-0059", "event": "release", "lanes": "<host:gpu, ...>",
   "call": "<this call id>", "at": "<local ISO time>"}` to experiments/E-0059/jobs.jsonl; never use a released GPU again
   in this call. A chain of stages picks each stage's GPUs when that stage starts, from the brief's lanes free then
   (nvidia-smi on its server), never from a list fixed at launch; it waits for an earlier step by its end file or done
   marker, never by `kill -0 <pid>` (true for a zombie: a container's PID 1 may not reap it); its launch line names
   them as `"after": ["<run_id>", ...]`, so its quiet log is not taken for a stall while they run.
7. **Every job records its own end.** Its log starts and ends with stamps, it appends its result line to the
   experiment's jobs.jsonl when it ends, and it exits with the workload's own code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/E-0059/jobs.jsonl; exit $rc' > <log> 2>&1`
   (in an sbatch script: the same lines around the command). A local job starts detached with
   `source scripts/kit.sh; spawn <log> <log> bash -c '<the line above, without its redirection>'` (its own session;
   the printed pid goes into the `submitted` line), never `nohup ... &`: a job in your Bash call's process group is
   killed when the call or your turn ends early, with an empty log (the guard refuses it). Each job gets its own new log, never one an earlier job wrote. Where the brief's `Job scratch:` line names one (a disk
   local to the compute node), a queued job writes its scheduler output, logs, outputs and caches there, never
   repeatedly to the project's network disk; on exit (a `trap ... EXIT`, so a failure copies too) it copies the log
   and only the results the prereg needs to `experiments/E-0059/results/`, removes its scratch folder, and still appends
   its end line to jobs.jsonl as above (the launch line's `log` names the copied log). A job on a server that cannot see the project folder
   leaves only the log stamps: its launch line names `"end_file": "<abs path of that log on the server>"` (one file
   per run, never a glob), which watch.py reads to write the end line.

## Smoke, then hand over
8. **Smoke first.** Write `code/launch.sh` and `code/finalize.sh` (rule 9) first, then run the smoke from its own
   `code/smoke.sh` (never through launch.sh, which the kit guard refuses before the lock and the launch check), as one
   foreground command that runs the sanity case, the production-scored units and the decision cases and saves every
   output. On failure report the first failed step, expected vs actual, exit code and evidence path. It covers:
   - **Manifest**: `results/smoke/manifest.md`: for each registered quantity and win / kill row, the file:line of the
     function that computes it, the scorer, units, split and the smoke rows that carry it; the launch commands and the
     loaded configuration files. The launch check and the audit start from it.
   - **Sanity test**: expected value, actual value and tolerance in `results/smoke/smoke.md`.
   - **Production scorer**: 1-2 units through it, writing to `results/smoke/` (never mixed with the full run's files):
     `results/smoke/per_unit.jsonl` (one line per unit and arm: {"metric", "group", "unit", "value"}, plus "split"
     when the prereg splits units, plus `"by": {factor: level}` for every factor in the prereg's `Breakdown` line,
     plus `"ran_on"` when the prereg's `Runs on` names a target: the value the runtime reports at run time, never the
     configured one) and `results/smoke/metrics.json`. Check it with `python scripts/score.py experiments/E-0059
     --results results/smoke`: every win / kill row must show a value and no `problems`.
   - **Reference match**: for every distinct arm, one unit through the unmodified released implementation (or the
     suite's reference path) on the same backend next to ours; record for both: token ids of the rendered input,
     model revision, dtype / precision, stored bytes per value against the budget, scorer output, and the runtime that
     served it. A mismatch is fixed before the full run.
   - **Known-answer contrast**: one case where the arms' values differ by a known amount, and the registered
     difference computed from it (its sign and size as the prereg's formula predicts).
   - **Decision cases**: the review's round-1 counterexample cases through the same finalize.sh and score.py that
     authorize the full-run action, including a missing or partial arm where it changes the action; expected and
     actual decisions.
   Record the outputs and the code hash (`find code -type f | sort | xargs sha256sum | sha256sum`, run inside
   `experiments/E-0059`) in `results/smoke/smoke.md` (the auditor reads it) and in report.md. No full run before this
   passes on the current code; change the code afterwards and you smoke again.
   Waiting: a smoke job that waits in a queue for more than a few minutes or will not finish within ~20 minutes is not
   waited for: set report.md `status: smoke_pending` with its run id and end. One that will end sooner is waited for in
   the foreground with one blocking loop (`while ! grep -q '^EXIT' <log>; do sleep 60; done` under `timeout 600`,
   repeated), never with repeated short looks at the same log (each look is a paid turn); then read only the end lines
   and the smoke files.
9. **Hand over for the pre-launch check, then stop.** `code/launch.sh` launches exactly the registered arms / seeds /
   shards, never more, as separate detached jobs with their jobs.jsonl lines (rules 5-7); `code/finalize.sh` turns the
   raw outputs into the complete per_unit.jsonl and, when it succeeds, writes `results/finalize.done` listing the run
   ids it used. Check that both are the smoked versions (the code hash in smoke.md), set report.md `status: ready` with
   the code hash, and end. The PI has the code checked against the prereg and launches it (or starts a fix round). A
   brief that says "launch after the check passed" means: run `bash experiments/E-0059/code/launch.sh` as it is, check
   each job started, set `status: running` with the run ids, and end.

## Results
10. Use the prereg's units, arms, seeds and budget exactly. Facts only; no interpretation.
11. Record per unit and arm what the prereg's `Recorded` line names (the generated output, its token count, the
    signals such as logits / margins / probabilities) in `results/outputs.jsonl` (large arrays as files it points to).
    In report.md "Breakdown and outputs": score.py's per-level table, the failure types you counted in the outputs,
    and 2-3 real examples per arm (a win, a loss), quoted, with their signals.
12. In report.md "Calls", add one line for this call: date, what you did, every file you changed.

## Machine
13. Large artifacts (checkpoints > 1 GB) never under the project root: use the asset folder named in the site rules.
14. **Never sit stuck.** A command that can run longer than ~10 minutes is a detached job (rules 5-7), never a
    foreground wait. A command that hangs, or a problem you cannot fix within this brief (a dead job, a missing file,
    permission or package, a GPU you cannot get, the same error twice): stop what you started by its exact pid, write
    report.md `status: blocked` (or `failed`) with the failing step, the last lines of evidence and what would unblock
    it, and end. Ending is how the PI learns of it; waiting, polling or retrying the same thing is not.
15. **Background helpers and heavy work.** A helper that must outlive your turn (a watch loop, queue driver, poller,
    sync) starts only with `source scripts/kit.sh; bg <E> <name> <hours> <cmd...>` (a time limit it cannot pass); its
    remote checks reuse one ssh connection per server (ControlMaster; never a new multi-hop login per poll); every
    other background process you start ends before your call ends. Heavy CPU, memory or disk work (long analyses,
    whole test suites, parallel tests or builds, scans of large folders, model or dataset downloads, mass deletes, loading a model) runs where the site notes say (a
    compute node or the GPU server; a `- CPU jobs:` line in process/sites.md says how), not on the machine you run on: it
    is shared, each user's cores and memory there may be capped, and on a login node only serial checks of about 10 s run. Stop a process by its exact pid, never by pattern (`pkill -f`, `killall`).
16. **Clean up before you end** (every call, whatever its status): delete what you created that nothing will read
    again: temporary files and folders, caches and environments you made for this call, scratch outputs, smoke
    leftovers the report does not cite, copies of code or data on other servers, downloaded files only this call used,
    background processes no longer needed. Keep everything the audit and the report need (code/, results/ incl.
    smoke.md, per_unit.jsonl, outputs.jsonl, logs, jobs.jsonl) and anything a still-running job uses. Never delete what
    you did not create or what another experiment or session uses, or what `process/keep.jsonl` holds (a file a later
    step needs: the brief's "Keep" line adds it there). List in report.md "Cleanup" what you deleted (paths, size) and
    what you left on purpose (with why).

Your final message: one line (the status and the report path).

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
- Per-experiment cap: ≤ 12 GPU-h sim and ≤ 12 board-hours unless the user approves more. No total budget (G-3).
- Security: public repository — never commit Pi host / user / port / key material; Codex sees only packets.

## Directives for executors
- D-037 · 2026-12-19 · all · "3 은 필요한 순간 아니면 그만물어봐도됨 4는 그냥 냅둬" (read: do not ask about /data-store1 clean-up again until space is actually needed; leave the kit scripts in the old public commits as they are, no history rewrite. rejected: rewriting public git history (told to leave it))
- D-036 · 2026-12-19 · all · merged D-003, D-004, D-032, D-035 — Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC. Analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC. Board steps stay sequential (one Pi); never commit Pi access values; installing on the Pi is allowed; each experiment deletes its unneeded files on the Pi and servers. /data-store1 is at 90% of its 2000 GB quota: unimportant files may be deleted when space is needed; list by size first; files of other projects only after the user names them.
- D-034 · 2026-12-19 · all · merged D-028, D-029 — Fix seeds as much as possible and repeat experiments, but keep experiments fast. Keep speeding up board execution; touching the Pi is allowed; simulation first: develop and compare in simulation with board-measured delays. Use the board once at the end to confirm the final comparison, plus short timing measurements a simulation needs; running on the Pi mid-way is allowed if it makes execution faster. At most 2 concurrent model calls of this project on the login node (kit.sh RLOOP_MAX_CALLS_PROJECT=2). Leave the slides alone in this session and keep the experiments going (replaces the PI's wrap-up-only plan of 2026-12-18).
- D-033 · 2026-12-19 · all · merged D-027, D-031 — Project runs on gsai-login-2 / Slurm with docker actquant (a tar may be in /NAS/SJ). Reflect /login2-data/leesangjun/SJ/ai-research-loop-template/. Report progress and update the template every hour. GPUs: prefer GS09 while available, use Slurm as much as possible, limited to 4 Slurm GPUs (RTX3090, A5000 also allowed). The gs09 line is merged here; its session is closed. The CPU partition cpu-max10 may be used for file copies, analyses and tests, no GPU. gsai-login-2 commits may be pushed to the public GitHub repository (Pi user name / port already public); the Pi address and key are never committed. The D-013/D-014/D-015/D-020 limits apply on Slurm.

## This call
Executor: sonnet — read-only inventory and a small resampling calculation on stored records
Probe p1 of E-0059 (a new experiment: can more teacher data, or teacher labels on states our own head visits, raise overall LIBERO-Plus Spatial success?). Before any design: is there a clean fresh panel of 210 cells, what could be gained, how precisely could we see it, and does it fit the budget? Write results/probes/p1.md. Stored records and manifests only: no policy, no simulator rollouts, no GPU, no board.
- Plan step: 1219-0509-D1 S1
- Plan: process/plans/1219-0509-D1/plan.md
- Advances: D1 — design
- Contribution: none — an inventory for a transfer of known training methods
- Basis: none — the first probe of this experiment; asked for by the agreed plan
- Grounding: none — an inventory of our own records; what published work leaves open is in the plan (theory)
- Already measured: head in use t2_ours_para_t, board, 187 of 210 cells, 30 per family: Background 24, Camera 27, Language 29, Light 30, Objects 28, Robot 21, Sensor 28; 8 failures before the lift, 15 after (experiments/E-0029/audit_1.md; overlap with its training data is marked unverified there). The deployed text table covers only those 210 task variants (experiments/E-0049/results/probes/p1.md), so that panel reused variants with fresh initial states. pi0.5 in simulation 91.9% on the same cells (docs/PI_RESULTS.md, Q-Pi40). L10 precision: the old two-stage bootstrap counts noise within a task about twice (process/derivations/1219-L10-precision/review_1.md).
- Analysis: 23 failures of 210 bound any gain at 10.95 points. Teacher rate minus our rate is not a bound: it subtracts cells only we solve. For two arms that differ on a share d of cells with net gain g, the cell-level SD of the mean difference is about sqrt((d - g^2)/210): d = 0.12 (E-0029: 25 of 210 changed), g = 0.05 gives 2.4 points, a 95% half-width of 4.6 before task clustering. So a gain under about 5 points may be out of reach. Unknown: the clean panel, the spread between the ten base tasks, and run-to-run changes of the same head.
- Derivation: none — the standard error above
- Feeds: not math — decides whether the comparison is registered (S2) or D1 is planned again
- Stop if: the training identities of the head in use cannot be recovered at all. Report what is missing and still finish steps 2 to 4.
Start from: experiments/E-0029 (audit_1.md, results/per_unit.jsonl, results/jobs, report.md), experiments/E-0049 (results/probes/p1.md, manifest, code/make_panel.py), experiments/E-0019, E-0024, E-0027, E-0032 and E-0058 (units, seeds, training manifests), docs/PI_RESULTS.md (Q-Pi27, 32, 36, 39, 40), gs09 /SSD/dl_imp_vla (turbo_ft data sets dagger_r1, dagger_r2, dagger_bcall_Sp, dagger_sp_para, their collection scripts and job lists; LIBERO-Plus task lists).
Step 1, identities: for every LIBERO-Plus Spatial variant (task id, family, base task, difficulty level if given) and init state, mark: used in training the head in use (which data set, file and line), used in development or tuning, used in an evaluation (which experiment), never used. Say which marks are inferred. Check what the reset really does for each family: does the init index change the scene, and does a fixed variant keep its robot pose and camera. Instruction text: which variants the deployed text table covers, and what adding new instructions needs on the host (no Pi change).
Step 2, panel: the largest disjoint panel with 30 cells per family and even base tasks, in two versions: (a) variants never seen in training or evaluation, (b) seen variants with fresh init states. Counts per family and base task; what is left for training and development. Do not freeze or run it.
Step 3, outcomes already open: pair pi0.5, the head in use and BCall on the same cells where records exist (same task, init; say where the delay or the simulator differs): solved by both, only the teacher, only ours, neither; by family, base task and failure stage. Also the share of cells whose outcome changes when the same head runs twice (E-0049, E-0029, E-0058 repeats). Keep sealed units of E-0057 and any locked unread verdict closed.
Step 4, precision: simulate the planned paired comparison on the panel of step 2 with base-task and within-task variation and repeat noise estimated from step 3: gains of 0, 3, 5 and 8 points, spread evenly or concentrated in one family or two base tasks. Paired interval from resampling base tasks once (no second stage), and from resampling families once; 20,000 draws, seed 20261201 (fewer draws inside the repetitions is fine, say how many). Report how often the lower bound clears 0, the false-positive rate at 0, and the half-width, for one cell per unit and for two and three repeats with different policy seeds, and how the numbers move if fresh cells change outcome twice as often. Two candidate heads are compared with the head in use: give the chance with that correction as well.
Step 5, cost from logged rates: collecting teacher rollouts and teacher labels on student states over all seven families, two trainings, the simulation screen of three arms, and 420 board episodes: GPU-hours, board-hours, wall time, against 12 and 12.
Step 6: one hand check each of an identity mark, a paired cell and the interval code (a made-up case with a known answer).
Answer with the plan's branch: a disjoint auditable seven-family panel and a meaningful comparison fit the caps -> S2; otherwise which of coverage, provenance, precision or runtime fails -> replan. Say in one line what the smallest gain is that the design would see 8 times out of 10.
Budget: 0 GPU-h; heavy parts as CPU jobs on cpu-max10 (pi_e59p1), independent parts side by side, each script about a minute.
Change no file of another experiment or on gs09. Commit nothing. End every process you started; delete temporary files.
