# Results behind the proposal figures
Object moving at 10 cm/s (random direction changes); the belt lets go once the gripper closes. `raw/` = episode files copied from gs09 `/SSD/dl_imp_vla/rt` (2026-12-19); `python3 summary.py` recounts everything (`summary.txt`). All counts match the figures.

| Figure number | Raw run | Count |
|---|---|---|
| Fig. 1, 5a: ours 83% on the Pi (Object) | `raw/g167/piobjdag2_*` | 83/100 |
| Fig. 1, 5a: TurboVLA 53% on the Pi (Object) | `raw/g230/pituboobj_*` | 53/100 |
| ours on the Pi: LIBERO-10 / Goal / Spatial | g221 / g210 / g156 + g219 | 69/100, 78/120, 123/200 |
| TurboVLA at Pi speed, simulation: Object / LIBERO-10 / Goal / Spatial | g182 / g220 / g206 / g121 (`turbocpu_*`) | 113/200, 104/200, 92/160, 120/200 |
| TurboVLA without delay, simulation | g183 / g220 / g206 / g183 (`turbo0_*`) | 146/200, 124/200, 89/160, 130/200 |

Limits
- The 83% was measured with the larger head (46-47 ms per decision). The 32 ms head was measured on the Pi on Spatial only (61.5%, equal to the larger head), so "ours 32 ms, 83%" in Fig. 5a joins two heads.
- TurboVLA here is the released checkpoint. It was run on the Pi on Object only; the other suites are simulation with its Pi delay.
- Without any delay TurboVLA reaches 73% on Object against our 85% (simulation), so part of the lead is skill, not speed.
