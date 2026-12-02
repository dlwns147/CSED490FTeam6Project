# Preregistration — E-0029: does the paraphrase-trained head (E-0019) keep its gains without losses across all seven fresh families on the board?

- Type: poc (board, deployment retention). Head: t2_ours_para_t (E-0019 treatment, unchanged). Comparator: deployed BCall on the same 210 Q-Pi39 cells (g339; plus the contemporaneous 30 Language cells of g378).
- Design: all 210 fresh LIBERO-Plus Spatial cells (30 per family), init 0, seed 5000, one episode each, Pi 5 + Hailo-8L, E8 async, NFE4, measured delay, deployed text table (g339_names.json) — identical to Q-Pi39.
- Rule (family-stratified paired bootstrap, 20k, seed 20261201): **deployable** if equal-family success difference new − BCall has lower bound > −5 points AND no single non-Language family loses ≥ 4 cells net; **improved** if the lower bound > 0. Reported: per-family scores, discordant cells, Language family vs. E-0019's 29 / 30, failures before / after lift, decision latency.
- Budget ≈ 5 board-hours.
