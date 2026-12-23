"""Problem-slide strip: the same TurboVLA, same start (LIBERO-PRO spatial, reworded task 8, round 2),
bowls sliding at 10 cm/s; top row decides every 50 ms, bottom row every 1.2 s (its Pi time).

Usage: python3 make_probstrip_t8.py fast.npz slow.npz fig/en_probstrip_t8.png
Frames are simulation steps at 20 Hz; mirrored left-right for display.
"""
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

TIMES = [0, 2, 4, 6.6, 12]
G, R = '#009E73', '#C0392B'

fast = np.load(sys.argv[1]); slow = np.load(sys.argv[2])
rows = [(fast['fr'], int(fast['t_ok']), 'decides every 50 ms'),
        (slow['fr'], int(slow['t_ok']), 'decides every 1.2 s\n(its Pi time)')]
fig, ax = plt.subplots(2, len(TIMES), figsize=(13, 5.6), gridspec_kw=dict(wspace=0.04, hspace=0.32))
for r, (fr, t_ok, lab) in enumerate(rows):
    for c, t in enumerate(TIMES):
        a = ax[r, c]; i = int(round(t * 20))
        done = t_ok > 0 and i >= t_ok - 1 and int(round(TIMES[c - 1] * 20)) < t_ok - 1
        a.imshow(fr[min(i, len(fr) - 1)][:, ::-1]); a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values(): s.set_color('#BBBBBB')
        if done:
            a.set_title(f'{t:g} s  ✓ placed', fontsize=15, color=G, weight='bold')
        elif r == 1 and c == len(TIMES) - 1:
            a.set_title(f'{t:g} s  ✗ missed', fontsize=15, color=R, weight='bold')
        else:
            a.set_title(f'{t:g} s', fontsize=15)
    ax[r, 0].set_ylabel(lab, fontsize=15, weight='bold', rotation=0, ha='right', va='center', labelpad=12)
plt.savefig(sys.argv[3], dpi=150, bbox_inches='tight', facecolor='white')
print('ok')
