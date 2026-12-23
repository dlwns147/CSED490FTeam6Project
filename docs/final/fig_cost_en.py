# Deck slide 5: training time per part on one GPU.
# Measured 2026-12-20 on gs09, one RTX 3090 each, both runs at once: encoder distill_x4.py cuda:4 8 12 (DISTILL_NOISE=0.06,
# x4dn3 recipe) 1317 s wall incl. video decoding; head train_t2.py --feat ours (60,000 updates, default recipe) 802 s.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK, MUTED, OURS = '#14213D', '#5A6478', '#2563C9'
fig, ax = plt.subplots(figsize=(6.4, 2.2))
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.barh(1, 22.0, height=.55, color=OURS); ax.text(22.7, 1, '22 min', va='center', fontsize=13, weight='bold', color=INK)
ax.barh(0, 13.4, height=.55, color='#009E73')
ax.text(14.1, 0, '13 min', va='center', fontsize=13, weight='bold', color=INK)
ax.set_yticks([1, 0]); ax.set_yticklabels(['vision encoder\n(copies CLIP)', 'action head\n(copies π0.5)'], fontsize=11.5, color=INK)
ax.tick_params(axis='y', length=0); ax.set_xlim(0, 30); ax.set_xticks([0, 10, 20, 30]); ax.set_xticklabels(['0', '10', '20', '30 min'], fontsize=10.5, color=MUTED)
ax.set_title('Training time on one RTX 3090 (24 GB), measured', loc='left', fontsize=12.5, weight='bold', color=INK)
fig.savefig('fig/en_cost.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
