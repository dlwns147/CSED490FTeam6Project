# Format repair

Your previous answer to a task is in `previous_answer.md`. It is missing a valid machine-readable block fenced as `~~~brief`. Re-emit ONLY that block, consistent with the conclusions of your previous answer (do not change them). Required format:

~~~brief
**What changed.** One sentence: how our understanding moved in this iteration (e.g. "the loss spike is now explained by two candidate mechanisms instead of one unknown cause"; "nothing new — we only re-ranked"). This line becomes the project timeline.
**Question.** What this stage tried to answer, in one or two sentences.
**Result.** The main proposal or finding, explained so it can be understood without the rest of this file.
**Why we think so.** The support and how strong it is (audited experiment / verified paper / reasoning only / speculation).
**What would prove it wrong.** The observation that would kill it.
**Disagreements.** Where the two models still differ, or "none".
**Next.** The proposed next step and its rough cost (GPU-hours or time).
~~~

## Run info
```yaml
iteration: 8
stage: S1
stage_name: diagnose
next_free_claim_id: C-0045
active_experiment: null
focus:
- C-0029
- C-0031
- C-0035
gpu_h_remaining: 500
human_language: en
research_md_exists: true
thread:
  id: T02
  title: Is the paraphrase command identifiable from text alone
  scope:
  - C-0029
  parent: main
  priority: normal
other_threads:
- id: main
  title: main
  scope: []
  stage: S1
  status: active
  priority: normal
- id: T01
  title: Robot-init is the weakest observed board family
  scope:
  - C-0027
  stage: S1
  status: active
  priority: normal
- id: T03
  title: Record mismatches inflate command-selection errors
  scope:
  - C-0036
  stage: S1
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
  queued: []
  running:
  - E-0020
  - E-0021
  - E-0022
  inbox: []
  mine_pending: []
  room: 8
repair_tag: brief
repair_for_phase: synthesize
```
