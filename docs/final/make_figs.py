# Figures for the final presentation (docs/final/slides_draft.md).
# Run: /SSD/dl_imp_vla/env/bin/python docs/final/make_figs.py   (needs matplotlib, imageio; Nanum font for Korean)
# Numbers are copied from docs/PI_RESULTS.md and experiments/E-00xx/report.md (sources next to each figure).
import os, re, shutil
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

ROOT = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(os.path.dirname(ROOT))
FIG = os.path.join(ROOT, 'fig'); DEMO = os.path.join(ROOT, 'demo'); os.makedirs(FIG, exist_ok=True); os.makedirs(DEMO, exist_ok=True)
for f in ('/usr/share/fonts/truetype/nanum/NanumGothic.ttf', '/usr/share/fonts/truetype/nanum/NanumSquareRoundR.ttf'):
    if os.path.exists(f): fm.fontManager.addfont(f); plt.rcParams['font.family'] = fm.FontProperties(fname=f).get_name(); break
plt.rcParams.update({'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#999999',
                     'axes.labelcolor': '#191919', 'xtick.color': '#666666', 'ytick.color': '#666666',
                     'font.size': 13, 'axes.titlesize': 15, 'axes.titleweight': 'bold', 'axes.unicode_minus': False})
OURS, TV, PI0, GREY, TXT, TXT2 = '#257de0', '#f47230', '#00b894', '#b4b4b4', '#191919', '#666666'

def save(fig, name):
    fig.savefig(os.path.join(FIG, name), dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig); print('wrote', name)

def bars(ax, x, h, colors, labels=None, fmt='{:g}', w=0.6):
    b = ax.bar(x, h, width=w, color=colors, edgecolor='white', linewidth=2)
    for xi, hi, lab in zip(x, h, labels or [fmt.format(v) for v in h]):
        ax.text(xi, hi, lab, ha='center', va='bottom', color=TXT, fontsize=13, fontweight='bold')
    return b

# ---- f1: size and decision time (PI_RESULTS s1, E-0033 latency, CHARTER s3b) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2))
names = ['π0.5\n(GPU 서버)', 'TurboVLA\n(Pi CPU)', '우리\n(Pi + Hailo)']
params = [3600, 216, 21.5]; ms = [120.7, 1200, 47]
for ax, vals, title, lab in ((a, params, '모델 크기 (백만 파라미터, log)', ['3.6B', '216M', '21.5M']),
                             (b, ms, '결정 1회 시간 (ms, log)', ['121 ms', '~1.2 s', ''])):
    bars(ax, range(3), vals, [PI0, TV, OURS], lab); ax.set_yscale('log'); ax.set_xticks(range(3), names)
    ax.set_title(title, loc='left'); ax.set_ylim(min(vals) / 3, max(vals) * 4); ax.yaxis.set_visible(False); ax.spines['left'].set_visible(False)
b.text(2, 30, '~47 ms', ha='center', va='center', color='white', fontsize=13, fontweight='bold'); b.axhline(50, color=TXT2, ls='--', lw=1.5); b.text(-0.45, 55, '50 ms 제어 주기', ha='left', va='bottom', color=TXT2, fontsize=11)
fig.suptitle('170배 작은 모델이, 로봇 제어 주기 안에 결정한다', x=0.02, ha='left', fontsize=17, fontweight='bold', y=1.04)
save(fig, 'f1_scale.png')

# ---- f2: DAgger vs demo-only on the Pi (PI_RESULTS s2) ----
suites = ['Spatial', 'Object', 'Goal', 'LIBERO-10']; demo = [52.0, 63.0, 44.2, 52.0]; dag = [61.5, 83.0, 65.0, 69.0]
gain = ['+9.5', '+20.0', '+20.8', '+17.0']
fig, ax = plt.subplots(figsize=(10, 4.4)); x = np.arange(4); w = 0.36
bars(ax, x - w / 2 - 0.01, demo, GREY, w=w); bars(ax, x + w / 2 + 0.01, dag, OURS, w=w)
for xi, g, h in zip(x, gain, dag): ax.text(xi + w / 2, h - 4, g, ha='center', va='top', color='white', fontsize=13, fontweight='bold')
ax.set_xticks(x, suites); ax.set_ylim(0, 100); ax.set_ylabel('Pi에서 성공률 (%)')
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=GREY), plt.Rectangle((0, 0), 1, 1, color=OURS)],
          labels=['시범만 보고 배움', '+ 실수에서 배우기 (DAgger)'], frameon=False, loc='upper center', ncol=2, bbox_to_anchor=(0.5, -0.12))
