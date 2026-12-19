# p4 read-out (gs09): moving runs of the ten cells. Arms OURS, TVrel, TVbc (+ OPENPI later). Reference = E-0043's recorded rows (per_unit.jsonl, success_60s / episode_s) where the unit was run there. Usage: p4_read_mov.py DIR [PREFIX_LIST]
import json, glob, sys, os
D = sys.argv[1]; E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/results/per_unit.jsonl'
ref = {}
for l in open(E43):
    x = json.loads(l)
    if x['metric'] in ('success_60s', 'episode_s'): ref[(x['group'], x['unit'], x['metric'])] = x['value']
CELLS = [(2,27,'shifted'),(2,10,'unshifted'),(2,11,'unshifted'),(8,4,'shifted'),(8,47,'shifted'),(8,10,'unshifted'),(6,10,'control'),(6,11,'control'),(9,10,'control'),(9,11,'control')]
G = {'OURS': 'OURS|mov', 'TVrel': 'TV|mov', 'TVbc': 'TVX|mov'}; out = {}
for arm in sys.argv[2].split(',') if len(sys.argv) > 2 else ['OURS', 'TVrel', 'TVbc']:
    print(f'== {arm}: cell class | ok (success within the run) t_ok(s) | E-0043 recorded success_60s, episode_s | n decisions, median dec delay steps')
    for t, i, cl in CELLS:
        fs = glob.glob(f'{D}/{arm}_*t{t}_i*.json')
        row = None; fn = None
        for f in fs:
            d = json.load(open(f)); 
            for r in d['rows']:
                if r['ep'] is not None and d['args']['init0'] + r['ep'] == i: row = r; fn = f; dd = d
        if row is None: print(f'  t{t} i{i} {cl}: not run / missing'); continue
        u = f't{t}_i{i}'; rf = ref.get((G.get(arm, ''), u, 'success_60s')); re_ = ref.get((G.get(arm, ''), u, 'episode_s'))
        prof = [p for p in dd.get('prof_dec', []) if p['ep'] == row['ep']]
        print(f'  t{t} i{i} {cl}: ok={row["ok"]} t_ok={None if row["t_ok"] is None else round(row["t_ok"]/20, 2)}s t_lift={row["t_lift"]} | ref {rf}, {re_} | decisions {len(prof)}')
        out[f'{arm}_t{t}_i{i}'] = dict(cls=cl, ok=bool(row['ok']), t_ok=row['t_ok'], ref_success=rf, ref_episode_s=re_, crcs=[p['chunk_crc'] for p in prof])
json.dump(out, open(f'{D}/read_mov.json', 'w'))
if 'OPENPI_A_t2_i10' in out and 'OPENPI_B_t2_i10' in out or any(k.startswith('OPENPI_A') for k in out):
    print('== two server starts (A, B): same outcome | decisions | first decision whose chunk differs (chunk crc over bytes; GPU kernels may differ in the last bit) | t_ok A, B')
    same = 0; n = 0
    for t, i, cl in CELLS:
        a, b = out.get(f'OPENPI_A_t{t}_i{i}'), out.get(f'OPENPI_B_t{t}_i{i}')
        if not a or not b: continue
        k = next((j for j, (x, y) in enumerate(zip(a['crcs'], b['crcs'])) if x != y), None); n += 1; same += (a['ok'] == b['ok'])
        print(f'  t{t} i{i} {cl}: {a["ok"]} / {b["ok"]} | {len(a["crcs"])} / {len(b["crcs"])} | first differing decision {k} | {a["t_ok"]}, {b["t_ok"]}')
    print('  same outcome in', same, 'of', n)
