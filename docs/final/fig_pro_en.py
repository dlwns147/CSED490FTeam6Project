# Deck setup slide: which LIBERO-PRO changes the main comparison uses (object appearance, reworded instruction; swap and
# new task left out: main/pro/PLAN.md).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK, MUTED, GR, RED = '#14213D', '#5A6478', '#009E73', '#B0B6C2'
R = [(True, 'Object appearance', 'new colours and textures'), (True, 'Reworded instruction', 'same task, new words'),
     (False, 'Swapped positions', 'left out: even π0.5 only 23%'), (False, 'New task', 'left out: all ≤ 5%, π0.5 too')]
fig, ax = plt.subplots(figsize=(5.4, 3.4)); ax.set(xlim=(0, 52), ylim=(-.5, 4.6)); ax.axis('off')
ax.text(0, 4.25, 'LIBERO-PRO changes', fontsize=14, weight='bold', color=INK, va='center')
for i, (use, name, sub) in enumerate(R):
    y = 3.2 - i * 0.95
    ax.scatter([2], [y], s=520, c=GR if use else RED, zorder=2)
    ax.text(2, y, '✓' if use else '–', ha='center', va='center', fontsize=15, color='white', weight='bold', zorder=3)
    ax.text(5, y + .14, name, fontsize=13.5, weight='bold', color=INK if use else MUTED, va='center')
    ax.text(5, y - .27, sub, fontsize=11, color=MUTED, va='center', style='italic')
fig.savefig('fig/en_pro.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
