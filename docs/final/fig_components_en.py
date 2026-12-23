# Deck: model components in the same visual language as fig_model_en.py (camera image, trapezoid encoder, layered head,
# action trajectory), with real example inputs and one short reason per component. Run from docs/final.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle
from PIL import Image
Gr = '#009E73'; B = '#0072B2'; P = '#CC79A7'; O = '#E69F00'; WHY = '#404040'
plt.rcParams['font.family'] = 'DejaVu Sans'
img = np.asarray(Image.open('fig/io_in.png').convert('RGB'))      # latency demo, ours at 50 ms, step 16 (0.8 s)
out = np.asarray(Image.open('fig/io_out.png').convert('RGB'))     # same run, step 24: after the 8 actions
fig, ax = plt.subplots(figsize=(12.8, 5.0)); ax.set(xlim=(0, 128), ylim=(-18, 33)); ax.axis('off'); ax.set_aspect('auto')
def arr(x1, y1, x2, y2, c='#333', cs=None):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', color=c, lw=1.5, connectionstyle=cs or 'arc3'))
def why(x, y, t, c=WHY, ha='center'):
    ax.text(x, y, t, ha=ha, va='top', fontsize=9, color=c, style='italic', linespacing=1.25)
# inputs: camera image, instruction, robot state
ax.imshow(img, extent=(0, 14, 9, 25)); ax.text(7, 26.5, 'camera image', ha='center', fontsize=9.5)
ax.add_patch(FancyBboxPatch((0, -5.0), 20, 3.4, boxstyle='round,pad=0.2,rounding_size=.6', fc=P, ec='none'))
ax.text(10, -3.3, '"put the bowl on the plate"', ha='center', va='center', fontsize=8, color='white')
ax.text(10, -0.7, 'instruction', ha='center', fontsize=9.5)
rng = np.random.default_rng(3)
for k in range(8): ax.add_patch(Rectangle((3 + k * 1.6, -16.2), 1.4, 2.4, fc=plt.cm.Greys(.3 + .5 * rng.random()), ec='none'))
ax.text(10, -12.6, 'robot state (arm, gripper)', ha='center', fontsize=9.5)
# vision encoder: trapezoid
ax.add_patch(Polygon([(18, 25), (18, 9), (31, 13), (31, 21)], closed=True, fc=B, ec='none'))
ax.text(24.5, 17, 'Vision\nencoder', ha='center', va='center', color='white', fontsize=10.5, weight='bold', linespacing=1.1)
ax.text(24.5, 7.6, '9.5M CNN', ha='center', va='top', fontsize=9, color=B, weight='bold')
why(24.5, 5.4, '10 ms\n(RN50x4: 57 ms)')
arr(14.5, 17, 17.6, 17)
# language encoder
ax.add_patch(FancyBboxPatch((38, -7.4), 13, 4.6, boxstyle='round,pad=0.2,rounding_size=.6', fc='white', ec=P, lw=1.8))
ax.text(44.5, -5.1, 'Language\nencoder', ha='center', va='center', fontsize=9, color=P, weight='bold', linespacing=1.05)
ax.text(44.5, -8.4, '63M CLIP RN50 text', ha='center', va='top', fontsize=9, color=P, weight='bold')
why(44.5, -10.3, 'once per task')
ax.plot([20.4, 30, 30], [-3.3, -3.3, -5.1], color='#333', lw=1.5); arr(30, -5.1, 37.6, -5.1)
# keypoints (as in docs/proposal/fig_model.py): faded scene + 7x7 grid; each heatmap is a soft set of hot cells, keypoint = weighted centre.
# Cell placement is illustrative, not a learned heatmap.
X0, X1, Y0, Y1 = 37.5, 50.5, 9.0, 22.0; cw = (X1 - X0) / 7
ax.imshow(img, extent=(X0, X1, Y0, Y1), alpha=.55)
for k in range(8):
    ax.plot([X0 + k * cw] * 2, [Y0, Y1], color='#666', lw=.4); ax.plot([X0, X1], [Y0 + k * cw] * 2, color='#666', lw=.4)
