# p2 part 1: 10 recorded cells re-run in simulation

Adapted TurboVLA: local FP32 ONNX graph (sha256 7c55fc26...) on gs09 CPU, text features from the RELEASED text encoder (the fine-tuned one is lost), Pi compute time replaced by seeded draws from the 667 board-measured times (median 1198 ms -> 24-25 control steps). Ours: t2_ours_para_t in simulation, delay 2, async, E 8. Same harness, init 0, seed 5000 as the stored rows.

| cell | family | base task | stored board TV: ok / t / lift | re-run TV: ok / t / lift / decisions / mean delay | stored board ours: ok / t / lift | re-run ours (sim): ok / t / lift | stored BCall sim (other head) ok |
|---|---|---|---|---|---|---|---|
| 15 | Backg | between_the_plate_and_the_ramekin | 1 / 516 / 433 | 1 / 504 / 425 / 14 / 24.2 | 1 / 76 / 50 | 1 / 78 / 51 | 1 |
| 615 | Camer | next_to_the_ramekin | 0 / 880 / None | 0 / 863 / 575 / 24 / 24.3 | 1 / 111 / 65 | 1 / 111 / 66 | 1 |
| 1002 | Langu | between_the_plate_and_the_ramekin | 1 / 230 / 176 | 1 / 245 / 171 / 7 / 24.1 | 1 / 74 / 51 | 1 / 78 / 53 | 1 |
| 2169 | Light | from_table_center | 0 / 880 / 178 | 1 / 289 / 175 / 8 / 24.4 | 1 / 97 / 49 | 1 / 97 / 49 | 1 |
| 1725 | Objec | between_the_plate_and_the_ramekin | 1 / 474 / 115 | 1 / 247 / 114 / 7 / 24.1 | 1 / 79 / 49 | 1 / 79 / 48 | 1 |
| 297 | Robot | next_to_the_ramekin | 0 / 883 / 436 | 0 / 864 / 433 / 24 / 24.3 | 0 / 282 / 62 | 1 / 182 / 63 | 0 |
| 1397 | Senso | between_the_plate_and_the_ramekin | 1 / 474 / 397 | 1 / 248 / 175 / 7 / 24.1 | 1 / 115 / 47 | 1 / 120 / 84 | 1 |
| 173 | Backg | on_the_ramekin | 0 / 880 / None | 0 / 864 / 401 / 24 / 24.3 | 0 / 282 / None | 0 / 282 / None | 0 |
| 185 | Backg | on_the_ramekin | 0 / 880 / None | 0 / 862 / None / 24 / 24.2 | 0 / 282 / 157 | 0 / 282 / 68 | 0 |
| 797 | Camer | on_the_ramekin | 1 / 294 / 141 | 0 / 861 / 106 / 24 / 24.2 | 1 / 97 / 43 | 1 / 95 / 44 | 1 |

Outcome agreement with the stored board row: adapted TV 8/10; ours 9/10.
adapted TV: stored successes 5, re-run successes 5 of 10
ours: stored successes 7, re-run successes 8 of 10