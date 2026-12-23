# Deck slide 5: what is distilled, and where the training states come from (DAgger loop). Run from docs/final.
# Encoder: student learns CLIP RN50x4's 7x7x64 features (docs/PART2_LEARNING.md 2c). Head: learns pi0.5's action chunks
# at the states the student itself reaches (DAgger rounds; dagger2/dagger3 heads).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from PIL import Image
OURS = '#2563C9'; TEACH = '#CC79A7'; INK = '#14213D'; MUTED = '#5A6478'
plt.rcParams['font.family'] = 'DejaVu Sans'
img = np.asarray(Image.open('fig/io_in.png').convert('RGB'))
fig, ax = plt.subplots(figsize=(10, 6.4)); ax.set(xlim=(0, 100), ylim=(-7, 64)); ax.axis('off')
def box(x, y, w, h, t, c, fs=12.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.2,rounding_size=1', fc=c, ec='none'))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, color='white', weight='bold', linespacing=1.15)
def arr(x0, y0, x1, y1, c='#444'): ax.annotate('', xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle='->', color=c, lw=1.5))
def grid(x, y, c, s=1.0):
    rng = np.random.default_rng(3)
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((x + i * s, y + j * s), s * .92, s * .92, fc=c, ec='none', alpha=.25 + .75 * rng.random()))
def chunk(x, y, c):
    t = np.linspace(0, 1, 8); ax.plot(x + 7 * t, y + 2.6 * np.sin(np.pi * t), color=c, lw=2); ax.scatter(x + 7 * t, y + 2.6 * np.sin(np.pi * t), s=9, c=c, zorder=3)
# panel titles
ax.text(1, 62, 'Encoder copies CLIP', fontsize=14.5, weight='bold', color=INK, va='center')
ax.text(52, 62, 'Head copies π0.5', fontsize=14.5, weight='bold', color=INK, va='center')
for x0, teach, stud, out in ((1, 'CLIP RN50x4\n66M', '9.5M CNN', 'grid'), (52, 'π0.5\n3.6B', '12M head', 'chunk')):
    ax.imshow(img, extent=(x0, x0 + 11, 36, 51))
    box(x0 + 15, 47, 16, 8, teach, TEACH, fs=10.5); box(x0 + 15, 31, 16, 8, stud, OURS)
    arr(x0 + 11.3, 45.5, x0 + 14.6, 50); arr(x0 + 11.3, 41.5, x0 + 14.6, 36)
    arr(x0 + 31.5, 51, x0 + 34.2, 51); arr(x0 + 31.5, 35, x0 + 34.2, 35)
    if out == 'grid': grid(x0 + 35, 49, TEACH); grid(x0 + 35, 33, OURS); lab = 'match the 7×7 features'
    else: chunk(x0 + 35, 49.5, TEACH); chunk(x0 + 35, 33.5, OURS); lab = 'match the 8-action chunk'
    ax.text(x0 + 38.5, 44.5, '≈', ha='center', va='center', fontsize=20, color=INK)
    ax.text(x0 + 24, 28.3, lab, ha='center', va='top', fontsize=12.5, color=INK, style='italic')
ax.text(52, 25, '', fontsize=1)
ax.text(1 + 5.5, 35.2, 'camera image', ha='center', va='top', fontsize=11, color=MUTED); ax.text(52 + 5.5, 35.2, 'a state the\nstudent reached', ha='center', va='top', fontsize=11, color=MUTED, linespacing=1.25)
# Demonstrations only vs on-policy (DAgger): paths (schematic, top view) and the training data each one builds
from matplotlib.patches import Ellipse
ax.plot([1, 99], [24.5, 24.5], color='#D9DEE7', lw=1)
GR = '#009E73'; DG = '#8A93A3'
t = np.linspace(0, 1, 40)
def panel(x0, title, tc):
    ax.add_patch(FancyBboxPatch((x0, -6.3), 47, 27.8, boxstyle='round,pad=0.2,rounding_size=1', fc='#F5F6F8', ec='none'))
    ax.text(x0 + 1.5, 19.6, title, ha='left', va='center', fontsize=14, weight='bold', color=tc)
    ax.add_patch(Ellipse((x0 + 25, 13.0), 5.5, 3.0, fc='white', ec='#B0B6C2', lw=1.5)); ax.text(x0 + 25, 10.8, 'plate', ha='center', va='top', fontsize=9.5, color=MUTED)
    ax.scatter([x0 + 3], [5], s=40, c=INK, zorder=4)
    px, py = x0 + 3 + 20 * t, 5 + 7.8 * t
    ax.plot(px, py, color=DG, ls='--', lw=1.5)
    for k in (8, 20, 31):
        ax.annotate('', xy=(px[k] + 2.4, py[k] + .95), xytext=(px[k], py[k]), arrowprops=dict(arrowstyle='->', color=DG, lw=1.9))
    return x0 + 3 + 17 * t, 5 + 4.6 * t - 3.4 * t ** 2
def data(x0, rows):
    X = x0 + 31.5
    ax.text(X + 7.25, 15.6, 'training pairs\n(state → action)', ha='center', va='center', linespacing=1.3, fontsize=10.5, weight='bold', color=INK)
    for i, (c, lab) in enumerate(rows):
        y = 11.6 - i * 3.0
        ax.add_patch(FancyBboxPatch((X, y - .9), 14.5, 1.8, boxstyle='round,pad=0.05,rounding_size=.4', fc=c, ec='none'))
        ax.text(X + 7.25, y, lab, ha='center', va='center', fontsize=9.5, color='white', weight='bold')
    return X
DEMO = [(DG, 'demo action')] * 3
# left: demonstrations only
dx, dy = panel(1, 'Demonstrations only', DG)
ax.plot(dx, dy, color=OURS, lw=2.6)
ax.text(dx[-1] + .7, dy[-1] + .1, '✗', fontsize=15, color='#C0392B', va='center', weight='bold')
ax.text(dx[-1] - 8, dy[-1] - 3.2, 'unseen state,\nno label', fontsize=10, color=OURS, va='top')
data(1, DEMO)
# right: on-policy, pi0.5's actions at the student's states become new training pairs
dx, dy = panel(51, 'On-policy (DAgger)', TEACH)
ax.plot(dx, dy, color=OURS, lw=2.2, alpha=.4)
for k in (14, 26, 38):
    ax.annotate('', xy=(dx[k] + 1.6, dy[k] + 2.7), xytext=(dx[k], dy[k]), arrowprops=dict(arrowstyle='->', color=TEACH, lw=2.3))
    ax.scatter([dx[k]], [dy[k]], s=18, c=OURS, zorder=4)
ax.text(dx[8] - 1, dy[8] - 3.2, 'π0.5 action at\nthe student\'s state', fontsize=10.5, linespacing=1.3, color=TEACH, va='top', weight='bold')
X = data(51, DEMO + [(TEACH, 'π0.5 action')] * 2)
ax.add_patch(FancyArrowPatch((dx[38] + 2.2, dy[38] + 1.0), (X - .3, 11.6 - 3 * 3.0), connectionstyle='arc3,rad=0.25', arrowstyle='->', mutation_scale=14, color=TEACH, lw=1.6))
ax.text(X + 7.25, -4.0, '→ retrain', ha='center', va='center', fontsize=11, weight='bold', color=GR)
fig.savefig('fig/en_distill.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
