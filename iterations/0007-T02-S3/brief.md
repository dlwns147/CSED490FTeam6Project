**What changed.** We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible.

**Question.** When a text selector chooses the wrong robot command, could a reader uniquely recover the intended command from the same wording and ten choices?

**Result.** We don’t know yet. The best selector recovered 79% of commands across 360 paraphrases, below the 95% threshold for board testing. Both models recommend asking readers to mark every compatible choice before giving their best answer. This separates a correct guess from a uniquely justified choice.

**Why we think so.** A reported board comparison found 30 successes in 30 trials with the intended command and 24 in 30 with raw paraphrases. That shows the command matters on those trials. The proposed explanations for selector errors rest on reasoning only.

**What would prove it wrong.** If readers uniquely recover the key from the wording on selector errors, missing scene information cannot explain those cases. If several choices still fit a clear image, readers should identify a valid referent for each.

**Disagreements.** One model included a glossary in the primary test and interpreted persistent image disagreement as label noise. The proposed comparison measures glossary assistance separately and checks suspected key errors against source records.

**Next.** Collect three blinded judgments per item, or 1,080 judgments, using zero graphics-processing-unit hours and zero board-hours. Verify image availability before the follow-up.

_Synthesis by codex, checked by claude._
