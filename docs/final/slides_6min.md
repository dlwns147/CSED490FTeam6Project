---
title: "Fast and Robust VLA Policy on a $140 Edge Board: Distilling π0.5 for Raspberry Pi 5 + Hailo-8L"
subtitle: "최종 발표 6분 — 슬라이드 초안 (CSED490F, Team 6), 2026-12-20 기준. 대상: ML 연구자"
format: "--- 로 나눈 블록 하나 = 슬라이드 한 장. 본 슬라이드 7장 = 6:00, 그 뒤는 Q&A 백업"
---

<!--
흐름: 문제 (예시로) -> architecture design (왜) -> training design (왜) -> 결과 -> 분석 (빨라서인가?) -> 시연 -> 한계와 결론
1. Problem      : 보드 위 VLA 는 결정에 1-30 s. 움직이는 목표에서는 계산하느라 멈춘 사이 놓친다 (TurboVLA 예시 장면).
2. Architecture : NPU CNN encoder + CPU flow head + async chunking, 각 선택의 이유 한 줄씩. 32-47 ms.
3. Training     : π0.5 on-policy distillation + 다양한 상황의 teacher 시범, 이유 한 줄씩.
4. Result       : LIBERO-PRO + moving target 에서 더 많이, 더 빨리 성공 (실험 세팅 포함).
5. Analysis     : latency 맞바꾸기로 architecture 효과와 training 효과 분리.
6. Demo         : 같은 장면, 두 정책 나란히.
7. Limits + conclusion.

