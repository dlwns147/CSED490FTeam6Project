# Objections to K1 (round 1; Codex value gate, quoted)

**K1.** FastOPD samples the robot observation from its dataset and queries the teacher at a student-generated *denoising* state. Its 59.6% Long result leaves open what teacher correction on student-visited *robot* states would recover. Consider a student that places the first object successfully but ends with its wrist partly obscuring the basket. That earlier motor error can make the stage harder to decode from student features than from teacher features on the same image. It can also cause a return to the first object precisely at the boundary. A privileged completion bit can prevent the return and recover success. All three observations fit compounding error. Conversely, a small linear-probe gap leaves open whether the action head uses the available cue. [FastOPD, Algorithm 1, steps 3–5](https://arxiv.org/html/2610.02832) · [Authors’ method and release status](https://fastopd.github.io/)

The oracle also needs a valid definition of *wrong subgoal*. For “put both the alphabet soup and the tomato sauce in the basket,” either object can go first. An oracle that enforces the demonstrator’s order supplies a plan as well as a completion signal. Published work already supplies stage-specific prompts and explicit subinstructions on these tasks. The consequential open comparison is whether a deployable student learns more from stage supervision or from teacher corrections at the states its own actions produce. [NS-VLA, Appendix A.1, Table 4](https://arxiv.org/html/2603.09542) · [MAP-VLA, §IV-E](https://arxiv.org/html/2511.09516)

```gate
  - id: K1
    verdict: REJECT
    class: strong
    pattern: association-as-mechanism
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'LIBERO-10 long-horizon failure subtask boundary state aliasing memoryless policy history repeats first subtask analysis' and 'few-step flow matching policy one step fails multimodal states long-horizon distillation mode averaging robot 2026'. Live search added fully observable LIBERO-10, oracle subtask progress, privileged distillation and robot-state covariate shift."
    nearest: "FastOPD, arXiv:2610.02832, Algorithm 1 steps 3–5 and §4. MAP-VLA, arXiv:2511.09516, §IV-E. NS-VLA, arXiv:2603.09542, Appendix A.1 Table 4. Internally G-0001, adaptive NFE withdrawn, and E-0014/G-0014, privileged named-target auxiliary loss retired."
    shown: "FastOPD holds dataset context fixed during the student flow update. MAP-VLA and NS-VLA already use stage information. G-0001 measured NFE1 minus NFE4 at −8.6 points [−18.1, +1.0], without a boundary contrast. G-0014 found a name-dependent readout with a closed-loop switch increment of only +0.02 [−0.03, +0.08]."
    open: "At fixed deployment cost and teacher-query budget, does distilling an observable completion cue improve LIBERO-10 board success beyond teacher correction on student-visited robot states, starting from the same transfer baseline?"
    reason: "Earlier drift can obscure the completed subtask, produce the probe gap and wrong-object returns at boundaries, and make an oracle bit valuable. The rival can therefore meet the entire WIN rule. Five hundred paired starts across ten tasks do not establish the claimed 3-point task-cluster SE. The packet supplies neither paired task effects nor the number of valid, order-unambiguous boundaries."
    contribution: "A board advantage for deployable stage supervision would justify spending teacher queries on completion cues. An advantage for robot-state correction would direct those queries to recovery behavior."
    repair: "Make that matched method comparison primary, with FastOPD-style flow supervision common to the arms. Score valid alternative task orders. Keep oracle recovery as a diagnostic and intervene on the learned stage signal to establish that the deployed action path uses it, as G-0014 requires for revival. A boundary correlation also leaves G-0001's timing-matched revival condition unmet."

```


# Round 2 (Codex re-gate of your repair 1, quoted)

### K1

My earlier objection was that “earlier drift can obscure the completed subtask.” The revision answers it with “π0.5 runs in sim until the first predicate is satisfied, then the base student takes over.” That removes prior student motor error **at that handover**. The “order-free vector … of BDDL goal predicates” also resolves the soup-first versus tomato-first objection. Using a common FastOPD base correctly distinguishes flow-state supervision from teacher correction on student-visited robot states. Dropping G-0001 resolves its revival objection. [FastOPD, Algorithm 1](https://arxiv.org/html/2610.02832) · [NS-VLA, Appendix A.1](https://arxiv.org/html/2603.09542)

My earlier objection that “a small linear-probe gap leaves open whether the action head uses the available cue” is partly answered by “flipping ĉ at handover states switches the approached object.” Concatenation lets the head ignore ĉ. A successful flip would establish that the action path responds to the input, addressing G-0014’s revival condition. It would still leave open how much that path contributes to **ordinary board success**. A concrete rival can meet all four WIN conditions. The base student can make a target-selection error on clean handovers, while accumulated motor errors cause most full-episode failures. Dense predicate labels can improve the encoder’s visual features and recovery behavior enough for S to beat R by eight points. S can then have both a good probe and a head that switches objects when fed an inconsistent predicate. All four observations can coexist with drift as the main source of the original deficit. ProgVLA makes this rival credible: its training-time progress objectives alone move Long from 85.1 to 88.6. [ProgVLA, Table 2 and Appendix B.4](https://arxiv.org/html/2605.28231)

**The decision rule can choose the losing recipe.** The revision says board success “is read only if handover diagnostic (a) passes.” A student could perform well at clean handovers and benefit substantially from completion supervision after its own imperfect placements. The gate would stop before training S. More directly, KILL sends queries to recovery states even when **S beats R by eight points** if the flip rate is low. That outcome favors deploying S and revising the explanation. Equal query counts make S versus R a meaningful comparison of two training recipes. They do not establish the claimed cause, since the arms change both the distribution of action labels and the provision of predicate supervision.

Two feasibility objections also survive. The public book-in-caddy task has exactly one goal predicate. Its first satisfaction terminates the task, so it contributes **zero** incomplete handovers under the proposed rule. Twenty handovers on each of ten tasks is already impossible as written. Also, Step 0 measures the task-to-task variation of *student minus teacher*, while the interval needs the variation of *S minus R*. For ten clusters and an 8-point observed effect, the stated approximation requires a paired SD below about **11.2 points** for the interval to exclude zero. Adding LIBERO-90 tasks changes the population being judged. The proposed 17–18 GPU-hours also exceeds the charter’s 12-hour cap. [LIBERO book-in-caddy task, `:goal`](https://raw.githubusercontent.com/Lifelong-Robot-Learning/LIBERO/master/libero/libero/bddl_files/libero_10/STUDY_SCENE1_pick_up_the_book_and_place_it_in_the_back_compartment_of_the_caddy.bddl)


```gate
  - id: K1
    verdict: REJECT
    class: strong
    pattern: association-as-mechanism
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused the prior LIBERO-10 boundary, memory and robot-state correction searches and the FastOPD, MAP-VLA, NS-VLA, G-0001 and G-0014 records. New search: robot policy predicate completion bottleneck, progress-conditioned actions, student DAgger, LIBERO, ProgVLA. Checked the released BDDL goal for handover eligibility."
    nearest: "ProgVLA, arXiv:2605.28231, Table 2 and Appendix B.4. FastOPD, arXiv:2610.02832, Algorithm 1. Internal E-0014/G-0014, privileged auxiliary target retired after a +0.02 closed-loop switch increment [−0.03, +0.08]."
    shown: "Progress supervision can improve Long without a deployed progress input. A successful flip would show that the revised head reads its completion input. The book-in-caddy task has zero eligible incomplete handovers under the registered rule."
    open: "At fixed teacher queries and deployment cost, which complete recipe wins on LIBERO-10 board success? How much of any S advantage requires its predicted completion input during ordinary rollouts?"
    reason: "Dense supervision can improve visual recovery while clean-state target errors, good probe accuracy and sensitivity to a flipped input all coexist with drift. The early stop suppresses the deployment comparison, and KILL can allocate queries to R after an observed eight-point board win for S."
    contribution: "A decisive board comparison would allocate the fixed training budget to the winning recipe in either direction. The functional-use result would determine which explanation for that win is justified."
    repair: "Let board S−R decide deployment in either direction independently of handover and flip results. If claiming the input caused the gain, isolate its contribution from shared encoder learning at fixed action-label distribution. Scope handovers to eligible tasks, assess precision for the actual paired contrast, and fit the 12 GPU-hour cap or obtain approval."

```

This is the last repair round: after it the verdict stands.
