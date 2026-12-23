# English figures for the slide deck (claude.ai Slides artifact). Run: python3 docs/final/make_figs_en.py
# Numbers: docs/proposal/results/main/pro_final/{summary,speed_summary,delay_summary}.txt, docs/PI_RESULTS.md, docs/PART1_HARDWARE.md.
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig'); os.makedirs(FIG, exist_ok=True)
INK, MUTED, GRID = '#14213D', '#5A6478', '#D9DEE7'
OURS, TV, SMOL, BASE = '#2563C9', '#E06A1F', '#8C6BB1', '#AEB6C4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#9AA3B2', 'axes.labelcolor': INK, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'axes.titlesize': 14, 'axes.titleweight': 'bold', 'axes.titlecolor': INK, 'figure.facecolor': '#FFFFFF',
                     'axes.facecolor': '#FFFFFF', 'savefig.facecolor': '#FFFFFF'})

def save(fig, name):
    fig.savefig(os.path.join(FIG, name), dpi=200, bbox_inches='tight'); plt.close(fig); print('wrote', name)

# board constraint -> design -> measured
R = [('NPU: int8 only;\ntime grows with model size', 'Small CNN encoder (9.5M),\ndistilled from CLIP RN50x4', '9.9 ms per frame\n(RN50x4 57 ms, ViT 118 ms)', OURS),
     ('NPU: small on-chip memory', 'Encoder fits on the chip\n(20 MB)', 'DINOv3 (138 MB)\ndoes not fit', OURS),
     ('CPU: 4 small ARM cores', 'Flow-matching action head (12M),\nsame output form as π0.5', '≈30 ms\n(slower if moved to the NPU)', '#1F8A70'),
     ('50 ms control step', 'NPU and CPU in parallel,\nasync action chunking', '46–47 ms per decision;\nthe arm never waits', '#1F8A70')]
fig, ax = plt.subplots(figsize=(12, 4.2)); ax.set(xlim=(0, 104), ylim=(0, len(R) * 10 + 3)); ax.axis('off')
for x, t in ((15, 'Board constraint'), (54, 'Design choice'), (87, 'Measured on the Pi')): ax.text(x, len(R) * 10 + 1.5, t, ha='center', fontsize=14, weight='bold', color=INK)
for i, (l, r, n, c) in enumerate(R):
    y = (len(R) - 1 - i) * 10 + 1.2
    ax.add_patch(FancyBboxPatch((1, y), 28, 7.2, boxstyle='round,pad=0.2,rounding_size=0.8', fc='#ECEFF4', ec='none')); ax.text(15, y + 3.6, l, ha='center', va='center', fontsize=11.5, color=INK)
    ax.annotate('', xy=(34.5, y + 3.6), xytext=(30, y + 3.6), arrowprops=dict(arrowstyle='->', lw=1.8, color=c))
    ax.add_patch(FancyBboxPatch((35, y), 38, 7.2, boxstyle='round,pad=0.2,rounding_size=0.8', fc=c, ec='none')); ax.text(54, y + 3.6, r, ha='center', va='center', fontsize=11.5, color='white', weight='bold')
    ax.text(87, y + 3.6, n, ha='center', va='center', fontsize=11, color=INK)
save(fig, 'en_board_design.png')

