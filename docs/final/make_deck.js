// Builds docs/final/final_6min.pptx from docs/final/slides_6min.md content (figures in fig/, videos in demo/).
// Run: NODE_PATH=<dir with pptxgenjs> node docs/final/make_deck.js
const path = require('path');
const pptxgen = require('pptxgenjs');
const D = __dirname, F = n => path.join(D, 'fig', n), V = n => path.join(D, 'demo', n);
const FONT = 'Malgun Gothic';
const NAVY = '1B2A41', OURS = '257DE0', TV = 'F47230', GREEN = '009E73', GREY = '666666', LIGHT = 'F2F5F9', TXT = '1F1F1F';

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.33 x 7.5
pres.title = 'Fast VLA Policy on Raspberry Pi 5 + Hailo-8L';
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };

const W = 13.33, M = 0.5;
function content(title, sub) {
  const s = pres.addSlide();
  s.background = { color: 'FFFFFF' };
  s.addText(title, { x: M, y: 0.3, w: W - 2 * M, h: 0.7, fontFace: FONT, fontSize: 30, bold: true, color: NAVY, margin: 0, isTextBox: true });
  if (sub) s.addText(sub, { x: M, y: 0.98, w: W - 2 * M, h: 0.4, fontFace: FONT, fontSize: 15, color: GREY, margin: 0, isTextBox: true });
  return s;
}
function img(s, file, x, y, w, ratio) { s.addImage({ path: F(file), x, y, w, h: w / ratio }); return y + w / ratio; }
function txt(s, t, o) { s.addText(t, Object.assign({ fontFace: FONT, fontSize: 15, color: TXT, margin: 0, valign: 'top', isTextBox: true }, o)); }
function stat(s, x, y, w, big, label, color) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 1.35, fill: { color: LIGHT }, line: { color: LIGHT }, rectRadius: 0.1 });
  txt(s, big, { x: x + 0.15, y: y + 0.12, w: w - 0.3, h: 0.7, fontSize: 32, bold: true, color, align: 'center', valign: 'middle' });
  txt(s, label, { x: x + 0.15, y: y + 0.82, w: w - 0.3, h: 0.45, fontSize: 13, color: GREY, align: 'center' });
}
function table(s, rows, o) {
  const data = rows.map((r, i) => r.map(c => ({ text: String(c), options: { bold: i === 0, fill: { color: i === 0 ? NAVY : (i % 2 ? 'FFFFFF' : LIGHT) }, color: i === 0 ? 'FFFFFF' : TXT } })));
  s.addTable(data, Object.assign({ fontFace: FONT, fontSize: 13, border: { type: 'solid', pt: 0.5, color: 'D0D5DD' }, valign: 'middle', margin: 0.06 }, o));
}

// 0. Title
{
  const s = pres.addSlide(); s.background = { color: NAVY };
  txt(s, 'Fast VLA Policy on a $140 Edge Board', { x: 0.8, y: 1.9, w: 11.7, h: 1.1, fontSize: 38, bold: true, color: 'FFFFFF' });
  txt(s, 'π0.5 를 Raspberry Pi 5 + Hailo-8L 로 증류: 50 ms 안에 결정하는 21.5M 정책', { x: 0.8, y: 3.25, w: 11.7, h: 0.6, fontSize: 20, color: 'CADCFC' });
  txt(s, 'CSED490F 최종 발표 · Team 6', { x: 0.8, y: 5.6, w: 11.7, h: 0.5, fontSize: 16, color: 'CADCFC' });
  s.addNotes('제목 슬라이드.');
}

