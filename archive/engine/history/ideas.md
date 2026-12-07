# Ideas

One graph per problem: live ideas by title; dropped or refuted ones folded into one node. [← research status](../HISTORY.md)

## Hypothesis board

| Proposed | Testing | Supported | Refuted | Dropped |
|---|---|---|---|---|
| **C-0013** Recent motion substitutes for the instructed name during pre-close replanning. | **C-0006** BCall's own pre-close supervision (demos + DAgger, slot-consistent) re-teaches the slot during the selection phase; removing it (pre-close loss only from the decorrelated expert) restores name use through the approach. (in E-0011) | **C-0003** At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13. | **C-0004** Within-scene name pairs (same start, both names) add a material (>= 10 point) increment in directed plan switches over one-name-per-scene decorrelated data at the plain dose. |  |
| **C-0014** Prompt-directed steering weakens when student execution enters approach states poorly covered by expert trajectories. | **C-0011** A positive single-prompt heading margin overcounts name-induced choices among apparent named starts that later fail. (in E-0011, E-0020) |  | **C-0007** Expert-only fine-tuning of the BCall Object head at exact rho retains motor competence while changing target choice. |  |
| **C-0015** Approach geometry strengthens steering toward the trained slot as the gripper nears it. | **C-0012** In a subset of crossed-cell failures the head continues to select the named object but fails during grasp execution. (in E-0020) |  |  |  |
| **C-0016** Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands. | **C-0017** Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts. (in E-0011) |  |  |  |
| **C-0019** Factorize each pre-close reach: supervise its planar heading (target choice) from the decorrelated (rho=0) expert across the whole pre-close phase and its motor profile (planar speed/magnitude, z, yaw, gripper) from frozen BCall on the SAME state; predicted to recover nominal placement without losing the reset-plan name switch and to raise closed-loop named first lifts above a speed-matched control. | **C-0037** Opening-command error from unfamiliar start (in E-0024, E-0028) |  |  |  |
| **C-0021** A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement. | **C-0038** Arm-posture kinematic execution limit (in E-0024) |  |  |  |
| **C-0023** Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014). | **C-0040** Shared base-task difficulty confound (in E-0024, E-0027) |  |  |  |
| **C-0031** Scene facts resolve ambiguous references | **C-0042** Single-run family-ranking variance (in E-0025) |  |  |  |
| **C-0032** Similarity scoring misses encoded command distinctions | **C-0043** Teacher-inherited behaviour under init shift (in E-0027, E-0028) |  |  |  |
| **C-0033** Equivalent object descriptions disrupt command selection |  |  |  |  |
| **C-0034** Selectors confuse spatial relational roles |  |  |  |  |
| **C-0035** Paraphrases omit a distinguishing scene detail |  |  |  |  |
| **C-0036** Record mismatches inflate command-selection errors |  |  |  |  |
| **C-0039** Training-init coverage gap (OOD start) |  |  |  |  |
| **C-0041** Episode-horizon exhaustion (eval artifact) |  |  |  |  |
| **C-0044** 12M capacity or int8 precision limit |  |  |  |  |
| **C-0045** Destination-directed transport stall after lift |  |  |  |  |
| **C-0046** Grasp slip during carry |  |  |  |  |
| **C-0047** Premature release outside valid region |  |  |  |  |
| **C-0048** Wrong-object lift miscounted as post-lift failure |  |  |  |  |
| **C-0049** Success-detector false negative on valid placement |  |  |  |  |
| **C-0050** Run variation explains Spatial disagreements |  |  |  |  |
| **C-0051** Execution timing changes Spatial outcomes |  |  |  |  |
| **C-0052** Deployed inference changes consequential commands |  |  |  |  |

## C-0027 — Robot-init is the weakest observed board family

From: C-0001 (On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive.)

Too many ideas for a readable graph — see the list below or the report's Flow tab.

<details><summary>Full statements, experiments and graveyard</summary>

