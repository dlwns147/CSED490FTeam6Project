```first_pass
first_pass: []
```

**Frontier B, row 1.** The board evidence identifies a deployment problem for new instructions, but it does not yet identify which language failure a new method should fix. E-0017 found six recoverable failures when the earlier head received canonical wording in place of raw paraphrases. The promoted paraphrase-trained head already succeeds on 29/30 Spatial Language cells. The larger deficit is on Goal/LIBERO-10 rewordings, where Q-Pi28 reports 65% board success against 90% for π0.5. That comparison changes both the policy and the execution platform. It leaves open how many of those same failures the promoted head would recover from canonical wording.

The published rivals change the interpretation of that deficit. SimVLA 2.0 found that a randomly initialized token table beat a full pretrained text encoder on LIBERO-Para, while a pretrained table did best on object-only rewordings. ParaVLA demonstrated that decoupling text from control can preserve success on a selected paraphrase set, and CoBoVLA already tested discrete instruction codes. These results make **the recoverable loss on the intended deployment path** the deciding quantity. [SimVLA 2.0, Table 21](https://arxiv.org/html/2611.39682v1) · [ParaVLA, Table 4](https://arxiv.org/html/2608.02497v1) · [CoBoVLA, supplement S10](https://arxiv.org/html/2611.22395v1)

The missing baseline is a paired rollout of the promoted head on the same Goal/LIBERO-10 tasks and starts, with canonical and held-out wording both encoded on the Pi. Count rescues and regressions separately, and measure fresh-instruction latency and energy as well as per-decision cost. A substantial excess of canonical rescues would establish room for an on-board text method. If both wordings fail on the same starts, the teacher gap alone gives little reason to change the text encoder. This is a baseline prerequisite, not a proposed research entry.

```searches
searches:
  - query: "LIBERO-Para object synonyms language encoder paraphrase action training robot language robustness compact text encoder paraphrase distillation robot policy"
    where: "Web search of arXiv and author papers"
    hits: ["arXiv:2603.28301 LIBERO-Para", "arXiv:2611.39682 SimVLA 2.0", "arXiv:2611.22395 CoBoVLA"]
    open: "The papers compare lexical perturbations, text components, and discrete instruction codes. None establishes the recoverable wording loss of the promoted Pi head."
  - query: "robot policy sentence encoder paraphrases language conditioned imitation learning paraphrase unseen synonyms train language embeddings action equivalence CLIP language distillation LIBERO"
    where: "Web search of proceedings and author project pages"
    hits: ["Language-Conditioned Imitation Learning for Robot Manipulation Tasks"]
    open: "Earlier language-conditioned imitation work does not supply a matched LIBERO-Para deployment comparison."
  - query: "ParaVLA LIBERO-Para official arxiv language grounding paraphrase canonical nearest matching success object synonyms"
    where: "arXiv and ACL Anthology via web search"
    hits: ["arXiv:2608.02497 Grounded Semantic Re-Binding for Robust Instruction Generalization in Vision-Language-Action Models", "arXiv:2603.28301 LIBERO-Para"]
    open: "ParaVLA reports selected-set and full-benchmark success separately. Its cached T5 path leaves fresh-instruction cost on the Pi open."
  - query: ["after:2026-12-11 LIBERO-Para language robustness paraphrases text encoder robot policy", "after:2026-12-11 \"LIBERO-Para\" on-device paraphrase text encoder robot Raspberry Pi"]
    where: "Date-filtered web search through the frontier refresh date, 2026-12-12"
    hits: []
    open: "No qualifying newly dated Pi comparison surfaced."

refs:
  - {id: "arXiv:2603.28301", title: "LIBERO-Para: A Diagnostic Benchmark and Metrics for Paraphrase Robustness in VLA Models", url: "https://aclanthology.org/2026.emnlp-main.101/", checked: "2026-12-12"}
  - {id: "arXiv:2608.02497", title: "Grounded Semantic Re-Binding for Robust Instruction Generalization in Vision-Language-Action Models", url: "https://arxiv.org/html/2608.02497v1", checked: "2026-12-12"}
  - {id: "arXiv:2611.22395", title: "CoBoVLA: Decoupling Language from Action with Discrete Codes for Robust and Interpretable Robot Manipulation", url: "https://arxiv.org/html/2611.22395v1", checked: "2026-12-12"}
  - {id: "arXiv:2611.39682", title: "SimVLA 2.0: Instruction-Conditioned Control without Language Pretraining", url: "https://arxiv.org/html/2611.39682v1", checked: "2026-12-12"}

papers:
  - id: "arXiv:2608.02497"
    title: "Grounded Semantic Re-Binding for Robust Instruction Generalization in Vision-Language-Action Models"
    date: "2026-08"
    result: "Table 4 reports ParaVLA at 92% canonical and 91% selected-paraphrase success. Full LIBERO-Para success is 72.51%, against 73.60% for π0.5."
    assumption: "An instruction can be encoded once with T5 and reused across control steps."
    endpoint: "Closed-loop LIBERO-Goal success for canonical and selected rewordings, plus a separately reported full LIBERO-Para evaluation."
    open: "Whether a Pi-resident text path preserves this separation at matched fresh-instruction latency and energy."
    contradicts: ""
  - id: "arXiv:2611.22395"
    title: "CoBoVLA: Decoupling Language from Action with Discrete Codes for Robust and Interpretable Robot Manipulation"
    date: "2026-11"
    result: "Contextual object synonyms alone yield 78.2% success. Combined with action rewordings they yield 68.8–73.3%."
    assumption: "Canonical step codes provide a reference for separating instruction interpretation from downstream execution."
    endpoint: "Executed LIBERO-Para success by paraphrase type, compared with agreement on canonical step codes."
    open: "Whether predicting discrete codes beats a continuously conditioned paraphrase-trained head with both text paths running at matched Pi cost."
    contradicts: ""
  - id: "arXiv:2611.39682"
    title: "SimVLA 2.0: Instruction-Conditioned Control without Language Pretraining"
    date: "2026-11"
    result: "Table 21 reports 60.12% overall with the random table and 42.25% with the SigLIP2 text encoder. On object-only rewordings, the SigLIP2 table scores 77.61% versus 74.52% for the random table."
    assumption: "The text-component comparison tests the value of pretraining within the authors' policy and training regime."
    endpoint: "Executed LIBERO-Para success overall and by action, object, and compositional rewording."
    open: "Whether the object-only advantage survives with a paraphrase-trained head and a fresh instruction encoded on the board."
    contradicts: ""
```