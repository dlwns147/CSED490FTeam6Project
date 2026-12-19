# Why the swapped LIBERO-PRO scenes fail (our policy, target sliding at 10 cm/s, 2026-12-20)
Same start in the normal and the swapped scene (`render.sh`, read by `grasp_place.py`, pictures in `swap_failures.png`).
- Object, 6 of 6 tasks: the first grasp is 1.8-3.0 cm from the target's normal place and 15-39 cm from where the target is now; the hand closes on whatever lies there.
- Spatial task 0: the bowl is picked up, then carried to the plate's normal place, where the cookie box is now.
- LIBERO-10 task 4: the first mug (not moved) is placed; then the hand goes to the red mug, which stands where the yellow-white mug normally is.
- Earlier evidence: E-0021 (crossed object names).
- Training scenes keep each object at its normal place (demonstrations and labelled rollouts of the same suite), so place and object are not told apart.
