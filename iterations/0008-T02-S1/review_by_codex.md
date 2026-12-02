**Prefer A.** It directly addresses C-0029 (whether a human can uniquely recover the intended robot command from a paraphrase) and includes the comparison needed to tell whether a scene image helps. [INFER] B contributes a useful test of how the selector ranks commands, but its main inference would treat a language model’s reading error as evidence that the wording lacks information. [INFER] Confidence in the design preference is high. Human recoverability remains unmeasured. [OBS:prev/synthesis.md]

## Candidate A

**Fatal flaws.** None identified. A reader can guess the benchmark key while judging that two commands fit. A preserves that distinction by locking the compatible set before the forced choice, and it leaves unsupported disagreements unresolved. [INFER]

**Evidence problems.** The reported baselines match the results log. E-0017 (the board comparison of instruction wording) recorded 30 successes on 30 cells with the intended command and 24 on the same 30 cells with raw wording, one trial per cell per condition. E-0018 (off-board selection among ten commands) reported 79% exact recovery on 360 paraphrases against a 95% threshold for board testing. [OBS:context/latest_results.md] The log gives aggregate scores and names the scoring script. A’s proposed item-by-item comparison assumes the original predictions can be retrieved. Confirm that they can be matched to the exact items, or reproduce the original score before using the comparison. [INFER]

**Fixable weaknesses.** Specify human annotators, recruitment, and time per judgment. Three judgments on each of 360 items require 1,080 judgments before controls or image review. If the same three people rate every item, uncertainty intervals clustered by task describe variation across tasks conditional on those readers. A broader claim about readers requires an assignment and analysis that capture reader variation. [INFER] For an item with several initial alternatives, credit unique image-assisted resolution only when the visible evidence eliminates **every** alternative. Eliminating one can still leave two commands compatible. [INFER]

**Unique value.** A gives fresh readers the same screened items in both the text-only and image-assisted conditions. That measures how often fresh readers converge even without an image. Its paired striped-bowl controls also test both outcomes of interest: one visible stripe can resolve the reference, while two striped bowls can preserve both interpretations. The latter directly tests whether the instrument can detect C-0035 (an omitted distinction that persists in a clear scene). [INFER]

**Clarity.** Define “key” as the benchmark’s intended command. Label the image result as applying to items where readers independently identified the same alternative **and** a suitable image was available. Report that count alongside the full 360-item denominator so a reader can see how much of the panel the result covers. [INFER]

## Candidate B

**Fatal flaws.**

1. **The model-reader study cannot establish human recoverability or a ceiling for text methods.** Different models can all misread the same decisive phrase. They can also agree on the key by guessing the more familiar command when two choices fit. Checking humans only near a model-defined boundary misses confidently shared errors. The proposed panel can measure those models’ performance, but its claimed partition of every selector error into “ambiguous” or “recoverable” is invalid. [INFER]
2. **The image comparison confounds the image with a second reading.** B selects items for initial disagreement or multiple compatible answers and compares fresh image readers against those original judgments. Unanimous sole-key recovery is already zero on the selected items by construction. Some fresh text-only readers could converge on the key as well. Without that comparison, the increase cannot estimate the image benefit predicted by C-0031 (scene facts resolve an ambiguous reference). [INFER]
3. **The saved-error analysis cannot distinguish the three mechanisms it claims to diagnose.** A fixed-embedding gain can support C-0032 (the original scoring rule misses a command distinction). A lexical association alone does not establish C-0033 (equivalent object descriptions disrupt selection), and an inverse choice alone does not establish C-0034 (the selector confuses target and landmark roles). Those cases need matched wording edits or verified role-reversal pairs. A precise null bounds the tested scoring rule only. [OBS:knowledge/claims.jsonl] [INFER]

**Evidence problems.** B reports $62.55 spent, while the supplied budget record lists $64.4501. [OBS:STATE.yaml] The results log documents aggregate selector scores and a two-camera rerender for a different object study. It does not establish that embeddings were retained, that re-encoding takes minutes, or that at most 120 paraphrases will qualify for image review. Treat these as feasibility checks and cost scenarios. [OBS:context/latest_results.md] [INFER] Likewise, an ambiguity rate on 360 off-board items cannot by itself attribute either policy’s failures on the separate 30-cell board panel to ambiguity. [INFER]

**Fixable weaknesses.** B predicts low reader agreement for omitted detail, although readers who independently identify the same two valid commands can agree perfectly. Score agreement on the complete compatible set separately from agreement on the forced choice. [INFER] For the rescoring test, specify which tasks and items can enter training. “Leave-task-out” and the existing 240-item training and 120-item test split impose different restrictions unless their membership is verified. [INFER]

**Unique value.** Retain the held-out comparison between the original ranking and one prespecified alternative using identical frozen embeddings and all ten candidate commands. The proposed synthetic case, where only the alternative score recovers the key, checks that the analysis can detect the effect it seeks. Recovery on verified human-resolvable errors would justify a narrow claim about information available to that readout. [INFER]

**Clarity.** B uses “held-out” for both the 360 items outside the board panel and the later 120-item test set. Name each denominator wherever an accuracy is reported. Its board summary also presents an interval as a range of outcomes. E-0006 (the board comparison with TurboVLA) reported a **+2.9 percentage-point** difference in favor of the deployed small policy across 210 cells, with an interval from −2.9 to +8.6 points. [OBS:context/latest_results.md]

## Head-to-head judgment

Use A’s human text panel and fresh text-only comparison for the image follow-up. Together they can distinguish a justified unique answer, a visually resolved alternative, and two interpretations that survive inspection of the scene. Retain B’s fixed-embedding comparison as a secondary diagnostic once human judgments and prediction records are available. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "Model-reader failure cannot establish human non-recoverability or a text-only ceiling."
    - "Selection on initial disagreement confounds the image benefit without fresh text-only readers."
    - "Saved substitutions and inverse choices cannot distinguish the claimed selector mechanisms."
fabrication_suspected:
  A: []
  B: []
```