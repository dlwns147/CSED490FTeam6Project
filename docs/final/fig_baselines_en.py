# Deck setup slide: the policies compared, one row each: size, where it runs, Pi-measured time per decision (log scale).
# Numbers: ours 47 ms end to end (PI_RESULTS), TurboVLA 1.2 s (Pi CPU), SmolVLA 30.3 s (Pi CPU), pi0.5 3.6B does not fit.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK, MUTED = '#14213D', '#5A6478'
R = [('Ours', '21.5M · Hailo-8L NPU + Pi CPU', 0.047, '47 ms', '#2563C9'),
     ('TurboVLA', '216M · Pi CPU', 1.2, '1.2 s', '#E06A1F'),
     ('SmolVLA', '450M · Pi CPU', 30.3, '30.3 s', '#8C6BB1'),
     ('π0.5', '3.6B · our teacher, training only', None, '', '#AEB6C4')]
fig, ax = plt.subplots(figsize=(9.5, 3.0)); ax.set_xscale('log'); ax.set_xlim(0.02, 100); ax.set_ylim(3.6, -0.7)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.set_yticks([]); ax.set_xticks([0.05, 0.1, 1, 10, 100]); ax.set_xticklabels(['50 ms', '0.1 s', '1 s', '10 s', '100 s'], fontsize=11, color=MUTED)
for i, (n, sub, t, lab, c) in enumerate(R):
    fig.text(0.0, 0, '')  # keep bbox from the axes
    ax.text(0.0105, i - .12, n, ha='right', va='center', fontsize=15, weight='bold', color=c if t else MUTED, transform=ax.get_yaxis_transform() if False else ax.transData)
    ax.text(0.0105, i + .27, sub, ha='right', va='center', fontsize=10.5, color=MUTED)
    if t:
        ax.barh(i, t - 0.02, left=0.02, height=.5, color=c)
        ax.text(max(t * 1.12, 0.056), i, lab, va='center', fontsize=13, weight='bold', color=INK)
ax.text(0.024, 3, 'does not fit on the Pi', va='center', fontsize=13, style='italic', color=MUTED)
ax.plot([0.05, 0.05], [-0.7, 2.45], color=INK, ls=':', lw=1.3); ax.text(0.053, -0.55, 'one 50 ms control step', fontsize=10.5, color=INK, va='center')
ax.set_xlabel('time per decision, measured on the Pi (log scale)', fontsize=11, color=MUTED)
fig.savefig('fig/en_baselines.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
