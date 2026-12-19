# E-0058 p7 smoke check (run in the container). Usage: p7_smoke_check.py SMOKE_DIR E43_FULL_DIR
import json, sys, glob, os, numpy as np
S, F = sys.argv[1], sys.argv[2]
def L(p): return json.load(open(p))
for t in (2, 6, 8, 9):
    for c in ('mov', 's0'):
        for arm in ('NAT', 'SLOW'):
            d = L(f'{S}/{arm}_{c}_t{t}_i10.json'); r = d['rows'][0]; arr = r['arr']
            lat = [b - a for a, b in arr]; st = r['stay']
            print(arm, c, 't', t, 'ok', r['ok'], 't_ok', r['t_ok'], 'lift', r['t_lift'], 'T', r['t'], 'acts', r['acts'], 'holds', r['holds'], 'ninf', r['ninf'], 'lat(min,mean,max)', (min(lat), round(float(np.mean(lat)), 1), max(lat)) if lat else None, 'dd==arr', (r['dd_asked'][:len(lat)] == lat), 'age(mean,max)', (round(float(np.mean(r['age'])), 1), max(r['age'])) if r['age'] else None, 'rel', st['rel'], 'acc3', st['acc'].get('3'), 'brk', [b[2] for b in st['breaks']], 'v', r['v'])
    # native vs E-0043 reference
    if arm == 'NAT':
        p = f'{F}/OURS_{c}_t{t}_i10.json'
        if os.path.exists(p):
            e = L(p); er = e['rows'][0]; n = L(f'{S}/NAT_{c}_t{t}_i10.json'); nr = n['rows'][0]
            same_chunk = [a['chunk_crc'] for a in e['prof_dec']] == [a['chunk_crc'] for a in n['prof_dec']] if e.get('prof_dec') and n.get('prof_dec') else None
            same_raw = [a['raw_crc'] for a in e['prof_dec']][:20] == [a['raw_crc'] for a in n['prof_dec']][:20] if e.get('prof_dec') and n.get('prof_dec') else None
            print('  ref E-0043', c, t, 'ok', er['ok'], er['t_ok'], 'lift', er['t_lift'], 'T', er['t'], 'acts', er['acts'], 'rel', er['stay']['rel'], '| same chunk crcs', same_chunk, 'same raw crcs(20)', same_raw, 'n prof', len(e.get('prof_dec') or []), len(n.get('prof_dec') or []))
            a, b = np.array(er['mtr'] if not isinstance(er['mtr'], str) else json.loads(er['mtr'])), np.array(nr['mtr'] if not isinstance(nr['mtr'], str) else json.loads(nr['mtr']))
            k = min(len(a), len(b)); print('  plate/bowl trace first', k, 'rows max abs diff vs E-0043', float(np.abs(a[:k] - b[:k]).max()))