# timeline
fig, ax = plt.subplots(figsize=(12, 2.4)); T = 3600; ax.set(xlim=(-480, T + 20), ylim=(-0.5, 3.4)); ax.axis('off')
ax.text(-25, 2.55, 'Ours', ha='right', va='center', fontsize=13, weight='bold', color=OURS)
ax.text(-25, 0.85, 'TurboVLA', ha='right', va='center', fontsize=13, weight='bold', color=TV)
for k in range(T // 400):
    s = k * 400; ax.add_patch(Rectangle((s + 2, 2.3), 396, .5, fc='#F2C46B', ec='none')); ax.add_patch(Rectangle((s + 400 - 47, 2.85), 47, .3, fc=OURS, ec='none'))
ax.text(T / 2, 2.55, 'arm keeps moving: next plan (47 ms) is computed while 8 actions run', ha='center', va='center', fontsize=10.5, color='#5A3A00')
t = 0
while t < T:
    w = min(1200, T - t); ax.add_patch(Rectangle((t, .6), w, .5, fc='#F4D3D0', ec='none'))
    if w == 1200: ax.text(t + 600, .85, 'computing, arm stopped (1.2 s)', ha='center', va='center', fontsize=10, color='#8E1F17')
    t += 1200
    if t >= T: break
    w = min(600, T - t); ax.add_patch(Rectangle((t, .6), w, .5, fc='#F2C46B', ec='none')); ax.text(t + w / 2, .85, 'run 12 actions', ha='center', va='center', fontsize=9.5, color='#5A3A00'); t += 600
ax.plot([0, T], [.3, .3], color=INK, lw=.8)
for x in range(0, T + 1, 600): ax.plot([x, x], [.25, .35], color=INK, lw=1); ax.text(x, .1, f'{x/1000:g} s', ha='center', va='top', fontsize=9.5, color=MUTED)
ax.text(T, 3.3, 'a target at 10 cm/s moves 36 cm in this window', ha='right', fontsize=10, color=MUTED)
save(fig, 'en_timeline.png')

# DAgger vs demo-only on the Pi
fig, ax = plt.subplots(figsize=(7.5, 4.2))
s = ['Spatial', 'Object', 'Goal', 'LIBERO-10']; d = [52.0, 63.0, 44.2, 52.0]; g = [61.5, 83.0, 65.0, 69.0]
for i in range(4):
    ax.bar(i - .19, d[i], .36, color=BASE, label='demonstrations only' if i == 0 else None)
    ax.bar(i + .19, g[i], .36, color=OURS, label='+ on-policy distillation (DAgger)' if i == 0 else None)
    ax.text(i - .19, d[i] + 1, f'{d[i]:g}', ha='center', fontsize=11, color=MUTED); ax.text(i + .19, g[i] + 1, f'{g[i]:g}', ha='center', fontsize=11, color=INK, weight='bold')
ax.set_xticks(range(4)); ax.set_xticklabels(s); ax.set_ylim(0, 95); ax.set_ylabel('success on the Pi (%)')
ax.legend(frameon=False, fontsize=10.5, loc='upper left', ncol=2); ax.set_title('Board-measured, target moving at 10 cm/s', loc='left')
save(fig, 'en_dagger.png')

# LIBERO-PRO main result (example scenes are on the setup slide)
# (frames: demo/old_2026-11/*_10cms.mp4 at 0.5 s, front camera; original LIBERO scenes, PRO changes appearance)
import matplotlib.image as mpimg
fig = plt.figure(figsize=(12, 5.0))
a = fig.add_axes([0.06, 0.15, 0.38, 0.74]); b = fig.add_axes([0.52, 0.15, 0.46, 0.74])
names = ['Ours 21.5M\n(50 ms)', 'TurboVLA 216M\n(1.2 s)', 'SmolVLA 450M\n(30 s)']; succ = [58.3, 51.1, 16.1]; med = [6.8, 23.3, 98.0]
a.bar(range(3), succ, color=[OURS, TV, SMOL], width=.6)
for i, (v, m) in enumerate(zip(succ, med)):
    a.text(i, v + 1.2, f'{v:.1f}%', ha='center', weight='bold', color=INK); a.text(i, v / 2, f'median\n{m:g} s', ha='center', va='center', color='white', fontsize=11)
a.set_xticks(range(3)); a.set_xticklabels(names, fontsize=11); a.set_ylim(0, 72); a.set_ylabel('success (%)'); a.set_title('Spatial + Object + LIBERO-10, 180 each', loc='left')
o, t, sm = [61.7, 71.7, 41.7, 47.9], [45.0, 58.3, 50.0, 35.4], [15.0, 23.3, 10.0, 27.1]; w = .26   # Goal: goal_summary.txt, 48 starts
for k, (v, c, lab) in enumerate(((o, OURS, 'Ours'), (t, TV, 'TurboVLA'), (sm, SMOL, 'SmolVLA'))):
    xs = [i + (k - 1) * w for i in range(4)]; b.bar(xs, v, width=w, color=c, label=lab)
    for x, y in zip(xs, v): b.text(x, y + 1, f'{y:.0f}', ha='center', fontsize=10, color=MUTED)
b.set_xticks(range(4)); b.set_xticklabels(['Spatial', 'Object', 'LIBERO-10', 'Goal']); b.set_xlim(-.6, 3.6); b.set_ylim(0, 85)
b.legend(frameon=False, fontsize=10.5, ncol=3, loc='upper left'); b.set_title('By suite (60 episodes each; Goal 48)', loc='left')
save(fig, 'en_libero_pro.png')

# latency swap
fig, ax = plt.subplots(figsize=(7.5, 4.3))
fast, slow = [64.4, 57.8], [60.8, 51.4]
for i, c in enumerate((OURS, TV)):
    ax.bar(i - .19, fast[i], .36, color=c, label='50 ms decision' if i == 0 else None)
    ax.bar(i + .19, slow[i], .36, color=c, alpha=.4, hatch='//', edgecolor='white', label='1.2 s decision' if i == 0 else None)
    ax.text(i - .19, fast[i] + .6, f'{fast[i]:.1f}', ha='center', weight='bold', color=INK); ax.text(i + .19, slow[i] + .6, f'{slow[i]:.1f}', ha='center', weight='bold', color=INK)
ax.set_xticks([0, 1]); ax.set_xticklabels(['Ours', 'TurboVLA']); ax.set_ylim(40, 72); ax.set_ylabel('success, moving target (%)')
ax.set_title('Mean of 5, 10, 15 cm/s; 120 episodes per cell', loc='left')
leg = ax.legend(frameon=False, loc='upper right', fontsize=10.5)
for h in leg.legend_handles: h.set_color('#7A8496')
save(fig, 'en_delay_swap.png')

# speed sweep
fig, ax = plt.subplots(figsize=(7.5, 4.3))
v = [0, 5, 10, 15]; o = [80.8, 74.2, 55.8, 65.0]; t = [73.3, 55.0, 52.5, 46.7]
ax.plot(v, o, '-o', color=OURS, lw=2.5, ms=7, label='Ours (50 ms)'); ax.plot(v, t, '-o', color=TV, lw=2.5, ms=7, label='TurboVLA (1.2 s)')
for x, y1, y2 in zip(v, o, t): ax.text(x, y1 + 2, f'{y1:.0f}', ha='center', color=OURS, weight='bold'); ax.text(x, y2 - 5, f'{y2:.0f}', ha='center', color=TV, weight='bold')
ax.set_xticks(v); ax.set_xticklabels(['still', '5 cm/s', '10 cm/s', '15 cm/s']); ax.set_ylim(35, 92); ax.set_ylabel('success (%)')
ax.legend(frameon=False, loc='lower left'); ax.set_title('Deployed settings, 120 episodes per speed', loc='left')
save(fig, 'en_speed.png')

# DAgger loop diagram (training slide)
from matplotlib.patches import FancyArrowPatch
fig, ax = plt.subplots(figsize=(9, 5.2)); ax.set(xlim=(-4, 104), ylim=(-6, 60)); ax.axis('off')
B = [(50, 50, 'Student policy (21.5M)\ndrives the arm', OURS, 'white'),
     (85, 24, 'π0.5 teacher labels\nevery visited state', '#1F8A70', 'white'),
     (50, 2, 'Add to the dataset, with\nteacher rollouts in varied scenes', '#ECEFF4', INK),
     (15, 24, 'Retrain the\nstudent', '#ECEFF4', INK)]
for x, y, t, fc, tc in B:
    ax.add_patch(FancyBboxPatch((x - 17, y - 6), 34, 12, boxstyle='round,pad=0.4,rounding_size=1.5', fc=fc, ec='none'))
    ax.text(x, y, t, ha='center', va='center', fontsize=10.5, color=tc, weight='bold' if tc == 'white' else 'normal')
for (x1, y1), (x2, y2) in [((66, 49), (82, 31.5)), ((82, 16.5), (66, 6)), ((34, 6), (18, 16.5)), ((18, 31.5), (34, 49))]:
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=18, lw=2, color='#7A8496', connectionstyle='arc3,rad=-0.25'))
ax.text(50, 27, 'states the student\nactually reaches,\nincluding its mistakes', ha='center', va='center', fontsize=10.5, color=MUTED, style='italic')
save(fig, 'en_dagger_loop.png')

