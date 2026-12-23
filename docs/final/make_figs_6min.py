# New figures for the 6-minute deck (docs/final/slides_6min.md): LIBERO-PRO moving-target results of 2026-12-19/20.
# Run: python3 docs/final/make_figs_6min.py   (matplotlib; NanumGothic for Korean)
# Numbers copied from docs/proposal/results/main/pro_final/{summary,speed_summary,delay_summary}.txt.
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(FIG, exist_ok=True)
for f in (os.path.expanduser('~/.local/share/fonts/NanumGothic-Regular.ttf'), '/usr/share/fonts/truetype/nanum/NanumGothic.ttf'):
    if os.path.exists(f): fm.fontManager.addfont(f); plt.rcParams['font.family'] = [fm.FontProperties(fname=f).get_name(), 'DejaVu Sans']; break
plt.rcParams.update({'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#999999',
                     'axes.labelcolor': '#191919', 'xtick.color': '#666666', 'ytick.color': '#666666',
                     'font.size': 13, 'axes.titlesize': 15, 'axes.titleweight': 'bold', 'axes.unicode_minus': False})
OURS, TV, SMOL, TXT, TXT2 = '#257de0', '#f47230', '#9b59b6', '#191919', '#666666'

def save(fig, name):
    fig.savefig(os.path.join(FIG, name), dpi=200, bbox_inches='tight', facecolor='white'); plt.close(fig); print('wrote', name)

# ---- g1: LIBERO-PRO, target sliding at 10 cm/s, 180 starts per policy (summary.txt) ----
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw={'width_ratios': [1, 1.1]})
names = ['우리 12M\n(결정 0.05 s)', 'TurboVLA 216M\n(결정 1.2 s)', 'SmolVLA 450M\n(결정 30 s)']
succ = [58.3, 51.1, 16.1]; med = [6.8, 23.3, 98.0]
bb = a.bar(range(3), succ, color=[OURS, TV, SMOL], width=0.6, edgecolor='white', linewidth=2)
for i, (s, m) in enumerate(zip(succ, med)):
    a.text(i, s + 1, f'{s:.1f}%', ha='center', va='bottom', fontweight='bold', color=TXT)
    a.text(i, s / 2, f'성공까지\n{m:g} s', ha='center', va='center', color='white', fontsize=11)
a.set_xticks(range(3)); a.set_xticklabels(names, fontsize=11); a.set_ylim(0, 75); a.set_ylabel('성공률 (%)')
a.set_title('LIBERO-PRO + 움직이는 목표 (180회씩)')
suites = ['Spatial', 'Object', 'LIBERO-10']; o = [61.7, 71.7, 41.7]; t = [45.0, 58.3, 50.0]; s = [15.0, 23.3, 10.0]
w = 0.26
for k, (v, c, lab) in enumerate(((o, OURS, '우리'), (t, TV, 'TurboVLA'), (s, SMOL, 'SmolVLA'))):
    xs = [i + (k - 1) * w for i in range(3)]; b.bar(xs, v, width=w, color=c, label=lab, edgecolor='white')
    for x, y in zip(xs, v): b.text(x, y + 1, f'{y:.0f}', ha='center', fontsize=10, color=TXT2)
b.set_xticks(range(3)); b.set_xticklabels(suites); b.set_ylim(0, 85); b.legend(frameon=False, fontsize=11, ncol=3, loc='upper left')
b.set_title('작업군별: 긴 작업(LIBERO-10)에선 뒤짐')
fig.text(0.5, -0.04, 'GPU 시뮬레이션에 각 모델의 Pi 실측 결정 시간을 지연으로 넣음. 우리 정책을 실제 Pi로 같은 180회 → 119회 성공 (66%)', ha='center', fontsize=10, color=TXT2)
save(fig, 'g1_libero_pro.png')

