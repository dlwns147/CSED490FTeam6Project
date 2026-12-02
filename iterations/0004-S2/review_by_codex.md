**Prefer B.** In E-0010, the single-seed simulation with corrected observation history, the robot initially moved toward the named object in 82 of 100 episodes where the name conflicted with the usual target location. Only 32 of those 82 episodes ended in a first lift of that object. [OBS:experiment/results/gate2_trajectories.txt] B identifies the missing measurement: whether changing the name on the same approach state changes the next command. A contributes a worthwhile teacher comparison, but its proposed interpretation could redirect the project on evidence that cannot establish a teacher or capacity ceiling. [INFER]

## Candidate A

**Fatal flaws**

1. **The proposed teacher ceiling rests on the wrong source of supervision.** The training mixture includes demonstrations, π0.5 labels, and actions executed by a separate privileged expert, ExpertP. The project recorded 400 named first lifts in 400 expert episodes across the four name–layout combinations. That establishes expert fidelity on its own trajectories, while fidelity on restored student states remains open. A weak π0.5 result on the exact test cells would establish a useful baseline. It would place no upper bound on a student receiving ExpertP supervision. Comparing three differently trained architectures also cannot isolate parameter count. [OBS:experiment/prereg.md][OBS:context/selection_line_queue.md][OBS:prev/synthesis.md][INFER]
2. **The trajectories do not establish that instruction use decays monotonically or “never recovers.”** The decline from 82% to 15% is a sequence of heading shares for one checkpoint, with eligibility changing across windows. The reported zero recoveries in 188 initially slotward episodes concerns the identity of the *first lifted object*. A robot could redirect toward the named object and then miss the grasp. A’s proposed override also changes the visited states and couples horizontal steering to the original descent and gripper timing. Success or failure would characterize that particular controller, leaving the learned policy’s use of the name unresolved. [OBS:experiment/results/gate2_trajectories.txt][OBS:knowledge/claims.jsonl][OBS:prev/synthesis.md][INFER]

**Evidence problems**

- The statement that every grounding recipe passed the reset-plan gate contradicts the recorded results. The original mixed-data fit scored 0.34 and 0.10 in the two layouts, and the phase-partitioned fit scored 0.37 and 0.46. Both missed the required 0.60 in each layout. The corrected-history mixed fit passed, and its closed-loop outcome remains a single-seed observation without a passing audit in the packet. [OBS:context/selection_line_queue.md][OBS:experiment/results/gate1_p_reach.txt][OBS:prev/synthesis.md]
- On perturbed robot starting poses, the deployed BCall policy succeeded on 20 of 30 board variants and TurboVLA on 18 of the same 30, with one run per variant. Their average deployment delays were 1.4 and 25 control steps respectively across the full panel. Similar totals cannot exclude different failure modes, a capacity effect, or a distillation effect. The hardware feature replay tested initial commands on fixed frames and cannot explain full-episode failures on this family. [OBS:context/latest_results.md][INFER]
- A’s claim of session-verified literature lacks a fetch record in the supplied material. Its references identified as *Encoded but Not in Control*, FLOWER, COLOSSEUM, and Habilis-β are absent from the supplied reference ledger. For the π0.5 position-perturbation paper, the literature matrix explicitly marks the provenance of the quoted performance figures as unresolved despite title and identifier verification. These are verification gaps. The packet supplies no affirmative evidence that the papers were invented. [OBS:candidates/A.md][OBS:knowledge/literature/refs.jsonl][OBS:knowledge/literature/matrix.csv]

**Fixable weaknesses.** The canonical command rescued all six raw-text failures on one 30-variant board run. That isolates the effect of changing the wording on those episodes, while leaving open whether the original text uniquely specified the command or whether the frozen text encoder lost the distinction. For the moving-belt question, comparing 1 cm of target motion with 5.7 cm of error at first close cannot rule out a displacement effect at *release*. The recorded simulation used fixed zero- and two-step delays, so A’s proposed within-run correlation first requires evidence of variation in actual queue length. [OBS:context/latest_results.md][OBS:context/selection_line_queue.md][INFER]

