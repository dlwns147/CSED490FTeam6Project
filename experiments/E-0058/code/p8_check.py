# E-0058 p8 stop-if check: the starts must not differ between arms. Usage: p8_check.py MAIN_DIR  -> prints counts; exit 1 on any difference.
# (1) first trace row (bowl / plate / hand pose, mtr[0]) bit-equal across arms and across the two plates for every start; (2) the drawn direction, wait, E, F equal across arms (pass);
# (3) the plate's commanded offset equal across arms over the steps before the earliest lift of the arms (st log col 1); (4) dd_asked (slow arms): equal between SLOW pass and rest on their common decisions is NOT required (the decisions differ), only the draw table is the same file.
import json, glob, sys, collections
D = sys.argv[1]; EP = collections.defaultdict(dict)
for f in sorted(glob.glob(D + '/*_t*_i*.json')):
    nm = f.split('/')[-1][:-5]
    if nm.startswith(('SH_', 'NOOP')): continue
    arm, cond = nm.split('_')[:2]; d = json.load(open(f)); inits = [int(x) for x in str(d['args']['m_inits']).split(',')]
    for i, r in enumerate(d['rows']): EP[(d['args']['task'], inits[i])][(arm, cond)] = r
bad = collections.Counter(); n = 0
for k, v in EP.items():
    n += 1; m0 = {c: json.dumps(r['mtr'][0]) for c, r in v.items()}
    if len(set(m0.values())) != 1: bad['first_row'] += 1
    pa = [(r['p8']['angle'], r['p8']['wait'], r['p8']['E'], r['p8']['F']) for c, r in v.items() if c[1] == 'pass']
    if len(set(map(tuple, pa))) != 1: bad['path_params'] += 1
    st = [r['st'] for c, r in v.items() if c[1] == 'pass']; tl = [r['p8']['t_lifted'] for c, r in v.items() if c[1] == 'pass' and r['p8']['t_lifted'] is not None]
    if tl:
        m = min(tl) - 1; cols = [[x[1] for x in s[:m]] for s in st]
        if any(c != cols[0] for c in cols): bad['plate_path_before_lift'] += 1
print('starts', n, 'cells per start', collections.Counter(len(v) for v in EP.values()), 'differences', dict(bad)); sys.exit(1 if bad else 0)
