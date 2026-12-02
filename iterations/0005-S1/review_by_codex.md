**Prefer B for the next diagnostic.** In E-0010 (the single-seed simulation with corrected observation history), the robot initially moved toward the named object in 82 of 100 trials where the name conflicted with the usual slot. Only 32 of those 82 trials produced a named first lift. [OBS:experiment/results/gate2_trajectories.txt] B’s replay can establish whether changing the name redirects the first command that reaches the moving robot. Confidence in that design is high, conditional on reproducing the recorded action and showing that one action can reveal target choice. [INFER]

## Candidate A

**Fatal flaws**

- **The replay can identify a prompt effect, but the regression cannot identify its cause.** A would promote “exactly one” mechanism based on the largest coefficient for incoming motion, slot distance, or distance from expert examples. All three can change together during the same reach. Resampling tasks estimates uncertainty without supplying the missing comparison, such as opposing incoming motions at matched geometry. Likewise, a name-directed command at the first replan leaves room for a later wrong turn before grasping. Neither outcome warrants A’s proposed mechanism updates. [INFER]
- **The coverage test measures the wrong policy.** C-0014 (weak student steering on states poorly represented in expert training trajectories) predicts a change in the *student’s* response. A privileged expert can give correct labels throughout a region the student never saw. That result would make learner-state relabeling feasible. An expert that gives the wrong labels would undermine that prerequisite. A draws the reverse conclusions and also uses the privileged expert to answer a question about a learned donor head. [OBS:knowledge/claims.jsonl] [INFER]

**Evidence problems.** A claims to have confirmed “100 crossed-cell trace files per head.” The job manifest specifies **20 crossed output paths per head**, each covering five episodes. The training log and checksum list record two saved checkpoints. None of these artifacts establishes that the moving-state camera inputs, queue, sampled noise, and privileged simulator state remain available. Exact replay at reset validates the reset pipeline only. [OBS:experiment/results/g363.jobs] [OBS:experiment/results/train_logs_excerpt.txt] [OBS:experiment/results/checkpoint_md5.txt] [OBS:experiment/results/gate1_p_reach.txt]

A also treats the privileged expert’s 400 correct first lifts in 400 bank episodes as a known answer for its immediate steering on learner states. These are different endpoints on different states. Its proposed identity decoder has a similar mismatch. The earlier decoder identified the object visible in an image cell and failed its board qualification. Reading the *requested* identity from a prompt-conditioned hidden state requires a separately qualified decoder. [OBS:context/selection_line_queue.md] [OBS:knowledge/graveyard.jsonl] [INFER]

A says it references one paper, uses three paper identifiers as `FACT` tags, and acknowledges fetching none. All three identifiers appear in the supplied reference ledger. The defect is missing session verification and exact titles, with no evidence here that the papers were invented. [OBS:candidates/A.md] [OBS:knowledge/literature/refs.jsonl]

**Fixable weaknesses.** Reporting the number of eligible episodes at each window reveals attrition. To estimate change within episodes, compare the same episodes at both decisions and report which episodes that comparison excludes. For the larger-model baseline, replace the teacher’s 89.5% Spatial benchmark headline with an Object-suite standard-placement control under the actual evaluation schedule. Allow the teacher and TurboVLA to produce different outcomes. [OBS:CHARTER.md] [OBS:experiment/results/gate2_trajectories.txt] [INFER]

**Unique value.** Preserve A’s last eligible decision before gripper closure as a paired secondary measurement. A trial that responds to the name at the first replan and loses that response near closure is scientifically different from one that still steers correctly near the object and then misses the grasp. [INFER]

**Clarity.** A uses `H`, `C_plan`, and `C` before explaining their denominators. A hit under one name, two correct plans under paired names, and two correct first lifts in closed-loop episodes are distinct observations. Naming those events directly would make the reset-to-lift comparison legible. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]

## Candidate B

**Fatal flaws.** None identified. For C-0025 (whether the name steers the first moving command), B limits a verified reversal to the tested decision and explicitly allows the assay to be inconclusive. For C-0026 (teacher and TurboVLA behavior on the same crossed scenes), B reports each model’s lift and placement rates and leaves architectural and training explanations open. [OBS:candidates/B.md] [INFER]

**Evidence problems.** B’s opening counts agree with the trajectory table across both layouts. Its warning about placement scoring is also supported. The scorer agreed with the environment on 298 of 300 trials requesting object A, leaving requests for object B unvalidated by that check. B labels costs as estimates and correctly treats the trace contents as unknown. Calling the reset score “published” overstates its provenance. It is a reported experiment result. [OBS:experiment/results/gate2_trajectories.txt] [OBS:experiment/results/gate2_p_mix.txt] [OBS:experiment/results/gate1_p_reach.txt] [OBS:candidates/B.md]

**Fixable weaknesses**

- Define how much displacement counts as having moved, the numerical tolerance for factual replay, and the expert switch rate and task coverage needed to qualify the single-action score in each layout. The historical 2 mm floor applied to net displacement across eight actions. Applying it to one action could classify meaningful small turns as failures. Keep the continuous displacement results and specify the qualification rule before inspecting student outcomes. [OBS:context/selection_line_queue.md] [INFER]
- B says a named-lift advantage without a placement advantage “localizes” the difference after pickup. Aggregate rates can diverge because the models lift the named object on different trials. Report each episode’s first-lift identity jointly with its placement outcome before attributing the gap to transport or release. [INFER]
- Verify policy compatibility with the common schedule before committing to the baseline panel. The documented teacher reference replans every five actions with zero delay, and the documented TurboVLA deployment uses twelve-action synchronous execution. A common eight-action schedule with a two-step delay answers a controlled simulation question. If a model cannot support it, report its native-schedule result separately. [OBS:context/selection_line_queue.md] [INFER]

**Unique value.** Keep B’s synthetic queue check, which deliberately makes the already queued actions point toward the wrong object. It catches an indexing error that could make a responsive policy appear insensitive. Also keep the paired reset comparison at the same one-action horizon and the known-object placement tests under both names. Each checks a distinct way the measurement could give the wrong answer. [OBS:candidates/B.md] [INFER]

**Clarity.** Define “standard placement” as the original layout with the original task instruction. The swapped layout can also put the requested object in the usual slot, so “slot-consistent” alone does not identify the 50 standard-control episodes. [OBS:experiment/prereg.md] [OBS:experiment/results/gate2_p_mix.txt]

## Head-to-head judgment

B gives the more useful first experiment because its positive, negative, and inconclusive outcomes each have a defensible interpretation. Use B’s first executable action as the primary measurement and retain A’s paired late-approach replay to determine whether an early response persists. [INFER]

```verdict
preferred: B
fatal:
  A:
    - "Correlated trajectory measurements cannot identify a unique cause of weak steering."
    - "Privileged expert fidelity cannot establish student training coverage or learned donor behavior."
  B: []
fabrication_suspected:
  A:
    - "Claimed direct confirmation of 100 crossed trace files per head from a manifest specifying 20 output paths per head."
  B: []
```