- **C-0027 — Robot-init is the weakest observed board family** · observed: On 210 fresh LIBERO-Plus Spatial cells (30 per perturbation family, one run per cell), the perturbed-initial-robot-pose (Robot-init) family is the weakest observed for the deployed 12M BCall head (board 20/30, float sim 19/30), and the 216M BC-adapted TurboVLA scores 18/30 on it on the board; with single runs and different per-system deployment timing, whether this reflects sensitivity to initial-pose shift versus shared task difficulty, capacity, distillation or quantization is unresolved. _(iter 4)_
  - experiment **E-0024** discriminative — Paired nominal and perturbed starts · not run yet
  - experiment **E-0025** discriminative — Repeat Robot-init and Language on the Pi · not run yet
  - **C-0037 — Opening-command error from unfamiliar start** · hypothesized: On the LIBERO-Plus Spatial Robot-init cells the deployed BCall policy issues a faulty first open-loop action chunk from a perturbed start - under-correcting so the signed first-approach error tracks the start-offset direction, and/or emitting a clipped/saturated command - rather than failing because the scene is hard or time runs out. _(iter 6)_
    - experiment **E-0024** discriminative — Paired nominal and perturbed starts · not run yet
    - experiment **E-0028** discriminative — Open-loop first-chunk command comparison on matched Robot-init states · not run yet
  - **C-0038 — Arm-posture kinematic execution limit** · hypothesized: On some Robot-init cells the perturbed joint configuration reduces clearance or brings a joint near its limit, so a target-directed command produces too little realized gripper motion, independent of command correctness. _(iter 6)_
    - experiment **E-0024** discriminative — Paired nominal and perturbed starts · not run yet
  - **C-0039 — Training-init coverage gap (OOD start)** · hypothesized: The perturbed Robot-init starting poses fall outside BCall's realized distillation/BC training-init distribution, so the first action chunk is computed from an out-of-distribution input and early motion is miscalibrated. _(iter 6)_
  - **C-0040 — Shared base-task difficulty confound** · hypothesized: The 30 Robot-init cells over-sample intrinsically hard base tasks, so the low family score reflects task difficulty with the initial-pose perturbation incidental and no distinct init boundary. _(iter 6)_
    - experiment **E-0024** discriminative — Paired nominal and perturbed starts · not run yet
    - experiment **E-0027** discriminative — Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells · not run yet
  - **C-0041 — Episode-horizon exhaustion (eval artifact)** · hypothesized: On Robot-init cells the shifted start lengthens the approach so an otherwise-competent placement runs out of control steps and times out; the failure is a fixed-horizon evaluation artifact rather than a grounding or control deficit. _(iter 6)_
  - **C-0042 — Single-run family-ranking variance** · hypothesized: With one episode per cell, Robot-init at 20/30 versus 22-25/30 for neighbouring families is within binomial noise, so 'weakest family' may be a ranking artifact of a noisy single-run 30-cell estimate rather than a stable deficit. _(iter 6)_
    - experiment **E-0025** discriminative — Repeat Robot-init and Language on the Pi · not run yet
  - **C-0043 — Teacher-inherited behaviour under init shift** · hypothesized: The pi0.5 teacher that produced BCall's distillation targets itself fails under initial-pose perturbation on these cells, so the student's Robot-init failures reflect behaviour shared with the supervision source rather than a student-specific gap. _(iter 6)_
    - experiment **E-0027** discriminative — Teacher behavioral overlap and nominal-start paired rollouts on Robot-init cells · not run yet
    - experiment **E-0028** discriminative — Open-loop first-chunk command comparison on matched Robot-init states · not run yet
  - **C-0044 — 12M capacity or int8 precision limit** · hypothesized: BCall fails more on the broadened initial-pose distribution because its 12M action head lacks capacity and/or the 9.5M 8-bit vision encoder loses precision on these inputs. _(iter 6)_
  - **C-0045 — Destination-directed transport stall after lift** · hypothesized: On some Robot-init cells the deployed BCall policy lifts the intended object but then commands hold or repeatedly return it to an off-destination region, so placement never completes even with extra time - a failure of destination-directed control, distinct from the opening reach and from the episode horizon. _(iter 18)_
  - **C-0046 — Grasp slip during carry** · hypothesized: On some Robot-init cells BCall lifts the intended object but loses mechanical purchase during carry, the object separating from the gripper while the executed gripper command still requests closure and before the fingers open. _(iter 18)_
  - **C-0047 — Premature release outside valid region** · hypothesized: On some Robot-init cells BCall carries the intended object but issues an opening command that takes effect outside the task's valid release region, dropping the object before placement. _(iter 18)_
  - **C-0048 — Wrong-object lift miscounted as post-lift failure** · hypothesized: A share of the ten Robot-init board failures are wrong-object lifts - BCall reaches and lifts an object that cannot satisfy the instruction and never acquires the intended one - which the any-lift board detector records as a post-lift failure, inflating the apparent post-lift count. _(iter 18)_
  - **C-0049 — Success-detector false negative on valid placement** · hypothesized: A share of Robot-init failures are valid placements that BCall completes within the horizon but that the board success detector scores as failures because its contact or region threshold is too tight; this is distinct from a placement that only settles after the cutoff, which is a horizon rather than a scoring artifact. _(iter 18)_