cc = np.arange(7) + .5; CX, CY = np.meshgrid(cc, cc)
for (px, py), col in [((2.7, 1.3), O), ((1.7, 5.1), Gr), ((2.8, 4.8), B)]:   # gripper, plate, bowl in this frame
    sc = -((CX - px) ** 2 + (CY - py) ** 2) / (2 * .42 ** 2); w = np.exp(sc - sc.max()); w /= w.sum()
    for i in range(7):
        for j in range(7):
            if w[i, j] > .04: ax.add_patch(Rectangle((X0 + j * cw, Y1 - (i + 1) * cw), cw, cw, fc=col, alpha=.85 * w[i, j] / w.max(), ec='none'))
    mx, my = (w * CX).sum(), (w * CY).sum()
    ax.scatter(X0 + mx * cw, Y1 - my * cw, s=30, c=col, edgecolors='white', lw=1.2, zorder=4)
ax.text(44, 26.5, 'keypoints', ha='center', fontsize=9.5)
why(44, 7.6, 'spatial softmax picks\nwhere things are')
arr(31.4, 17, 37.1, 17)
# head: stacked layers
for k in range(4): ax.add_patch(FancyBboxPatch((61 + k * 3.4, 9), 2.6, 16, boxstyle='round,pad=0.1,rounding_size=.6', fc=Gr, ec='none'))
ax.text(66.4, 26.5, 'Flow-matching head', ha='center', fontsize=10.5, color=Gr, weight='bold')
ax.text(61, 7.6, '12M MLP (4 blocks)', ha='left', va='top', fontsize=9, color=Gr, weight='bold')
why(61, 5.4, 'same output as π0.5\n→ easy to distill', ha='left')
arr(50.9, 17, 60.6, 17)
ax.plot([51.4, 55.5, 55.5], [-5.1, -5.1, 12.5], color=P, lw=1.5); arr(55.5, 12.5, 60.6, 12.5, P); ax.text(56.0, 13.4, 'FiLM', fontsize=8.5, color=P)
ax.plot([17.4, 57.8, 57.8], [-15.0, -15.0, 10.3], color='#333', lw=1.5); arr(57.8, 10.3, 60.6, 10.3)
# action chunk: trajectory
t = np.linspace(0, 1, 12); xs = 84 + 16 * t; ys = 13 + 7 * np.sin(t * 2.6)
ax.plot(xs, ys, color=O, lw=2); ax.scatter(xs, ys, s=12, c=O, zorder=3)
ax.annotate('', xy=(xs[-1] + .8, ys[-1] - .3), xytext=(xs[-2], ys[-2]), arrowprops=dict(arrowstyle='->', color=O, lw=2))
ax.text(92, 26.5, 'Action chunk', ha='center', fontsize=10.5, color='#B07800', weight='bold')
ax.text(92, 7.6, '8 actions × 7 numbers', ha='center', va='top', fontsize=9, color='#B07800', weight='bold')
why(92, 5.4, 'Δ position, Δ rotation,\ngripper open / close')
arr(75.4, 17, 82.6, 17)
# robot arm
ax.imshow(out, extent=(108, 124, 9, 25)); ax.text(116, 26.5, 'after 8 actions (0.4 s)', ha='center', fontsize=9.5)
arr(101, 17, 107.6, 17)
# where each part runs
def zone(x0, y0, x1, y1, c, lab, below=False):
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle='round,pad=0,rounding_size=1.2', fc=c, ec='none', alpha=.08, zorder=-1))
    ax.text(x0 + 1, y0 - 0.6 if below else y1 + 0.6, lab, fontsize=11, weight='bold', color=c, va='top' if below else 'bottom')
zone(16.5, 1.0, 32.8, 29.3, B, 'Hailo-8L NPU')
zone(34.0, -13.0, 80.6, 29.3, Gr, 'Pi 5 CPU')
fig.savefig('fig/en_components.png', dpi=200, bbox_inches='tight', facecolor='#FFFFFF'); print('ok')
