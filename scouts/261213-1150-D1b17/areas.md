Request: D1 (a head that runs well on the Pi + Hailo on a harder benchmark than clean LIBERO-Spatial; board-measured success above the incumbent) with G-9 (Pi-class frontier, process/frontier.md "Goal P"). Theses T-1 name grounding, T-2 paraphrase robustness, T-3 board-vs-sim gap.
Measured baseline records:
- LIBERO-10 head t2_l10_dagger3bcall (sim, E-0032 audited hold, 105 Plus L10 cells): base 58.1, C (student-state pi0.5 labels) 60.0, R (labels + teacher recovery segments) 58.1; R-C -1.9 [-10.7,+7.1]; R-C +12.5 on tasks 2,3,7,8 vs -10.8 on the rest; recovery was 14.5% of R's draws.
- Spatial incumbent t2_ours_para_t: LIBERO-Plus Spatial board 187/210 vs prior 172/210 (E-0029, paraphrase training); remaining failures 23: Robot-init 9, Language 1, others 13 across 5 families.
- E-0027: pi0.5 solves 5 of 8 of BCall's board Robot-init failures (student-side gap). E-0021: crossed Object, pi0.5 vs BCall named first lift +17 pp.
- Pi decision 27-32 ms (HEF encoder ~8.8 ms/frame, head ~26.6 ms at NFE 4).
Do not re-propose: recovery DAgger mixes (E-0032), paraphrase training (E-0029, done), Hailo calibration recipes (batch 12), candidate selection at the head (batch 14 K1), arm-gripper factorization (batch 14 K2), more seeds or larger runs of earlier tests.
- E-0042 p0 (code reading): the head's inputs are only 2 time frames (request tick and the tick before) of 2-camera image features and 8-d state, plus the instruction; no longer history, no progress / stage signal, no action-prefix input.
- Batch 15 (not adopted): teacher-value targets for on-policy distillation (over the 12 GPU-h cap); information-acquisition behaviour (decision-free).
Do not re-propose also: teacher-value distillation targets (batch 15 K1), information-acquisition behaviour (batch 15 K2), dynamic-task release mechanisms (batches 9, 10, 13, 16).
Wanted: a mechanism for a measured deficit on a harder benchmark (LIBERO-10 / Plus L10 / PRO), a rival with an opposite prediction on our units, the strongest eligible comparator at matched Pi cost, a cheap decisive first test (<= 12 GPU-h sim, readable within 4 h).