</details>

## C-0029 — Is the paraphrase command identifiable from text alone

From: C-0001 (On 210 fresh LIBERO-Plus Spatial variants the deployed BCall head on the Pi 5 + Hailo-8L scores 81.9% [76.7, 86.7] (family-weighted), board minus float sim -1.0 [-5.7, +3.8]; the pre-registered 79.76% floor verdict is inconclusive.)

```mermaid
flowchart LR
  C0029["C-0029<br/>Is the paraphrase command identifiable from text alone"]
  C0031["C-0031<br/>Scene facts resolve ambiguous references"]
  C0032["C-0032<br/>Similarity scoring misses encoded command distinctions"]
  C0033["C-0033<br/>Equivalent object descriptions disrupt command selection"]
  C0034["C-0034<br/>Selectors confuse spatial relational roles"]
  C0035["C-0035<br/>Paraphrases omit a distinguishing scene detail"]
  C0036["C-0036<br/>Record mismatches inflate command-selection errors"]
  E0023C0036[/"E-0023 FAIL"/]
  C0029 --> C0031
  C0029 --> C0032
  C0029 --> C0033
  C0029 --> C0034
  C0029 --> C0035
  C0029 --> C0036
  C0036 -.- E0023C0036
  classDef experiment fill:#e3eefc,stroke:#2a78d6
  class E0023C0036 experiment
```

<details><summary>Full statements, experiments and graveyard</summary>

- **C-0029 — Is the paraphrase command identifiable from text alone** · observed: The LIBERO-Plus Spatial language gap has two separable causes currently conflated: whether an independent human reader can recover the benchmark's intended command from a held-out paraphrase using only the information available to the text model (identifiability), and whether similarity/choice-based off-board canonicalizers can select it; on the tested selectors none reached the 0.95 board-eligibility bar (bge-base 0.79, a 7B chooser 0.72, all-MiniLM 0.63) because the paraphrases vary the referring expression while the ten candidate commands differ only in spatial relation. _(iter 4)_
  - **C-0031 — Scene facts resolve ambiguous references** · hypothesized: Some LIBERO-Plus Spatial paraphrases permit multiple canonical commands from text alone because choosing the intended command requires locating the described object in the matching scene. _(iter 7)_
  - **C-0032 — Similarity scoring misses encoded command distinctions** · hypothesized: On some human-resolvable LIBERO-Plus Spatial paraphrases, frozen selector embeddings retain command distinctions that the original similarity ranking fails to recover. _(iter 7)_
  - **C-0033 — Equivalent object descriptions disrupt command selection** · hypothesized: On some uniquely text-resolvable LIBERO-Plus Spatial paraphrases, changing how the object is described causes a frozen selector to rank an incorrect command first. _(iter 7)_
  - **C-0034 — Selectors confuse spatial relational roles** · hypothesized: Some tested text selectors fail on uniquely recoverable LIBERO-Plus Spatial commands because they miscompose the described target and its spatial relation to a landmark. _(iter 7)_
  - **C-0035 — Paraphrases omit a distinguishing scene detail** · hypothesized: Some LIBERO-Plus Spatial paraphrases omit a distinction needed to select one command even when readers can see the relevant objects and landmarks. _(iter 7)_
  - **C-0036 — Record mismatches inflate command-selection errors** · hypothesized: Some apparent LIBERO-Plus Spatial selector errors arise from a mismatch between the source command, scored candidate identifier, or saved prediction. _(iter 7)_
    - experiment **E-0023** discriminative — Reconstruct historical selector scores · audit ✗ fail

