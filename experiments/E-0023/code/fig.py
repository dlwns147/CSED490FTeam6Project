# E-0023 figures (corrected after audit round 1, blocking issue 3). Reproducible from the raw run
# outputs (results/reconstruction.json + results/panel_per_item.json). All numeric labels are
# DERIVED from the paired per-item rows, not hard-coded.
#   Fig 1: the SAME 120 archived board-panel choice STRINGS graded under TWO keys -- the E-0018
#          scoring key and the independently rebuilt true source. Shows the historical grade and
#          the true-source grade side by side and annotates the number of saved-string FLIPS
#          between them (from the paired rows). This is a KEY-level check only: it cannot see a
#          decode/saving defect (fixture 2 in sanity.py), and NONE of the 1560 original choices
#          (incl. these 120) is independently verified, so it is NOT a verified-false-error count.
#   Fig 2: (a) scoring-key / identity integrity over the 390 VARIANTS; (b) DECISION coverage over
#          the 1560 decisions, distinguishing saved strings, independently decoded choices (0), and
#          held-out unresolved decisions.
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = '/NAS/SJ/POSTECH/dl_imp/project'
OUT = f'{ROOT}/experiments/E-0023/results/figures'
R = json.load(open(f'{ROOT}/experiments/E-0023/results/reconstruction.json'))
PI = json.load(open(f'{ROOT}/experiments/E-0023/results/panel_per_item.json'))
SEL = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

# ---- Fig 1: same saved strings graded under two keys; flips counted from paired rows ---------
# All labels derived from the per-item rows (panel_per_item.json), never hard-coded.
hist = {s: sum(1 for r in PI if r['selector'] == s and r['historical_correct']) for s in SEL}
tsrc = {s: sum(1 for r in PI if r['selector'] == s and r['saved_string_correct_vs_true_source'])
        for s in SEL}
flips = {s: sum(1 for r in PI if r['selector'] == s and r['saved_string_flip']) for s in SEL}
n_panel = {s: sum(1 for r in PI if r['selector'] == s) for s in SEL}

fig, ax = plt.subplots(figsize=(7.2, 4.0))
x = range(len(SEL)); w = 0.38
b1 = ax.bar([i - w / 2 for i in x], [hist[s] for s in SEL], w,
            label='graded under E-0018 scoring key (historical grade)', color='#4C72B0')
b2 = ax.bar([i + w / 2 for i in x], [tsrc[s] for s in SEL], w,
            label='graded under independently rebuilt true source', color='#55A868')
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3,
                f'{int(b.get_height())}', ha='center', fontsize=8)
for i, s in enumerate(SEL):
    ax.text(i, 31.3, f'saved-string flips {flips[s]}/{n_panel[s]}', ha='center', fontsize=7.5)
ax.set_xticks(list(x)); ax.set_xticklabels(SEL, rotation=15, ha='right', fontsize=8)
ax.set_ylabel('board-panel decisions graded correct (/30)'); ax.set_ylim(0, 34)
ax.set_title('E-0018 board-panel: the SAME 120 saved choice strings graded under two keys\n'
             '(key-level check only; all 120 original choices independently UNVERIFIED)', fontsize=8.5)
ax.legend(fontsize=7.5, loc='lower left')
fig.tight_layout(); fig.savefig(f'{OUT}/panel_recon.png', dpi=110); plt.close(fig)

# ---- Fig 2: variant-level key integrity vs decision-level coverage ---------------------------
fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.2, 3.8))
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
axR.set_ylabel('decisions')
axR.set_title(f"(b) Coverage over {cov['total_decisions']} DECISIONS (390 variants x 4 selectors)\n"
              f"independently verified original choices: "
              f"{cov['original_choices_independently_verified']}; "
              f"verified false errors found: {R['verified_false_error_count']}", fontsize=8.5)
axR.tick_params(axis='x', labelsize=7.5)
fig.tight_layout(); fig.savefig(f'{OUT}/coverage.png', dpi=110); plt.close(fig)
print('wrote figures: panel_recon.png, coverage.png')
