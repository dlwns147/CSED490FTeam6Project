I would reject the synthesis and return to S1 (diagnostic design). Its strongest feature is the comparison between fresh text-only and image-assisted readers on the same items. The supplied synthesis begins midway through the selector analysis, however, and the experiment it names as the source of reader judgments is already assigned to a robot starting-pose study. I am confident the proposed image experiment cannot run from the registered dependency. [OBS:synthesis.md] [OBS:STATE.yaml] [INFER]

```verdict
approved: false
issues:
  - "Restore the missing beginning of the synthesis, including the complete text-panel preregistration and the opening and budget of the selector-rescoring preregistration. The supplied text starts inside the inverse-choice analysis. Its first standalone tilde fence has no matching opener for that card and disrupts the following preregistration fence. Verify that each intended card can be extracted independently. [OBS:synthesis.md]"
  - "Correct the dependencies before queue admission. E-0024 is the queued robot starting-pose comparison, and E-0025 is the queued repeatability study of the starting-pose family ranking. Neither supplies paraphrase labels or selector scores. Register the text panel first, then reference its assigned identifier. Specify how the selector analysis obtains verified records from E-0023, the separate record-mismatch experiment, or which analyses can proceed while verification is pending. [OBS:STATE.yaml] [OBS:synthesis.md]"
  - "Restore the measurement of C-0029, the question of whether humans can uniquely recover the intended command. Specify reader availability, assignment, workload and controls. Each reader should lock all compatible choices before giving a forced guess. If model readers are used, label their results as model-specific and leave human recoverability open. Any human validation intended to bridge that gap should cover confident model agreement as well as disagreement. The reviews explicitly disagreed about the validity of this proxy. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_B.md]"
  - "Supply reader instructions and scoring rules that work across both image conditions. The current image reader is asked which options it removed from an earlier list that it never supplied. Retain the fresh text-only arm. Specify a common competing command at screening, require visible evidence eliminating every plausible alternative for unique resolution, and restore independent, key-blind review of the rationales for both resolution and persistent ambiguity. To test whether adding an image preserves a clear textual answer, administer that control in both conditions. [OBS:synthesis.md] [OBS:candidates/A.md] [OBS:candidates/B.md]"
  - "Use a predictions fence containing a YAML list with a claim, metric, group, above or below direction, and numeric threshold for each primary prediction. The current yaml fences, wrapper mapping, interpret and symbolic directions, null threshold and control-only rows do not match the template. Keep descriptive triage and control checks separate. Resolve strict versus inclusive thresholds explicitly, since four successes in five planted controls meet the stated 80% pass rule but fail a strict above-80% rule. [OBS:synthesis.md] [OBS:experiment_template/prereg.md]"
  - "Correct the selector reproduction check. The reported 79% accuracy belongs to 360 off-board items in E-0018, the original command-selection experiment. Accuracy on the later 120-item test split is unknown. Reproduce the original item scores and aggregate on their original denominator, then measure the original and alternative scorers on identical test items. Lock the primary scorer, its training and task exclusions, and its decision rule. A confidence interval entirely between zero and five percentage points would currently satisfy both the positive-gain and upper-bound rules. [OBS:context/latest_results.md] [OBS:synthesis.md]"
  - "Limit interpretation of C-0032, the frozen-embedding scoring hypothesis, to what the comparison measures. A gain on all test items measures benchmark accuracy. Attribute recovery on human-resolvable errors only after matching the reader judgments to those items. Keep saved noun-phrase substitutions and inverse choices as case selection for controlled edits and role reversals. For the inverse-choice statistic, replace the unconditional one-in-ten chance reference with a justified reference conditional on an eligible error; a uniform wrong guess among nine incorrect candidates picks a single eligible inverse with probability one in nine. [OBS:knowledge/claims.jsonl] [OBS:synthesis.md] [INFER]"
  - "Repair the brief and opening summary for an outside reader. Explain C-0033 (object-description sensitivity), C-0034 (target–landmark role confusion), the reader outcome codes, the image-minus-text recovery difference, and GPU-hours at first use. Replace the claim of a unanimous vote with the actual design disagreement. State that human recovery and the image effect are unknown, and identify the initial text panel as the cheapest check. A failed planted control invalidates the instrument, while a low aggregate rate alone cannot defeat a hypothesis about some items. Explain that conclusions from the selected off-board items do not establish why either policy failed on the separate board panel. [OBS:synthesis.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/claims.jsonl]"
```

The paraphrase thread has passed calibration and has neither a pending experiment of its own nor results in its inbox. Repairing the text-panel design costs no graphics-processing-unit time and supplies the missing input for both follow-ups. [OBS:PROMPT.md] [OBS:STATE.yaml] [INFER]

```vote
next: S1
focus: [C-0029, C-0031, C-0035]
reason: "Register a runnable blinded text panel to measure whether readers can uniquely identify the intended robot command, then use its judgments to test which alternatives a matching image eliminates and which remain valid."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The supplied synthesis lacks a complete text-panel preregistration, and the image experiment depends on an unrelated starting-pose study."
  - "The proposed model-reader measurements leave human recoverability unresolved, and the prediction blocks do not meet the queue schema."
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