**What changed.** We narrowed the diagnosis to one audit that can show whether the original evaluation counted correct choices as errors.

**Question.** In E-0018 (the off-board text-selector evaluation), did a mismatch between the benchmark’s intended command, the model’s original choice, and the saved records make any correct choices look wrong?

**Result.** Both models recommend reconstructing the scores item by item for all four selectors. The best reported selector, bge-base, matched the intended command on 79% of 360 held-out paraphrases in its reported run, against a 95% threshold for board testing. The audit also checks the 30 board-panel paraphrases separately.

**Why we think so.** The results log reports aggregate scores. The proposed diagnosis is based on reasoning alone, and we don’t know yet whether independent records of the original choices survive. The cheapest check is to inventory the archived outputs, candidate lists, and scoring records.

**What would prove it wrong.** Complete reconstruction with zero falsely recorded errors would rule out record mismatch as a source of apparent errors in these runs.

**Disagreements.** One model favored complete coverage from the start. The other favored beginning with a subset and expanding if it found a defect.

**Next.** Inventory and reconstruct the records, with up to two hours of elapsed time as a planning estimate, zero graphics processing unit hours, and zero Raspberry Pi time.

_Synthesis by codex, checked by claude._
