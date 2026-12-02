I now have everything I need. Here is my queue review.

---

## Queue review — iteration 17

**Summary.** Five threads are active. Three experiments are running in the main thread (E-0020, E-0021, E-0022, covering after-motion name steering and teacher/baseline comparisons). The API budget is nearly exhausted ($130.72 of $150, ~87%), so new model-call-intensive work must be deferred or scoped tightly. The most urgent structural problems are: (a) T03 is blocked by a failing E-0023 audit that only the PI can resolve; (b) T02's queued experiment E-0026 has no claim targets and links to a wrong dependency. T01 has the highest information-to-cost ratio because its queued experiments (E-0024, E-0025) are GPU-bound, not API-bound, and directly test the leading opening-command-error hypothesis.

**main (iteration 17, S3).** Three running experiments (E-0020: does the name steer after motion starts; E-0021: teacher and 216M baseline on crossed cells; E-0022: does student steering weaken away from expert examples) already cover C-0025, C-0026, C-0014, and C-0023. Hypothesis-sharpening work for C-0013, C-0015, C-0016, and C-0017 uses near-zero API cost (formulating predictions against existing trajectories), which is feasible within the remaining budget. Keep at normal priority.

**T01 (Robot-init is the weakest observed board family, S3).** E-0024 (paired nominal-and-perturbed-start simulation, estimated 4–6 GPU-h) and E-0025 (board repeat of Robot-init and Language families, ≤12 board-hours) are queued and ready; neither requires significant new API calls. E-0024 would directly test C-0037 (opening-command error from unfamiliar start), the leading mechanistic account for the weakest family, at low GPU cost; a positive result narrows the mechanism for T04 and informs whether a fix search is warranted. This is the cheapest pending experiment that could change the most other work. Raise to high priority, keep.

**T02 (Is the paraphrase command identifiable from text alone, S1).** The scientific question is important, but E-0026 has two structural defects flagged in STATE.yaml: it carries no claim targets and its eligibility labels appear to depend on E-0024, a T01 starting-pose experiment that will never produce the text-ambiguity labels E-0026 requires. A prerequisite blinded text-only reader panel must be preregistered as a T02 experiment (targeting C-0029, C-0031, C-0035) before E-0026 can be admitted as runnable. This preregistration work is feasible within the remaining API budget. Keep at normal priority.

**T03 (Record mismatches inflate command-selection errors, S2).** E-0023's audit is failing after two fix rounds, flagged as a blocking human checkpoint. The fundamental obstacle is that E-0018 never saved per-item independent-choice evidence, so C-0036 is neither verifiable nor refutable with existing data; a new experiment with better logging would be needed. Designing and preregistering that experiment would draw from the nearly-exhausted API budget ($19 remaining). Pausing T03 conserves resources and waits for the PI to resolve the blocking audit issue before the thread continues. Pause, normal priority.

**T04 (Teacher-inherited behaviour under init shift, S1).** E-0027 (teacher behavioral overlap and nominal-start rollouts on the 30 Robot-init cells, 0–8 GPU-h depending on whether a planned teacher simulation has completed) and E-0028 (open-loop first-chunk command comparison, 0.3–0.5 GPU-h) are queued and ready. Their results determine whether Robot-init failures are inherited from the teacher or student-specific, which shapes the direction of any fix and distinguishes C-0043 from C-0039. The prerequisite free CPU records check (whether the teacher's distillation labels covered perturbed starts) is a zero-cost gating step. Keep at normal priority.

```queue
threads:
  - id: main
    priority: normal
    action: keep
    reason: "Three running experiments cover the central after-motion steering and baseline questions; hypothesis-sharpening for C-0013/C-0015/C-0016/C-0017 uses near-zero API cost while they complete."
  - id: T01
    priority: high
    action: keep
    reason: "E-0024 (paired start simulation, 4-6 GPU-h) is the cheapest queued experiment that directly tests the leading opening-command-error hypothesis and would reshape both T01 and T04 at negligible API cost."
  - id: T02
    priority: normal
    action: keep
    reason: "E-0026 needs structural repair (correct claim targets and removal of its wrong E-0024 dependency) and a prerequisite text-only reader panel before it can run; the question remains important and the fix is feasible within budget."
  - id: T03
    priority: normal
    action: pause
    reason: "E-0023's audit is failing after 2 rounds (blocking human checkpoint) and C-0036 cannot be tested without a new experiment with per-item logging; pausing conserves the near-exhausted API budget until the PI resolves the audit issue."
  - id: T04
    priority: normal
    action: keep
    reason: "E-0027 and E-0028 are queued and ready at modest GPU cost; their results determine whether init-shift failures are teacher-inherited or student-specific, a prerequisite for designing any fix."
```