# one decision on the board: where each part runs (encoder 9.9 ms per frame, head about 30 ms: board-design row; 47 ms end to end)
fig, ax = plt.subplots(figsize=(12, 2.9)); ax.set(xlim=(-14, 62), ylim=(-0.9, 3.0)); ax.axis('off')
NPU_C, CPU_C = '#0072B2', '#009E73'
for y, lab, c in ((2.0, 'Hailo-8L NPU', NPU_C), (0.8, 'Pi 5 CPU', CPU_C)):
    ax.text(-1.2, y, lab, ha='right', va='center', fontsize=12.5, weight='bold', color=c)
    ax.plot([0, 60], [y, y], color=GRID, lw=1, zorder=0)
ax.add_patch(FancyBboxPatch((0, 1.65), 9.9, 0.7, boxstyle='round,pad=0,rounding_size=.15', fc=NPU_C, ec='none'))
ax.text(4.95, 2.0, 'encoder\n≈10 ms', ha='center', va='center', color='white', fontsize=10, weight='bold', linespacing=1.1)
ax.add_patch(FancyBboxPatch((9.9, 0.45), 30, 0.7, boxstyle='round,pad=0,rounding_size=.15', fc=CPU_C, ec='none'))
ax.text(24.9, 0.8, 'flow-matching head, 4 flow steps  ≈30 ms', ha='center', va='center', color='white', fontsize=10.5, weight='bold')
ax.add_patch(Rectangle((39.9, 0.45), 7.1, 0.7, fc='#C9CED8', ec='none'))
ax.text(43.45, 0.8, 'rest', ha='center', va='center', color=INK, fontsize=10)
ax.plot([50, 50], [0.2, 2.6], color=INK, ls=':', lw=1.4); ax.text(50.4, 2.55, '50 ms control step', fontsize=10.5, color=INK, va='top')
ax.annotate('', xy=(47, -0.25), xytext=(0, -0.25), arrowprops=dict(arrowstyle='<->', color=INK, lw=1.2))
ax.text(23.5, -0.42, 'one decision: 47 ms, measured end to end on the Pi', ha='center', va='top', fontsize=11, color=INK)
save(fig, 'en_lanes.png')

