"""Frame strip of the latency demo: same policy, same start; 50 ms vs 1.2 s per decision.

Usage: python3 make_latstrip.py fast.npz slow.npz out.png [config.json]
config.json (optional): {"times": [...], "labels": [top, bottom], "notes": [[row, time, text, "ok"|"bad"], ...]}
Frames are simulation steps at 20 Hz (50 ms each).
"""
import json
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OURS = '#2563C9'
RIVAL = '#C2561A'
TIMES = [0.0, 1.5, 3.0, 4.8, 8.0, 13.0]   # seconds

NOTES = [[0, 4.8, 'on the plate ✓', 'ok'], [1, 3.0, 'bowl slid away', 'bad'], [1, 13.0, 'missed ✗', 'bad']]
LABELS = ['50 ms\nper decision', '1.2 s\nper decision']
if len(sys.argv) > 4:
    cfg = json.load(open(sys.argv[4]))
    TIMES = cfg.get('times', TIMES); LABELS = cfg.get('labels', LABELS); NOTES = cfg.get('notes', NOTES)
fa = np.load(sys.argv[1])['fr']
fb = np.load(sys.argv[2])['fr']
rows = [(fa, LABELS[0], OURS), (fb, LABELS[1], RIVAL)]
fig, ax = plt.subplots(2, len(TIMES), figsize=(13.5, 5.0),
                       gridspec_kw={'wspace': 0.04, 'hspace': 0.06})
plt.rcParams['font.family'] = 'DejaVu Sans'
for r, (fr, lab, col) in enumerate(rows):
    for c, t in enumerate(TIMES):
        a = ax[r, c]
        j = min(int(round(t * 20)), len(fr) - 1)
        a.imshow(fr[j])
        a.set_xticks([]); a.set_yticks([])
        for s in a.spines.values():
            s.set_color('#D5DBE4')
        if r == 0:
            a.set_title(f'{t:.1f} s', fontsize=13, color='#14213D')
        if c == 0:
            a.set_ylabel(lab, fontsize=13, color=col, weight='bold', rotation=0, ha='right', va='center', labelpad=10)
        note = next(((n[2], '#1F8A50' if n[3] == 'ok' else RIVAL) for n in NOTES if n[0] == r and abs(n[1] - t) < 1e-6), None)
        if note:
            a.text(128, 244, note[0], ha='center', va='bottom', fontsize=10.5, color='white', weight='bold',
                   bbox=dict(boxstyle='round,pad=0.25', fc=note[1], ec='none'))
fig.savefig(sys.argv[3], dpi=200, bbox_inches='tight', facecolor='#FFFFFF')
print('ok')
