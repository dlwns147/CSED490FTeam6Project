# E-0058: do the moving-runner reruns of Part C reproduce the recorded E-0043 rows (same units, arm settings)? Usage: c_vs_e43.py C_COMPARE.json OUT.json
import sys, json, gzip, os
res = json.load(open(sys.argv[1])); out = {}
for st, eps in res['episodes'].items():
    rows = []
    for k, v in eps.items():
        unit, ep = k.split('#'); f = f'experiments/E-0043/results/raw/{unit}.json.gz'
        if not os.path.exists(f): rows.append((k, None)); continue
        r = json.load(gzip.open(f))['rows'][int(ep)]; rows.append((k, dict(rec_ok=bool(r['ok']), rec_t=r['t'], ok=v['ok'], t=v['t'])))
    have = [x for x in rows if x[1]]
    out[st] = dict(n=len(have), same_outcome=sum(x[1]['rec_ok'] == x[1]['ok'] for x in have), identical_t=sum(x[1]['rec_t'] == x[1]['t'] for x in have), recorded_ok=sum(x[1]['rec_ok'] for x in have), rerun_ok=sum(x[1]['ok'] for x in have),
                   differing_outcome=[(x[0], x[1]['rec_t'], x[1]['t']) for x in have if x[1]['rec_ok'] != x[1]['ok']])
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out, indent=1))