# slide 4, one figure: bottom = 3.6 s timeline split into model time and action time (both policies);
# top = one of our 47 ms model blocks zoomed out into where it runs on the board
from matplotlib.patches import ConnectionPatch
fig = plt.figure(figsize=(12, 5.6))
axz = fig.add_axes([0.13, 0.58, 0.80, 0.40]); axt = fig.add_axes([0.02, 0.02, 0.96, 0.46])
axz.set(xlim=(-14, 62), ylim=(-1.0, 2.8)); axz.axis('off')
NPU_C, CPU_C = '#0072B2', '#009E73'
for y, lab, c in ((2.0, 'Hailo-8L NPU', NPU_C), (0.8, 'Pi 5 CPU', CPU_C)):
    axz.text(-1.2, y, lab, ha='right', va='center', fontsize=12, weight='bold', color=c)
    axz.plot([0, 60], [y, y], color=GRID, lw=1, zorder=0)
axz.add_patch(FancyBboxPatch((0, 1.65), 9.9, 0.7, boxstyle='round,pad=0,rounding_size=.15', fc=NPU_C, ec='none'))
axz.text(4.95, 2.0, 'encoder\n≈10 ms', ha='center', va='center', color='white', fontsize=10, weight='bold', linespacing=1.1)
axz.add_patch(FancyBboxPatch((9.9, 0.45), 30, 0.7, boxstyle='round,pad=0,rounding_size=.15', fc=CPU_C, ec='none'))
axz.text(24.9, 0.8, 'flow-matching head, 4 flow steps  ≈30 ms', ha='center', va='center', color='white', fontsize=10.5, weight='bold')
axz.add_patch(Rectangle((39.9, 0.45), 7.1, 0.7, fc='#C9CED8', ec='none'))
axz.text(43.45, 0.8, 'rest', ha='center', va='center', color=INK, fontsize=10)
axz.plot([50, 50], [0.2, 2.6], color=INK, ls=':', lw=1.4); axz.text(50.4, 2.55, '50 ms control step', fontsize=10.5, color=INK, va='top')
axz.annotate('', xy=(47, -0.25), xytext=(0, -0.25), arrowprops=dict(arrowstyle='<->', color=INK, lw=1.2))
axz.text(23.5, -0.42, 'one decision of ours: 47 ms, measured end to end on the Pi', ha='center', va='top', fontsize=11, color=INK)