// 1. Problem
{
  const s = content('보드 위 VLA 는 너무 느려서, 움직이는 물체를 놓친다', 'VLA 는 강력하지만 GPU 서버가 필요하다. 로봇에 붙는 저가 보드 (Pi 5 + Hailo-8L, 약 20만 원) 에 올리면?');
  // decision time cards
  const cards = [['π0.5 · 3.6B', '올라가지 않음', 'B4B4B4'], ['SmolVLA · 450M', '30.3 s', 'B4B4B4'], ['TurboVLA · 216M', '1.2 s', TV]];
  cards.forEach(([n, v, c], i) => {
    const x = M + i * 4.15;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 3.95, h: 1.05, fill: { color: LIGHT }, line: { color: LIGHT }, rectRadius: 0.1 });
    txt(s, n, { x: x + 0.2, y: 1.68, w: 3.6, h: 0.35, fontSize: 14, color: GREY });
    txt(s, v, { x: x + 0.2, y: 2.0, w: 3.6, h: 0.55, fontSize: 26, bold: true, color: c });
  });
  txt(s, 'Pi 5 에서 결정 1회에 걸리는 시간', { x: M, y: 2.68, w: 6, h: 0.3, fontSize: 11, color: GREY });
  txt(s, '예시: TurboVLA 를 Pi 결정 시간 그대로, "그릇을 집어 움직이는 접시(10 cm/s)에 놓아라"', { x: M, y: 3.1, w: 12.3, h: 0.35, fontSize: 15, bold: true });
  img(s, 'p1_problem_strip.png', M, 3.5, 9.0, 3.571);
  txt(s, [
    { text: '17.5 s ', options: { bold: true } }, { text: '그릇을 접시에 올림 (성공 직전)', options: { breakLine: true } },
    { text: '18.5 s ', options: { bold: true, color: 'C0392B' } }, { text: '다음 결정 계산에 1.2 s 정지 → 그 사이 접시가 12 cm 빠져나가 그릇이 떨어짐', options: { breakLine: true } },
    { text: '→ 66 s 제한에 실패', options: { bold: true } }
  ], { x: 9.75, y: 3.5, w: 3.1, h: 2.6, fontSize: 14, paraSpaceAfter: 8 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 6.25, w: W - 2 * M, h: 0.8, fill: { color: NAVY }, line: { color: NAVY }, rectRadius: 0.1 });
  txt(s, '목표: 보드 위에서 50 ms 제어 주기 안에 결정하면서, 큰 VLA 만큼 잘하는 정책', { x: M + 0.3, y: 6.25, w: W - 2 * M - 0.6, h: 0.8, fontSize: 18, bold: true, color: 'FFFFFF', valign: 'middle' });
  s.addNotes('보시는 건 TurboVLA 를 Pi 에서 실제로 걸리는 시간대로 돌린 장면입니다. 그릇을 거의 다 올려놨는데, 다음 행동을 계산하느라 1.2초 멈춘 사이 접시가 빠져나갑니다. 저희 목표는 이 보드 위에서 50 ms 안에 결정하면서도 큰 모델만큼 잘하는 정책입니다.\n(영상: demo/problem_turbovla_9s.mp4 를 이 슬라이드에 넣어 틀어도 됨)');
}

// 2. Architecture
{
  const s = content('Architecture: 보드의 제약마다 설계 하나씩', 'Encoder 는 NPU, action head 는 CPU, 그리고 팔은 기다리지 않는다');
  img(s, 'a2_board_design.png', 1.2, 1.45, 10.9, 2.73);
  txt(s, '결과: 팔이 멈추지 않는다 (Pi 실측 결정 시간 기준)', { x: M, y: 5.5 - 0.05, w: 8, h: 0.35, fontSize: 15, bold: true });
  img(s, 'a3_timeline.png', 1.9, 5.8, 6.6, 3.896);
  stat(s, 9.4, 5.55, 3.4, '46-47 ms', '결정 1회 (TurboVLA 1.2 s, 25배)', OURS);
  s.addNotes('보드의 제약마다 설계를 하나씩 맞췄습니다. NPU 는 int8 전용이고 모델이 클수록 느려서, 큰 CLIP 모델을 9.5M 짜리 작은 CNN 으로 증류해 10 ms 로 줄였습니다. 행동을 만드는 head 는 teacher 와 같은 flow-matching 방식으로 CPU 에 뒀고요. 마지막으로 NPU 와 CPU 를 병렬로 돌리고, 팔이 행동을 실행하는 동안 다음 계획을 계산합니다. 아래 그림처럼 TurboVLA 는 1.2초씩 멈추지만 저희 팔은 계속 움직입니다.');
}