# ---- g2: speed sweep, 120 starts per speed (speed_summary.txt) ----
fig, ax = plt.subplots(figsize=(7.5, 4.4))
v = [0, 5, 10, 15]; o = [80.8, 74.2, 55.8, 65.0]; t = [73.3, 55.0, 52.5, 46.7]
ax.plot(v, o, '-o', color=OURS, lw=3, ms=8, label='우리 (0.05 s)'); ax.plot(v, t, '-o', color=TV, lw=3, ms=8, label='TurboVLA (1.2 s)')
for x, y1, y2 in zip(v, o, t):
    ax.text(x, y1 + 2, f'{y1:.0f}', ha='center', color=OURS, fontweight='bold'); ax.text(x, y2 - 5, f'{y2:.0f}', ha='center', color=TV, fontweight='bold')
ax.set_xticks(v); ax.set_xticklabels(['정지', '5 cm/s', '10 cm/s', '15 cm/s']); ax.set_ylim(35, 92); ax.set_ylabel('성공률 (%)')
ax.set_title('목표가 빨라질수록: 둘 다 떨어지지만 우리가 위'); ax.legend(frameon=False, loc='lower left', bbox_to_anchor=(0, 0.06))
ax.text(15.3, 37, '움직일 때 평균 차이 +13.6%p [95% 구간 +3.6, +23.9]', ha='right', fontsize=10, color=TXT2)
save(fig, 'g2_speed.png')

# ---- g3: delay swap, moving mean of 5/10/15 cm/s (delay_summary.txt) ----
fig, ax = plt.subplots(figsize=(8, 4.4))
grp = ['우리 정책', 'TurboVLA']; fast = [64.4, 57.8]; slow = [60.8, 51.4]
for i in range(2):
    ax.bar(i - 0.18, fast[i], width=0.34, color=[OURS, TV][i], edgecolor='white', label='빠른 결정 (0.05 s)' if i == 0 else None)
    ax.bar(i + 0.18, slow[i], width=0.34, color=[OURS, TV][i], alpha=0.45, hatch='//', edgecolor='white', label='느린 결정 (1.2 s)' if i == 0 else None)
    ax.text(i - 0.18, fast[i] + 1, f'{fast[i]:.1f}', ha='center', fontweight='bold'); ax.text(i + 0.18, slow[i] + 1, f'{slow[i]:.1f}', ha='center', fontweight='bold')
ax.set_xticks([0, 1]); ax.set_xticklabels(grp); ax.set_ylim(40, 75); ax.set_ylabel('움직이는 목표 성공률 (%)')
ax.set_title('같은 속도로 맞춰도 우리가 앞선다')
ax.text(0.5, 68.5, '실제 차이 +13.6%p ≈ 실력 +7~9  +  속도 약 +6', ha='center', fontsize=11, color=TXT)
leg = ax.legend(frameon=False, loc='upper right', fontsize=10)
for h in leg.legend_handles: h.set_color('#888888')
save(fig, 'g3_delay_split.png')

# ---- a2: board limit -> design choice (after docs/proposal/fig_board_design.py, updated to the 12M head) ----
# Sources: PI_RESULTS s1 (0.6 ms/MB law, DINOv3 117.7 ms, NPU head ~25 vs 16.6 ms, width-1024 decision 46-47 ms, head 30.3 ms), PART1 (RN50x4 57.2 ms, x4d 9.9 ms, cos 0.996).
from matplotlib.patches import FancyBboxPatch, Rectangle
B, G, D = '#0072B2', '#009E73', '#444444'
R = [('NPU: int8 전용,\n모델이 클수록 느림', '작은 CNN encoder (9.5M)\n큰 CLIP 모델에서 증류', '9.9 ms / frame\n(원래 CLIP 57 ms, ViT 118 ms)', B),
     ('NPU: 칩 메모리가 작음', 'encoder 가 칩에 통째로 들어감\n(20 MB)', '(DINOv3 138 MB: 넘침)', B),
     ('CPU: 작은 ARM 코어 4개', 'Flow-matching action head (12M)\nteacher π0.5 와 같은 출력 방식', '약 30 ms\n(NPU 에 올리면 더 느림)', G),
     ('제어 주기 50 ms', 'NPU · CPU 병렬 + async chunking\n계산하는 동안에도 팔은 계속 움직임', '결정 1회 46-47 ms\n팔이 멈추지 않음', G)]
