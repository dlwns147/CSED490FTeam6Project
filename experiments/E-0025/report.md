- 2026-12-12 exec_6: launch.sh rsync->tar via docker exec, guard via docker exec; code hash f2fc78db...1e66 (calls/prep_5.md)

## PI note (2026-12-12 19:15): close withdrawn
- A 19:00 close as UNSCORABLE (audit_2 class D: "npu=0, CUDA -> GPU simulation") was withdrawn. All 180 g380 files carry pi_ms (Pi round-trip timings, 67-88 ms totals), the same header shape as the promoted board run E-0029 (also npu=0, dev cuda): the scene simulates on a GPU host and the Pi serves the policy. Recheck sent to the auditor (calls/audit_2/recheck_1, output audit_2r.md); close after its verdict.

## PI close (2026-12-12 19:20)
- Outcome: HOLD (audit_2 recheck audit_2r.md: pass, hold; the deployment-identity finding withdrawn, Pi service shown by pi_ms in 180/180 episodes).
- Board result: Language minus Robot-init = 0 / +1 / +4 placements (seeds 5101/5207/5349), mean +1.67 [-3.50, +6.84]; neither directional gate met. Reversal rates Language 3.3-10%, Robot-init 10-16.7%; delay median 1 step, p95 2.
- Claims: C-0042 and the original C-0027 observation preserved; no status change.
- Kit note: a board run should log a Pi-side request id joined to the loaded checkpoint (issue 261212-1851-project-fc1d).
- Cleanup: gs09 rt/g380 to be removed in the next cleanup pass (D-019) once results/ here are confirmed complete.
