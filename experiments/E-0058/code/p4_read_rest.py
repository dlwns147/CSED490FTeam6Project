import json, glob
D = '/SSD/dl_imp_vla/work/E-0058/p4/rest'; CELLS = [(2,27),(2,10),(2,11),(8,4),(8,47),(8,10),(6,10),(6,11),(9,10),(9,11)]
r0 = json.load(open(f'{D}/rel_run_t2_i27.json'))['rows'][0]; print('runner row keys:', [k for k in r0 if k != 'e33'][:40])
tot = {}
for ck in ('rel', 'bc'):
    print(f'== {ck}: cell | evaluator success (steps from log) | runner success, steps')
    for t, i in CELLS:
        e = json.load(open(f'{D}/{ck}_ev_t{t}_i{i}.json')); es = e['tasks'][0]['successes']
        r = json.load(open(f'{D}/{ck}_run_t{t}_i{i}.json')); row = r['rows'][0]; rs = int(bool(row.get('ok', row.get('succ', r['rate'] > 0))))
        print(f'  t{t} i{i}: ev {es} | run {rs} ok-key={row.get("ok")} t_ok={row.get("t_ok")} steps={row.get("steps", row.get("t"))} rate={r["rate"]}')
        tot.setdefault(ck, []).append((es, rs))
    print('  totals evaluator', sum(a for a, b in tot[ck]), 'runner', sum(b for a, b in tot[ck]), 'of 10; disagreeing cells', [CELLS[k] for k, (a, b) in enumerate(tot[ck]) if a != b])
