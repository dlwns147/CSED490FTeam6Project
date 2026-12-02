**What changed.** Problem-discovery turned the two models' independent scans into a shortlist of seven low-cost diagnostic questions and removed several overclaims from the earlier draft; nothing new was measured, but our best single next check is now stated testably.

**Question.** Without proposing methods, which problems in the on-board instruction-grounding and deployment work are most worth testing next?

**Result.** The top question is whether changing only the object name on a state the robot reaches *after it has begun moving* redirects its next command. Next is a matched behavioral baseline of the π0.5 teacher and the larger 216-million-parameter TurboVLA baseline on the exact "crossed" trials (the named object sits in the other object's usual place), to see whether the name-following failure is shared across bigger models. The language gap is split into whether a person can even identify the intended command from a paraphrase versus whether small text models can.

**Why we think so.** In an active single-seed, not-yet-audited simulation the head starts toward the named object on 82 of 100 crossed trials but only 32 end in lifting it; on the real board its 8-step reset plans steer to the correct named object on 0.84 and 0.81 of paired instructions in the two layouts (a fixed-frame hardware replay). The closed-loop lift result is simulated, not deployed.

**What would prove it wrong.** If a prompt swap on the same reproduced state leaves the next command unchanged, the name no longer controls there; if repeated runs show board and simulation disagree only as much as a system disagrees with itself, there is no board-specific failure to chase.

**Disagreements.** One model treated board and simulation as equivalent; the other found 28 of 210 cells disagreed on a single run each — a sub-one-GPU-hour pilot resolves it. The claim that the crossed-cell failure is a hard ceiling is not established and was removed.

**Next.** Replay the first eligible post-reset decision under both names (≈ 1 GPU-hour if saved inputs survive), then run the teacher and 216M baselines on the crossed cells (≈ 2–4 GPU-hours, no training).

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
