- 2026-12-12 exec_6: launch.sh rsync->tar via docker exec, guard via docker exec; code hash f2fc78db...1e66 (calls/prep_5.md)

## PI close (2026-12-12 19:00)
- Outcome: UNSCORABLE for the registered Pi comparison (audit_2: pass false, class D). All 178 checked episode headers record npu=0 and CUDA: g380 ran as GPU simulation on gs09, not on the Pi. The "5.3 board-h" earlier in Now was wrong; no board time was spent.
- Kept as a simulation result only: across three CUDA BCall repeats of the frozen LIBERO-Spatial panels, Language minus Robot-init = 0 / 1 / 4 placements (mean +1.67, paired-seed t95 [-3.50, +6.84], df 2); sim reversal rates Language 3.3-10%, Robot-init 10-16.7%.
- Claims: C-0042 and the original C-0027 observation stay as they were (no board evidence added).
- Process gap: the launcher/finalizer accepted sim episodes as fresh_board_repeats; future board runs must require deployment identity (npu=1, Pi host) in scoring. Reported as a kit issue.
- Downstream: E-0031 A2 used these "board" reversal rates as its tolerance; they are sim rates. E-0031 must set the board tolerance from a real board repeat instead.
- Cleanup: gs09 run copy rt/g380 to be removed in the next cleanup pass (D-019) once the results/ files here are confirmed.
