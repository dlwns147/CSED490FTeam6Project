# Deck slide 8: the gain is not only speed (pro_final/delay_summary.txt, 2x2 delay swap, GPU, mean of 5/10/15 cm/s,
# 120 episodes per cell). Shown: TurboVLA 1.2 s 51.4, ours 1.2 s 60.8 (+9.4 [+1.4, +17.5]), ours 50 ms 64.4 (+3.6).
# Faded: TurboVLA 50 ms 57.8; ours - TurboVLA at 50 ms +6.7 [-1.1, +14.7].
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK, MUTED, TV, OURS = '#14213D', '#5A6478', '#E06A1F', '#2563C9'
fig, ax = plt.subplots(figsize=(10, 5.6)); B = 40; W = .6
bars = [(0, 64.4, OURS, 1), (1, 57.8, TV, .25), (2.2, 60.8, OURS, 1), (3.2, 51.4, TV, 1)]
for x, v, c, al in bars:
    ax.bar(x, v - B, W, bottom=B, color=c, alpha=al)
    ax.text(x, v + .4, f'{v:.1f}', ha='center', va='bottom', fontsize=15, weight='bold', color=INK, alpha=1 if al == 1 else .35)
ax.axvspan(1.7, 3.65, color='#EEF1F6', zorder=0)
ax.text(.5, 73.2, 'at 50 ms', ha='center', fontsize=14, color=INK, weight='bold')
ax.text(2.7, 73.2, 'same 1.2 s delay', ha='center', fontsize=14, color=INK, weight='bold')
top = 64.6
ax.plot([2.2, 2.2, 3.2, 3.2], [top - .8, top, top, top - .8], color=OURS, lw=2)
ax.text(2.7, top + .5, '+9.4  training', ha='center', va='bottom', fontsize=14, color=OURS, weight='bold')
xa = 2.2 - W / 2 - .1
ax.plot([W / 2, xa + .05], [64.4, 64.4], color=MUTED, ls=':', lw=1.3)
ax.annotate('', xy=(xa, 64.4), xytext=(xa, 60.8), arrowprops=dict(arrowstyle='->', color=MUTED, lw=1.8))
ax.text(xa - .06, 62.4, '+3.6\nspeed', ha='right', va='center', fontsize=13, color=MUTED, weight='bold', linespacing=1.1)
ax.set_xticks([0, 1, 2.2, 3.2]); ax.set_xticklabels(['Ours\n50 ms', 'TurboVLA\n50 ms', 'Ours\n1.2 s', 'TurboVLA\n1.2 s'], fontsize=14, color=INK)
ax.get_xticklabels()[1].set_alpha(.4)
ax.set_xlim(-.45, 3.65); ax.set_ylim(B, 75)
ax.set_ylabel('success, moving target (%)', fontsize=12, color=MUTED); ax.tick_params(axis='y', labelsize=11, colors=MUTED)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
fig.savefig('fig/en_gain.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
