```gaps
gaps: []
```

**Drop the first-pass proposal to select teacher demonstrations by the student’s ability to finish the episode.** Stage two establishes damage on LIBERO-10. One 12M head scored 62.9% on the board against 81.0% for π0.5 in simulation on the same cells. Recovering 15 percentage points would close about 83% of that reported difference. The record gives neither the corresponding score for the current `t2_ours_para_t` head nor the number of episodes in which changing a successful first subtask could rescue the final outcome. E-0029 shows why the head matters. Paraphrase training shifted failures from after lift toward before lift on LIBERO-Plus. [Observations, line 7](stage2/observations.md#L7) · [E-0029, line 23](stage2/observations.md#L23)

The first-pass comparison also missed a direct precedent and a stronger rival. FutureBridge-OPD already executes teacher guidance and uses the student’s subsequent trajectory to decide whether to learn from it. TILDE trains on recoveries executed by the teacher from student-visited states. A selector could beat the proposed correction-label baseline simply by supplying more useful recovery trajectories, even if teacher and student agree on which successful handoff they prefer. That result would leave the choice between prefix selection and recovery training unresolved. [FutureBridge-OPD](https://arxiv.org/abs/2608.01953) · [TILDE](https://arxiv.org/abs/2610.25376)

**Lead worth retaining.** The decision that distinguishes the accounts is whether two teacher prefixes from the *same start*, both satisfying the first subgoal, exchange rank when control passes from teacher to student. The relevant quantity is the gain in final student success from that choice, weighted over **all** starts and scored on independent continuations. E-0027 found a whole-episode outcome flip even after fixing seed delivery. Published branching experiments also found that single continuations inflate apparent selection gains. I could verify neither the frequency of rank reversals nor enough eligible starts to support a 15-point gain within 12 GPU-hours. That leaves feasibility open. [E-0027, line 19](stage2/observations.md#L19) · [Selectable Headroom](https://arxiv.org/abs/2610.37196)

```searches
searches:
  - query: "imitation learning choose expert candidate actions by learner rollouts student continuation cost to go coaching learner rollouts LOLS robot policy distillation expert labels manipulation"
    where: "Web search; checked primary arXiv records"
    hits: ["arXiv:2608.01953", "arXiv:2610.25376"]
    open: "Student-continuation validation and teacher-executed recovery are established alternatives. Their equal-budget comparison on native LIBERO-10 handoffs with the deployed head remains unverified."
  - query: "LIBERO Plus Long teacher student continuation rollout ranking teacher action candidates student success best of N policy distillation long horizon December 2026 pi0.5 LIBERO verifier preference"
    where: "Web search; checked primary arXiv records"
    hits: ["arXiv:2610.37196", "arXiv:2612.14407"]
    open: "Independent continuation scoring and mixed teacher–student rollout training both have direct precedents. Neither result establishes a teacher–student handoff rank reversal on the project’s cells."

refs:
  - {id: "arXiv:2608.01953", title: "Look Ahead Before You Distill: Future Trajectory Validation of Teacher Guidance for Agentic On-Policy Distillation", url: "https://arxiv.org/abs/2608.01953", checked: "2026-12-12"}
  - {id: "arXiv:2610.25376", title: "TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models", url: "https://arxiv.org/abs/2610.25376", checked: "2026-12-12"}
  - {id: "arXiv:2610.37196", title: "Selectable Headroom: How Much Best-of-N Can Gain in World Action Models and Where to Find It", url: "https://arxiv.org/abs/2610.37196", checked: "2026-12-12"}
  - {id: "arXiv:2612.14407", title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers", url: "https://arxiv.org/abs/2612.14407", checked: "2026-12-12"}

papers:
  - id: "arXiv:2608.01953"
    title: "Look Ahead Before You Distill: Future Trajectory Validation of Teacher Guidance for Agentic On-Policy Distillation"
    date: "2026-08"
    result: "FutureBridge-OPD gained 16.6 points over vanilla on-policy distillation and 7.6 over TCOD on average."
    assumption: "A student continuation after a short teacher intervention reveals whether that intervention supplies useful supervision."
    endpoint: "Benchmark performance across ALFWorld, WebShop and ScienceWorld with a Qwen3-32B teacher and Qwen3-1.7B student."
    open: "Whether alternative physically successful handoffs reverse rank across continuation policies."
    contradicts: ""
  - id: "arXiv:2610.25376"
    title: "TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models"
    date: "2026-10"
    result: "Teacher-executed recovery and on-policy supervision improved performance by up to 4.1× over behavioral cloning. Automated intervention more than doubled recovery-trajectory collection speed relative to human monitoring."
    assumption: "Training has access to a teacher that can intervene and execute corrective trajectories."
    endpoint: "Executed performance on three real-world manipulation tasks; recovery-data collection speed."
    open: "Whether spending the same collection budget on student-selected teacher prefixes improves full-episode LIBERO-10 success."
    contradicts: ""
  - id: "arXiv:2610.37196"
    title: "Selectable Headroom: How Much Best-of-N Can Gain in World Action Models and Where to Find It"
    date: "2026-10"
    result: "With 17 continuations, an in-sample oracle retained 52–66% of the original estimated gain from selecting native samples. A learned selector raised success from 62.6% to 69.8% on tasks excluded from selector training."
    assumption: "The simulator can restore a branch point and score candidates under held-out continuations."
    endpoint: "Candidate-selection gain across four world action models and two benchmarks; executed episode success for the learned selector."
    open: "Whether the identity of the continuation policy changes which successful multi-action handoff is preferable."
    contradicts: ""
  - id: "arXiv:2612.14407"
    title: "Physical-Action Distillation: Learning VLA Policies from Heterogeneous Black-Box Teachers"
    date: "2026-12"
    result: "A teacher-to-student rollout curriculum reached 90.4% LIBERO-Long success in the reported open-source-student setting."
    assumption: "The teacher supplies executable physical actions, and training can collect experience under both policies."
    endpoint: "Executed LIBERO-Long success by teacher, student and rollout schedule; a separate held-out LIBERO-Plus evaluation."
    open: "The reported comparison varies who generates training states. It does not measure whether the teacher and student prefer different handoffs from the same start."
    contradicts: ""
```