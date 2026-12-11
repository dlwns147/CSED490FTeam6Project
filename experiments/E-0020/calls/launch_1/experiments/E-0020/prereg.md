# Preregistration — Does the object name steer the first moving command?

**In plain words.** Restore a decision the student reached after it started moving. Ask for each object in turn, then check whether the first new action points toward the requested object. Repeating the test just before closure can distinguish an early response from one that persists near grasp. [INFER]

- Type: diagnostic
- Target claims: C-0025 (name control after motion starts), C-0011 (apparent named starts), C-0012 (grasp failure despite correct selection).
- Depends on: none
- Question: At the first eligible moving replan, how often do the two prompts direct the first executable action toward their respective objects?

## Machine-readable predictions

```predictions
- claim: C-0025
  metric: first_action_switch_fraction
  group: decorrelated_layout0
  direction: above
  threshold: 0.5
  why: "A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-zero states."
- claim: C-0025
  metric: first_action_switch_fraction
  group: decorrelated_layout1
  direction: above
  threshold: 0.5
  why: "A rate above one half would mean that both names direct the first moving action correctly on a majority of eligible layout-one states."
```

## Hypotheses under test & predictions

| Hypothesis | If true | Observation against it |
|---|---|---|
| The name commonly steers the first moving command. | Both prompts produce their respective directed actions on most eligible states. | A qualified assay places the switch rate below one half. |
| Steering weakens after reset. | The first-action switch rate declines within the same episodes. | Moving decisions switch as frequently as matched reset decisions, with a precise paired estimate. |
| One action is insufficient to reveal choice. | Even ExpertP produces tiny or common first actions, potentially followed by distinct net chunks. | ExpertP reliably redirects the first action on the same moving states. |

## Design

Use the frozen decorrelated E-0010 student, trained with seed 0. The source panel contains ten Object tasks, resets 60–64, two crossed layouts and rollout seed 9500, totaling 100 episodes. The runner uses eight-action chunks and two steps of asynchronous delay. This historical replay estimates behavior for one trained checkpoint and one rollout seed. Three independent training fits are unavailable. [OBS:experiment/prereg.md] [OBS:experiment/results/g363.jobs]

Inspect one record per layout. Require both views, episode-correct observation history, robot and object poses, sampled flow noise, clipped commands, queue contents and execution indices. If missing, capture short prefixes prospectively on the same pinned keys and identify them as newly collected data. Do not attach a historical lift outcome to a new prefix without verifying trajectory identity. [INFER]

Before inspecting either prompt response or lift outcome, select the first post-reset replan with measured gripper displacement of at least 2 mm from reset, a newly executable action before first closure, and object bearings at least 15° apart at execution. Use the pose after the common queued prefix. Reproduce the factual queue index exactly and each clipped factual action component within an absolute tolerance of 0.00001 in normalized action units. Recover or report failed records explicitly. Change only the name. [INFER]

A hit requires at least 2 mm of commanded planar displacement after controller scaling, positive projection toward the named object, and a smaller angle to that object than to its alternative. Both prompts must hit for a switch. Count sub-floor actions as non-switches and retain continuous projections, angular margins and the frequency below the floor. The one-action floor is prospective. The historical floor applied to an eight-action sum. [OBS:context/selection_line_queue.md] [INFER]

**Controls.** A synthetic slotward queued prefix followed by opposed directed commands must score a switch. Duplicating one command under both prompts must score zero. Query ExpertP on exactly restored learner states. For each layout and horizon, require at least eight contributing tasks, expert single-prompt hit rate at least 0.75 and paired switch rate at least 0.60. Apply these proposed gates before reading student results. Use frozen BCall and the slot-consistent trained head as secondary behavioral references on common inputs, subject to checkpoint verification. [INFER]

## Metrics

Report first-action switch counts, task-weighted fractions and 95% intervals by layout. Resample whole tasks 20,000 times with bootstrap seed 20261201, preserving all within-task pairings. Score reset and first replan with identical one-action and eight-action metrics. For the chunk outcome, use only newly executable actions and report truncation at closure. Report eligibility, exclusions and distinct tasks at every index. [INFER]

Pair reset, first and last eligible pre-close decisions within episodes. Report how often first and last are the same decision. For an index trend, use the episodes eligible at every compared index and show how many are lost. Join verified factual first-lift identities and inspect continuous reset margins among apparent named starts. Exploratory associations with slot distance, incident motion, expert-bank distance and time require reporting predictor overlap and collinearity. [INFER]

## Decision rule

| Outcome | Interpretation and ledger action | Next stage |
|---|---|---|
| The qualified first-action interval lies above 0.50. | Record majority steering for that layout and decision under C-0025. A verified switch preceding failure motivates inspection nearer closure. | Analyze after audit in S8, then formulate a phase-specific hypothesis in S3. |
| The interval lies below 0.50. | Record infrequent switching. Call it a decline from reset only if the paired moving-minus-reset interval lies below zero. History, geometry and coverage remain live explanations. | S8, then S3. |
| The interval spans 0.50, or layouts differ. | Record estimates and verified individual switches with their scope. The prevalence verdict is unresolved wherever the interval crosses the boundary. | S8 after audit. |
| Restoration, factual replay or expert qualification fails. | Leave the affected horizon open. Report a qualified eight-action result separately if available. | Return the failed measurement to S1. |

## Budget

- Max GPU-hours: 3, including prospective capture. Expected cost with complete inputs is about 1 GPU-hour.
- Max wall-clock: 6 hours. Board time is zero. [SPEC]

## Pseudocode

```
select eligible decisions from factual geometry and queue timing
restore state and reproduce factual chunk and executable index
run planted queue controls and qualify expert at each horizon
query frozen student with each name using identical sampled noise
score paired reset, first moving and last pre-close actions
aggregate by task and layout, retaining exclusions and joint outcomes
```