// 3. Training
{
  const s = content('Training: 학생이 실제로 간 상황에서 배운다', 'Teacher π0.5 (3.6B) → student 21.5M, on-policy distillation');
  const cards = [
    ['1', 'On-policy distillation (DAgger)', 'Student 가 직접 움직이고, student 가 간 상황마다 π0.5 가 정답 행동을 라벨', '왜: 시범만 따라 하면 조금 벗어난 순간부터 배운 적 없는 상황이 된다 (covariate shift)'],
    ['2', '다양한 상황의 teacher 시범', '카메라 · 배치 · 겉모습이 바뀐 장면, 같은 뜻의 다른 명령어에서 teacher 가 푼 궤적 추가', '왜: 실제 환경은 학습 장면과 다르다']];
  cards.forEach(([n, h, b, why], i) => {
    const y = 1.6 + i * 2.35;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y, w: 5.6, h: 2.1, fill: { color: LIGHT }, line: { color: LIGHT }, rectRadius: 0.1 });
    s.addShape(pres.shapes.OVAL, { x: M + 0.25, y: y + 0.25, w: 0.55, h: 0.55, fill: { color: GREEN }, line: { color: GREEN } });
    txt(s, n, { x: M + 0.25, y: y + 0.25, w: 0.55, h: 0.55, fontSize: 18, bold: true, color: 'FFFFFF', align: 'center', valign: 'middle' });
    txt(s, h, { x: M + 1.0, y: y + 0.28, w: 4.4, h: 0.5, fontSize: 18, bold: true, color: NAVY });
    txt(s, b, { x: M + 1.0, y: y + 0.8, w: 4.4, h: 0.65, fontSize: 14 });
    txt(s, why, { x: M + 1.0, y: y + 1.45, w: 4.4, h: 0.55, fontSize: 13, color: GREY, italic: true });
  });
  img(s, 'f2_dagger.png', 6.5, 1.55, 6.3, 1.85);
  txt(s, '시범만 따라 한 경우보다 4개 작업군 모두 +9.5 ~ +20.8 pp (Pi 실측, 물체 10 cm/s 이동)', { x: 6.5, y: 5.05, w: 6.3, h: 0.6, fontSize: 14, bold: true, color: GREEN });
  s.addNotes('학습은 큰 모델 π0.5 를 선생님으로 한 증류입니다. 핵심은 학생이 직접 움직이고, 학생이 간 상황마다 선생님이 정답을 알려 주는 방식이라는 점입니다. 운전 연수처럼 실수한 그 자리에서 배우니까 시범만 보는 것보다 10~20점 높았습니다.');
}

// 4. Result
{
  const s = content('Result: 어려운 시험에서 더 많이, 더 빨리 성공', 'LIBERO-PRO × Spatial / Object / LIBERO-10, 목표 10 cm/s 이동, 정책당 180회, 각 정책의 Pi 실측 결정 시간 적용');
  img(s, 'g1_libero_pro.png', M, 1.55, 8.3, 2.22);
  stat(s, 9.2, 1.6, 3.6, '58.3%', '성공률 (TurboVLA 51.1, SmolVLA 16.1)', OURS);
  stat(s, 9.2, 3.1, 3.6, '6.8 s', '성공까지 중앙값 (23.3 s, 98 s)', OURS);
  txt(s, [
    { text: 'vs TurboVLA: +7.2 pp [−2.8, +17.2]', options: { bold: true, breakLine: true } },
    { text: 'Spatial +16.7 [+1.7, +31.7] · LIBERO-10 −8.3 (긴 작업은 열세)', options: { breakLine: true } },
    { text: 'vs SmolVLA: +42.2 pp [+32.2, +52.2]', options: { bold: true } }
  ], { x: 9.2, y: 4.6, w: 3.6, h: 1.5, fontSize: 13, paraSpaceAfter: 6 });
  txt(s, '실제 Pi 로 같은 180회 재현: 119회 성공 (66%), sim 보다 높음 (원인 미확정)', { x: M, y: 5.45, w: 8.3, h: 0.4, fontSize: 13, color: GREY });
  s.addNotes('10배, 20배 큰 모델보다 많이 성공했고, 성공까지 걸린 시간은 3분의 1 이하입니다. 단 TurboVLA 대비 전체 차이는 CI 가 0 을 포함하고, 긴 작업인 LIBERO-10 에서는 뒤졌습니다.');
}

