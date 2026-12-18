# E-0057 step 1b: every logged LIBERO-Plus libero_10 variant, by source (run from experiments/E-0057 on the login node, serial, ~5 s).
# Sources: id lists (E-0032 eval/train, E-0042 panel/p4 dev cells, p4 units), and a token scan of experiments/, docs/, process/ (all text files <60 MB, E-0057 itself excluded)
# for any catalog variant name (longest catalog-name prefix at a '_' boundary of each SCENE token).
import json, re, subprocess, collections, os
R = json.load(open('results/catalog_raw.json')); nm = {r['name']: r['id'] for r in R}; idn = {r['id']: r['name'] for r in R}
E = '..'; src = collections.defaultdict(set)
def ids(path, key=None):
    t = open(path).read()
    return {int(x) for x in re.findall(r'\d+', t)}
for p, s in ((f'{E}/E-0032/code/eval_plus_ids.txt', 'E-0032 eval_plus_ids (Q-Pi35 105-cell panel)'), (f'{E}/E-0032/code/train_plus_ids.txt', 'E-0032 train_plus_ids')):
    for i in ids(p): src[s].add(idn[i])
for i in json.load(open(f'{E}/E-0042/code/panel.json'))['cells']: src['E-0042 panel.json (45 cells)'].add(idn[i])
for d in json.load(open(f'{E}/E-0042/results/probes/p4_split.json'))['dev_cells']: src['E-0042 p4_split dev_cells (30)'].add(idn[d['id']])
for u in json.load(open(f'{E}/E-0042/results/probes/p4_cl_p4_units.json')): src['E-0042 p4 units (cells run)'].add(idn[u['cell']])
tok = subprocess.run(['grep', '-rEoH', '-I', '--exclude=*.npz', '--exclude=*.pt', '--exclude-dir=E-0057', r'(KITCHEN|LIVING_ROOM|STUDY)_SCENE[0-9]+_[A-Za-z0-9_]+', 'experiments', 'docs', 'process'], capture_output=True, text=True, cwd='../..').stdout.splitlines()
LISTINGS = ('p4_camnames.json',)  # catalogue listings (498 camera / robot-state names), not runs: ignored
for l in tok:
    f, t = l.split(':', 1)
    if f.endswith(LISTINGS): continue
    parts = f.split('/'); e = parts[1] if parts[0] == 'experiments' else parts[0]; sub = parts[2] if parts[0] == 'experiments' and len(parts) > 3 else ''
    for n in range(len(t), 0, -1):
        if (n == len(t) or t[n] == '_') and t[:n] in nm: src[f'scan:{e}/{sub}'].add(t[:n]); break
allv = set().union(*src.values())
out = dict(sources={k: sorted(v) for k, v in sorted(src.items())}, counts={k: len(v) for k, v in sorted(src.items())}, union=sorted(allv), n_union=len(allv),
           ignored_listings=list(LISTINGS), looked=['experiments/E-0032/code/eval_plus_ids.txt', 'experiments/E-0032/code/train_plus_ids.txt', 'experiments/E-0042/code/panel.json', 'experiments/E-0042/results/probes/p4_split.json', 'experiments/E-0042/results/probes/p4_cl_p4_units.json',
                   'token scan (rg, all text files < 60 MB, no .npz/.pt) of experiments/ (all E-*, calls/ copies included), docs/, process/ for every catalog variant name; E-0057 excluded'])
json.dump(out, open('results/exclusions.json', 'w'), indent=1); print(out['n_union']); [print(v, k) for k, v in out['counts'].items()]