메모
- 그림: fig/ (g1-g3: python3 docs/final/make_figs_6min.py, g4 = main/swap/swap_failures.png, g5 = 시연 영상 장면, p1 = 같은 영상의 TurboVLA 쪽 15-20 s; f1-f5: make_figs.py).
- 영상: demo/demo_main_20s.mp4 (본 시연), 나머지 demo/*.mp4 예비.
- 숫자 출처: docs/proposal/results/main/pro_final/{summary,speed_summary,delay_summary}.txt, docs/PI_RESULTS.md, CHARTER.md §3.
- TODO: fig/arch.png head 박스 라벨 (옛 2.2M head -> 12M flow head). 보드 실물 사진.
- 이전 판 (12-18, gs09 에서 가져옴): old/slides_draft.md, old/slides_draft_en.md
-->

# 1. Problem: 보드 위 VLA 는 너무 느려서, 움직이는 물체를 놓친다 `0:00-0:50`

**배경:** VLA (vision-language-action) 정책은 강력하지만 GPU 서버가 필요. 로봇에 붙는 저가 edge 보드 (Raspberry Pi 5 + Hailo-8L NPU, 약 20만 원) 에 올리면:

| Policy | Params | Pi 5 에서 결정 1회 |
|---|---|---|
| π0.5 | 3.6B | 올라가지 않음 |
| SmolVLA | 450M | 30.3 s |
| TurboVLA | 216M | 1.2 s |

**예시 (TurboVLA, Pi 결정 시간 그대로):** "그릇을 집어 움직이는 접시에 놓아라" (접시 10 cm/s)

![문제 예시](fig/p1_problem_strip.png)

- 17.5 s: 그릇을 접시에 올림 (2.7 / 3 s, 성공 직전)
- 18.5 s: "computing, arm waits", 다음 결정을 계산하는 1.2 s 동안 팔이 멈춤 → 그 사이 접시가 12 cm 이동, 그릇이 떨어짐
- 결국 66 s 제한에 실패

**짧은 영상 (9 s):** [demo/problem_turbovla_9s.mp4](demo/problem_turbovla_9s.mp4)

**문제:** 보드 위에서 **50 ms 제어 주기 안에** 결정하면서 큰 VLA 의 능력을 유지하는 정책이 필요하다.

**멘트:** "보시는 건 TurboVLA 를 Pi 에서 실제로 걸리는 시간대로 돌린 장면입니다. 그릇을 거의 다 올려놨는데, 다음 행동을 계산하느라 1.2초 멈춘 사이 접시가 빠져나갑니다. 저희 목표는 이 보드 위에서 50 ms 안에 결정하면서도 큰 모델만큼 잘하는 정책입니다."

---

# 2. Architecture design: 보드에 맞춘 작은 정책 `0:50-1:50`

**보드의 제약마다 설계 하나씩**

![보드 제약과 설계](fig/a2_board_design.png)

**결과: 팔이 멈추지 않는다** (Pi 실측 결정 시간 기준)

![우리 vs TurboVLA 타임라인](fig/a3_timeline.png)

**멘트:** "보드의 제약마다 설계를 하나씩 맞췄습니다. NPU 는 int8 전용이고 모델이 클수록 느려서, 큰 CLIP 모델을 9.5M 짜리 작은 CNN 으로 증류해 10 ms 로 줄였습니다. 행동을 만드는 head 는 teacher 와 같은 flow-matching 방식으로 CPU 에 뒀고요. 마지막으로 NPU 와 CPU 를 병렬로 돌리고, 팔이 행동을 실행하는 동안 다음 계획을 계산합니다. 아래 그림처럼 TurboVLA 는 1.2초씩 멈추지만 저희 팔은 계속 움직입니다."

**발표자 메모:** 그림 출처 docs/proposal/fig_board_design.py (12M head 수치로 갱신, make_figs_6min.py). 세부 수치는 백업 A.

---

# 3. Training design: 큰 모델에게 배우기 `1:50-2:40`

**원칙:** 작은 student 가 teacher (π0.5) 를 따라 하되, student 가 **실제로 마주치는 상황**에서 배우게 한다.

| 설계 | 이유 |
|---|---|
| **On-policy distillation (DAgger):** student 가 직접 움직이고, student 가 간 상황마다 π0.5 가 정답 행동을 알려 줌 | 시범만 따라 하면, 조금 벗어난 순간부터는 배운 적 없는 상황이 됨. 그 상황에서의 정답을 직접 가르침 |
| **다양한 상황의 teacher 시범 추가:** 카메라, 배치, 겉모습이 바뀐 장면 + 같은 뜻의 다른 명령어 | 실제 환경은 학습 장면과 다름. teacher 가 그런 장면을 푸는 모습을 함께 보여 줌 |

**효과 (Pi 측정):** 시범만 따라 한 경우보다 4개 작업군 모두 **+9.5 ~ +20.8 pp**

**멘트:** "학습은 큰 모델 π0.5 를 선생님으로 한 증류입니다. 핵심은 학생이 직접 움직이고, 학생이 간 상황마다 선생님이 정답을 알려 주는 방식이라는 점입니다. 운전 연수처럼 실수한 그 자리에서 배우니까 시범만 보는 것보다 10~20점 높았습니다."

---

# 4. Result: 어려운 시험에서 더 많이, 더 빨리 성공 `2:40-3:30`

**실험 세팅**
- LIBERO-PRO (물체 겉모습 변경, 명령어 paraphrase) x Spatial / Object / LIBERO-10, 목표가 10 cm/s 로 이동. 정책당 180 episodes, 모든 정책이 같은 시작 상태
- 각 정책의 **Pi 실측 결정 시간**을 sim 에 delay 로 넣음 (ours 50 ms, TurboVLA 1.2 s, SmolVLA 30.3 s)
- 95% CI: task 단위 paired bootstrap

![LIBERO-PRO 결과](fig/g1_libero_pro.png)

| 180 episodes | **Ours 21.5M** | TurboVLA 216M | SmolVLA 450M |
|---|---|---|---|
| Success | **58.3%** | 51.1% | 16.1% |
| Median time-to-success | **6.8 s** | 23.3 s | 98.0 s |

| Paired Δ (ours − X), pp [95% CI] | all | Spatial | Object | LIBERO-10 |
|---|---|---|---|---|
| vs TurboVLA | +7.2 [−2.8, +17.2] | **+16.7 [+1.7, +31.7]** | +13.3 [−5.0, +31.7] | **−8.3 [−25.0, +10.0]** |
| vs SmolVLA | **+42.2 [+32.2, +52.2]** | +46.7 | +48.3 | +31.7 |

- 실제 Pi 재현 (ours, 같은 180): **119 / 180 (66%)**, sim 보다 높음 (원인 미확정, 백업 C)

**멘트:** "10배, 20배 큰 모델보다 많이 성공했고, 성공까지 걸린 시간은 3분의 1 이하입니다. 단 TurboVLA 대비 전체 차이는 CI 가 0 을 포함하고, 긴 작업인 LIBERO-10 에서는 뒤졌습니다."

---

# 5. Analysis: 빨라서 이긴 것뿐인가? `3:30-4:20`

**질문:** 이긴 이유가 architecture (빠른 결정) 인가, training (더 나은 정책) 인가?

**실험:** 두 정책의 latency 를 맞바꾸는 2x2 factorial, {ours, TurboVLA} x {50 ms, 1.2 s}, 실행 방식 통일

![지연 바꾸기](fig/g3_delay_split.png)

| 이동 목표 success (5/10/15 cm/s 평균) | 50 ms | 1.2 s |
|---|---|---|
| Ours | 64.4 | 60.8 |
| TurboVLA | 57.8 | 51.4 |

**분해: 실제 배치 조건의 gap +13.6 pp [+3.6, +23.9]**
- **학습 (policy) 효과**, latency 를 같게 맞춰도 남는 차이: +6.7 [−1.1, +14.7] @ 50 ms, **+9.4 [+1.4, +17.5] @ 1.2 s**
- **속도 (latency) 효과**, TurboVLA 를 50 ms 로 빠르게 하면: +6.4 pp
- 사전 예측 "latency 손해는 정지보다 이동에서 크다": −5.0 [−10.7, +0.6], 확인 안 됨

(속도 sweep 0 / 5 / 10 / 15 cm/s 그래프는 백업 D)

**멘트:** "두 해결책 중 무엇이 효과를 냈는지 보려고 latency 를 서로 맞바꿨습니다. 같은 속도로 맞춰도 저희가 앞섰습니다. 차이의 절반 이상은 학습, 나머지는 속도에서 왔습니다."

---

# 6. Demo: 같은 장면, 두 정책 `4:20-5:00`

**영상 (20 s):** [demo/demo_main_20s.mp4](demo/demo_main_20s.mp4) (전체 69 s: [demo/new_plate_moving_only_ours_succeeds.mp4](demo/new_plate_moving_only_ours_succeeds.mp4))
- Task: "pick up the black bowl on the cookie box and place it on the plate". Plate 는 10 cm/s 로 계속 이동, plate 위 3 s 유지 = 성공
- 왼쪽 ours (Hailo-8L + CPU), 오른쪽 TurboVLA (Pi CPU, 결정마다 1.2 s 정지)

![시연 연속 사진](fig/g5_demo_filmstrip.png)

**짚을 포인트**
1. 1 s: TurboVLA "computing, arm waits", 결정 동안 팔 정지
2. 4 s: ours 는 grasp 후 움직이는 plate 를 따라감
3. 8.2 s: ours 성공
4. 17 s (말로): TurboVLA 는 2.4 / 3 s 까지 갔다가 plate 가 빠져나가 실패, 66 s timeout

**예비 영상:** 둘 다 성공 [both_succeed](demo/new_plate_moving_both_succeed.mp4) · ours 실패 [ours_fails](demo/new_plate_moving_ours_fails.mp4) · 실제 보드 [성공](demo/new_board_bowl_moving_success.mp4) / [실패](demo/new_board_bowl_moving_failure.mp4)

**발표자 메모:** sim + Pi 실측 latency 주입 영상 (실시간 Pi 연결 아님). 영상의 "0.1 s" 는 2 control step 으로 넉넉히 잡은 설정, 본 결과는 50 ms (100 ms 로 돌려도 61.1%, summary.txt).

---

# 7. Limitations & conclusion `5:00-6:00`

**남은 문제: 물체가 아니라 위치를 외운다 (positional shortcut)**

![자리 바꾸기 실패](fig/g4_swap_failures.png)

- LIBERO-PRO 위치 바꾸기: 모든 정책 ~0%. 실패 trajectory 분석 결과, Object suite 6/6 task 에서 첫 grasp 가 target 의 **원래 자리** 1.8-3.0 cm 이내 (현재 target 에서는 15-39 cm)
- 원인: 학습 데이터에서 물체와 위치가 항상 함께 바뀜 → 둘을 구분할 신호가 없음
- 그 밖: LIBERO-10 (긴 작업) 열세, Pi vs sim 불일치 원인 미확정

**결론**

| 설계 | 무엇을 | 결과 |
|---|---|---|
| Architecture | NPU CNN encoder + CPU flow head + async chunking | 결정 32-47 ms, 팔이 멈추지 않음 (TurboVLA 대비 25배 빠름) |
| Training | π0.5 on-policy distillation + 다양한 상황의 teacher 시범 | LIBERO-PRO + 이동 목표에서 58.3% (TurboVLA 51.1, SmolVLA 16.1) |
| 분석 | latency 맞바꾸기 | 차이의 절반 이상은 속도가 아니라 정책 자체 (training) |

**다음 과제:** 물체와 위치를 분리하는 데이터 (counterfactual layout), 긴 작업

**멘트:** "정리하면, 보드에 맞춘 구조로 50 ms 안에 결정하고, on-policy distillation 으로 큰 모델의 능력을 옮겨서, 같은 보드 조건에서 더 큰 모델들보다 앞섰습니다. 그 이유의 절반 이상은 속도가 아니라 학습이었습니다. 남은 문제는 정책이 물체가 아니라 위치를 외운다는 점입니다. 감사합니다."

---

<!-- ========== Q&A 백업 (발표 시간 미포함) ========== -->

# 백업 A. Board profile [PI_RESULTS §1, CHARTER §3]

| Pi 5 + Hailo-8L | 값 |
|---|---|
| Decision latency (width-512 head) | median 32.4 ms, p99 42.6 ms |
| Decision latency (12M head, 현재) | median 46-48 ms |
| 30 min sustained | 41.9 → 41.7 ms, SoC ≤ 63.7 °C, no throttling |
| Energy / decision (SoC) | 0.42 J |
| Head 도 NPU 로? | ~25 ms vs CPU 16.6 ms → 기각 (CPU preprocessing 이 남음) |
| Encoder 후보 (NPU, ms/frame) | CLIP RN50 20.5, CLIP RN50x4 57.2, 증류 student 9.9 (cos 0.996) |
| NPU 시간 규칙 | CNN 은 compiled size 에 비례 ≈ 0.6 ms/MB (r = 0.998); ViT 는 더 느림 (DINOv3 117.7 ms/view) |
| Head width vs CPU 시간 (NFE 4) | 256 / 512 / 1024 / 2048 → 3.3 / 5.4 / 13.5 / 67.0 ms |
| Flow step 수 | NFE 2 는 10 cm/s 에서 −6.5 pp → NFE 4 사용 |

---

# 백업 B. On-policy distillation 효과 (Pi 측정) [PI_RESULTS §2]

![DAgger 효과](fig/f2_dagger.png)

| Suite | Demo-only BC | DAgger | Δ |
|---|---|---|---|
| Spatial | 52.0 | 61.5 | +9.5 |
| Object | 63.0 | 83.0 | +20.0 |
| Goal | 44.2 | 65.0 | +20.8 |
| LIBERO-10 | 52.0 | 69.0 | +17.0 |

- 교란 robustness 에서는 teacher rollout BC 가 DAgger 와 같거나 더 나음 (appearance 91.7 vs 81.7) → 교란 데이터는 teacher rollout 으로 수집 [README]

---

# 백업 C. Pi vs GPU sim 불일치 [pro_final/summary.txt]

| 같은 episodes | Pi | GPU sim | 비고 |
|---|---|---|---|
| Ours, 180 | 119 | 105 | discordant 22 vs 8, exact sign test p = 0.016 |
| Ours, LIBERO-10 60 | 35 | 25 | p = 0.031 |
| Ours vs GPU @ 100 ms | 119 | 110 | p = 0.12 |
| TurboVLA, 60 | 31 | 32 | 차이 없음 |

- Head weights 동일 (51 tensors). 알려진 차이: int8 NPU encoder vs float encoder, 가변 vs 고정 latency

---

# 백업 D. Speed sweep 과 latency swap 세부 [speed_summary.txt, delay_summary.txt]

![속도별 성공률](fig/g2_speed.png)

- Deployed 조건, 속도별 120 episodes: 이동 시 평균 gap +13.6 [+3.6, +23.9], 정지 대비 증가분 +6.1 [−3.1, +15.3] (속도에 따라 gap 이 커진다는 증거 없음)

| Success (%) | 0 cm/s | 5 | 10 | 15 |
|---|---|---|---|---|
| Ours 50 ms | 81.7 | 70.0 | 63.3 | 60.0 |
| Ours 1.2 s | 85.8 | 66.7 | 60.0 | 55.8 |
| TurboVLA 50 ms | 77.5 | 65.8 | 54.2 | 53.3 |
| TurboVLA 1.2 s | 73.3 | 55.0 | 52.5 | 46.7 |

- 실행 통일: 12-action chunk 실행 후 다음 결정 대기 (sync). Deployed ours (async chunk 8) 이동 평균 65.0 vs 여기 64.4, 거의 같음
- Ours 는 정지 목표에서 1.2 s 가 오히려 +4.2 [−0.8, +9.2], 설명 안 됨
- 1440 runs, 실패 0

---

# 백업 E. 이전 결과: LIBERO-Plus (정지 장면, 교란 7종) [PI_RESULTS §2]

| | Success | Decision |
|---|---|---|
| π0.5 3.6B (GPU sim) | 89.5 | 120 ms |
| Ours (Pi) | 84.8 | 79 ms |
| TurboVLA 216M (Pi, 같은 데이터로 재학습) | 79.0 (같은 cells 에서 ours 81.9) | 1.25 s |

- Paraphrase 학습: 바꾼 명령 24/30 → 29/30 (원래 명령 30/30) [E-0017, E-0019]

---

# 백업 F. 안 된 것들

| 시도 | 결과 | 해석 |
|---|---|---|
| Instruction 의 object name 을 따르나 | crossed-name 20쌍 중 1쌍만 전환 [E-0021] | positional shortcut, 7번 슬라이드와 일관 |
| 교란 여러 개를 head 하나에 mix | layout 46 vs 단일 66 [Q-Pi29] | int8 encoder 오차에 민감 |
| LIBERO-10 teacher recovery 구간 추가 | 58.1 / 60.0 / 58.1 [E-0032] | grasp 실패는 줄지만 (29 → 14) 뒤 단계로 이동 |
| Off-board instruction canonicalizer | 최고 79% (목표 95%) [E-0018] | policy 안에서 고치는 게 맞음 |
