# E-0058 p6 Part 1 read-out (numpy only): rules 5 and 6 of results/p6_rules.md. Usage: p6_compare.py ROOT OUT.json [SUB [TAGS]]   (ROOT/ref = reference; start folders ROOT/SUB/<tag> for tag in TAGS, default run 1: ref,D1,D2,S1,S2 with SUB empty)
import sys, os, json, re, numpy as np
R, OUT = sys.argv[1], sys.argv[2]; SUB = sys.argv[3] if len(sys.argv) > 3 else ''; TAGS = (sys.argv[4] if len(sys.argv) > 4 else 'ref,D1,D2,S1,S2').split(','); ORDER = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../results/probes/p6_data/order.json')))['order']
def eq(a, b): return a.shape == b.shape and a.dtype == b.dtype and np.array_equal(a.view(np.uint8), b.view(np.uint8)) if a.dtype.kind in 'fiub' else False
def mx(a, b): return float(np.max(np.abs(a.astype(np.float64) - b.astype(np.float64)))) if a.shape == b.shape and a.dtype.kind == 'f' else None
def smoke_cmp(a, b):  # a = reference, b = test; first boundary mismatch in the registered order: tensors / noise of request, then its chunk
    tens_bad, first = [], None
    for i in ORDER:
        for k in sorted(x for x in a.files if x.startswith(f'req{i}/')):
            if k not in b.files or not eq(a[k], b[k]):
                tens_bad.append(k); first = first or dict(request=i, what=k.split('/', 1)[1], kind='tensor_or_noise')
        if not eq(a['chunks'][i], b['chunks'][i]): first = first or dict(request=i, what='chunk', kind='chunk', max_abs=mx(a['chunks'][i], b['chunks'][i]))
    ch_bad = [i for i in ORDER if not eq(a['chunks'][i], b['chunks'][i])]
    return dict(tensors_not_bit_equal=len(tens_bad), tensor_names=sorted(set(t.split('/', 1)[1] for t in tens_bad)), chunks_not_bit_equal=len(ch_bad), requests_with_chunk_diff=ch_bad, max_abs_chunk=max([mx(a['chunks'][i], b['chunks'][i]) or 0.0 for i in ORDER]), first_mismatch=first, n_tensors_compared=sum(1 for k in a.files if k.startswith('req')))
def dd(t): return f'{R}/{t}' if (t == 'ref' or not SUB) else f'{R}/{SUB}/{t}'
def cache(t):
    f = f'{dd(t)}/cache_log.txt'; s = open(f).read() if os.path.exists(f) else ''
    hit = len(re.findall(r"cache hit for '([^']*)'", s)); miss = re.findall(r"CACHE MISS for '([^']*)'", s); comp = re.findall(r"Compiling ([\w.\-<>]+)", s)
    return dict(hits=hit, misses=len(miss), miss_names=sorted(set(miss))[:20], compile_lines=len(comp), compiled_names=sorted(set(comp))[:30])
def trace(t, cell):
    f = f'{dd(t)}/trace_{cell}.json'
    if not os.path.exists(f): return None
    d = json.load(open(f)); r = d['rows'][0]; return dict(r=r, dec=[(x.get('raw_crc'), x.get('prev_crc'), x.get('st_crc')) for x in d.get('prof_dec', [])])
def tcmp(a, b):
    if a is None or b is None: return dict(missing=True)
    out = {}
    for k in ('tr', 'mtr', 'st', 'stay', 'ok', 't_ok', 't', 'acts', 'holds', 'ninf', 'st_why'):
        x, y = a['r'].get(k), b['r'].get(k); out[k] = x == y
        if x != y and isinstance(x, list) and isinstance(y, list):
            n = next((j for j in range(min(len(x), len(y))) if x[j] != y[j]), min(len(x), len(y))); out[k + '_first_diff_row'] = n
    out['decision_crcs_equal'] = a['dec'] == b['dec']; out['n_decisions'] = [len(a['dec']), len(b['dec'])]
    if a['dec'] != b['dec']: out['first_diff_decision'] = next((j for j in range(min(len(a['dec']), len(b['dec']))) if a['dec'][j] != b['dec'][j]), min(len(a['dec']), len(b['dec'])))
    out['all_equal'] = all(out[k] for k in ('tr', 'mtr', 'st', 'stay', 'ok', 't_ok', 't', 'acts')) and out['decision_crcs_equal']; return out
res = dict(order=ORDER, starts={}); ref = {p: np.load(f'{R}/ref/{p}.npz') for p in ('smoke_pass1', 'smoke_pass2') if os.path.exists(f'{R}/ref/{p}.npz')}
res['ref_twice_in_process'] = smoke_cmp(ref['smoke_pass1'], ref['smoke_pass2']) if len(ref) == 2 else None
CELLS = ('t8_i47', 't9_i10'); rt = {c: trace('ref', c) for c in CELLS}
res['ref_outcome'] = {c: ({k: rt[c]['r'].get(k) for k in ('ok', 't_ok', 't', 'acts', 'holds', 'ninf')} | dict(stay_acc=rt[c]['r']['stay'].get('acc'), stay_breaks=rt[c]['r']['stay'].get('breaks'), n_decisions=len(rt[c]['dec']))) if rt[c] else None for c in CELLS}
for t in TAGS:
    if not os.path.isdir(dd(t)): continue
    e = dict(cache=cache(t)); e['start'] = json.load(open(f'{dd(t)}/start.json')) if os.path.exists(f'{dd(t)}/start.json') else None
    for p in ('smoke_pass1', 'smoke_pass2'):
        f = f'{dd(t)}/{p}.npz'; e[p + '_vs_ref_pass1'] = smoke_cmp(ref['smoke_pass1'], np.load(f)) if (os.path.exists(f) and 'smoke_pass1' in ref) else None
    e['traces_vs_ref'] = {c: tcmp(rt[c], trace(t, c)) for c in CELLS}; res['starts'][t] = e
AF = f'{R}/attempts.jsonl' if not SUB else f'{R}/attempts_{SUB}.jsonl'; res['attempts'] = [json.loads(l) for l in open(AF)] if os.path.exists(AF) else []
json.dump(res, open(OUT, 'w'), indent=1, default=str)
print('ref twice in one process:', {k: res['ref_twice_in_process'][k] for k in ('tensors_not_bit_equal', 'chunks_not_bit_equal', 'max_abs_chunk')} if res['ref_twice_in_process'] else None)
for t, e in res['starts'].items(): print(t, 'cache', {k: e['cache'][k] for k in ('hits', 'misses', 'compile_lines')}, 'files', (e['start'] or {}).get('cache_files_at_start'), (e['start'] or {}).get('cache_files_at_end'), '|', {p: (None if e[p + '_vs_ref_pass1'] is None else (e[p + '_vs_ref_pass1']['tensors_not_bit_equal'], e[p + '_vs_ref_pass1']['chunks_not_bit_equal'], e[p + '_vs_ref_pass1']['max_abs_chunk'])) for p in ('smoke_pass1', 'smoke_pass2')}, '| traces equal', {c: v.get('all_equal') for c, v in e['traces_vs_ref'].items()})
