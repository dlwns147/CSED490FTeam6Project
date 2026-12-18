# E-0043: do traces depend on the number of parallel clients? Compares every common episode file of two runs of the same units. Usage: trace_check.py DIR_A DIR_B OUT.json [LABEL_A LABEL_B]
import sys, json, glob, os, numpy as np
A, B, O = sys.argv[1:4]; R = []
for f in sorted(glob.glob(A + '/*.json')):
    g = B + '/' + os.path.basename(f)
    if not os.path.exists(g) or '_t' not in f: continue
    for x, y in zip(json.load(open(f))['rows'], json.load(open(g))['rows']):
        a, b = np.array(x['st']), np.array(y['st']); n = min(len(a), len(b)); d = np.abs(a[:n] - b[:n]).max(1) > 0
        R.append(dict(file=os.path.basename(f)[:-5], ep=x['ep'], identical=bool(len(a) == len(b) and not d.any()), first_difference=int(d.argmax()) if d.any() else None, steps=[len(a), len(b)], solved=[bool(x['ok']), bool(y['ok'])], start=[x['stay']['acc'].get('3'), y['stay']['acc'].get('3')]))
S = {}
for r in R: s = S.setdefault(r['file'].split('_')[0], dict(episodes=0, identical=0, same_outcome=0)); s['episodes'] += 1; s['identical'] += r['identical']; s['same_outcome'] += r['solved'][0] == r['solved'][1]
json.dump(dict(a=A, b=B, summary=S, episodes=R), open(O, 'w'), indent=1); print(S); [print(r) for r in R if not r['identical']]