// 5. Analysis
{
  const s = content('Analysis: 빨라서 이긴 것뿐인가?', '두 정책의 결정 시간을 맞바꿔 다시 실행 (2×2: {ours, TurboVLA} × {50 ms, 1.2 s}, 실행 방식 통일)');
  img(s, 'g3_delay_split.png', M, 1.55, 7.6, 1.69);
  txt(s, '실제 차이 +13.6 pp 를 둘로 나누면', { x: 8.6, y: 1.6, w: 4.2, h: 0.4, fontSize: 16, bold: true });
  stat(s, 8.6, 2.1, 4.2, '+7 ~ +9 pp', '정책 자체 (같은 결정 시간에서도 남는 차이)', OURS);
  stat(s, 8.6, 3.65, 4.2, '+6 pp', '속도 (TurboVLA 를 50 ms 로 빠르게 하면)', TV);
  txt(s, [
    { text: '같은 1.2 s: +9.4 [+1.4, +17.5], 같은 50 ms: +6.7 [−1.1, +14.7]', options: { breakLine: true } },
    { text: '사전 예측 "느릴수록 이동할 때 더 손해": −5.0 [−10.7, +0.6], 확인 안 됨' }
  ], { x: 8.6, y: 5.2, w: 4.2, h: 1.2, fontSize: 12, color: GREY, paraSpaceAfter: 6 });
  s.addNotes('두 해결책 중 무엇이 효과를 냈는지 보려고 latency 를 서로 맞바꿨습니다. 같은 속도로 맞춰도 저희가 앞섰습니다. 차이의 절반 이상은 학습, 나머지는 속도에서 왔습니다.');
}

// 6. Demo
{
  const s = content('Demo: 같은 장면, 두 정책', '"pick up the black bowl on the cookie box and place it on the plate", 접시는 10 cm/s 로 계속 이동, 3초 유지 = 성공');
  if (!process.env.NOVIDEO) s.addMedia({ type: 'video', path: V('demo_main_20s.mp4'), x: 0.9, y: 1.5, w: 3.9, h: 3.9 * 1284 / 1040 });
  txt(s, [
    { text: '왼쪽 우리 (Hailo-8L + CPU) · 오른쪽 TurboVLA (Pi CPU, 결정마다 1.2 s 정지)', options: { bold: true, breakLine: true } },
    { text: '1 s   TurboVLA "computing, arm waits", 팔 정지', options: { breakLine: true } },
    { text: '4 s   우리는 그릇을 들고 움직이는 접시를 따라감', options: { breakLine: true } },
    { text: '8.2 s  우리 성공', options: { bold: true, color: GREEN, breakLine: true } },
    { text: '17 s  TurboVLA 성공 직전 접시가 빠져나감 → 66 s 제한에 실패' }
  ], { x: 5.4, y: 1.6, w: 7.4, h: 3.0, fontSize: 15, paraSpaceAfter: 10 });
  img(s, 'g5_demo_filmstrip.png', 5.4, 4.85, 7.4, 5.714);
  txt(s, '시뮬레이션 + Pi 실측 결정 시간 (실시간 Pi 연결 아님)', { x: 5.4, y: 6.25, w: 7.4, h: 0.35, fontSize: 11, color: GREY });
  s.addNotes('영상 재생. 1초: TurboVLA 는 계산하느라 팔이 멈춰 있습니다. 4초: 저희는 그릇을 들고 움직이는 접시를 따라갑니다. 8.2초: 성공. TurboVLA 는 17초쯤 거의 성공했지만 접시가 빠져나가 실패했습니다.\n(영상의 0.1 s 표시는 2 control step 설정, 본 결과는 50 ms.)');
}

