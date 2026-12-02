# Chapters

Newest first. A chapter is the iterations one digest summarizes. [← research status](../HISTORY.md)

<a id="chapter-1"></a>
## Chapter 1: Current chapter (no digest yet)

_iterations 1–7_

| # | Stage | What changed | → Next | Outcome |
|---|---|---|---|---|
| [0007](../iterations/0007-T02-S3/) | S3 hypotheses · T02 | We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible. | S1 | +C-0031,C-0032,C-0033,C-0034,C-0035,C-0036 |
| [0006](../iterations/0006-T01-S3/) ⚠ | S3 hypotheses · T01 | – | – | 1 synthesis rejected |
| [0005](../iterations/0005-S1/) | S1 diagnose | – | – | graveyard G-0014 |
| [0004](../iterations/0004-S2/) ⚠ | S2 find problems | Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably. | S1 | +C-0018,C-0024,C-0025,C-0026,C-0027,C-0028,C-0029,C-0030; 1 synthesis rejected |
| [0003](../iterations/0003-S5/) ⚠ | S5 adversarial review | – | S2 | – |
| [0002](../iterations/0002-S4/) ⚠ | S4 solution | – | S5 | +C-0019,C-0020,C-0021,C-0022,C-0023; 1 synthesis rejected |
| [0001](../iterations/0001-S3/) | S3 hypotheses | – | S7 | +C-0011,C-0012,C-0013,C-0014,C-0015,C-0016,C-0017 |

<details><summary><b>0007</b> · S3 hypotheses → S1 · T02 · brief</summary>

**What changed.** We can now distinguish a paraphrase that needs a scene image from one that remains ambiguous even when the objects are visible.

**Question.** When a text selector chooses the wrong robot command, could a reader uniquely recover the intended command from the same wording and ten choices?

**Result.** We don’t know yet. The best selector recovered 79% of commands across 360 paraphrases, below the 95% threshold for board testing. Both models recommend asking readers to mark every compatible choice before giving their best answer. This separates a correct guess from a uniquely justified choice.

**Why we think so.** A reported board comparison found 30 successes in 30 trials with the intended command and 24 in 30 with raw paraphrases. That shows the command matters on those trials. The proposed explanations for selector errors rest on reasoning only.

**What would prove it wrong.** If readers uniquely recover the key from the wording on selector errors, missing scene information cannot explain those cases. If several choices still fit a clear image, readers should identify a valid referent for each.

**Disagreements.** One model included a glossary in the primary test and interpreted persistent image disagreement as label noise. The proposed comparison measures glossary assistance separately and checks suspected key errors against source records.

**Next.** Collect three blinded judgments per item, or 1,080 judgments, using zero graphics-processing-unit hours and zero board-hours. Verify image availability before the follow-up.

_Synthesis by codex, checked by claude._

</details>

<details><summary><b>0004</b> · S2 find problems → S1 · brief</summary>

**What changed.** Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably.

**Question.** Without proposing methods, which problems in the on-board instruction-grounding and deployment work are most worth testing next?

**Result.** The top question is whether changing only the object name on a state the robot reaches *after it has begun moving* redirects its next command. Next is a matched behavioral baseline of the π0.5 teacher and the larger 216-million-parameter TurboVLA baseline on the exact "crossed" trials (the named object sits in the other object's usual place), to see whether the name-following failure is shared across bigger models. The language gap is split into whether a person can even identify the intended command from a paraphrase versus whether small text models can.

**Why we think so.** In an active single-seed, not-yet-audited simulation the head starts toward the named object on 82 of 100 crossed trials but only 32 end in lifting it; on the real board its 8-step reset plans steer to the correct named object on 0.84 and 0.81 of paired instructions in the two layouts (a fixed-frame hardware replay). The closed-loop lift result is simulated, not deployed.

**What would prove it wrong.** If a prompt swap on the same reproduced state leaves the next command unchanged, the name no longer controls there; if repeated runs show board and simulation disagree only as much as a system disagrees with itself, there is no board-specific failure to chase.

**Disagreements.** One model treated board and simulation as equivalent; the other found 28 of 210 cells disagreed on a single run each — a sub-one-GPU-hour pilot resolves it. The claim that the crossed-cell failure is a hard ceiling is not established and was removed.

**Next.** Replay the first eligible post-reset decision under both names (≈ 1 GPU-hour if saved inputs survive), then run the teacher and 216M baselines on the crossed cells (≈ 2–4 GPU-hours, no training).

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

</details>

⚠ = worth a second look (disagreement, kill, failed audit, rejected synthesis or claim, guard note, human input).
