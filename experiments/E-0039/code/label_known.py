# Known answer for the label on the E-0038 full-run traces (review_1: OURS 97 / 76 of 97 at speed 0 / moving, TV 88 / 56, OURS - TV motion effect about +12 pp, tasks weighted equally)
import json, glob, re, sys, os, collections, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C); from first_grasp import first_grasp
G = collections.defaultdict(list)
for f in glob.glob(C + '/../../E-0038/results/raw/M2_*.json'):
    m = re.match(r'M2_(mov|s0)_(OURS|TV)_t(\d)_', os.path.basename(f))
    if m: [G[m.groups()].append(first_grasp(r)['ok']) for r in json.load(open(f))['rows']]
S = {(c, a): sum(sum(v) for k, v in G.items() if k[:2] == (c, a)) for c in ('mov', 's0') for a in ('OURS', 'TV')}; N = {(c, a): sum(len(v) for k, v in G.items() if k[:2] == (c, a)) for c, a in S}
E = [np.mean(G['mov', 'OURS', t]) - np.mean(G['s0', 'OURS', t]) - np.mean(G['mov', 'TV', t]) + np.mean(G['s0', 'TV', t]) for t in '01268']
print(S, set(N.values()), 'effect pp %+.1f' % (100 * np.mean(E)), 'PASS' if (S['s0', 'OURS'], S['mov', 'OURS'], S['s0', 'TV'], S['mov', 'TV']) == (97, 76, 88, 56) else 'FAIL')
