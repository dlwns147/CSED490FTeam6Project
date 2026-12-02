I reviewed all five threads against the queue state, experiment records, and claim ledger. [OBS:STATE.yaml] [OBS:threads.yaml] [OBS:knowledge/claims.jsonl]
I recommend high priority for paired starting-pose tests and a blinded text-only reader panel because they can guide the board repeats, teacher comparisons, and language follow-up. [INFER]
E-0023 (historical selector-score reconstruction) remains under a blocking audit escalation, and the reported absence of independent records of the original choices leaves historical scoring errors unresolved. [OBS:STATE.yaml] [OBS:threads.yaml]
E-0022 (student steering on learner and expert approaches) remains listed as running, but its supplied scorer uses the first action where the locked plan specifies the net pre-grasp action sequence. [OBS:STATE.yaml] [OBS:experiment/code/score_e22.py] [OBS:experiment/prereg.md]

```queue
threads:
  - id: main
    priority: normal
    action: keep
    reason: "Continue the object-name steering and matched policy comparisons, and bring the student-versus-expert steering scorer into line with its preregistered action window and incoming-motion matching before using its results to justify new training. [INFER]"
  - id: T01
    priority: high
    action: keep
    reason: "Use the available trajectory records and compare nominal and perturbed starts in identical scenes to distinguish starting-pose sensitivity from scene difficulty, then use sequential Raspberry Pi repeats to check whether the observed weakness recurs. [INFER]"
  - id: T02
    priority: high
    action: keep
    reason: "Preregister a blinded text-only human reader panel without graphics processor or board time, and require its ambiguity labels before the queued image-assisted reader panel runs, since the cited starting-pose experiment cannot supply those labels. [OBS:HISTORY.md] [INFER]"
  - id: T03
    priority: low
    action: pause
    reason: "Wait for the principal investigator to resolve the blocking audit and for an independent record of the selectors' original choices or a prospectively logged replication that can test the proposed scoring error. [OBS:STATE.yaml] [OBS:threads.yaml] [INFER]"
  - id: T04
    priority: low
    action: keep
    reason: "Check existing distillation records and validate the teacher diagnostics on cases with known outcomes before spending rollout compute, using paired nominal and perturbed starts to test teacher sensitivity and comparable commands from identical states to test for a shared opening error. [OBS:HISTORY.md] [INFER]"
```