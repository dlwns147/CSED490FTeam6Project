#!/usr/bin/env python3
"""Compare the legacy gs11 rollouts (results/legacy_gs11/rollouts, no tr3 signals) with the new runs on the same keys
(arm, task, noise draw): placement outcome (ok), episode length, t_lift. Writes <out>/legacy_compare.json.
usage: legacy_compare.py NEW_ROLLOUTS_DIR OUT_JSON"""
import json, glob, os, sys
new_dir, out = sys.argv[1], sys.argv[2]
leg = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'legacy_gs11', 'rollouts')
rows = []
for p in sorted(glob.glob(f'{leg}/*.json')):
    q = f'{new_dir}/{os.path.basename(p)}'
    try:
        a = json.load(open(p))['rows'][0]
    except Exception:
        rows.append(dict(key=os.path.basename(p), legacy='invalid'));  continue
    if not os.path.exists(q):
        rows.append(dict(key=os.path.basename(p), new='missing')); continue
    b = json.load(open(q))['rows'][0]
    rows.append(dict(key=os.path.basename(p)[:-5], ok_legacy=bool(a['ok']), ok_new=bool(b['ok']), match=bool(a['ok']) == bool(b['ok']),
                     t_legacy=a.get('t'), t_new=b.get('t'), t_lift_legacy=a.get('t_lift'), t_lift_new=b.get('t_lift')))
cmp_ = [r for r in rows if 'match' in r]
res = dict(n_legacy_files=len(rows), n_compared=len(cmp_), n_outcome_match=sum(r['match'] for r in cmp_), rows=rows)
json.dump(res, open(out, 'w'), indent=1)
print(f"legacy compare: {res['n_outcome_match']}/{res['n_compared']} placement outcomes match on the same keys")
