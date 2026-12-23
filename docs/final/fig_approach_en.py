# Deck bridge slide (problem -> approach). Three columns, problem on top (red), our answer below (blue).
# 1 fit the Pi: drawn Pi 5 board; pi0.5 3.6B does not fit; ours: encoder on the Hailo-8L NPU, flow head on the CPU.
# 2 keep up with a moving target: top-down sketch; at 10 cm/s a 1.2 s old image puts the bowl 12 cm off, a 50 ms one 0.5 cm.
# 3 keep the skill: top-down sketch; demos-only student drifts into a state it never saw and misses the bowl;
#   with pi0.5 labels at the student's own states (DAgger) it learns to steer back.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Ellipse
from PIL import Image
import numpy as np
INK, MUTED, BAD, OURS, TEACH, PIG, OK = '#14213D', '#5A6478', '#C0392B', '#2563C9', '#D6336C', '#2E7D4F', '#1E9E5A'
FR = 'fig/approach/f_{}.png'
fig = plt.figure(figsize=(18, 9.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set(xlim=(0, 180), ylim=(0, 94)); ax.axis('off')
COLS = [(1, 38, 'Fit the Pi'), (41, 82, 'Keep up with a moving target'), (125, 54, 'Keep the skill')]
for x, w, t in COLS:
    ax.add_patch(FancyBboxPatch((x, 47), w, 37, boxstyle='round,pad=0,rounding_size=1.5', fc='#FBEDEC', ec='none'))
    ax.add_patch(FancyBboxPatch((x, 2), w, 37, boxstyle='round,pad=0,rounding_size=1.5', fc='#EAF1FB', ec='none'))
    ax.text(x + w / 2, 89.5, t, ha='center', va='center', fontsize=21, weight='bold', color=INK)
    ax.add_patch(FancyArrowPatch((x + w / 2, 46.2), (x + w / 2, 39.8), arrowstyle='-|>', mutation_scale=30, color=INK, lw=3))
def tag(x, y, t, c): ax.text(x, y, t, fontsize=13, weight='bold', color='white', va='center', bbox=dict(boxstyle='round,pad=0.3', fc=c, ec='none'))
for x, w, _ in COLS: tag(x + 1.5, 81, 'problem', BAD); tag(x + 1.5, 36, 'ours', OURS)
def text(x, y, t, c=INK, fs=15, **k): ax.text(x, y, t, fontsize=fs, color=c, va='center', **k)
def board(x, y, w, h):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=1', fc=PIG, ec='#1E5A37', lw=1.5))
    for k in range(int((w - 3) / 1.8)): ax.add_patch(Rectangle((x + 1.5 + k * 1.8, y + h - 1.6), .9, .9, fc='#E8C547', ec='none'))
    ax.text(x + w - 1, y + .9, 'Raspberry Pi 5', ha='right', va='bottom', fontsize=10, color='white', weight='bold')
# --- column 1
x0 = 1
board(x0 + 3, 54, 22, 17)
ax.add_patch(FancyBboxPatch((x0 + 12, 58), 23, 19, boxstyle='round,pad=0,rounding_size=1', fc='#AEB6C4', ec=BAD, lw=2.5, alpha=.92))
ax.text(x0 + 23.5, 70, 'π0.5  3.6B', ha='center', fontsize=17, weight='bold', color=INK); ax.text(x0 + 23.5, 64, 'does not fit', ha='center', fontsize=14, color=BAD, style='italic', weight='bold')
text(x0 + 3, 50.5, 'large VLAs are too big for the Pi', MUTED, 13.5, style='italic')
board(x0 + 3, 12, 32, 20)
ax.add_patch(FancyBboxPatch((x0 + 5.5, 16), 12, 10, boxstyle='round,pad=0,rounding_size=.6', fc='#222', ec='none'))
ax.text(x0 + 11.5, 22.6, 'Hailo-8L', ha='center', fontsize=10.5, color='white', weight='bold'); ax.text(x0 + 11.5, 18.6, 'encoder', ha='center', fontsize=12, color='#9CC3FF', weight='bold')
ax.add_patch(FancyBboxPatch((x0 + 20.5, 16), 12, 10, boxstyle='round,pad=0,rounding_size=.6', fc='#555', ec='none'))
ax.text(x0 + 26.5, 22.6, 'CPU', ha='center', fontsize=10.5, color='white', weight='bold'); ax.text(x0 + 26.5, 18.6, 'flow head', ha='center', fontsize=12, color='#9CC3FF', weight='bold')
text(x0 + 3, 6.5, 'small model split over NPU and CPU', MUTED, 13.5, style='italic')
# --- column 2: top-down sketch of acting on an old image (target on a belt at 10 cm/s: 1.2 s -> 12 cm, 50 ms -> 0.5 cm)
x0 = 41
def belt(y):
    ax.add_patch(FancyBboxPatch((x0 + 4, y), 74, 9, boxstyle='round,pad=0,rounding_size=1', fc='#D9DDE4', ec='none'))
    for k in range(9): ax.text(x0 + 8 + k * 8, y + 4.5, '›', fontsize=22, color='#A4ACBA', ha='center', va='center', weight='bold')
    ax.text(x0 + 77, y + 11.5, 'target moves 10 cm/s  →', ha='right', fontsize=12, color=MUTED, style='italic')
def bowl(x, y, ghost=False):
    ax.add_patch(Ellipse((x, y), 8, 5.4, fc='none' if ghost else '#E69F00', ec='#9A6A00' if not ghost else MUTED, lw=2, ls='--' if ghost else '-', zorder=4, alpha=1))
def gripper(x, y, c):
    ax.add_patch(Rectangle((x - 5, y + 4.2), 10, 1.6, fc=c, ec='none', zorder=6))
    for d in (-5, 3.6): ax.add_patch(Rectangle((x + d, y - 3.4), 1.4, 7.6, fc=c, ec='none', zorder=6))
    ax.add_patch(Rectangle((x - .8, y + 5.8), 1.6, 6, fc=c, ec='none', zorder=6))
def panel(y, gx, ax_, c, lab_ghost, lab_real, dist, ok):
    belt(y)
    bowl(gx, y + 4.5, ghost=True); ax.text(gx, y - 2.6, lab_ghost, ha='center', fontsize=12, color=MUTED, weight='bold')
    bowl(ax_, y + 4.5)
    if ok:
        ax.text(ax_ + 6, y + 15, '✓', fontsize=28, color=OK, weight='bold', va='center')
    else:
        ax.text(ax_, y - 2.2, lab_real, ha='center', fontsize=12, color='#9A6A00', weight='bold')
        ax.add_patch(FancyArrowPatch((gx + 4.5, y + 4.5), (ax_ - 4.5, y + 4.5), arrowstyle='-|>', mutation_scale=18, color='#9A6A00', lw=2.2, zorder=5))
        ax.text((gx + ax_) / 2, y + 7.2, dist, ha='center', fontsize=13, color='#9A6A00', weight='bold', zorder=5)
        ax.text(gx + 7, y + 15, '✗', fontsize=28, color=BAD, weight='bold', va='center')
    gripper(gx, y + 5.2, c)
# problem: grasps at the old position
panel(57, x0 + 20, x0 + 58, BAD, 'seen 1.2 s ago', 'the bowl now', '12 cm', False)
ax.text(x0 + 79.5, 80.5, '1.2 s per decision', ha='right', fontsize=14, color=BAD, weight='bold', va='center')
text(x0 + 4, 50.7, 'acts on an old image: grasps where the bowl was', BAD, 13, weight='bold')
# ours: the bowl has barely moved
panel(12, x0 + 38, x0 + 38.5, OURS, 'seen 50 ms ago: moved only 0.5 cm', '', '', True)
ax.text(x0 + 79.5, 35.5, '50 ms per decision', ha='right', fontsize=14, color=OURS, weight='bold', va='center')
text(x0 + 4, 5.7, 'decides fast and keeps moving (asynchronous chunks)', OURS, 13, weight='bold')
# --- column 3: top-down sketch
x0 = 125
def scene(y0):
    ax.add_patch(Ellipse((x0 + 46, y0 + 20), 7, 5, fc='#E69F00', ec='#9A6A00', lw=1.5, zorder=3)); ax.text(x0 + 46, y0 + 20, 'bowl', ha='center', va='center', fontsize=11, weight='bold', color=INK, zorder=4)
    ax.add_patch(Circle((x0 + 6, y0 + 8), 2.2, fc=INK, zorder=3)); ax.text(x0 + 6, y0 + 3.6, 'gripper', ha='center', fontsize=11, color=INK, weight='bold')
    t = np.linspace(0, 1, 60); ax.plot(x0 + 8 + 34 * t, y0 + 9 + 9.5 * t, color='#8A93A6', lw=7, alpha=.45, solid_capstyle='round', zorder=2)
    ax.text(x0 + 27, y0 + 17.8, 'demonstrations', fontsize=11.5, color=MUTED, weight='bold', rotation=14, ha='center')
    return t
t = scene(51)
dx, dy = x0 + 8 + 20 * t, 51 + 9 + 4 * t - 6 * t ** 2           # drift below the demos
ax.plot(dx, dy, color=OURS, lw=3, zorder=4)
ax.add_patch(Circle((dx[-1], dy[-1]), 3.4, fc='none', ec=BAD, lw=2, ls='--', zorder=4))
ex, ey = dx[-1] + 14 * t, dy[-1] - 3 * t                         # wrong action in the unseen state
ax.plot(ex, ey, color=BAD, lw=3, ls='--', zorder=4); ax.text(ex[-1] + 1, ey[-1], '✗', fontsize=22, color=BAD, weight='bold', va='center')
text(x0 + 27, 50.7, 'never saw this state → wrong action, misses', BAD, 12.5, weight='bold', ha='center')
ax.text(dx[-1], dy[-1] - 5.2, 'unseen', ha='center', fontsize=11, color=BAD, weight='bold')
t = scene(6)
dx, dy = x0 + 8 + 20 * t, 6 + 9 + 4 * t - 6 * t ** 2
ax.plot(dx, dy, color=OURS, lw=3, zorder=4)
bx = dx[-1] + (x0 + 42.5 - dx[-1]) * t; by = dy[-1] + (6 + 19 - dy[-1]) * t ** 1.5
ax.plot(bx, by, color=OURS, lw=3, zorder=4); ax.text(bx[-1] - 1.5, by[-1] + 3.4, '✓', fontsize=22, color=OK, weight='bold', va='center')
for k in (25, 40, 59):
    xk, yk = dx[k], dy[k]
    ax.add_patch(FancyArrowPatch((xk, yk), (xk + 3, yk + 5.5), arrowstyle='-|>', mutation_scale=16, color=TEACH, lw=2.6, zorder=5))
ax.text(dx[40] + 2, dy[40] - 4.6, 'π0.5 labels the\nstudent\'s own states', fontsize=12, color=TEACH, weight='bold', ha='center', va='center', linespacing=1.1)
text(x0 + 27, 5.7, 'learns to steer back (on-policy, DAgger)', OURS, 12.5, weight='bold', ha='center')
fig.savefig('fig/en_approach.png', dpi=170, facecolor='white'); print('ok')
