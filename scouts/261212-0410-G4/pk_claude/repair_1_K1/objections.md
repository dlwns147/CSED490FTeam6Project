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
