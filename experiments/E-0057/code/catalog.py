# E-0057 step 1a: the LIBERO-Plus libero_10 catalog (2519 tasks) with family, base task (0-9), language, view parameters. Runs inside the dlimp container (env_plus).
import json, re, sys, collections, hashlib
sys.path.insert(0, '/SSD/dl_imp_vla/work/E-0057/code')
from libero.libero import benchmark, get_libero_path
B = benchmark.get_benchmark_dict()['libero_10'](); J = json.load(open('/SSD/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
cat = {x['name']: (x['category'], x['difficulty_level'], x['id']) for x in J}
# canonical LIBERO-10 base tasks: the 10 plain names without suffix in the catalog
rows = []; D = get_libero_path('bddl_files')
for i, t in enumerate(B.tasks):
    base = re.split(r'_table_\d|_tb_\d|_view_|_light_|_add_|_noise_|_language_|_initstate_|_level', t.name)[0]
    c = cat.get(t.name)
    rows.append(dict(id=i, name=t.name, lang=t.language, bddl=t.bddl_file, cls=c[0] if c else None, diff=c[1] if c else None, clsid=c[2] if c else None, base_raw=base))
print(len(rows), collections.Counter(r['cls'] for r in rows))
print('no cls', sum(r['cls'] is None for r in rows), [r['name'] for r in rows if r['cls'] is None][:12])
bases = collections.Counter(r['base_raw'] for r in rows); print(len(bases)); [print(b, n) for b, n in bases.items()]
json.dump(rows, open('/SSD/dl_imp_vla/work/E-0057/catalog_raw.json', 'w'))
# name patterns per class
for c in sorted({r['cls'] for r in rows if r['cls']}):
    ex = [r for r in rows if r['cls'] == c][:3] + [r for r in rows if r['cls'] == c][-1:]
    print(c, [(r['id'], r['name'][-60:], r['lang'][-50:]) for r in ex])
