# LIBERO-PRO with a moving object (2026-12-19)
LIBERO-PRO (official files): new object appearance, reworded instruction, swapped positions; suites Spatial, Object, LIBERO-10; 10 tasks x 3 starts each = 270 episodes per policy. The target slides at 10 cm/s as in the proposal. Every policy waits its time measured on the Pi: ours 2 steps (0.1 s), TurboVLA 24 (1.2 s), SmolVLA 606 (30.3 s). No arm without delay.
The fourth LIBERO-PRO change (new task) is left out of this first pass: on still scenes ours 5, TurboVLA 4, pi0.5 4 percent.
Ours: the heads used for LIBERO-PRO before (t2_ours_para_t, t2_obj_dagger3bcall, t2_l10_dagger3bcall), trained with pi0.5 data under LIBERO-Plus changes; the two rivals are the released models.
Simulation first; then the same comparison on the real Pi. Every category is reported, also where ours fails (swapped positions were 0 to 1 percent on still scenes).

Real Pi (main): all three policies compute on the Pi; rounds of 90 starts per policy (round r = init state r), order ours, TurboVLA, SmolVLA. The report uses complete rounds only. SmolVLA: released checkpoint, fp32, PyTorch on the Pi CPU; its server reproduces the original policy exactly (difference 0.0 on a test input).
