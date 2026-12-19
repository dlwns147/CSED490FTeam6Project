**Choose A, with B’s completion-time curve as a secondary analysis.** Keep the approved 210-pair comparison, subject to endpoint consent and a revised cost check.

### Where the plans differ

The principal disagreement is what counts as winning D1.

- **A** measures overall success within equal robot time, including inference delays.
- **B** measures completions per minute, charging failures 60 seconds, with overall success as a safeguard.

They also differ on sample size, whether to retain full trajectories, and whether to verify affordability before registration.

### What settles the technical choice

`CHARTER.md` and `user_words.md` G-12, G-15 and G-17 together favor an overall success measure that incorporates deployment speed. G-16 approves 210 pairs. B changes the primary criterion and reduces the sample size without establishing that either change is necessary. Its final branch also omits the promised success safeguard.

The archived results in `experiments/E-0059/results/probes/p8.md` establish why endpoint consent matters.

| Robot-time allowance | Archived lead |
|---|---:|
| 14 seconds | +82.4 pp |
| 16 seconds | +61.4 pp |
| 20 seconds | +23.3 pp |
| 280 executed actions | +10.0 pp |

These are cell-weighted historical estimates. TurboVLA subsequently completed 152 of its 196 deadline misses. The result supports a deployment-speed hypothesis, while the practical relevance of exactly 14 seconds remains open.

Both plans correctly retain the recovered adapted TurboVLA. Its identity is supported by E-0059 p3, but replay reproduced only 17/20 rival and 16/20 own outcomes. Neither agreement forecast supports fresh performance predictions.

A needs one important correction. The p8 analyzer currently rejects unsuccessful episodes ending before 280 **actions**. A deadline-only experiment therefore requires a revised harness and analyzer with explicit truncation tests. Its affordability also remains unverified. Full traces already project to 8.2 GPU-hours on average and 25.4 board-hours under historical model error.

