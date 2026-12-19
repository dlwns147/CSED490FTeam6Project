# Main experiment: moving objects on the real Pi (decided 2026-12-19, before the new runs)
Question: when objects move, does a policy that answers in about 46 ms on the Pi do better than a VLA that needs 1.2 s on the same Pi?
- Same board, same 420 starts per policy: Object 100, LIBERO-10 100, Goal 120, Spatial 200. The target slides at 10 cm/s with random direction changes; each policy is charged the compute time measured on the Pi.
- Ours: the distilled head of the proposal (runs g167, g221, g210, g156 + g219; done). Rival: the released TurboVLA on the Pi CPU (Object done, g230; the other three are new, run with the same program as g230).
- Reported for every suite, whatever comes out: success, time to success, completions per minute (failure = 60 s), paired difference with a 95% interval over task x seed clusters; then the mean of the four suites.
- Expected from simulation on the same starts: LIBERO-10 69 vs 58, Goal 65 vs 57.5, Spatial 61.5 vs 60. Spatial is expected to be about equal in success.
- No suite is dropped after seeing its result. An episode is repeated only if the program or the connection fails.
- The comparison on still scenes (E-0059) runs after it, as a supporting result.
