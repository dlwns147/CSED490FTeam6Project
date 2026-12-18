# E-0058 Part E: which (task, init) pairs of LIBERO-Spatial were used by E-0038..E-0043 (units in per_unit.jsonl / units.json / raw file names / job args), plus the declared training inits.
import json, glob, re, gzip, os, collections
U = collections.defaultdict(lambda: collections.defaultdict(set)); R = 'experiments'
def add(task, init, src): U[int(task)][int(init)].add(src)
for e in ('E-0039', 'E-0040', 'E-0043', 'E-0038'):
    f = f'{R}/{e}/results/per_unit.jsonl'
    if not os.path.exists(f): continue
    for l in open(f):
        r = json.loads(l); u = str(r.get('unit', '')); m = re.match(r't(\d+)_i(\d+)$', u)
        if m: add(m.group(1), m.group(2), e)
        m = re.match(r'M2_t(\d+)_e(\d+)$', u)  # E-0038 M2: episode k used init 0 + k (init0=0, 20 per task)
        if m: add(m.group(1), m.group(2), e)
for e in ('E-0038', 'E-0039', 'E-0040', 'E-0041', 'E-0043'):  # raw job outputs: args.task, args.init0, args.eps, args.m_inits
    for f in glob.glob(f'{R}/{e}/results/**/*.json*', recursive=True):
        if os.path.getsize(f) > 3e7: continue
        try: d = json.load(gzip.open(f) if f.endswith('.gz') else open(f))
        except Exception: continue
        a = d.get('args') if isinstance(d, dict) else None
        if not isinstance(a, dict) or a.get('suite') != 'libero_spatial' or 'task' not in a: continue
        mi = [int(x) for x in str(a.get('m_inits') or '').split(',') if x]
        for k in (mi or range(a.get('init0', 0), a.get('init0', 0) + int(a.get('eps', 1)))): add(a['task'], k, e + ':raw')
u43 = json.load(open(f'{R}/E-0043/results/units.json'))
for t, d in eval(u43['units']).items() if isinstance(u43['units'], str) else u43['units'].items():
    for k, v in d.items():
        for i in v: add(t, i, 'E-0043:' + k)
for t in range(5):  # E-0043 p1 plain sanity: task t init 35 + t
    add(t, 35 + t, 'E-0043:p1')
for t in range(10):  # E-0038 parity: init0 40, 5 episodes
    for i in range(40, 45): add(t, i, 'E-0038:parity')
TRAIN = set(range(0, 2)) | set(range(20, 30))  # declared training inits (E-0043 prereg.md line 26)
KNOWN = set(range(31, 35))  # results known (same line)
out = {str(t): dict(used={str(i): sorted(s) for i, s in sorted(U[t].items())}, free=[i for i in range(50) if i not in U[t] and i not in TRAIN and i not in KNOWN]) for t in range(10)}
json.dump(out, open('experiments/E-0058/results/inventory.json', 'w'), indent=1)
for t in range(10): print(t, 'used', len(U[t]), 'free', out[str(t)]['free'])