```plan
goal: "D1"
question: "Does our native Pi deployment achieve higher equal-family overall success than BC-adapted TurboVLA on fresh paired LIBERO-Plus Spatial cells within 14 seconds of robot time?"
theory: "G-17 makes deployment speed part of the comparison. Historical inference holds occupied 1.6% of our ticks and 68.4% of TurboVLA's. Native asynchronous dispatch should therefore permit earlier completion under a common clock. The effect depends strongly on the deadline and requires fresh board confirmation."
method: "none"
baseline: "Recovered Q-Pi40 BC-adapted FP32 TurboVLA on the Pi CPU, synchronous 12-action chunks. E-0059 p3 verifies checkpoint identity. Historical board success was 166/210 under the action allowance and 14/210 by tick 280, versus our current 187/210 under both scores."
measures: "Primary proposal is equal-family overall success across seven families at 280 robot ticks of 50 ms each. Report completion curves through 14 seconds, paired cluster intervals, inference holds and historical longer-window sensitivity. ask: 같은 초기 상태에서 시작해 추론 대기까지 포함한 14초 안의 전체 성공률로 D1을 판정하고 성공 또는 14초에 종료할까요? 이 경우 이후 280행동까지의 성공률은 기존 기록으로만 공개합니다. 아니면 움직이는 접시 과제처럼 실패에 60초를 부과한 분당 완료 건수를 주 지표로 하고 280행동 성공률 하락 여부도 함께 판정할까요?"
prediction: "Our deployment leads at the proposed deadline. Archived equal-family lead +82.41 pp at 14 seconds and +10.10 pp with the action allowance informed selection. No fresh magnitude forecast. Neither missed replay-agreement forecast is used as evidence."
steps:
- {id: S1, kind: "probe", does: "Keep both panels sealed. From existing p5 and p8 traces, recompute costs through first success or tick 280, including startup, full drawing, swaps, four-lane allocation, slow rates, historical model error and one score-blind whole-block retry. Evaluate the maximum 280 ticks per arm and 15 blocks of 14 pairs. Check R4 against recorded live delay variation, including one/two-tick transitions. No new rollouts or cutoff search.", advances: "design", branches: ["Conservative schedule including retry fits 8 GPU-hours and 23 board-hours with blocks at most 4 hours and replay suitable for screening -> S2", "Either budget fails or replay is unsuitable -> replan"], cost: "0 GPU-hours / 2 calls"}
- {id: S2, kind: "prereg", does: "Obtain endpoint consent and independently review the amended E-0059 registration. Freeze the deadline-only v2 revision, full drawing, ondemand governor, artifact hashes, keyed noise, paired snapshots and interruption rule. Start after ten settling waits at first observation. Credit native success through tick 280 inclusive, including holds. Specify valid tick-280 timeout separately from infrastructure abort and remove the full-action requirement for that timeout. Require truncation fixtures before opening dev70. Document 33 reused instructions, 159/180 previously encountered layouts and zero recorded exact confirmation-cell reuse. Freeze the 210-pair design and p8 conditional precision assumptions.", advances: "design", branches: ["14-second endpoint accepted and independent design review passes -> S3", "Throughput selected, deadline rejected or validity unresolved -> replan"], cost: "0 GPU-hours / 3 calls"}
- {id: S3, kind: "probe", does: "Validate revised harness and analyzer fixtures for success at ticks 279 and 280, exclusion after 280, hold success, valid timeout, premature termination and infrastructure abort. Only after fixtures pass, run rebuilt dev70 once per arm on common MuJoCo 3.8.1 using frozen R4 Pi delays. Score the deadline, completion curve, holds, first chunks, lifts and delivery failures. Keep panel210 sealed.", advances: "test", branches: ["Fixtures pass and valid overall deadline lead is in (0,100] pp within budget -> S4", "Fixture failure, tie, loss, invalid screen or exhausted budget -> replan"], cost: "≤8 GPU-hours including fixtures / 3 calls"}
- {id: S4, kind: "first_test", does: "Run panel210 once on the live Pi sequentially in 15 blocks of 14 pairs with alternating arm order. Apply the locked score-blind interruption rule within budget. Audit paired starts, dispatch, clock, trajectories, termination and success. Report equal-family overall difference, separate paired base-task and family cluster bootstrap intervals with 20000 draws, seed 20261201, two-sided 95%, completion curves through 14 seconds, family breakdowns, historical later successes and recorded weaker settings. Limit the claim to the selected deadline and deployments.", advances: "test", branches: ["Complete audited comparison and both lower bounds strictly positive, attainable maximum +100 pp -> stop", "Either lower bound nonpositive, incomplete comparison, budget exhaustion or audit failure -> replan"], cost: "≤23 board-hours including retry / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "Supersede the full-trace E-0059 proposal. Retain qualification work and keep both panels sealed until their respective gates pass."
failed_before: ["Q-Pi40 earlier head achieved +2.9 [−2.9,+8.6] pp against adapted TurboVLA, docs/PI_RESULTS.md.", "Full traces project 8.2 GPU-hours mean and 25.4 board-hours under historical model error, E-0059 p8.md.", "Recorded-delay replay agreement was 17/20 and 16/20, E-0059 p3.md."]
against: ["152/196 historical rival deadline misses later succeeded. Fourteen seconds has no independently established operational requirement, process/readings/E-0059-p8/reading.md.", "The current p8 analyzer rejects truncated unsuccessful trajectories. The deadline-only revision requires explicit validation.", "The governor changes delay quantization and trajectories. Fresh-cell transfer remains uncertain."]
alternative: "If throughput is selected, replan around a justified failure charge, explicit success safeguard in the final verdict, jointly calibrated precision, full-trajectory costs and a preregistered completion curve. The 70-pair design needs separate justification."
answer: "Pi 지연은 관측 후 행동 계산을 기다리는 시간입니다. 기존 보드 기록에서 TurboVLA는 전체 시간의 68.4%, 우리는 1.6%를 기다렸습니다. 이 장점을 반영하려면 같은 시간 안의 전체 성공률을 비교하는 것이 적합합니다. 다만 14초라는 기준은 과거 결과를 보고 선택했으므로 새 보드 평가로 확인하고, 시간을 더 주면 격차가 줄어든다는 사실도 함께 공개합니다."
undecided: "D1을 추론 대기를 포함한 14초 전체 성공률로 판정하고 그 시점에 종료할까요, 아니면 실패에 60초를 부과한 분당 완료 건수와 280행동 성공률 보호 조건으로 판정할까요? 전자는 S1의 비용 검증을 거쳐 210쌍 비교를 진행하고, 후자는 처리량 기준과 성공률 보호 조건을 함께 검증하도록 재계획합니다."
decided_by: "CHARTER.md G-12 and G-15 require audited overall board success against the strongest deployed baseline. user_words.md G-16 approves 210 pairs and G-17 requires speed to matter. E-0059 p8.md establishes deadline sensitivity, the full-trace budget problem and the analyzer change needed for truncation. process/readings/E-0059-p8/reading.md leaves the operating endpoint to the user."
```