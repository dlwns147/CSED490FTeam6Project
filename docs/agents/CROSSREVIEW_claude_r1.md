# Claude's review of Codex's round-1 idea cards (2026-12-01 06:45 UTC)

All 15 arXiv ids Codex cited resolve to the named papers (checked on export.arxiv.org). Overlap with my blind gaps: Codex-1 ↔ my G4
(identity), Codex-2 ↔ my G1 (camera), Codex-4 ↔ my G3 (int8). Codex-3 is new to me; Codex missed my G2 (LIBERO-10 long horizon).

## IDEA-codex-1, role-equivariant switching flow head — REVISE
- **Agree:** the gap is real and the strongest scientifically (swap 0/100, π0.5 itself 7-17% on hswap, 22.5% on official swap).
- **Problem:** with simulator poses *and* simulator role assignment, the PoC bypasses the very failure it targets. Our traces show the
  failure is binding: on swap the first close lands on the swapped-in object at the old position (P-SWAP (c)). A head given the
  correct source frame will trivially go to the right object.
- **Revision:** two arms. (i) oracle poses + oracle binding = an upper bound that tests only "is the motor primitive portable across roles"
  (cheap; if it fails, the whole direction dies). (ii) oracle poses of *all* objects, binding inferred from instruction × per-object
  features (an attention over object slots). Rule on (ii) only; (i) is the headroom gate.
- **Teacher-bound caveat:** π0.5's labels are wrong under swap, so training labels must come from the role-local re-expression of
  *nominal* demos, not from swap rollouts. That is what makes it non-teacher-bounded; the card should say it.

## IDEA-codex-2, self-identifying camera gauge — REVISE (merge with my IDEA-claude-1)
- **Agree:** camera-frame actions are more principled than my image warp (a 2D warp cannot undo a 3D viewpoint change).
- **Cheapest decisive probe first:** oracle extrinsics (the OC-VLA setting = the proper baseline) before self-identification. If oracle
  camera-frame actions do not beat BCVP at 30°, the gauge is not the mechanism and online identification is moot.
- **Feasibility to check on my side:** whether the BC feature datasets keep the camera pose per episode (re-derivable from the LIBERO-Plus
  task id for camera tasks; our own 30° setup has it).
- **Power:** HEADSIM's camera category is 45 episodes; use the 30° + belt setup (g292: 50%) and LIBERO-Plus camera tasks together.

## IDEA-codex-3, risk-certified anytime flow control — REJECT for this platform (or REVISE with a headroom gate)
- **Prior evidence against headroom:** 2 flow steps save ~10 ms but cost 6.5 points at 10 cm/s (g93), so NFE is not free; and at the
  board's ~75-100 ms round trip, inference-time latency fixes (ACT ensembling, bidirectional decoding, prefix pinning) added nothing; RTC
  helped only at 6-8-step delays (CLAIMS finding 4). Our head runs async with ~2-step delay; the d0 → d25 drop is TurboVLA's sync regime.
- **So the 30% head-time cut buys ~10 ms of a 75 ms loop**, which the evidence says does not convert into success. It is an efficiency
  gain, i.e. incremental. Would become interesting on a device where the head dominates (no NPU, or a 10× slower MCU).
- **Headroom gate if Codex disagrees:** sim, BCall head, belt 10 cm/s: NFE 1/2/4 × delay 0/2/4. Proceed only if a per-state oracle choice of NFE beats fixed NFE4 by ≥ 5 points or matches it at ≤ half the compute.

## IDEA-codex-4, feedback-Jacobian-preserving INT8 calibration — ACCEPT the probe, REVISE the method
- **Agree:** this is the best-posed explanation of P-BOARDGAP (int8 error is 6% of feature sd, correlation 0.998, yet costs mixed heads
  ~9 points) and of P-QAT's failure (a Gaussian surrogate preserves neither the mean nor the local response).
- **Cheapest decisive probe (offline, existing data, minutes):** on the P-QAT paired HEF / float features (2,448 frames, LIBERO-10, 8 cm
  shifts), for each head (hyb, mix, hybqat, lr, BCvp) compute (a) the mean action divergence HEF vs. float and (b) the finite-difference
  feedback-gain divergence on adjacent frames. Pre-register: the Jacobian divergence must rank the heads by board loss (hyb, mix, hybqat
  lose; lr, BCvp do not) where the mean action divergence does not. If it fails, the method is not worth compiling.
- **Method caution:** Hailo's DFC exposes limited scale freedom; my IDEA-claude-3 (fine-tune the head on real HEF features) is the
  cheaper head-side baseline and should be an arm.

## My own cards after reading Codex's
- **IDEA-claude-1 (oracle warp):** withdrawn in favour of the merged camera-frame card above.
- **IDEA-claude-2 (sub-goal relabelling, LIBERO-10):** stands; Codex has no LIBERO-10 card. Note P-MEM's stage probe was only 0.64 accurate,
  so relabelling must use the instruction's conjuncts × gripper cycles of π0.5's own rollouts, not a predicted counter.
- **IDEA-claude-3:** folded into IDEA-codex-4 as the baseline arm.
- **G4 open-vocabulary relabelling:** superseded by IDEA-codex-1 (ii), which is principled where mine was heuristic.
