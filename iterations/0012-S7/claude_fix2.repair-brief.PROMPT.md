# Format repair

Your previous answer to a task is in `previous_answer.md`. It is missing a valid machine-readable block fenced as `~~~brief`. Re-emit ONLY that block, consistent with the conclusions of your previous answer (do not change them). Required format:

~~~brief
**What changed.** One sentence: what we now know that we did not before (facts only, e.g. "E-0002 (width-2 ablation) ran: task-B loss 0.21 vs 0.83 at width 1").
**What was run.** The experiment in plain words, including the comparison it makes.
**Result.** The key numbers next to what the prereg predicted (with units, seeds, and the baseline).
**Checks.** Sanity / known-answer test outcome; any deviation from the prereg.
**Caveats.** Anything that could make the numbers misleading (bugs found, too few seeds, budget cut short).
~~~

## Run info
```yaml
iteration: 12
stage: S7
stage_name: execute
next_free_claim_id: C-0045
active_experiment: E-0022
focus: []
gpu_h_remaining: 500
human_language: en
research_md_exists: true
thread:
  id: queue
  title: experiment queue (E-0022)
  scope: []
  parent: null
  priority: normal
other_threads:
- id: main
  title: main
  scope: []
  stage: S3
  status: active
  priority: normal
- id: T01
  title: Robot-init is the weakest observed board family
  scope:
  - C-0027
  stage: S3
  status: active
  priority: normal
- id: T02
  title: Is the paraphrase command identifiable from text alone
  scope:
  - C-0029
  stage: S1
  status: active
  priority: normal
- id: T03
  title: Record mismatches inflate command-selection errors
  scope:
  - C-0036
  stage: S2
  status: active
  priority: normal
- id: T04
  title: Teacher-inherited behaviour under init shift
  scope:
  - C-0043
  stage: S1
  status: active
  priority: normal
experiment_queue:
  queued:
  - E-0024
  - E-0025
  - E-0026
  - E-0027
  - E-0028
  running:
  - E-0020
  - E-0021
  - E-0022
  - E-0023
  inbox: []
  mine_pending: []
  room: 3
experiment_dir: experiments/E-0022
job_command: /SSD/dl_imp_vla/env/bin/python -m rloop --root /NAS/SJ/POSTECH/dl_imp/project
  job --exp E-0022 --
executor: 'local: runs directly on this machine (default GPUs counted: 1; override
  with `--gpus N` before `--`).'
audit_feedback: experiments/E-0022/audit_feedback.md
repair_tag: brief
repair_for_phase: exec
```
