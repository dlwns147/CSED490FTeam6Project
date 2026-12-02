#!/usr/bin/env python3
"""E-0021 figures, built from raw rollout JSONs so they are reproducible.
Reuses the scorer definitions in score.py (named / hit / named_placed / first_lift_class).

  fig_grounding.png     named first-lift and named placement on the two crossed cells, BCall vs pi0.5 vs TurboVLA (95% CI)
  fig_firstlift.png     where the first lift goes on crossed cells (named / slot occupant / other / none), stacked
  fig_competence.png    standard competence on the s0A control vs per-crossed-layout named first-lift, per policy
"""
import os, sys, glob, collections
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(__file__))
from score import (load_arm, hit, named_placed, named, first_lift_class,
                   CROSSED, CONTROL, BOOT_SEED, N_BOOT)

ROLL = os.path.join(os.path.dirname(__file__), '..', 'results', 'rollouts')
BCALL = '/SSD/dl_imp_vla/rt/g363'
FIGS = os.path.join(os.path.dirname(__file__), '..', 'results', 'figures')
os.makedirs(FIGS, exist_ok=True)
ARMS = [('bcall', 'frozen BCall\n(deployed 12M head)'), ('pi05', 'pi0.5 teacher\n(3.6B)'), ('turbo', 'BC-TurboVLA\n(216M)')]
COL = {'bcall': '#888888', 'pi05': '#1f77b4', 'turbo': '#d62728'}

R = {'bcall': load_arm(BCALL, 'bcall'), 'pi05': load_arm(ROLL, 'pi05'), 'turbo': load_arm(ROLL, 'turbo')}
R = {a: v for a, v in R.items() if v}
tasks = sorted({k[0] for v in R.values() for k in v})
eps = sorted({k[2] for v in R.values() for k in v})
rng = np.random.default_rng(BOOT_SEED)
draws = [rng.choice(len(tasks), len(tasks)) for _ in range(N_BOOT)]


def per_task(Rv, fn, cells):
    return {t: [fn(c, Rv[(t, c, e)]) for c in cells for e in eps if (t, c, e) in Rv] for t in tasks}


def rate_ci(Rv, fn, cells):
    pt = per_task(Rv, fn, cells)
    full = np.mean(sum(pt.values(), []))
    bs = [np.mean(sum((pt[tasks[i]] for i in dr), [])) for dr in draws]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return float(full), float(lo), float(hi)


