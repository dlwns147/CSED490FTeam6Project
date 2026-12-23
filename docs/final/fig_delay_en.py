# Deck setup slide: delays measured on the Pi, then replayed in the GPU simulation (RTX 3090).
# Pi decision times: ours 47 ms (sim: 50 ms, one tick), TurboVLA 1.2 s, SmolVLA 30.3 s (run_all_gpu.sh; target slides at 10 cm/s).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse
INK, MUTED, PI, GPU = '#14213D', '#5A6478', '#C51A4A', '#5A6B85'
fig, ax = plt.subplots(figsize=(9.6, 3.6)); ax.set(xlim=(0, 96), ylim=(0, 36)); ax.axis('off')
def panel(x, w, c, num, title):
    ax.add_patch(FancyBboxPatch((x, 1), w, 33, boxstyle='round,pad=0,rounding_size=1.5', fc='white', ec=c, lw=2))
    ax.add_patch(plt.Circle((x + 3.2, 30.3), 1.9, color=c)); ax.text(x + 3.2, 30.3, num, ha='center', va='center', color='white', fontsize=12, weight='bold')
    ax.text(x + 6.2, 30.3, title, va='center', fontsize=13, weight='bold', color=c)
# 1. measure on the Pi
panel(1, 33, PI, '1', 'Measure on the Pi')
ax.text(3, 25.3, 'decision time on Pi 5 + Hailo-8L', fontsize=10.5, color=MUTED, style='italic', va='center')
for i, (n, t) in enumerate([('ours', '47 ms'), ('TurboVLA', '1.2 s'), ('SmolVLA', '30.3 s')]):
    y = 19.5 - i * 6
    ax.text(4, y, n, fontsize=13, color=INK, va='center', weight='bold' if n == 'ours' else 'normal')
    ax.text(31, y, t, fontsize=13, color=PI, va='center', ha='right', weight='bold')
ax.add_patch(FancyArrowPatch((35, 17.5), (41, 17.5), arrowstyle='-|>', mutation_scale=22, color=INK, lw=2.5))
# 2. replay on the GPU
panel(42, 53, GPU, '2', 'Replay in simulation on RTX 3090')
X0, X1 = 46, 92; ax.plot([X0, X1], [11, 11], color=INK, lw=1.5)
for k in range(24): xx = X0 + k * 2; ax.plot([xx, xx], [10.4, 11.6], color=MUTED, lw=1)
ax.text(X1, 12.3, 'sim, 20 steps/s', ha='right', fontsize=10, color=MUTED)
a, b = 50, 78
ax.add_patch(FancyBboxPatch((a, 12.5), b - a, 3, boxstyle='round,pad=0,rounding_size=.6', fc=PI, ec='none', alpha=.85))
ax.text((a + b) / 2, 14, 'measured Pi delay', ha='center', va='center', fontsize=10, color='white', weight='bold')
ax.annotate('image + state', xy=(a, 12.4), xytext=(a, 5), ha='center', fontsize=10.5, color=INK, arrowprops=dict(arrowstyle='->', color=INK, lw=1.5))
ax.annotate('actions applied', xy=(b, 12.4), xytext=(b, 5), ha='center', fontsize=10.5, color=INK, arrowprops=dict(arrowstyle='->', color=INK, lw=1.5))
# the target keeps sliding meanwhile
for xx, al in [(a, .35), ((a + b) / 2, .6), (b, 1)]:
    ax.add_patch(Ellipse((xx, 21.5), 4.4, 2.4, fc='#E69F00', ec='none', alpha=al))
ax.add_patch(FancyArrowPatch((a + 3, 21.5), (b - 3, 21.5), arrowstyle='->', mutation_scale=15, color='#E69F00', lw=2))
ax.text(46, 25.2, 'the target keeps sliding (10 cm/s)', ha='left', fontsize=10.5, color=INK, style='italic')
fig.savefig('fig/en_delay.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
