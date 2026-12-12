```first_pass
first_pass:
  - question: "On crossed layouts, can a compact policy place the named object more reliably by identifying it before the arm moves and tracking that same object through approach? The competing design grounds the noun afresh at every replan. This tests Goal B, frontier rows 1–3."
    source: "Instruction Write-Back (arXiv:2612.14234, abstract) reports that π0.5 initially aimed at the named mug on every start, yet picked it only about half the time. In E-0021, π0.5 led BCall by 17 percentage points on named first lift and 10 on placement. Those gaps are against BCall. The deployed paraphrase head scored 187/210 on Plus Spatial (E-0029), and its crossed-Object deficit still needs to be established. E-0020 is on hold and does not establish that the student loses object identity."
    rival: "Instruction Write-Back shows that the current frame can retain enough language information to recover the target. Amplifying that information at every call raised named-mug picks from 50.8% to 94.2%. If fresh grounding suffices, a compact head trained to select the named object in each frame should match a head that carries identity forward. Fresh grounding can also correct a mistaken initial selection."
    test: >-
      Use paired crossed-Object starts with both noun assignments, held-out position swaps, and the official named-object placement predicate. First run the deployed paraphrase head and score initial approach, named first lift, and placement on the same episodes. Proceed only if correct initial approaches followed by wrong-object lifts account for a meaningful recoverable share of failed placements. Compare two students using identical training trajectories, object masks available only during training, encoder, flow head, and compute budget. One selects a target patch from the noun and current image at every call. The other selects it at reset, caches its appearance descriptor, and locates the matching patch in each new image before predicting actions. Both receive current visual and robot feedback. Include ordinary crossed-layout teacher-rollout distillation (C-0026) in the GPU screen. Carry the strongest eligible challenger and the deployed paraphrase head into the paired Pi 5 + Hailo-8L contest. Count placement over every assigned start, including initial misidentifications. Select persistent identity only if its paired placement gain over both baselines has a positive lower 95% task-cluster bootstrap bound at matched model bytes, p95 decision latency, and joules per decision. Otherwise retain the strongest cost-matched baseline. Named first lift and trajectories explain where the recipes differ. Cap the screen at 12 GPU-hours and the decisive comparison at 12 board-hours.
```

```searches
searches:
  - query: "robot manipulation object position shortcut swapped location language conditioned object centric action frames grounding pick place CLIPort PerAct disentangle what where object relative actions LIBERO"
    where: "Web search and arXiv"
    hits: ["arXiv:2611.32206 Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models"]
    open: "The teacher can use visual evidence after relocation. The paper leaves open whether a compact student should recover target identity from each new frame or carry it forward."
  - query: "after:2026-12-12 LIBERO object position swap grounded action transport policy robot instruction crossed layout Raspberry Pi"
    where: "Web search"
    hits: []
    open: "No eligible board comparison surfaced after the frontier refresh."
  - query: "after:2026-12-11 LIBERO-PRO object shortcut position action grounding target reaching equivariance distilled policy December"
    where: "Web search, with submission dates checked on arXiv"
    hits: ["arXiv:2612.14234 Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back", "arXiv:2611.39249 Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction"]
    open: "The December 9 write-back paper supplies the strongest fresh-grounding rival. The November steering paper uses an externally supplied target position."
  - query: "target object tracking first frame point tracks conditioned robot manipulation policy target object closed loop persistent target correspondence robot policy arxiv ATM track transformer target grounding"
    where: "Web search, author project pages and arXiv"
    hits: ["Point Policy: Unifying Observations and Actions with Key Points for Robot Manipulation", "arXiv:2401.00025 Any-point Trajectory Modeling for Policy Learning"]
    open: "First-frame correspondence followed by tracking is established. The open comparison is whether preserving the policy's own noun assignment improves executed placement enough to outweigh initial selection errors."

refs:
  - {id: "arXiv:2612.14234", title: "Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back", url: "https://arxiv.org/abs/2612.14234", checked: "2026-12-12"}
  - {id: "arXiv:2611.39249", title: "Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction", url: "https://arxiv.org/abs/2611.39249", checked: "2026-12-12"}
  - {id: "arXiv:2611.32206", title: "Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models", url: "https://arxiv.org/abs/2611.32206", checked: "2026-12-12"}
  - {id: "project:PointPolicy", title: "Point Policy: Unifying Observations and Actions with Key Points for Robot Manipulation", url: "https://point-policy.github.io/mfiles/paper.pdf", checked: "2026-12-12"}
  - {id: "arXiv:2401.00025", title: "Any-point Trajectory Modeling for Policy Learning", url: "https://arxiv.org/abs/2401.00025", checked: "2026-12-12"}

papers:
  - id: "arXiv:2612.14234"
    title: "Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back"
    date: "2026-12"
    result: "Named-mug picks rose from 50.8% to 94.2%. LIBERO-CF success rose from 11.4% to 22.8%, with a 4.05-point loss on original LIBERO."
    assumption: "The action expert reads visual features that already carry an instruction-dependent signal."
    endpoint: "Named mug picked on held-out starts, and separately, completed LIBERO-CF episodes."
    open: "Does preserving one initial identification beat repeated grounding on crossed-object placement at the deployed student's cost?"
    contradicts: ""
  - id: "arXiv:2611.39249"
    title: "Unlocking Hidden Skills of Generalist Robot Policies by Steering Them in the Right Direction"
    date: "2026-11"
    result: "Steering achieved 3.7–7.8 times base-policy success on held-out LIBERO tasks. The real Franka score rose from 32% to 79%."
    assumption: "A person or vision-language model supplies the target position used to choose a steering direction."
    endpoint: "Executed manipulation success on held-out LIBERO tasks and a real-arm score."
    open: "Can the board policy identify and retain the target well enough to realize the motor capability that external steering reveals?"
    contradicts: ""
```