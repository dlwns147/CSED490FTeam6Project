```gaps
gaps: []
```

Stage 1 returned no entries. Stage 2 supplied a stronger rival for Robot-init and a useful distinction for LIBERO-PRO, but neither yielded a decisive experiment on the deployed student.

- **Row D · Distillation and Robot-init.** A teacher could use recent execution history to select a coherent action chunk, then distill that choice into the student. The counterexample is that the teacher could gain just by selecting higher-quality actions. On the LIBERO-Plus LIBERO-10 Robot-init split, history-aware TeV scored 75.6%, while TACO, which ranks candidates by estimated training-data density, scored 77.1% at the same four-candidate budget. TeV led on the seven-family average. A board gain over ordinary teacher-rollout BC would therefore leave both explanations viable. E-0027 also identifies teacher rescues against BCall, while E-0029 leaves the corresponding rescues for the stronger paraphrase-trained head unknown. [TeV, Tables 1 and 3](https://arxiv.org/html/2609.39038v1)
- **Row H · LIBERO-PRO.** The literature map reports 52.6% target reaching and 40.8% task success after PSG on Object Position. E-0021 measures a different event: the first object lifted was the named object in 22/100 crossed scenes for π0.5 and 5/100 for BCall. Neither result establishes how often the deployed head reaches the correct object and then loses it before placement on the same PRO starts. Without that overlap, a gain from transformed replay could come entirely from reaching the right object more often. It would leave the proposed post-reach mechanism unresolved. [Seeing Is Not Reaching](https://arxiv.org/abs/2611.32206) · [ECT](https://arxiv.org/abs/2609.39971)

```leads
leads:
  - "D — The missing comparison is which Robot-init failures of the current head admit a successful teacher continuation from the student's visited state. Teacher success from reset answers a different question."
  - "H — The missing quantity is the current head's paired count of correct reaches followed by failed placements on official PRO Position starts. The crossed-Object first-lift audit cannot supply it."
```

```searches
searches:
  - query: "robot flow policy distillation distinguish mode coverage from incompatible action chunks matching temporal consistency between replans held-out imitation policy teacher robot LIBERO temporal consistency action modes"
    where: "Web search, checked against the authors' arXiv paper, Tables 1 and 3"
    hits: ["arXiv:2609.39038 Looking Back to Move Forward: Temporal Verification for Generative Robot Policies"]
    open: "The overall ranking reverses on Robot-init. The paper does not establish whether a single deployed student can inherit the benefit of ranking multiple teacher candidates."
refs:
  - id: "arXiv:2609.39038"
    title: "Looking Back to Move Forward: Temporal Verification for Generative Robot Policies"
    url: "https://arxiv.org/html/2609.39038v1"
    checked: "2026-12-12"
papers:
  - id: "arXiv:2609.39038"
    title: "Looking Back to Move Forward: Temporal Verification for Generative Robot Policies"
    date: "2026-09"
    result: "TeV scored 79.8% on the seven-family average versus 76.0% for TACO and 73.2% for base π0.5. On Robot-init, TeV scored 75.6%, TACO 77.1%, and base π0.5 72.3%."
    assumption: "The verifier can access recent observations and actions and rank four candidate chunks per decision."
    endpoint: "Executed success in simulation on the LIBERO-10 portion of LIBERO-Plus, covering 2,519 task instances."
    open: "Transfer of candidate selection into a single-sample student at matched Pi latency and energy."
    contradicts: ""
```

The PSG figures come from the supplied literature map. I could not verify current-head teacher rescues, paired post-reach failures on PRO, or Pi latency and energy for a distilled verifier from the available evidence.