ax.set_title('실수에서 배우면 실제 보드에서 10~20점 오른다  (물체가 10 cm/s로 움직이는 조건)', loc='left')
save(fig, 'f2_dagger.png')

# ---- f3: LIBERO-Plus (PI_RESULTS Q-Pi36 / Q-Pi40) + paraphrase (E-0019, E-0029) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={'width_ratios': [1.15, 1]})
bars(a, range(3), [89.5, 84.8, 57.1], [PI0, OURS, TV], ['89.5', '84.8', '57.1'])
a.set_xticks(range(3), ['π0.5 3.6B\nGPU · 121 ms', '우리 21.5M\nPi · 79 ms', 'TurboVLA 공식\n(참고)'])
a.set_ylim(0, 105); a.set_ylabel('성공률 (%)'); a.set_title('교란 7종 (LIBERO-Plus Spatial, 210셀)', loc='left')
a.text(0.5, 97, '차이 -4.8, 유의하지 않음', ha='center', color=TXT2, fontsize=11)
# paraphrase: before/after, two panels of the same unit (% success)
cats = ['언어 교란 30셀\n(E-0019)', '교란 7종 210셀\n(E-0029)']; bef = [23 / 30 * 100, 172 / 210 * 100]; aft = [29 / 30 * 100, 187 / 210 * 100]
x = np.arange(2); w = 0.36
bars(b, x - w / 2 - 0.01, bef, GREY, ['23/30', '172/210'], w=w); bars(b, x + w / 2 + 0.01, aft, OURS, ['29/30', '187/210'], w=w)
b.set_xticks(x, cats); b.set_ylim(0, 112); b.set_ylabel('Pi에서 성공률 (%)'); b.set_title('바꿔 말한 명령어로 학습하면', loc='left')
b.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=GREY), plt.Rectangle((0, 0), 1, 1, color=OURS)],
         labels=['기존 head', '바꿔 말하기 학습 head'], frameon=False, loc='upper center', ncol=2, bbox_to_anchor=(0.5, -0.2))
save(fig, 'f3_plus_language.png')

# ---- f4: F3 moving receptacle: example timelines (E-0037 anatomy.md s5) + releases (E-0037 fact 3, success at 60 s) ----
md = open(os.path.join(PROJ, 'experiments/E-0037/results/anatomy.md')).read()
def timeline(header):
    blk = md.split(header, 1)[1].split('###', 1)[0]
    rows = [list(map(float, r.split('|'))) for r in re.findall(r'^`([-+0-9. |]+)`$', blk, re.M)]
    return np.array(rows)  # t, along, across, vy, g, obj-rec
fail = timeline('### OURS: fail, released while moving'); succ = timeline('### OURS: success')
fig = plt.figure(figsize=(13, 4.6)); gs = fig.add_gridspec(1, 3, width_ratios=[1.3, 1.3, 1])
for k, (tl, title) in enumerate(((succ, '성공 예: 그릇 위에서 놓음'), (fail, '실패 예: 그릇이 방향을 바꾼 직후 놓음'))):
    ax = fig.add_subplot(gs[k]); t = tl[:, 0] * 0.05; d = tl[:, 5] * 100
    ax.plot(t, d, color=OURS, lw=2.5, marker='o', ms=6)
    for i in range(len(t) - 1):
        if tl[i, 3] != 0: ax.axvspan(t[i], t[i + 1], color='#eeeeee' if tl[i, 3] > 0 else '#dddddd', lw=0)
    rel = np.where(tl[:, 4] < 0)[0]
    if len(rel): ax.axvline(t[rel[0]], color=TXT, lw=2, ls='--'); ax.text(t[rel[0]], ax.get_ylim()[1] if False else 34, ' 놓음', color=TXT, fontsize=12, va='top', ha='left', rotation=0)
    flips = [t[i + 1] for i in range(len(t) - 1) if tl[i, 3] * tl[i + 1, 3] < 0]
    for f in flips: ax.annotate('', xy=(f, 30), xytext=(f, 36), arrowprops=dict(arrowstyle='->', color=TV, lw=2))
    ax.set_ylim(0, 37); ax.set_xlabel('시간 (s)'); ax.set_ylabel('물체–그릇 거리 (cm)' if k == 0 else '')
    ax.set_title(title, loc='left', fontsize=13)
