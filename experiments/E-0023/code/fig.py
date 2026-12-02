# E-0023 figures, drawn from results/reconstruction.json (reproducible from the raw run).
import sys, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = '/NAS/SJ/POSTECH/dl_imp/project'
OUT = f'{ROOT}/experiments/E-0023/results/figures'
R = json.load(open(f'{ROOT}/experiments/E-0023/results/reconstruction.json'))
SEL = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

# Fig 1: per-selector board-panel accuracy, historical vs corrected (they coincide; FE=FC=0).
fig, ax = plt.subplots(figsize=(6.2, 3.6))
hist = [int(R['by_selector'][s]['panel_accuracy'].split('/')[0]) for s in SEL]
corr = [h + R['by_selector'][s]['false_error'] - R['by_selector'][s]['false_credit'] for h, s in zip(hist, SEL)]
x = range(len(SEL)); w = 0.38
ax.bar([i - w/2 for i in x], hist, w, label='historical (choice==stored key)', color='#4C72B0')
ax.bar([i + w/2 for i in x], corr, w, label='corrected (choice==independent source)', color='#DD8452')
for i, (h, c) in enumerate(zip(hist, corr)):
    ax.text(i - w/2, h + 0.3, str(h), ha='center', fontsize=8)
    ax.text(i + w/2, c + 0.3, str(c), ha='center', fontsize=8)
ax.set_xticks(list(x)); ax.set_xticklabels(SEL, rotation=15, ha='right', fontsize=8)
ax.set_ylabel('correct / 30 board-panel variants'); ax.set_ylim(0, 31)
ax.set_title('E-0018 board-panel selector accuracy reproduces exactly\n(0 false errors, 0 false credits across all 4 selectors)', fontsize=9)
ax.legend(fontsize=7, loc='upper right')
fig.tight_layout(); fig.savefig(f'{OUT}/panel_recon.png', dpi=110); plt.close(fig)

# Fig 2: coverage + scoring-key integrity.
fig, ax = plt.subplots(figsize=(6.2, 3.2))
kv = R['key_verification']
cats = ['scoring key\ncorrect (bddl)', 'scoring key\nmismatch', 'board-panel\nreconstructed', 'held-out\nunresolved']
vals = [kv['key_correct'], kv['key_mismatch'], R['n_panel'] * 4, R['n_heldout']]
colors = ['#55A868', '#C44E52', '#4C72B0', '#8C8C8C']
bars = ax.bar(cats, vals, color=colors)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width()/2, v + max(vals)*0.01, str(v), ha='center', fontsize=8)
ax.set_ylabel('count')
ax.set_title('Scoring key verified for all 390 variants; panel per-item reconstructed,\n'
             'held-out per-item outputs were never archived (unresolved)', fontsize=9)
ax.tick_params(axis='x', labelsize=8)
fig.tight_layout(); fig.savefig(f'{OUT}/coverage.png', dpi=110); plt.close(fig)
print('wrote figures')
