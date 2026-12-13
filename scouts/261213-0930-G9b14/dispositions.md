# Dispositions — batch 261213-0930-G9b14 (G-9 research track: Goal P G-P3/G-P4/G-P5)
Round 1 (09:42):
| K | source | Codex R1 | Claude R1 | rule | next |
|---|---|---|---|---|---|
| K1 few-step flow student: sample-recoverable success; spare head compute to candidates vs steps | claude #1 | REJECT moderate (strawman-rival) | REJECT moderate (cannot-fail: slice-1 WIN occurs under pure outcome stochasticity; repair: per-decision branch-rollout separability AUROC vs random pick) | REJECT for design | author repair (clsr), then re-gate both |
| K2 joint arm-gripper timing in few-step policy | codex #1 | PARK strong (missing: exposure of native successes to an independent gripper redraw) | REJECT superficial (product arm is a policy no method deploys; G-0001 one-step gap -8.6 [-18.1,+1.0] includes 0; repair: ESP-style joint vs channel-summed energy score contest) | value split | both threads re-gate on value |
Round 2 (09:47):
- K2 value split re-gates: Codex PARK strong ("Separately predicted gripper timing is a published architectural choice ... still open: exposure"); Claude REJECT superficial ("neither outcome changes a decision ... No published or internal policy draws arm and gripper sequences independently"). Rule (value split): a decision left open clears value; Claude shows none depends on the answer and Codex names no decision either -> value not cleared -> NOT ADOPTED, stops.
- K1 last repair: re-gates by both running.
Round 3 (09:49, K1 last repair):
- K1: Claude R2 REJECT incremental ("the selector is KeyStone's published method ... only a choice among existing configurations survives"; power ~20% at the published 5-7 pp), accept_if empty -> NOT ADOPTED regardless of the Codex re-gate (recorded when it returns).
Batch result: 0 adopted.
- K1 Codex R2:  verdict: REJECT  class: incremental 
Round 4 (22:50, kit b74ed7c once-step: Claude value veto re-gated under the new rule, Claude only):
- K2 Claude R3: PARK moderate (value veto withdrawn: W-MoE arXiv:2612.11015 App. A.3 predicts the gripper with an independent binary head, so "no method deploys it" is refuted and the other gate's decision is live; missing: native-success exposure to an independent gripper redraw, >= 16 of 105 needed for a 15-pp effect). With Codex R2 PARK strong (same missing fact) -> both strong/moderate, PARK -> ADOPTED as PARK: C-0059, feasibility E-0045 (exposure replay, no product arm).
