I now have enough context to write the queue review. Let me synthesize across all threads.

---

## Queue Review — Iteration 5, Stage S3

**Summary.** The main thread has three experiments running (E-0020, E-0021, E-0022) targeting the core name-steering mechanism questions; nothing is needed from queue management until those results come in. T01 (Robot-init weakness) has finished its independent analyses and is idle with 8 GPU slots free — its next step is a free CPU record check then a within-scene paired simulation that is cheap and would discriminate pose effect from task difficulty across all eight competing hypotheses, making it the highest-value next action in the queue. T02 (paraphrase identifiability) needs a zero-GPU reader study, well-defined and not competing for GPUs. T03 (record mismatch audit) already has E-0023 running and has narrow scope. T04 (teacher-inherited behaviour) has completed review and should design the g360 teacher simulation run, which is complementary to T01 and can run in parallel.

**Thread-by-thread reasoning:**

- **main** — experiments E-0020/E-0021/E-0022 are actively running against the focus claims (C-0013, C-0015, C-0016, C-0017, C-0028); no action warranted until results arrive. Progress history is modest (3 last iteration) but that reflects the experiment-waiting phase, not stall. Normal priority is correct: the experiments will determine whether the name-steering mechanism hypotheses survive, but we cannot accelerate them.

- **T01** — independent phase done, nothing running, 8 GPU slots open. The cheapest next step is a free CPU check of which perturbed-start and training-start records exist, followed by a within-scene paired normal-vs-perturbed-start simulation with first-command-vs-realized-motion readout. This single cheap test discriminates an opening-command error (C-0037), arm-posture limit (C-0038), shared difficulty (C-0040), and single-run variance (C-0042) simultaneously. That is a high information-to-cost ratio by any measure — a confirmed pose effect would immediately focus solutions; a null would deprioritize T01 and T04 together. Raising to **high**.

- **T02** — review done, nothing running. Next step (zero-GPU blinded reader study, 1,080 judgments) requires no GPU and does not compete with any running work. Priority stays **normal**: the result is important for the language-gap direction but is not blocking GPU work and cannot be accelerated by raising priority.

- **T03** — E-0023 is already running, scope is narrow (record mismatch check for C-0036). If a defect is found it may revise T02 conclusions; if not, the thread has little remaining scope. Already running, so management here is minimal. **Low** priority: not blocking anything, low blast radius, E-0023 covers it.

- **T04** — review done, zero progress so far, no experiment running. Its scope is C-0043 (teacher-inherited behaviour under init shift), tested by the planned g360 run (pi0.5, sim, same 210 cells). That run is complementary to T01's within-scene test and can run in parallel (no board conflict). It doesn't depend on T01's result. Normal priority: useful, can proceed once preregistered, but T01's paired test is more fundamental.

```queue
threads:
  - id: main
    priority: normal
    action: keep
    reason: "Three experiments (E-0020, E-0021, E-0022) are running against the name-steering mechanism hypotheses; results are needed before the next synthesis step."
  - id: T01
    priority: high
    action: keep
    reason: "Independent analyses are complete and the queue has 8 open GPU slots; a free CPU record check followed by a within-scene paired simulation is the cheapest test that discriminates pose effect from task difficulty across all eight Robot-init hypotheses."
  - id: T02
    priority: normal
    action: keep
    reason: "The next step is a zero-GPU blinded reader study (1,080 judgments) that tests text-only command identifiability; well-defined and not competing for GPU or board resources."
  - id: T03
    priority: low
    action: keep
    reason: "E-0023 is already running and covers the record-mismatch audit; scope is narrow and the result has limited blast radius on other threads."
  - id: T04
    priority: normal
    action: keep
    reason: "Review is complete; the g360 teacher simulation run tests C-0043 (teacher-inherited Robot-init failure) and can proceed in parallel with T01's within-scene test once preregistered."
```