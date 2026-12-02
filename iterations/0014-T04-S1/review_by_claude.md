I now have enough context to write the Phase B review. Here it is:

---

## Phase B Cross-Review — T04/S1 Diagnose (Candidate answer)

**Summary.** The candidate's answer addresses C-0043 (teacher-inherited behaviour under init shift) with two proposals: a zero-marginal-cost analysis of existing paired records (Experiment 1) and a within-scene paired-pose comparison that adds the teacher arm to T01's planned setup (Experiment 2). Both proposals are scientifically sound and correctly targeted at discriminating C-0043 from the other Robot-init hypotheses. There are no fatal flaws. The main correctable weaknesses are a misleading framing of Experiment 1's cost and an unexplained OBS citation to a file that does not appear in the project index.

---

### 1. Fatal Flaws

None identified. The prediction tables in both proposals are discriminating: each experiment has at least two hypotheses that predict measurably different outcomes, and the candidate correctly notes when outcomes would leave C-0043 unresolved rather than falsified.

---

### 2. Evidence Problems

**OBS:RESEARCH.md is unverifiable.** In the second proposal, the sentence "Across all 30 cells this requires at most 180 additional teacher episodes" is tagged `[OBS:RESEARCH.md]`. No file named `RESEARCH.md` appears in the project index, the knowledge directory, or the context directory. The claim itself is a simple multiplication (30 cells × 2 poses × 3 seeds = 180) and does not need an OBS tag at all; inventing a file reference is worse than tagging it `[INFER]`. This should be corrected.

**context/selection_line_queue.md claims are not directly verifiable.** The candidate tags several specific details to `[OBS:context/selection_line_queue.md]`, including the descriptions of g360 and g339 and the claim that the teacher executes five actions per decision with zero simulated delay. The full text of that file is not available to me (only its index entry is included at stage S1), so I cannot confirm or deny these details. They are consistent with C-0043's ledger entry, which describes "the already-planned g360 run (pi0.5, native timing, sim)," so the tags are plausible. However, the reviewer flags that all three of these specific claims rest on a single unverifiable source; the synthesis author should cross-check against the full selection_line_queue.md.

---

### 3. Fixable Weaknesses

**The cost framing for Experiment 1 buries a critical conditional.** The opening sentence calls this "the cheapest discriminating measurement" and the cost section reads "zero additional GPU-hours and zero board-hours if g360 records exist." C-0043's own ledger entry says "the project records describe a *planned* teacher run, g360, but give no per-cell Robot-init results, so the teacher's behavior on BCall's ten board failures remains unknown." [OBS:knowledge/claims.jsonl] This means g360 may not yet have run. If g360 is still pending, Experiment 1 is not zero-cost — it depends on completing the full planned teacher simulation. The hedge appears at the end of the cost paragraph, but the opening framing will give readers the wrong prior. The correct structure is: state the conditional upfront ("if g360 records exist, the analysis costs zero GPU-hours; if g360 is still pending, the cost equals the planned teacher simulation run"), then describe the analysis design.

**The teacher-timing confound is noted but not analyzed.** The candidate correctly observes that "the planned teacher executes five actions between decisions with zero simulated delay, while the board uses measured deployment delay," but then does not connect this to the interpretation of Experiment 1. Under C-0043's falsification condition, "the teacher succeeds on the Robot-init cells where the student fails" — but if the teacher runs at native timing and the student runs with deployment delay, teacher success could reflect the absence of timing pressure rather than better grounding. The candidate should explicitly state that Experiment 1 tests only the behavioral overlap question (do teacher and student fail the same cells?) and that a teacher success on a board-failure cell does not by itself locate the gap at distillation versus timing, leaving that attribution open for a follow-up discriminative experiment. This does not prevent the experiment from being useful, but the prediction table implies a stronger mechanistic interpretation than the data warrant.

**Experiment 2's dependency on T01 is implicit.** The candidate says "Reuse its frozen BCall simulation arm and exact reset snapshots." If T01's paired-start BCall simulation has not yet been run, Experiment 2 has an unstated dependency on that arm completing first. The proposal should state whether T01's BCall simulation arm is already available or must be awaited, so the sequencing is clear to the PI.

**The "net pose penalty" metric definition is ambiguous.** The candidate writes: "For each policy, report both nominal-success → perturbed-failure transitions and the reverse transitions. Their difference divided by all paired runs gives the net pose penalty." A reader does not know which sign is "positive" or which direction is taken as the numerator. Write it out explicitly: net pose penalty = (count of episodes where nominal succeeds and perturbed fails) − (count where nominal fails and perturbed succeeds), divided by total paired episodes; a positive value means perturbation causes net losses.

---

### 4. Unique Value

The join design for Experiment 1 is carefully specified. The requirement to verify the teacher checkpoint against the distillation source, the explicit handling of missing and duplicate pairs, and the sanity check that plants a duplicate key to verify the join is invalidated — these details protect against silent data-alignment errors that would produce misleading teacher-student overlap counts. These should survive into the synthesis.

The resampling strategy for Experiment 1 (resampling whole base tasks with their pairs intact rather than individual episodes) is methodologically correct for correlated clustered data and is explicitly justified. This is better than episode-level resampling and should be retained.

The first-missed-milestone analysis in Experiment 2 — distinguishing failure to lift the intended object from failure to place it after lifting — adds discriminating power that bare success/failure counts miss. If the teacher and student share the same failure stage on the same cell, that narrows the mechanistic explanation; if they fail at different stages, it complicates the inheritance story. This should survive into the synthesis.

The comparison against g338 (the float BCall simulation with a fixed two-step delay) as a sensitivity check for Experiment 1's teacher-student overlap is a useful addition that the synthesis should retain.

---

### 5. Clarity

**g360 and g339 appear without explanation on first use.** The writing guidelines require every ID to be explained at first use. "g339" and "g360" appear in the second sentence of the opening paragraph with no gloss. The candidate should write "g360 (the planned π0.5 teacher simulation over all 210 Spatial cells at native timing)" and "g339 (the completed BCall board run on the same 30 Robot-init cells)" at their first appearances.

**The teacher timing sentence floats without connection to the analysis.** "The planned teacher executes five actions between decisions with zero simulated delay, while the board uses measured deployment delay" appears in the measurement setup but a reader who has not followed the project will not know why this detail matters. One sentence explaining its relevance — that it makes teacher-student comparisons cross-system and not purely a distillation test — would make the design self-contained.

**"At most 180 teacher episodes" is misleading.** Since 30 cells × 2 poses × 3 seeds = 180 exactly, "at most" implies some episodes might be skipped, but the text does not say which. If T01 will already generate BCall episodes on these pairs (which the proposal reuses), the "180" refers to teacher-only rollouts; clarify this.

---

```verdict
fatal: []
fabrication_suspected: ["OBS:RESEARCH.md — file not found in project index; citation for a simple multiplication"]
unique_value: [
  "join design with duplicate-key invalidation sanity check in Experiment 1",
  "task-cluster resampling for uncertainty in Experiment 1",
  "first-missed-milestone (lift vs. place) analysis in Experiment 2",
  "g338 float-sim sensitivity comparison in Experiment 1"
]
```