# Deck backup slide: FiLM in the flow-matching head. Matches rt_gate/pi_policy_server.py:
# each of the 4 residual MLP blocks computes u = Linear(LN(h)) * (1 + gamma) + beta, with (gamma, beta) = Linear_k(text).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
Gr = '#009E73'; P = '#CC79A7'; INK = '#222'
fig, ax = plt.subplots(figsize=(11, 4.2)); ax.set(xlim=(0, 66), ylim=(0, 25)); ax.axis('off')
ax.add_patch(FancyBboxPatch((1, 9.75), 10, 4.5, boxstyle='round,pad=0.2,rounding_size=.8', fc=P, ec='none'))
ax.text(6, 12, 'instruction\nvector', ha='center', va='center', fontsize=12, color='white', weight='bold', linespacing=1.1)
ax.add_patch(FancyBboxPatch((14.5, 9.75), 8, 4.5, boxstyle='round,pad=0.2,rounding_size=.8', fc='#4A90C2', ec='none'))
ax.text(18.5, 12, 'keypoints\n+ state', ha='center', va='center', fontsize=12, color='white', weight='bold', linespacing=1.1)
bus = 4.0; lx = [27 + 8.5 * k for k in range(4)]
ax.plot([6, 6, lx[-1] + 2], [9.75, bus, bus], color=P, lw=2)
ax.annotate('', xy=(lx[0] - .3, 12), xytext=(22.9, 12), arrowprops=dict(arrowstyle='->', color='#555', lw=1.5))
for k, x in enumerate(lx):
    ax.add_patch(FancyBboxPatch((x, 7.5), 4, 9, boxstyle='round,pad=0,rounding_size=.6', fc=Gr, ec='none'))
    ax.text(x + 2, 12, f'block {k + 1}', ha='center', va='center', rotation=90, fontsize=11, color='white', weight='bold')
    ax.annotate('', xy=(x + 2, 7.5), xytext=(x + 2, bus), arrowprops=dict(arrowstyle='->', color=P, lw=2))
    ax.text(x + 2.5, bus + 1.7, f'γ{k + 1}, β{k + 1}', fontsize=10.5, color=P, va='center')
    nxt = lx[k + 1] - .3 if k < 3 else x + 7.5
    ax.annotate('', xy=(nxt, 12), xytext=(x + 4.2, 12), arrowprops=dict(arrowstyle='->', color='#555', lw=1.5))
ax.text(lx[-1] + 7.8, 12, 'actions', va='center', fontsize=12, color=INK)
ax.text(33, 22.5, r"inside each block, on its hidden features $z$:   $z \;\rightarrow\; (1+\gamma) \odot z + \beta$", ha='center', va='center', fontsize=15, color=INK)
ax.text(33, 19.2, r'$\gamma, \beta$ = a linear map of the instruction vector, one pair per block, computed once per task', ha='center', va='center', fontsize=12, color=P)
fig.savefig('fig/en_film.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