fig, ax = plt.subplots(figsize=(12, 4.2)); ax.set(xlim=(0, 102), ylim=(0, len(R) * 10 + 3)); ax.axis('off')
ax.text(15, len(R) * 10 + 1.5, '보드의 제약', ha='center', fontsize=14, weight='bold', color=D)
ax.text(54, len(R) * 10 + 1.5, '우리의 설계', ha='center', fontsize=14, weight='bold', color=D)
ax.text(86, len(R) * 10 + 1.5, '결과 (Pi 실측)', ha='center', fontsize=14, weight='bold', color=D)
for i, (l, r, n, c) in enumerate(R):
    y = (len(R) - 1 - i) * 10 + 1.2
    ax.add_patch(FancyBboxPatch((1, y), 28, 7.2, boxstyle='round,pad=0.2,rounding_size=1', fc='#eeeeee', ec='none')); ax.text(15, y + 3.6, l, ha='center', va='center', fontsize=11.5)
    ax.annotate('', xy=(34.5, y + 3.6), xytext=(30, y + 3.6), arrowprops=dict(arrowstyle='->', lw=2, color=c))
    ax.add_patch(FancyBboxPatch((35, y), 38, 7.2, boxstyle='round,pad=0.2,rounding_size=1', fc=c, ec='none')); ax.text(54, y + 3.6, r, ha='center', va='center', fontsize=11.5, color='white', weight='bold')
    ax.text(86, y + 3.6, n, ha='center', va='center', fontsize=11, color='#333')
save(fig, 'a2_board_design.png')

# ---- a3: timeline, ours vs TurboVLA on the Pi (ours: 47 ms decision every 8 actions, async; TurboVLA: 1.2 s stop, then 12 actions) ----
fig, ax = plt.subplots(figsize=(11, 2.6)); T = 3600; ax.set(xlim=(-430, T + 20), ylim=(-0.6, 3.4)); ax.axis('off')
ax.text(-20, 2.55, '우리', ha='right', va='center', fontsize=13, weight='bold', color=OURS)
ax.text(-20, 0.85, 'TurboVLA', ha='right', va='center', fontsize=13, weight='bold', color=TV)
for k in range(T // 400):
    s = k * 400; ax.add_patch(Rectangle((s + 2, 2.3), 396, .5, fc='#f2b84b', ec='none'))
    ax.add_patch(Rectangle((s + 400 - 47, 2.85), 47, .3, fc=OURS, ec='none'))
ax.text(T / 2, 2.55, '팔이 계속 움직임 (8개 행동 실행 중에 다음 계획 계산, 47 ms)', ha='center', va='center', fontsize=10.5, color='#5a3a00')
t = 0
while t < T:
    w = min(1200, T - t); ax.add_patch(Rectangle((t, .6), w, .5, fc='#d9534f', alpha=.25, ec='none'))
    if w == 1200: ax.text(t + 600, .85, '계산 중, 팔 정지 1.2 s', ha='center', va='center', fontsize=10, color='#a02020')
    t += 1200
    if t >= T: break
    w = min(600, T - t); ax.add_patch(Rectangle((t, .6), w, .5, fc='#f2b84b', ec='none')); ax.text(t + w / 2, .85, '12개 실행', ha='center', va='center', fontsize=9.5, color='#5a3a00'); t += 600
ax.plot([0, T], [.3, .3], color='#333', lw=.8)
for x in range(0, T + 1, 600): ax.plot([x, x], [.25, .35], color='#333', lw=1); ax.text(x, .1, f'{x/1000:g} s', ha='center', va='top', fontsize=9.5, color='#555')
ax.text(0, 3.3, '■ = 다음 계획 계산 (47 ms)', ha='left', fontsize=10, color=OURS); ax.text(T, 3.3, '같은 3.6 s 동안 접시는 36 cm 이동 (10 cm/s)', ha='right', fontsize=10, color='#555')
save(fig, 'a3_timeline.png')
