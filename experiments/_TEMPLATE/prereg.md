# Preregistration — <E-id>: <short title>

> Created by the synthesis of S1 or S6 and locked with `prereg.lock` (sha256) once the synthesis check passes.
> If the hash changes after execution, the engine treats it as a blocking issue. To change a design, create a new experiment.

**In plain words** (2–3 sentences for someone outside the project: what we test, why it matters, and what each
outcome would tell us):

- Type: diagnostic | discriminative | poc
- Target claims: C-xxxx, C-yyyy
- Depends on: none            (or E-xxxx: wait for that queued experiment's result)
- Question (one sentence):

## Machine-readable predictions
The engine checks these against `results/metrics.json` and draws the prediction-vs-result chart. One row per
primary metric; `group` = the arm the prediction is about (as named in metrics.json), `direction` = below | above.
```predictions
- claim: C-xxxx
  metric: primary_metric_name
  group: treatment
  direction: below
  threshold: 0.5
  why: "one sentence: what crossing the threshold would mean"
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|

## Design
- Manipulated variable:
- Controlled variables:
- Strongest simple baseline:
- Model / data (smallest that can answer the question):
- Seeds: (>= 3)
- Known-answer / sanity test: (plant a synthetic effect and check that the pipeline detects it)

## Metrics
- Primary (diagnostic, hypothesis-specific):
- Secondary:

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|

## Budget
- Max GPU-hours:
- Max wall-clock:

## Pseudocode
```
```