fig.text(0.02, -0.04, '회색 띠 = 그릇이 움직이는 구간 (진하기 = 방향), 주황 화살표 = 방향 전환, 점선 = 첫 놓기.  출처: E-0037', color=TXT2, fontsize=11)
ax = fig.add_subplot(gs[2]); bars(ax, range(3), [13.4, 7.7, 3.3], [OURS, PI0, TV], w=0.55)
ax.set_xticks(range(3), ['우리', 'π0.5', 'TurboVLA']); ax.set_title('에피소드당 놓는 횟수', loc='left', fontsize=13); ax.set_ylim(0, 16)
ax.yaxis.set_visible(False); ax.spines['left'].set_visible(False)
fig.suptitle('움직이는 그릇에 놓기: 집기는 되는데, 놓는 타이밍을 모른다', x=0.02, ha='left', fontsize=17, fontweight='bold', y=1.05)
save(fig, 'f4_f3_release.png')

# ---- f5 (backup): board test speed-up (E-0031 report) ----
fig, ax = plt.subplots(figsize=(10, 2.8))
parts = [('시뮬레이터 렌더링·물리', 58.1, '#9c9c9c'), ('시작·준비·리셋', 20.6, '#cfcfcf'), ('Pi 계산', 1.2, OURS)]
left = 0
for lab, v, c in parts:
    ax.barh(1, v, left=left, color=c, edgecolor='white', linewidth=2, height=0.55)
    if v > 5: ax.text(left + v / 2, 1, f'{lab}\n{v:.0f} s', ha='center', va='center', fontsize=11, color=TXT)
    left += v
ax.text(left + 1, 1, '← Pi 1 s', va='center', fontsize=11, color=OURS)
ax.barh(0, 10.9, color=OURS, edgecolor='white', linewidth=2, height=0.55); ax.text(12, 0, '10.9 s   (30셀 패널: 2932 s → 328 s, 8.9배)', va='center', fontsize=13, fontweight='bold')
ax.set_yticks([1, 0], ['이전\n(1개 프로파일)', '이후\n(8개 병렬)']); ax.set_xlabel('보드 에피소드 하나에 걸리는 시간 (s)'); ax.set_xlim(0, 95)
ax.set_title('보드 시험 시간의 대부분은 Pi가 아니라 시뮬레이터였다 (E-0031)', loc='left')
save(fig, 'f5_board_speed.png')

# ---- demo: copy the side-by-side videos and make a filmstrip + GIF from the Object one ----
SRC = '/SSD/dl_imp_vla/agents/repo/demo/videos'
for f in sorted(os.listdir(SRC)):
    if f.endswith('.mp4'): shutil.copy(os.path.join(SRC, f), os.path.join(DEMO, f))
import imageio.v2 as imageio
fr = [f for f in imageio.get_reader(os.path.join(SRC, 'object_t0_10cms.mp4'))]  # 10 fps, one frame = 2 control steps = 0.1 s
H0 = 46  # header height of each tile; tile = 512 x 302 (third-person 256 | wrist 256)
def tile(f, col): return f[H0:H0 + 256, col * 512: col * 512 + 256]
picks = [0, 30, 60, 115, 150]
fig, axs = plt.subplots(2, len(picks), figsize=(2.6 * len(picks), 6.0))
rows = [(0, '우리 (Pi, ~40 ms)', OURS), (1, 'TurboVLA (Pi CPU, 1.2 s)', TV)]
status = {0: {115: '성공', 150: '성공'}, 1: {150: '15 s: 아직 못 넣음'}}
for r, (col, lab, c) in enumerate(rows):
    for j, k in enumerate(picks):
        ax = axs[r, j]; ax.imshow(tile(fr[min(k, len(fr) - 1)], col)); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(True); s.set_color(c); s.set_linewidth(3)
        if r == 0: ax.set_title(f'{k * 0.1:.1f} s', fontsize=13)
        if j == 0: ax.set_ylabel(lab, fontsize=13, color=c, fontweight='bold')
        if k in status.get(r, {}): ax.text(5, 245, status[r][k], color='white', fontsize=12, fontweight='bold', bbox=dict(facecolor=c, lw=0, pad=3))
fig.suptitle('같은 장면, 같은 움직이는 바구니 작업 — "캔을 바구니에 넣어라" (시뮬레이션, 각 모델의 실제 결정 시간 적용)', x=0.01, ha='left', fontsize=13, fontweight='bold')
fig.tight_layout(); save(fig, 'demo_filmstrip.png')
