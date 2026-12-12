# E-0031 — Board throughput and seed determinism (infrastructure; user directives D-016, D-017)

- Type: infrastructure (not a research claim; no value gate: the user asked for it directly, D-017).
- Goal 1 (seed): every stochastic source the policy uses is keyed by the run seed: the Pi flow-head noise (today `np.random.default_rng(0)` at server start, rt_gate/pi_policy_server.py:43, not keyed by the client seed), the client torch / numpy streams, GPU kernels in simulation (deterministic algorithms where available). Timing on the board stays real (deployment property) but is logged per decision.
- Goal 2 (board speed): board episodes take ~80-105 s (g339 / g380) while Pi compute is ~30 s per episode (~80 ms x ~400 decisions). Find where the rest goes (gs09 sim step + rendering, network round trip, waits, process start-up per job, env build) and cut it.
- Acceptance (each change must pass before it is kept):
  - A1 Seeded determinism in simulation: the same head, cell and seed run twice in sim gives identical outcomes and action traces (max abs diff <= 1e-5) on >= 20 cells; a different seed changes the noise.
  - A2 Board equivalence of any speed change: on a fixed 30-cell panel (15 Language + 15 Robot-init of E-0025's frozen cells), the faster pipeline's per-decision measured delay distribution (median / p95 steps) does not get worse, and success on the panel is within the board-vs-board reversal rate measured by E-0025 (Language 3-10%, Robot-init 10-17%); the protocol (async, 50 ms control step, same head / HEF) is unchanged unless the report names the change.
  - A3 Throughput: wall s / episode on that panel before vs after, same cells.
- Reported: time breakdown per episode (before / after), each Pi-side change (file, diff summary, backup path), determinism check outputs, A2 table.
- Budget: <= 6 board-h, <= 4 GPU-h. One board job at a time (D-006). Pi changes: back up originals on the Pi first; never print or commit Pi access values.
