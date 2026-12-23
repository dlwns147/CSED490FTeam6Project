# Deck setup slide, bottom row: (1) the policies compared and their decision time measured on the Pi (log scale),
# (2) that delay replayed in the simulation on an RTX 3090. Numbers: ours 47 ms end to end (sim: 50 ms, one tick),
# TurboVLA 1.2 s, SmolVLA 30.3 s (Pi CPU), pi0.5 3.6B does not fit (PI_RESULTS, run_all_gpu.sh; target 10 cm/s).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse
INK, MUTED, PI, GPU = '#14213D', '#5A6478', '#C51A4A', '#5A6B85'
fig = plt.figure(figsize=(16, 3.5))
# frame layer
F = fig.add_axes([0, 0, 1, 1]); F.set(xlim=(0, 160), ylim=(0, 39)); F.axis('off')
def panel(x, w, c, num, title):
    F.add_patch(FancyBboxPatch((x, 1), w, 37, boxstyle='round,pad=0,rounding_size=1.5', fc='none', ec=c, lw=2))
    F.add_patch(plt.Circle((x + 3, 34.3), 1.7, color=c)); F.text(x + 3, 34.3, num, ha='center', va='center', color='white', fontsize=13, weight='bold')
    F.text(x + 5.8, 34.3, title, va='center', fontsize=15, weight='bold', color=c)
panel(1, 88, PI, '1', 'Measure the decision time on the Pi 5 + Hailo-8L')
panel(97, 62, GPU, '2', 'Replay it in simulation on an RTX 3090')
F.add_patch(FancyArrowPatch((89.5, 19), (96.5, 19), arrowstyle='-|>', mutation_scale=24, color=INK, lw=2.5))
# panel 1: bars
ax = fig.add_axes([0.205, 0.17, 0.33, 0.62]); ax.set_xscale('log'); ax.set_xlim(0.02, 100); ax.set_ylim(3.6, -0.7)
R = [('Ours', '21.5M · Hailo-8L NPU + Pi CPU', 0.047, '47 ms', '#2563C9'),
     ('TurboVLA', '216M · Pi CPU', 1.2, '1.2 s', '#E06A1F'),
     ('SmolVLA', '450M · Pi CPU', 30.3, '30.3 s', '#8C6BB1'),
     ('π0.5', '3.6B · our teacher, training only', None, '', '#AEB6C4')]
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.patch.set_alpha(0)
ax.set_yticks([]); ax.set_xticks([0.05, 1, 10, 100]); ax.set_xticklabels(['50 ms', '1 s', '10 s', '100 s'], fontsize=11, color=MUTED)
for i, (n, sub, t, lab, c) in enumerate(R):
    ax.text(0.0105, i - .12, n, ha='right', va='center', fontsize=15, weight='bold', color=c if t else MUTED)
    ax.text(0.0105, i + .3, sub, ha='right', va='center', fontsize=10.5, color=MUTED)
    if t:
        ax.barh(i, t - 0.02, left=0.02, height=.5, color=c)
        ax.text(max(t * 1.12, 0.056), i, lab, va='center', fontsize=13, weight='bold', color=INK)
ax.text(0.024, 3, 'does not fit on the Pi', va='center', fontsize=13, style='italic', color=MUTED)
ax.plot([0.05, 0.05], [-0.7, 2.45], color=INK, ls=':', lw=1.3); ax.text(0.053, -0.55, 'one 50 ms control step', fontsize=10.5, color=INK, va='center')
# panel 2: timeline
X0, X1, a, b = 101, 155, 106, 140
F.plot([X0, X1], [12, 12], color=INK, lw=1.5)
for k in range(28): xx = X0 + k * 2; F.plot([xx, xx], [11.4, 12.6], color=MUTED, lw=1)
F.text(X1, 13.4, 'sim, 20 steps/s', ha='right', fontsize=11, color=MUTED)
F.add_patch(FancyBboxPatch((a, 13.6), b - a, 3.4, boxstyle='round,pad=0,rounding_size=.6', fc=PI, ec='none', alpha=.85))
F.text((a + b) / 2, 15.3, 'measured Pi delay', ha='center', va='center', fontsize=12, color='white', weight='bold')
F.annotate('image + state', xy=(a, 13.4), xytext=(a, 5.5), ha='center', fontsize=12, color=INK, arrowprops=dict(arrowstyle='->', color=INK, lw=1.5))
F.annotate('actions applied', xy=(b, 13.4), xytext=(b, 5.5), ha='center', fontsize=12, color=INK, arrowprops=dict(arrowstyle='->', color=INK, lw=1.5))
for xx, al in [(a, .35), ((a + b) / 2, .6), (b, 1)]:
    F.add_patch(Ellipse((xx, 23), 4.2, 2.6, fc='#E69F00', ec='none', alpha=al))
F.add_patch(FancyArrowPatch((a + 3, 23), (b - 3, 23), arrowstyle='->', mutation_scale=15, color='#E69F00', lw=2))
F.text(X0, 27.8, 'meanwhile the target keeps sliding (10 cm/s)', ha='left', fontsize=12, color=INK, style='italic')
fig.savefig('fig/en_setup_delay.png', dpi=200, facecolor='white'); print('ok')
