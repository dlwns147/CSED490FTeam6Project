# Preregistration — Repeat Robot-init and Language on the Pi

**In plain words.** Robot-init finished two placements behind Language in the original board evaluation, with one episode per cell. Repeat both families on the same deployed policy to see whether that ordering holds and to measure how often individual cell outcomes reverse. [OBS:context/latest_results.md] [INFER]

- Type: discriminative
- Target claims: C-0042 (single-run family-ranking variance), C-0027 (observed Robot-init weakness).
- Depends on: none
- Question: Does Robot-init reproducibly finish below Language on the original Raspberry Pi panels?

## Machine-readable predictions

```predictions
- claim: C-0042
  metric: minimum_language_minus_robot_init_placements
  group: fresh_board_repeats
  direction: below
  threshold: 0
  why: "A negative gap is a strict reversal of the original ordering."
- claim: C-0042
  metric: maximum_language_minus_robot_init_placements
  group: fresh_board_repeats
  direction: above
  threshold: 0
  why: "A positive gap alongside a negative gap shows both strict orderings among fresh repeats."
```

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0042, ranking instability | Fresh complete runs produce both strict orderings, and within-cell outcome changes are large enough to account for the original two-placement gap. | Robot-init finishes lower on every fresh seed and the task-aware interval for the mean gap excludes zero. |

## Design

- Manipulated variable: Evaluation seed within each original board cell.
- Controlled variables: Frozen deployed BCall, original raw instructions, the same 30 cells per family, realized cell starts, and deployment configuration. Randomize and interleave family order within each seed. Record measured inference delay and run one board job at a time. Reuse compatible repeat records from the board versus simulation repeatability study when provenance matches the locked design.
- Strongest simple baseline: Language on the same Pi and deployed policy. The original board counts were 22 of 30 Language placements and 20 of 30 Robot-init placements, with one episode per cell. [OBS:context/latest_results.md]
- Model / data: Thirty original cells per family and three new seeds, for 180 board episodes.
- Seeds: Three independent evaluation seeds fixed before execution, each applied to both panels.
- Known-answer / sanity test: Duplicate a score file and verify zero reversals. Flip one planted result in a 30-cell file and verify one reversal and a one-placement change.

## Metrics

- Primary: Language placements minus Robot-init placements for each complete seed and the minimum and maximum of those differences.
- Secondary: Within-cell reversal rates by family for all pairs of fresh seeds, placement counts, and a 95% interval for the mean fixed-panel gap. Preserve both families’ seed blocks and keep repetitions of each cell and shared base tasks together in the uncertainty analysis. Report measured delay and any deviations in realized starts.

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change after audit | Next stage |
|---|---|---|---|
| Both strict orderings occur and within-cell outcome changes account for at least the original two-placement gap | The observed ordering is unstable on these two board panels. | Support C-0042 for the Robot-init–Language comparison and preserve the original C-0027 observation. | S8 |
| Robot-init scores lower on all three fresh seeds and the interval excludes zero | The two-family gap is reproducible under the tested board configuration. | Weaken C-0042 for this comparator and add an audited board observation. The remaining five family rankings are open. | S8 |
| Ties alone, wide uncertainty, incomplete seed blocks, or family-specific timing drift | The test leaves the ranking unresolved. | Preserve the claim statuses. | S8 |

## Budget

- Max GPU-hours: 0.
- Max wall-clock: 12 board-hours. Time the first balanced block and stop at the cap if the full panel cannot finish. [SPEC]

## Pseudocode

```
verify original cell manifests and freeze fresh seeds
validate the reversal scorer
for each seed:
    interleave the two board families in randomized order
    verify each realized start and record placement and measured delay
compute complete-block gaps and within-cell reversals
apply the decision rules to audited metrics
```