</details>

## C-0002 — The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.

Too many ideas for a readable graph — see the list below or the report's Flow tab.

<details><summary>Full statements, experiments and graveyard</summary>

- **C-0002 — The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant.** · observed: The deployed Object heads do not follow the object name when names and slots are crossed: correctly directed first-lift switches 1/20 pairs on the board (P-XINST, g331); ~70% of first lifts go to the trained-slot occupant. _(iter 0)_
  - experiment **E-0021** diagnostic — Which policies lift and place the named object? · not run yet
  - **C-0003 — At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13.** · ✓ supported: At the reset frame, name-directed plans need BOTH a training distribution where the slot rule fails (rho = 0) AND enough supervision on decision frames: early-weighted rho=0 heads make directed switches on 0.41-0.54 of fresh frames under a history-boundary training bug and 0.83-0.86 with it fixed (3 seeds), rho=1 heads with the same weighting 0.00-0.06, rho=0 at the plain dose 0.04-0.13. _(iter 0)_
    - experiment **E-0009** diagnostic (robustness of supported claim C-0003 to a training bug found by Codex's E-0005 audit) — does the DAgger history-boundary bug change the P-DOSE conclusions? · audit ✗ fail
    - experiment **E-0010** poc (re-run of E-0004's design after the history-boundary bug; E-0009 showed the bug suppressed reset-frame name use: UNP-early C_plan 0.49-0.54 → 0.83-0.86 with the fix) — P-MIX with episode-correct history (--hist_fix 1) · not run yet
    - experiment **E-0002**  — P-NCON: within-scene name pairs vs one-name-per-scene (plan probe) · audit ✓ pass
    - experiment **E-0003**  — P-DOSE: decorrelation x decision-frame dose, 3 seeds (plan probe) · audit ✓ pass
    - **C-0005 — Mixing a 25% decorrelated expert stream into BCall training retains nominal placement (50/50) but the plan-level name redirection does not survive closed loop: crossed-cell first-window heading toward the named object 32% vs 10-14% for controls, later windows 22/19/24%; no slotward start recovers to the named object (0/162 across arms); C_UNP - C_rho1 = +0.02 [0, 0.05].** · ✓ supported: Mixing a 25% decorrelated expert stream into BCall training retains nominal placement (50/50) but the plan-level name redirection does not survive closed loop: crossed-cell first-window heading toward the named object 32% vs 10-14% for controls, later windows 22/19/24%; no slotward start recovers to the named object (0/162 across arms); C_UNP - C_rho1 = +0.02 [0, 0.05]. _(iter 0)_
      - experiment **E-0010** poc (re-run of E-0004's design after the history-boundary bug; E-0009 showed the bug suppressed reset-frame name use: UNP-early C_plan 0.49-0.54 → 0.83-0.86 with the fix) — P-MIX with episode-correct history (--hist_fix 1) · not run yet
      - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
      - **C-0006 — BCall's own pre-close supervision (demos + DAgger, slot-consistent) re-teaches the slot during the selection phase; removing it (pre-close loss only from the decorrelated expert) restores name use through the approach.** · hypothesized: BCall's own pre-close supervision (demos + DAgger, slot-consistent) re-teaches the slot during the selection phase; removing it (pre-close loss only from the decorrelated expert) restores name use through the approach. _(iter 0)_
        - experiment **E-0011** discriminative (accepted measurement: Codex round 23 "test later replanning", rloop iteration 0001 synthesis "same-state prompt swap at a later replan"; implemented in vivo with valid histories) — E-0011 (P-REDIRECT): do later replans read the instruction? · not run yet
        - experiment **E-0005**  — P-PHASE: phase-partitioned sources (plan + closed loop) · audit ✗ fail
      - **C-0011 — A positive single-prompt heading margin overcounts name-induced choices among apparent named starts that later fail.** · hypothesized: A positive single-prompt heading margin overcounts name-induced choices among apparent named starts that later fail. _(iter 1)_
        - experiment **E-0011** discriminative (accepted measurement: Codex round 23 "test later replanning", rloop iteration 0001 synthesis "same-state prompt swap at a later replan"; implemented in vivo with valid histories) — E-0011 (P-REDIRECT): do later replans read the instruction? · not run yet
        - experiment **E-0020** diagnostic — Does the object name steer the first moving command? · not run yet
        - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
      - **C-0012 — In a subset of crossed-cell failures the head continues to select the named object but fails during grasp execution.** · hypothesized: In a subset of crossed-cell failures the head continues to select the named object but fails during grasp execution. _(iter 1)_
        - experiment **E-0020** diagnostic — Does the object name steer the first moving command? · not run yet
        - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
      - **C-0013 — Recent motion substitutes for the instructed name during pre-close replanning.** · hypothesized: Recent motion substitutes for the instructed name during pre-close replanning. _(iter 1)_
        - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
      - **C-0014 — Prompt-directed steering weakens when student execution enters approach states poorly covered by expert trajectories.** · hypothesized: Prompt-directed steering weakens when student execution enters approach states poorly covered by expert trajectories. _(iter 1)_
        - experiment **E-0022** discriminative — Does student steering weaken away from expert examples? · audit ✗ fail
        - experiment **E-0007**  — P-CONF-2: expert-only fine-tuning at exact rho (closed loop) · audit ✓ pass
        - **C-0023 — Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014).** · hypothesized: Collect one DAgger round of student trajectories and relabel the first eligible pre-close replan with the decorrelated expert's named heading (motor profile from frozen BCall) to test whether decorrelated supervision fails because the student visits approach states poorly covered by the expert bank (C-0014). _(iter 2)_
          - experiment **E-0022** discriminative — Does student steering weaken away from expert examples? · audit ✗ fail
      - **C-0015 — Approach geometry strengthens steering toward the trained slot as the gripper nears it.** · hypothesized: Approach geometry strengthens steering toward the trained slot as the gripper nears it. _(iter 1)_
        - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
      - **C-0016 — Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands.** · hypothesized: Requested identity remains available in a prompt-conditioned representation but has weak influence on approach commands. _(iter 1)_
        - experiment **E-0003**  — P-DOSE: decorrelation x decision-frame dose, 3 seeds (plan probe) · audit ✓ pass
      - **C-0017 — Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts.** · hypothesized: Variation across training seeds inflates the apparent P-MIX reset redirection and its association with named lifts. _(iter 1)_
        - experiment **E-0011** discriminative (accepted measurement: Codex round 23 "test later replanning", rloop iteration 0001 synthesis "same-state prompt swap at a later replan"; implemented in vivo with valid histories) — E-0011 (P-REDIRECT): do later replans read the instruction? · not run yet
        - experiment **E-0004**  — P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop) · audit ✓ pass
    - **C-0018 — With episode-correct history, the motor-retaining mixture (25% decorrelated expert stream, early-weighted) yields the first material closed-loop switch gain (C 0.21 vs 0.02, +0.19 [0.10, 0.29]) and 82% name-directed first windows on crossed cells, but later replans decay toward the slot (56/50/39/24%) and both trained arms lose nominal placement (0.74 vs 1.00).** · observed: With episode-correct history, the motor-retaining mixture (25% decorrelated expert stream, early-weighted) yields the first material closed-loop switch gain (C 0.21 vs 0.02, +0.19 [0.10, 0.29]) and 82% name-directed first windows on crossed cells, but later replans decay toward the slot (56/50/39/24%) and both trained arms lose nominal placement (0.74 vs 1.00). _(iter 4)_
      - experiment **E-0011** discriminative (accepted measurement: Codex round 23 "test later replanning", rloop iteration 0001 synthesis "same-state prompt swap at a later replan"; implemented in vivo with valid histories) — E-0011 (P-REDIRECT): do later replans read the instruction? · not run yet
      - **C-0020 — On common held-out pre-close states, does the decorrelated donor supply prompt-directed heading changes, and does applying its net-heading rotation to BCall increments improve unconditional named first lifts in paired simulation?** · open: On common held-out pre-close states, does the decorrelated donor supply prompt-directed heading changes, and does applying its net-heading rotation to BCall increments improve unconditional named first lifts in paired simulation? _(iter 2)_
      - **C-0022 — At fixed reset mass and total expert share, how does redistributing later pre-close weights change motor targets, prompt-directed steering and nominal placement?** · open: At fixed reset mass and total expert share, how does redistributing later pre-close weights change motor targets, prompt-directed steering and nominal placement? _(iter 2)_
      - **C-0024 — Reset-plan gate can pass with closed-loop failure** · observed: In the active experiment E-0010 (single-seed, corrected-history motor-retaining mixture), the decorrelated head passed the reset-frame plan gate (float C_plan 0.847/0.813 on the init 35-49 panel) yet missed the closed-loop named-lift gate on fresh init 60-64 resets (closed-loop switch score C 0.21), showing a reset-frame plan-selection pass is not sufficient for sustained named lifts; whether the reset-plan metric systematically overcounts deployable grounding by a calibrated margin is not established. _(iter 4)_
      - **C-0025 — Does the name still steer after motion starts** · open: On a crossed-cell state the policy actually reaches after it has begun moving (the first eligible replan after the 8-action reset chunk), does changing only the named object redirect the next executable command toward the newly named object, holding both camera views, observation history, queued actions and sampled policy noise fixed and first reproducing the recorded factual command? _(iter 4)_
        - experiment **E-0020** diagnostic — Does the object name steer the first moving command? · not run yet
    - **C-0019 — Factorize each pre-close reach: supervise its planar heading (target choice) from the decorrelated (rho=0) expert across the whole pre-close phase and its motor profile (planar speed/magnitude, z, yaw, gripper) from frozen BCall on the SAME state; predicted to recover nominal placement without losing the reset-plan name switch and to raise closed-loop named first lifts above a speed-matched control.** · hypothesized: Factorize each pre-close reach: supervise its planar heading (target choice) from the decorrelated (rho=0) expert across the whole pre-close phase and its motor profile (planar speed/magnitude, z, yaw, gripper) from frozen BCall on the SAME state; predicted to recover nominal placement without losing the reset-plan name switch and to raise closed-loop named first lifts above a speed-matched control. _(iter 2)_
    - **C-0021 — A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement.** · hypothesized: A specified slot-position penalty may improve behavioral prompt-directed switching over matched decorrelated decision-frame weighting while retaining nominal placement. _(iter 2)_
  - **C-0004 — Within-scene name pairs (same start, both names) add a material (>= 10 point) increment in directed plan switches over one-name-per-scene decorrelated data at the plain dose.** · ✗ refuted: Within-scene name pairs (same start, both names) add a material (>= 10 point) increment in directed plan switches over one-name-per-scene decorrelated data at the plain dose. _(iter 0)_
    - experiment **E-0002**  — P-NCON: within-scene name pairs vs one-name-per-scene (plan probe) · audit ✓ pass
  - **C-0009 — Plans of fine-tuned heads trained with one name per scene are name-blind at reset: H ~0.5, cos(plan_A, plan_B) ~0.97, although the expert control reveals the target within 8 actions (H 0.98-1.00).** · ✓ supported: Plans of fine-tuned heads trained with one name per scene are name-blind at reset: H ~0.5, cos(plan_A, plan_B) ~0.97, although the expert control reveals the target within 8 actions (H 0.98-1.00). _(iter 0)_
    - experiment **E-0008**  — P-REACH: zero-rollout early-plan identity probe · audit ✓ pass
  - **C-0026 — Teacher and 216M baseline on crossed cells unmeasured** · open: The named-first-lift and named-placement behavior of the pi0.5 teacher and of the 216M BC-adapted TurboVLA on our exact crossed Object cells is unmeasured; a matched behavioral baseline (named first lift and named placement on the crossed scenes, with standard placement as a separate control) is needed before the crossed-cell name-following failure can be attributed to the teacher, to model capacity, or to the recipe. _(iter 4)_
    - experiment **E-0021** diagnostic — Which policies lift and place the named object? · not run yet

</details>

## Other findings (not under a problem)

- **C-0007 — Expert-only fine-tuning of the BCall Object head at exact rho retains motor competence while changing target choice.** · ✗ refuted: Expert-only fine-tuning of the BCall Object head at exact rho retains motor competence while changing target choice. _(iter 0)_
  - experiment **E-0007**  — P-CONF-2: expert-only fine-tuning at exact rho (closed loop) · audit ✓ pass
  - ✗ graveyard **G-0005**: motor competence collapsed (nominal 0.32 / 0.16 vs 1.00) · revive if: a motor-retaining recipe makes the same contrast interpretable
- **C-0008 — Does BC-adapted TurboVLA (216M, Pi CPU, deployment timing) beat or match the 12M board BCall on the hard fresh Spatial panel?** · open: Does BC-adapted TurboVLA (216M, Pi CPU, deployment timing) beat or match the 12M board BCall on the hard fresh Spatial panel? _(iter 0)_
  - experiment **E-0006**  — Q-Pi40: BC-adapted TurboVLA on the Pi CPU vs board BCall on the Q-Pi39 cells · not run yet
- **C-0010 — Harness bug (fixed 2026-12-02): SAME_STEP auto-reset advanced LiberoEnv.init_state_id after every env-terminated episode, so in multi-episode jobs episode k used init init0 + k + (#earlier terminated episodes); per-reset pairings across separately run arms before the fix are approximate; single-episode jobs unaffected.** · observed: Harness bug (fixed 2026-12-02): SAME_STEP auto-reset advanced LiberoEnv.init_state_id after every env-terminated episode, so in multi-episode jobs episode k used init init0 + k + (#earlier terminated episodes); per-reset pairings across separately run arms before the fix are approximate; single-episode jobs unaffected. _(iter 0)_
- **C-0030 — Why the 2-step belt delay costs 9-11 points** · open: On the 10 cm/s moving belt a 2-step async execution delay costs the policy 9-11 points of success (control 72->63, treatment 70->59 of 100) with failures concentrated after pickup (lift >=96%), and delay-compensated labels did not reduce it; the cause is unidentified, with displacement of the target at release and stale action chunks during placement/release timing left as competing explanations. _(iter 4)_

## Dropped before becoming a claim

- **G-0001** P-NFE / Q-1STEP: adaptive or 1-step flow solving for speed — board stage 1: NFE1 - NFE4 -8.6 [-18.1, +1.0] on LIBERO-10 (keep NFE4); adaptive NFE withdrawn · revive if: a timing-matched decomposition shows the delivery benefit exceeds the solver cost on a task family
- **G-0002** P-DEADLINE: per-decision solver depth by deadline value — stage A: crossings come from unpredictable CPU head-time jitter (lag-1 autocorrelation -0.01); nothing to condition on · revive if: a pre-dispatch signal predicts deadline crossings (AUC > 0.6) on held-out tasks
- **G-0003** P-DCAD: delay-compensated labels (pi0.5 at o_{t+2}) — no advance: Delta_2 = -4 [-14, +5] at ~13% dose; belt moves 1 cm in 2 steps vs 5.7 cm close error; failures post-pickup · revive if: an undiluted dose on a task where target displacement during the delay dominates error
- **G-0004** P-USE: instruction-directed use of exchanged candidate features (HEF) — board qualification failed (lower bounds 0.57 / 0.61 < 0.75): non-informative · revive if: a decoder with >= 95% per-layout identity accuracy on deployed features
- **G-0006** P-CAMF: known-yaw camera-frame gauge — rejected in sim · revive if: —
- **G-0007** P-JAC: int8 Jacobian gate — failed; DiD -13 [-28, +1] · revive if: —
- **G-0008** P-DID / P-DID-CARRY / P-DID-LONG: destination-intervention probes — not supported / non-informative · revive if: —
- **G-0009** P-TANGENT-R: tangent-response probe — student response power 4-7.5% of pi0.5 · revive if: —
- **G-0010** P-REF: style-matched privileged expert as reference teacher — failed named-B fidelity (16/50 no-lift) · revive if: —
- **G-0011** P-DEST-FF: destination feed-forward — prerequisite failed (leave-task-out R^2 < 0) · revive if: —
- **G-0012** P-SEL / P-ID: identity selection / identity given location at 7x7 — sim gate failed / nothing usable at 7x7 · revive if: —
- **G-0013** Pi <-> server hybrid execution — closed by the PI · revive if: PI reopens it
- **G-0014** E-0014 auxiliary privileged named-target position loss on the shared hidden state (LUPI-style) — D_0 = +0.02 [-0.03, +0.08] closed-loop switch increment; readout name-dependent but behaviour unchanged; same motor loss on/off · revive if: a target-conditioned architecture whose action path demonstrably reads the supervised variable (intervention test passes)
