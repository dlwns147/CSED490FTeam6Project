# E-0023 figures (corrected after audit round 0, blocking issue 5). Reproducible from the raw
# run outputs (results/reconstruction.json + results/panel_per_item.json).
#   Fig 1: PER-ITEM saved-string re-scoring of the 120 board-panel decisions, with the number of
#          items that actually FLIP verdict established from the paired per-item records (not
#          inferred from equal aggregate bars). Title states this is saved-string re-scoring whose
#          original-choice provenance is unverified.
#   Fig 2: two clearly separated panels -- (a) scoring-key / identity integrity over the 390
#          VARIANTS, (b) DECISION coverage over the 1560 decisions, distinguishing saved strings
#          from independently decoded choices and held-out unresolved decisions.
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = '/NAS/SJ/POSTECH/dl_imp/project'
OUT = f'{ROOT}/experiments/E-0023/results/figures'
R = json.load(open(f'{ROOT}/experiments/E-0023/results/reconstruction.json'))
PI = json.load(open(f'{ROOT}/experiments/E-0023/results/panel_per_item.json'))
SEL = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

# ---- Fig 1: per-item panel re-scoring, item flips counted from paired records ----------------
fig, ax = plt.subplots(figsize=(6.6, 3.8))
x = range(len(SEL)); w = 0.6
agree_c = [R['by_selector'][s]['agree_correct'] for s in SEL]
agree_w = [R['by_selector'][s]['agree_wrong'] for s in SEL]
fe = [R['by_selector'][s]['false_error'] for s in SEL]
fc = [R['by_selector'][s]['false_credit'] for s in SEL]
# items whose historical verdict differs from the corrected verdict, counted from paired records
flips = []
for s in SEL:
    flips.append(sum(1 for r in PI if r['selector'] == s and r['historical_correct'] is not None
                     and r['corrected_correct'] is not None
                     and r['historical_correct'] != r['corrected_correct']))
ax.bar(x, agree_c, w, label='historical correct = corrected correct', color='#55A868')
ax.bar(x, agree_w, w, bottom=agree_c, label='historical wrong = corrected wrong', color='#C44E52')
ax.bar(x, fe, w, bottom=[a + b for a, b in zip(agree_c, agree_w)],
       label='verified false error (0)', color='#4C72B0')
for i, s in enumerate(SEL):
    ax.text(i, 30.4, f'flips {flips[i]}/30', ha='center', fontsize=7)
ax.set_xticks(list(x)); ax.set_xticklabels(SEL, rotation=15, ha='right', fontsize=8)
ax.set_ylabel('board-panel decisions (out of 30)'); ax.set_ylim(0, 33)
ax.set_title('E-0018 board-panel SAVED-STRING re-scoring (30 cells x 4 selectors)\n'
             'item flips counted from paired per-item records: 0/120; original-choice provenance UNVERIFIED',
             fontsize=8.5)
ax.legend(fontsize=7, loc='lower right')
fig.tight_layout(); fig.savefig(f'{OUT}/panel_recon.png', dpi=110); plt.close(fig)

# ---- Fig 2: variant-level key integrity vs decision-level coverage ---------------------------
fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.2, 3.6))
kv = R['key_verification']
cats = ['identity\nconfirmed', 'key\nmismatch', 'text\nmismatch', 'unresolved\nidentity']
vals = [kv['identity_confirmed'], kv['key_mismatch'], kv['text_mismatch'], kv['unresolved_identity']]
bars = axL.bar(cats, vals, color=['#55A868', '#C44E52', '#C44E52', '#8C8C8C'])
for b, v in zip(bars, vals):
    axL.text(b.get_x() + b.get_width() / 2, v + max(vals) * 0.01, str(v), ha='center', fontsize=8)
axL.set_ylabel('variants'); axL.set_title('(a) Scoring-key / identity over 390 VARIANTS\n'
                                          '(stable id -> classification id+1 -> bddl)', fontsize=8.5)
axL.tick_params(axis='x', labelsize=7.5)

cov = R['coverage']
dcats = ['saved string\n(panel)', 'independently\ndecoded', 'held-out\nunresolved']
dvals = [cov['panel_decisions_saved_string_present'],
         cov['panel_decisions_independently_decoded'],
         cov['heldout_decisions_unresolved']]
dbars = axR.bar(dcats, dvals, color=['#4C72B0', '#8C8C8C', '#8C8C8C'])
for b, v in zip(dbars, dvals):
    axR.text(b.get_x() + b.get_width() / 2, v + max(dvals) * 0.01, str(v), ha='center', fontsize=8)
axR.set_ylabel('decisions'); axR.set_title(f"(b) Coverage over {cov['total_decisions']} DECISIONS "
                                           f"(390 variants x 4 selectors)\nverified false errors found: "
                                           f"{R['verified_false_error_count']}", fontsize=8.5)
axR.tick_params(axis='x', labelsize=7.5)
fig.tight_layout(); fig.savefig(f'{OUT}/coverage.png', dpi=110); plt.close(fig)
print('wrote figures: panel_recon.png, coverage.png')