// 7. Limitation
{
  const s = content('Limitation: 물체가 아니라 위치를 외운다', 'LIBERO-PRO 위치 바꾸기: 모든 정책 ~0% → 실패 궤적 분석');
  s.addImage({ path: F('g4_swap_failures.png'), x: M, y: 1.5, w: 5.6, h: 5.6 / 1.084 });
  txt(s, [
    { text: '예: "pick up the alphabet soup" 에서 수프와 버터의 자리를 바꾸면 → 원래 수프 자리의 버터를 집음', options: { bold: true, breakLine: true } },
    { text: 'Object 6/6 task: 첫 grasp 가 target 의 원래 자리 1.8-3.0 cm 이내 (현재 target 에서는 15-39 cm)', options: { breakLine: true } },
    { text: '원인: 학습 데이터에서 물체와 위치가 항상 같이 움직여, 둘을 구분할 신호가 없음', options: { breakLine: true } },
    { text: '그 밖: 긴 작업 (LIBERO-10) 열세, Pi vs sim 불일치 원인 미확정' }
  ], { x: 6.6, y: 1.7, w: 6.2, h: 4.5, fontSize: 16, paraSpaceAfter: 14 });
  s.addNotes('남은 가장 큰 문제는 정책이 물체가 아니라 위치를 외운다는 점입니다. 수프를 집으라고 했는데 수프와 버터의 자리를 바꾸면, 원래 수프가 있던 자리의 버터를 집습니다. 학습 데이터에서 물체와 위치가 항상 함께 움직이기 때문입니다.');
}

// 8. Conclusion
{
  const s = pres.addSlide(); s.background = { color: NAVY };
  txt(s, '정리', { x: M + 0.3, y: 0.45, w: 12, h: 0.7, fontSize: 30, bold: true, color: 'FFFFFF' });
  const rows = [['Architecture', 'NPU CNN encoder + CPU flow head + async chunking', '결정 46-47 ms, 팔이 멈추지 않음 (TurboVLA 대비 25배 빠름)'],
                ['Training', 'π0.5 on-policy distillation + 다양한 상황의 teacher 시범', 'LIBERO-PRO + 이동 목표에서 58.3% (TurboVLA 51.1, SmolVLA 16.1)'],
                ['Analysis', '결정 시간 맞바꾸기', '차이의 절반 이상은 속도가 아니라 정책 자체']];
  rows.forEach(([a, b, c], i) => {
    const y = 1.5 + i * 1.45;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M + 0.3, y, w: 12.1, h: 1.2, fill: { color: '24385A' }, line: { color: '24385A' }, rectRadius: 0.1 });
    txt(s, a, { x: M + 0.6, y, w: 2.2, h: 1.2, fontSize: 20, bold: true, color: 'CADCFC', valign: 'middle' });
    txt(s, b, { x: M + 2.9, y, w: 4.3, h: 1.2, fontSize: 15, color: 'FFFFFF', valign: 'middle' });
    txt(s, c, { x: M + 7.4, y, w: 4.8, h: 1.2, fontSize: 15, bold: true, color: 'FFFFFF', valign: 'middle' });
  });
  txt(s, '다음 과제: 물체와 위치를 분리하는 데이터 (counterfactual layout), 긴 작업', { x: M + 0.3, y: 6.0, w: 12, h: 0.5, fontSize: 16, color: 'CADCFC' });
  s.addNotes('정리하면, 보드에 맞춘 구조로 50 ms 안에 결정하고, on-policy distillation 으로 큰 모델의 능력을 옮겨서, 같은 보드 조건에서 더 큰 모델들보다 앞섰습니다. 그 이유의 절반 이상은 속도가 아니라 학습이었습니다. 남은 문제는 정책이 물체가 아니라 위치를 외운다는 점입니다. 감사합니다.');
}