**Unique value.** Retain the proposal to score π0.5 on exactly the same crossed Object scenes, reporting named first lift and placement separately. The existing teacher-reference plan covers a Spatial panel, so it does not supply that comparison. Also retain A’s inexpensive check of whether robot-start failures cluster on base tasks that fail under other perturbations. That check could distinguish a hard set of tasks from sensitivity to the robot’s starting pose. [OBS:context/selection_line_queue.md][INFER]

**Clarity.** A uses “switch” for two different outcomes. The reset score asks whether both names direct an eight-action plan toward their respective objects. The closed-loop score asks whether both names produce the respective first lifts in paired episodes. Defining both up front would prevent readers from interpreting their difference as a measured rate of decay. The claimed 8–16-step decay length should be removed because A gives no estimator for it. [OBS:experiment/prereg.md][OBS:candidates/A.md][INFER]

## Candidate B

**Fatal flaws.** None identified. Each question admits an informative outcome even if the suspected problem proves small, and B preserves the registered decision against advancing the corrected-history checkpoint to board rollouts. [OBS:candidates/B.md][OBS:experiment/results/gate2_p_mix.txt][INFER]

**Evidence problems.** B accurately reports both the first-lift counts and the loss of nominal competence: each trained head succeeded on 37 of 50 standard-placement episodes, compared with 50 of 50 for frozen BCall. Its main overstatement is that one replay can distinguish loss of instruction control from a failed grasp. A prompt swap measures sensitivity at the sampled decision. Steering can still fail later, and queue timing or grasp geometry can still prevent a lift after a correct command. B also leaves the requested external closest-work search incomplete, although it states that limitation plainly. [OBS:experiment/results/gate2_p_mix.txt][OBS:candidates/B.md][INFER]

**Fixable weaknesses**

- The first eligible replan after eight actions is a well-defined starting point and was already proposed in the project record. To answer *when* instruction use weakens, compare reset and later eligible decisions within the same episodes, report how many episodes remain observable, and inspect the last eligible decision before closure. First reproduce the recorded command with the original views, history, queued actions, and policy noise. The sub-one-GPU-hour estimate depends on those inputs being recoverable. [OBS:context/selection_line_queue.md][OBS:prev/synthesis.md][OBS:candidates/B.md][INFER]
- For the paraphrase test, two readers may agree on a plausible alternative or improve simply from seeing an item twice. Score agreement with each other and compatibility with the benchmark label separately. Independent or counterbalanced text-only and image-assisted judgments would make any benefit from seeing the scene easier to interpret. [INFER]
- For the repeated board comparison, fresh random seeds measure sensitivity to sampling as well as run-to-run platform variation. Repeating an identical seed on each system answers the separate question of whether the same requested run reproduces. The proposed 12-variant pilot can screen for persistent disagreement, but estimates by direction of disagreement will be imprecise. [OBS:candidates/B.md][INFER]

**Unique value.** B identifies two evaluation gaps absent from A. A reader allowed to mark multiple commands as acceptable can reveal when exact-label scoring penalizes a valid interpretation. Repeated paired runs can reveal whether simulation reliably identifies *which* variants fail on the board. In the original single-run comparison, 13 of 210 variants succeeded only on the board and 15 only in simulation, despite a mean difference of just −1.0 percentage point. [OBS:context/selection_line_queue.md][INFER]

**Clarity.** Define the “first executable movement” as the first action the new policy decision can change after queued actions finish. Replace “all four focus claims” with the specific decisions this measurement informs most directly: whether the trained head can supply a useful steering direction and whether collecting expert corrections on student-visited states is warranted. [OBS:knowledge/claims.jsonl][INFER]

## Head-to-head judgment

B offers the more informative first check because changing only the prompt on a reproducible state directly tests whether the name affects the command there. A’s matched teacher baseline and robot-start failure analysis should survive as independent questions. Neither comparison justifies a direction change on its own. [INFER]

```verdict
preferred: B
fatal:
  A:
    - "Teacher performance cannot bound a student receiving independent privileged-expert supervision."
    - "Changing window eligibility and terminal lift counts cannot establish irreversible within-episode loss of instruction use."
  B: []
fabrication_suspected:
  A: []
  B: []
```