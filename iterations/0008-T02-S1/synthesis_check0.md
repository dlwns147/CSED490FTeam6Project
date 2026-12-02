**Reject the synthesis and keep the thread in S1 (diagnostic design).** The fresh text-only comparison is worth preserving because it measures how often a second group of readers resolves an item without seeing an image. The text-panel preregistration still draws conclusions about human readers from model judgments, and all three preregistrations fail the queue’s prediction schema. These problems are visible before any experiment runs. [OBS:synthesis.md] [OBS:experiment_template/prereg.md] [INFER]

```verdict
approved: false
issues:
  - "The text-panel card says low unanimous recovery means text-only methods cannot recover the items. High agreement can also reflect a shared guess. For C-0029 (whether humans can uniquely recover the intended command), obtain blinded human judgments across model-unanimous keyed, model-unanimous non-key, multiple-choice and split cases, or report only model performance and leave human recovery open. Checking only disputed cases misses confident shared errors."
  - "Restore an unresolved category to the text panel, diagram and brief. An item can receive three different singleton answers without two readers identifying the same plausible alternative. Define eligibility consistently, require the benchmark key and a specific shared alternative for the image comparison, and explain the change from candidate A’s two-of-three screening rule to unanimity. Readers who select the same two commands can agree perfectly, so low agreement is an invalid prediction for omitted detail."
  - "All three predictions blocks are parseable YAML mappings, but the engine requires a list of rows with claim, metric, group, direction, numeric threshold and why. Align the machine thresholds with the written decisions, including the text card’s 70% versus 80% high threshold, and specify what happens in the intermediate or imprecise range."
  - "The image card names the proposed text panel as dependency P1, which is a local label without an existing experiment ID. Register the upstream panel first and use its assigned ID before admitting the image card. Give each card an explicit dependency, experiment type, maximum wall-clock time and reproducible execution procedure. The rescoring computation can run independently if interpretation waits for the reader labels."
  - "Lock the number, identities, versions, prompts and randomization settings of the model readers. Unanimity changes with the number of readers, and access to enough distinct readers has not been demonstrated. Give the controls exact pass criteria, restore a disjoint known-answer empty-set control, and verify that forcing a guess preserves the locked compatible set. Use disjoint controls or qualify the promise that the board panel stays untouched."
  - "For rescoring, verify that the original embeddings and predictions exist or can be reproduced within the cap. Match the item IDs, reproduce the original ranking, and incorporate verified corrections from the record-mismatch investigation before attributing errors. Compare each alternative with its own encoder’s original score on the same 120 test items. Specify how each test task is excluded from fitting the logistic scorer on the 240 training items."
  - "The rescoring card still says error patterns separate three mechanisms. A paired gain on qualified errors can support C-0032 (a tested scoring rule recovers an encoded distinction). Only a sufficiently precise nonpositive gain bounds that rule. Recurring phrases and inverse choices select cases for matched wording edits and verified role reversals. They cannot diagnose either mechanism on their own."
  - "The image card budgets for at most 120 eligible items while promising to test every eligible item among 360. Specify a sampling rule within the cap, balanced assignment of fresh readers across conditions, and what happens if matched renders are unavailable. Report eligible, sampled and evaluated counts against both the screened subset and the full panel."
  - "For C-0031 (a visible scene fact resolves a reference), restore the paired uncertainty criterion and require evidence eliminating every surviving alternative. For C-0035 (an omitted detail leaves several commands valid), score independently verified referents even when all readers agree on the same two choices. A small average image effect cannot establish omission. Run the clear-text invariance control in the image arm as well as the fresh text arm."
  - "Correct the cross-thread conclusion and the PI brief. The 360 off-board items cannot establish why either policy failed on the separate 30 board cells, justify excluding benchmark items, or establish that a deployed policy must use images. The reported 79% off-board accuracy belongs to bge-base, while the one success in eight incorrect board retrievals belongs to MiniLM. Describe the main thread’s planned work as policy-side paraphrase training."
  - "Correct the review attribution and budget. Both reviews identified the missing fresh-text control, but only one classified it as fatal. The other called it fixable. The supplied budget record lists USD 82.1765 used, not USD 75.797."
  - "Make the summary and brief stand alone. At first use, explain C-0032 through C-0034 as scoring, object-wording and relational-role hypotheses, define the key as the benchmark’s intended command, and spell out graphics processing unit. Replace the brief’s promised partition and instruction to shift entirely to selector work with the outcomes the proposed readers can actually measure."
```

Calibration has passed, and the supplied run information shows neither pending experiments nor results for this thread. S8 (results analysis) therefore has no eligible work. Repairing the reader protocol and prediction records in S1 requires no graphics-processing-unit or board time. [OBS:STATE.yaml] [OBS:PROMPT.md] [INFER]

```vote
next: S1
focus: [C-0029, C-0031, C-0035]
reason: "Revise the reader study so it can distinguish a uniquely justified command, an alternative ruled out by the scene, and two interpretations that survive a clear view. The current model judgments leave human recoverability unresolved."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The text-panel decision rule attributes model-reader outcomes to human recoverability."
  - "The prediction records and image-study dependency prevent queue admission as written."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```