# Recheck of your E-0025 audit: deployment identity

Your blocking finding (class D) reads `"npu": 0` and `dev: cuda:N` in the episode headers as proof that g380 ran as GPU simulation instead of the Pi. The PI disputes the reading with these facts, which you can check in the packet copies under `recheck_1/`:

1. In this rig the LIBERO scene always simulates on a GPU host; the policy (`args.policy == "pi"`) is served by the Pi 5 + Hailo-8L over the network through a jump host (`args.jump_ghost`, `args.pi`). `npu` is a client-side flag for local NPU emulation, not for whether the Pi served the actions.
2. Every g380 episode file carries `pi_ms`, the per-decision Pi round-trip times (e.g. ~16 / 19 / 25-46 / 67-88 ms stage timings in `pi_ms[i]`), the same structure and magnitudes as the audited, promoted board run E-0029 (g379), whose headers also say `"npu": 0`, `dev: cuda:1`.
3. `recheck_1/header_compare.txt` shows one header and the first six `pi_ms` rows from g379 (E-0029) and from g380 (E-0025).

Decide: does g380 count as a fresh Pi repeat under the registered rule? If `pi_ms` is not sufficient proof of Pi service, name the exact field or record that would be, and say whether its absence blocks or only weakens the result. Then redo the verdict. End with the audit block in the same format as before.
