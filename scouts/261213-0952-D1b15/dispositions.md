# Dispositions — batch 261213-0952-D1b15 (D1 harder benchmark)
Round 1 (10:03):
| K | source | Codex R1 | Claude R1 | rule | next |
|---|---|---|---|---|---|
| K1 teacher-value targets vs action labels (L10 on-policy distillation) | claude #1 | REJECT strong (strawman-rival) | REJECT moderate (strawman-rival: label-noise/selection rival; AggreVaTe best-of-5 teacher chunk would tie V) | REJECT for design | author repair (clsr), then re-gate both |
| K2 student learning to acquire teacher's information | codex #1 | PARK moderate (paired-world feasibility census) | REJECT incremental (peripheral: positive V follows by construction; follow-on board contest 21-26 board-h > 12 cap) | value split | both threads re-gate on value |
Round 2 (10:06):
- K2 Claude value re-gate: REJECT incremental ("Decision-free by derivation ... eleven pairs on starts C already completes ... fire WIN while adding 0 of C's 42 natural failures") -> value not cleared -> NOT ADOPTED (Codex value re-gate recorded when it returns).
- K1 repaired (last repair); re-gates: Claude running, Codex after its K2 re-gate.
- K2 Codex value re-gate:  verdict: PARK  class: moderate 
Round 3 (10:09, K1 last repair):
- K1: Codex R2 REJECT strong (budget: 12.6 GPU-h before Stage A, 15.4-16.8 GPU-h with Stage A continuations, > 12 cap; pool charging), accept_if empty. Claude R2 PARK moderate with accept_if (charge PAD-lite V's teacher seconds; register total from measured t; stop before Stage B if > 12). Rule: after the last repair adoption needs accept_if from both -> NOT ADOPTED.
- Open (both): whether teacher-value targets beat teacher-action labels, teacher-filtered labels and best-of-5 teacher chunks for L10 on-policy distillation at a cost that fits 12 GPU-h.
Batch result: 0 adopted.