T = 3600; MOD_O = MOD_T = '#5A6B85'; ACT = '#F2C46B'
axt.set(xlim=(-560, T + 20), ylim=(-0.45, 3.5)); axt.axis('off')
rows = {'Ours': (2.95, 2.4, OURS), 'TurboVLA': (1.35, 0.8, TV)}
for name, (ym, ya, c) in rows.items():
    axt.text(-330, (ym + ya) / 2, name, ha='right', va='center', fontsize=13, weight='bold', color=c)
    axt.text(-25, ym, 'model', ha='right', va='center', fontsize=10, color=MUTED)
    axt.text(-25, ya, 'arm moving', ha='right', va='center', fontsize=10, color=MUTED)
    for y in (ym, ya): axt.plot([0, T], [y, y], color=GRID, lw=.8, zorder=0)
H = .38
for k in range(T // 400):
    axt.add_patch(Rectangle((k * 400 + 6, 2.4 - H / 2), 388, H, fc=ACT, ec='none'))
    axt.text(k * 400 + 200, 2.4, '8 actions', ha='center', va='center', fontsize=9.5, color='#5A3A00')
for k in range(T // 400):
    axt.add_patch(Rectangle((k * 400 + 353, 2.95 - H / 2), 47, H, fc=MOD_O, ec='none'))
ZK = 4; zx0 = ZK * 400 + 353
axt.add_patch(Rectangle((zx0 - 6, 2.95 - H / 2 - .04), 59, H + .08, fc='none', ec=INK, lw=1.2))
t = 0
while t < T:
    w = min(1200, T - t); axt.add_patch(Rectangle((t, 1.35 - H / 2), w, H, fc=MOD_T, ec='none'))
    if w == 1200: axt.text(t + 600, 1.35, 'computing 1.2 s', ha='center', va='center', fontsize=10, color='white', weight='bold')
    t += 1200
    if t >= T: break
    w = min(600, T - t); axt.add_patch(Rectangle((t + 6, .8 - H / 2), w - 12, H, fc=ACT, ec='none'))
    axt.text(t + w / 2, .8, '12 actions', ha='center', va='center', fontsize=9.5, color='#5A3A00'); t += 600
for x0 in (0, 1800, 3600):
    if x0 < T: axt.text(x0 + 600, .8, 'arm stopped', ha='center', va='center', fontsize=9.5, color='#8E1F17', style='italic')
axt.plot([0, T], [.3, .3], color=INK, lw=.8)
for x in range(0, T + 1, 600): axt.plot([x, x], [.25, .35], color=INK, lw=1); axt.text(x, .12, f'{x/1000:g} s', ha='center', va='top', fontsize=9.5, color=MUTED)
for xa, xb in ((zx0 - 6, 0), (zx0 + 53, 47)):
    fig.add_artist(ConnectionPatch(xyA=(xa, 2.95 + H / 2 + .04), coordsA=axt.transData, xyB=(xb, -0.95), coordsB=axz.transData,
                                   color=INK, lw=.9, ls='--'))
save(fig, 'en_opt.png')