// Backup
{
  const s = content('Backup A. Board profile', 'Pi 5 + Hailo-8L 실측');
  table(s, [['항목', '값'],
    ['결정 시간 (12M head)', 'median 46-48 ms'], ['결정 시간 (width-512 head)', 'median 32.4 ms, p99 42.6 ms'],
    ['30분 연속', '41.9 → 41.7 ms, SoC ≤ 63.7 °C, throttling 없음'], ['결정당 에너지 (SoC)', '0.42 J'],
    ['Head 를 NPU 로', '~25 ms vs CPU 16.6 ms → 기각 (CPU 전처리 남음)'],
    ['Encoder 후보 (NPU)', 'CLIP RN50 20.5 ms, RN50x4 57.2 ms, 증류 student 9.9 ms (cos 0.996)'],
    ['NPU 시간 규칙', 'CNN: compiled size 에 비례 ≈ 0.6 ms/MB (r = 0.998); ViT 는 더 느림 (DINOv3 117.7 ms)'],
    ['Head width vs CPU (NFE 4)', '256 / 512 / 1024 / 2048 → 3.3 / 5.4 / 13.5 / 67.0 ms'],
    ['Flow step 수', 'NFE 2 는 10 cm/s 에서 −6.5 pp → NFE 4']], { x: M, y: 1.6, w: 12.3, colW: [3.5, 8.8], fontSize: 14 });
}
{
  const s = content('Backup B. Pi vs GPU sim 불일치', '같은 episodes, exact paired sign test');
  table(s, [['같은 episodes', 'Pi', 'GPU sim', '비고'],
    ['Ours, 180', '119', '105', 'discordant 22 vs 8, p = 0.016'], ['Ours, LIBERO-10 60', '35', '25', 'p = 0.031'],
    ['Ours vs GPU @ 100 ms', '119', '110', 'p = 0.12'], ['TurboVLA, 60', '31', '32', '차이 없음']], { x: M, y: 1.6, w: 12.3, colW: [3.5, 1.5, 1.5, 5.8], fontSize: 15 });
  txt(s, 'Head weights 동일 (51 tensors). 알려진 차이: int8 NPU encoder vs float encoder, 가변 vs 고정 latency. 본 결과는 보수적인 GPU 숫자로 보고', { x: M, y: 4.4, w: 12.3, h: 0.8, fontSize: 14, color: GREY });
}
{
  const s = content('Backup C. Speed sweep 과 latency swap 세부', '속도별 120 episodes');
  img(s, 'g2_speed.png', M, 1.5, 6.0, 1.612);
  table(s, [['Success (%)', '0 cm/s', '5', '10', '15'],
    ['Ours 50 ms', '81.7', '70.0', '63.3', '60.0'], ['Ours 1.2 s', '85.8', '66.7', '60.0', '55.8'],
    ['TurboVLA 50 ms', '77.5', '65.8', '54.2', '53.3'], ['TurboVLA 1.2 s', '73.3', '55.0', '52.5', '46.7']], { x: 6.9, y: 1.6, w: 5.9, colW: [1.9, 1.0, 1.0, 1.0, 1.0], fontSize: 14 });
  txt(s, [
    { text: 'Swap 실행 방식: 12-action chunk 실행 후 대기 (sync). Deployed ours (async chunk 8) 이동 평균 65.0 vs 64.4', options: { breakLine: true } },
    { text: 'Ours 는 정지 목표에서 1.2 s 가 오히려 +4.2 [−0.8, +9.2], 설명 안 됨. 1440 runs, 실패 0' }
  ], { x: 6.9, y: 4.4, w: 5.9, h: 1.6, fontSize: 13, color: GREY, paraSpaceAfter: 6 });
}
{
  const s = content('Backup D. 이전 결과와 안 된 시도', 'LIBERO-Plus (정지 장면, 교란 7종) 와 실패한 시도');
  table(s, [['LIBERO-Plus', 'Success', 'Decision'], ['π0.5 3.6B (GPU sim)', '89.5', '120 ms'], ['Ours (Pi)', '84.8', '79 ms'], ['TurboVLA 216M (Pi, 같은 데이터로 재학습)', '79.0', '1.25 s']], { x: M, y: 1.6, w: 12.3, colW: [7.3, 2.5, 2.5], fontSize: 15 });
  table(s, [['시도', '결과'],
    ['Object name 을 따르나', 'crossed-name 20쌍 중 1쌍만 전환 (위치를 따름)'],
    ['교란 여러 개를 head 하나에 mix', 'layout 46 vs 단일 66'],
    ['LIBERO-10 teacher recovery', '58.1 / 60.0 / 58.1, 변화 없음'],
    ['보드 밖 명령어 rewriter', '최고 79% (목표 95%)']], { x: M, y: 3.6, w: 12.3, colW: [5.0, 7.3], fontSize: 15 });
}

pres.writeFile({ fileName: process.env.OUT || path.join(D, 'final_6min.pptx') }).then(f => console.log('wrote', f));