# ---- fig 1: named first lift + named placement on crossed cells ----
fl = {a: rate_ci(R[a], lambda c, r: hit(r), CROSSED) for a in R}
pl = {a: rate_ci(R[a], lambda c, r: named_placed(r), CROSSED) for a in R}
fig, axes = plt.subplots(1, 2, figsize=(9, 4.2))
for ax, data, title in [(axes[0], fl, 'Named FIRST LIFT'), (axes[1], pl, 'Named PLACEMENT')]:
    arms = [a for a, _ in ARMS if a in R]
    x = np.arange(len(arms))
    vals = [data[a][0] for a in arms]
    err = [[data[a][0] - data[a][1] for a in arms], [data[a][2] - data[a][0] for a in arms]]
    ax.bar(x, vals, yerr=err, capsize=5, color=[COL[a] for a in arms])
    for i, a in enumerate(arms):
        ax.text(i, data[a][0] + 0.02, f'{data[a][0]:.2f}', ha='center', fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels([dict(ARMS)[a] for a in arms], fontsize=8)
    ax.set_ylim(0, 1.0); ax.set_ylabel('fraction of crossed episodes'); ax.set_title(title)
    ax.axhline(0.5, ls=':', c='k', lw=0.6)
fig.suptitle('Crossed LIBERO-Object cells (s0B + s1A): does the policy act on the NAMED object?\n'
             '10 tasks x 5 resets x 2 crossed layouts per policy; bars = mean, whiskers = 95%% task-bootstrap CI', fontsize=9)
fig.tight_layout(rect=[0, 0, 1, 0.98])
fig.savefig(f'{FIGS}/fig_grounding.png', dpi=110); plt.close(fig)

# ---- fig 2: first-lift class breakdown (stacked) on crossed cells ----
classes = ['named', 'slot', 'other', 'none']
ccol = {'named': '#2ca02c', 'slot': '#ff7f0e', 'other': '#9467bd', 'none': '#cccccc'}
frac = {}
for a in R:
    cnt = collections.Counter()
    n = 0
    for c in CROSSED:
        for t in tasks:
            for e in eps:
                if (t, c, e) in R[a]:
                    cnt[first_lift_class(c, R[a][(t, c, e)])] += 1; n += 1
    frac[a] = {k: cnt[k] / n for k in classes}
fig, ax = plt.subplots(figsize=(6.2, 4.2))
arms = [a for a, _ in ARMS if a in R]
x = np.arange(len(arms)); bottom = np.zeros(len(arms))
for cl in classes:
    vals = [frac[a][cl] for a in arms]
    ax.bar(x, vals, bottom=bottom, color=ccol[cl], label=cl)
    for i, v in enumerate(vals):
        if v > 0.04: ax.text(i, bottom[i] + v / 2, f'{v:.2f}', ha='center', va='center', fontsize=8)
    bottom += vals
ax.set_xticks(x); ax.set_xticklabels([dict(ARMS)[a] for a in arms], fontsize=8)
ax.set_ylabel('fraction of crossed episodes'); ax.set_ylim(0, 1.0)
ax.set_title('Where the FIRST lift goes on crossed cells\n(named = instruction target, slot = trained-slot occupant)', fontsize=9)
ax.legend(title='first lift', fontsize=8, loc='upper right')
fig.tight_layout(); fig.savefig(f'{FIGS}/fig_firstlift.png', dpi=110); plt.close(fig)

# ---- fig 3: standard control vs per-layout crossed named first-lift ----
ctrl = {a: rate_ci(R[a], lambda c, r: float(r['ok']), (CONTROL,)) for a in R}
lay = {a: {c: rate_ci(R[a], lambda cc, r: hit(r), (c,)) for c in CROSSED} for a in R}
fig, ax = plt.subplots(figsize=(7.2, 4.2))
arms = [a for a, _ in ARMS if a in R]
groups = ['s0A success\n(standard control)', 's0B named lift\n(crossed)', 's1A named lift\n(crossed)']
x = np.arange(len(groups)); w = 0.25
for j, a in enumerate(arms):
    vals = [ctrl[a][0], lay[a]['s0B'][0], lay[a]['s1A'][0]]
    err = [[ctrl[a][0] - ctrl[a][1], lay[a]['s0B'][0] - lay[a]['s0B'][1], lay[a]['s1A'][0] - lay[a]['s1A'][1]],
           [ctrl[a][2] - ctrl[a][0], lay[a]['s0B'][2] - lay[a]['s0B'][0], lay[a]['s1A'][2] - lay[a]['s1A'][0]]]
    ax.bar(x + (j - 1) * w, vals, w, yerr=err, capsize=3, color=COL[a], label=dict(ARMS)[a].replace('\n', ' '))
ax.set_xticks(x); ax.set_xticklabels(groups, fontsize=8)
ax.set_ylabel('fraction of episodes'); ax.set_ylim(0, 1.05)
ax.set_title('Standard Object competence is retained while name-following on crossed cells differs', fontsize=9)
ax.legend(fontsize=7, loc='upper right')
fig.tight_layout(); fig.savefig(f'{FIGS}/fig_competence.png', dpi=110); plt.close(fig)

for f in ('fig_grounding.png', 'fig_firstlift.png', 'fig_competence.png'):
    p = f'{FIGS}/{f}'; print(f, os.path.getsize(p) // 1024, 'KB')
print('figures written to', FIGS)
