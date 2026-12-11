# Executor: implement and run E-0028

You implement and run one preregistered experiment, then stop. The PI reads only `experiments/E-0028/report.md`, so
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
0. **First**, if `experiments/E-0028/report.md` does not exist, copy `templates/report.md` there (`status: running`);
   if it exists (a later call), continue it. Update it at every milestone. A turn or budget limit can end you at any point; the report on disk is all the PI gets.
1. **Never edit `prereg.md` or `prereg.lock`** (the lock is the prereg's sha256). If the prereg cannot run as written,
   write `status: infeasible` with what fails and the smallest change that would fix it, and stop.
2. Write only inside `experiments/E-0028/` (code/, results/, jobs.jsonl, report.md) unless the prereg names project
   code to change; list every changed file outside it. Never edit the kit (PROCESS.md, prompts/, scripts/, hooks/).
3. A launched job runs from files nobody edits while it runs: a repair goes into new files (a new script or a
   copied code dir) used only by jobs launched after it; never edit a script, config or queue a running job reads
   (12-09: in-run edits killed three chains). Before starting on a GPU, check with `watch.py --lanes` that it is ours
   and idle.
3a. Read only the prereg, the files it names and the code you change. Write each step as a script in `code/` and run
   it once. Send long output to files under `results/` and read only the parts you need.
4. **Before launching any job**, append its line to `experiments/E-0028/jobs.jsonl` (see templates/jobs.example.jsonl):
   run_id (`E-0028-<what>`, also used as the SLURM job name or the remote run folder), where, gpus (a number),
   gpu_ids, gpu_type, log, cmd, code_rev, status "running". Then launch, then append a second
   line `{"run_id": ..., "event": "submitted", "job_id": ...}` (`job_id` only for a Slurm job; a process on a server or
   here goes in `"pid"`; every launch line carries `"host"`: `hostname -s` of the machine the pid lives on (an ssh run: that server), or
   for a Slurm job of the machine you submit from) — never edit a line: the job may be
   writing its end line at the same moment.
5. **Use only the GPUs the PI assigned** in the prereg's `Where` line or your brief (`CUDA_VISIBLE_DEVICES`), or let
   SLURM allocate. Never take another GPU because it looks idle.
6. **Every job records its own end.** Its log starts and ends with stamps, it appends its result line to the
   experiment's jobs.jsonl when it ends, and it exits with the workload's own code:
   `bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES"; <cmd>; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"<run_id>\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> <abs path>/experiments/E-0028/jobs.jsonl; exit $rc' > <log> 2>&1`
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
   `results/smoke/metrics.json`. Then check it with `python scripts/score.py experiments/E-0028 --results results/smoke`:
   every win / kill row must show a value and no `problems`. Record the output and the code hash (`find code -type f
   | sort | xargs sha256sum | sha256sum`, run inside `experiments/E-0028`) in `results/smoke/smoke.md` (the auditor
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
   run in the foreground right after the smoke: then run finalize.sh and `python scripts/score.py experiments/E-0028
   --out experiments/E-0028/verdict.json` and set `status: done` (the audit checks it). A brief that says "launch after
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
- Out of scope (never propose): easy, heuristic, incremental or superficial ideas (PROCESS.md proposal rule);
  Pi ↔ server hybrid execution (closed by the PI); quantisation studies for their own sake; anything that needs
  installs on the Pi.

## 2b. Weak for this project
<!-- pending the user (Q-004); from our own records so far: -->
- An off-board canonicalizer / rewriter in front of the policy (E-0018: none reached 0.95; also breaks "fully on the Pi").
- An auxiliary loss added without a mechanism it targets (E-0014: aux target loss inert).

## 4. Resources
- Compute: gs09 (8× RTX 3090, ssh, actquant container; dedicated) and Slurm partitions RTX3090 + RTXA5000 (shared, at
  most 4 GPUs of ours at once), per process/sites.md (D-011, D-013, D-014); one Raspberry Pi 5 + Hailo-8L, one board job at a time.
- Per-experiment cap: ≤ 12 GPU-h sim and ≤ 12 board-hours unless the user approves more. No total budget (G-3).
- Security: public repository — never commit Pi host / user / port / key material; Codex sees only packets.

## Directives for executors
- D-003 · 2026-12-01 · all · "analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC."
- D-004 · 2026-12-01 · all · "Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC."
- D-006 · 2026-12-02 · all · "Board steps must stay sequential (one Pi); never install anything on the Pi; never commit Pi access values."
- D-011 · 2026-12-12 · all · "gs11 actquant docker 에서 진행하던 pi project 를 여기서 진행할거임, GPU는 gs09 와 slurm RTX3090 (최대8개) 를 사용하고, docker 는 actquant를 사용 (/NAS/SJ 에 tar 가 있을 수 있음) , @/login2-data/leesangjun/SJ/ai-research-loop-template/ 도 반영할거고 1시간마다 진행상황 및 템플릿 업데이트 하도록, 진행할 준비를 해봐"
- D-012 · 2026-12-12 · all · "cron 으로 해도되고 claude 로 직접해도 1시간 점검해도 됨, 굳이 docker 에 다 포함해야 하나? 큰 데이터는 여기서 물려서 하면 되지 않나?"
- D-013 · 2026-12-12 · all · "진행해도 됨 slurm GPU는 4개로 제한하고 진행"
- D-014 · 2026-12-12 · all · "slurm gpu 에 3090 및 A5000 도 사용해도 됨"
- D-015 · 2026-12-12 · all · "GS09 GPU 를 우선적으로 사용하고 slurm gpu 도 최대한 사용"
## GPUs: gs09 GPUs 6, 7 (check each is free with nvidia-smi before use)
## This call
Executor: sonnet — new open-loop forward-pass code checked by a known-answer smoke.
Read: experiments/E-0028/prereg.md and experiments/E-0028/poc.md. The pi0.5 teacher is served with lerobot pi05 (code in /SSD/dl_imp_vla/baselines/pi05_site, server script baselines/serve_pi05.pre_vel.py); its weights are being staged to gs09 at /SSD/huggingface/lerobot/pi05_libero_finetuned (host path /SSD/sj_dl_imp/huggingface/lerobot/...). Until they exist there (the PI is copying them now; check, do not copy them yourself), write the code and test the BCall student side. Note: the gs11 serve log printed 'Missing key ... language_model.embed_tokens.weight' at load; verify the teacher's first chunk on one nominal cell reproduces a plausible LIBERO action before trusting it.
Task: write the code for the registered first-chunk comparison (30 Robot-init cells x 2 poses x 3 seeds x 2 models), a smoke on 2 cells, results/smoke/manifest.md, code/launch.sh; stop with status ready (or smoke_pending if the weights are not there yet). Cap 1 GPU-h.
The project moved sites on 2026-12-12 (gs11 -> gs09 + Slurm). Paths under /SSD/dl_imp_vla are unchanged inside the dlimp container. Earlier partial results in this experiment's results/ were produced on gs11 and stay valid as data; check that any run you resume uses the same checkpoints (md5 where the prereg or code records one). Before launching, append jobs.jsonl lines as the executor prompt says. Do not touch the Pi (another experiment, E-0029, holds the board).
