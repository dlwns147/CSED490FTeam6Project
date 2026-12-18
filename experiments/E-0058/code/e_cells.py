# E-0058 Part E: frozen lists of cells (task, init, plate seed) for collection (moving, at rest), development (60 = 6/task), confirmation (150 = 15/task).
# A cell is disjoint from every earlier unit when its (task, init, plate seed) triple was never run (E-0038..E-0043) and its init is not a declared training init (0-1, 20-29).
# The init states are scarce (50 per task, see results/inventory.json), so scenes are ranked by earlier use: never-used first, then used least; ties by a seeded shuffle (seed 20261219).
import json, random, hashlib, glob, gzip, os
inv = json.load(open('experiments/E-0058/results/inventory.json')); TRAIN = set(range(0, 2)) | set(range(20, 30)); KNOWN = set(range(31, 35))
# largest plate / run seed in the args of earlier raw outputs, to show that the new seed range is above all of them
mx = 0
for e in ('E-0038', 'E-0039', 'E-0040', 'E-0041', 'E-0043'):
    for f in glob.glob(f'experiments/{e}/results/**/*.json*', recursive=True):
        if os.path.getsize(f) > 3e7: continue
        try: d = json.load(gzip.open(f) if f.endswith('.gz') else open(f))
        except Exception: continue
        if isinstance(d, dict) and isinstance(d.get('args'), dict): mx = max(mx, int(d['args'].get('seed') or 0) + 1000)
SPL = dict(coll_mov=0, coll_s0=1, dev=2, conf=3); BASE = 580000
rng = random.Random(20261219); out = dict(rule='cell = (task, init, plate seed); eligible inits exclude declared training inits 0-1 and 20-29; scenes ranked by earlier use (never-used first), seeded shuffle for ties; seeds above every earlier seed', max_earlier_seed_plus_1000=mx, seed_formula='580000 + 10000*split + 100*task + init, split: coll_mov 0, coll_s0 1, dev 2, conf 3', cells={k: [] for k in SPL}, per_task={}, unfilled={})
for t in range(10):
    u = inv[str(t)]['used']; elig = [i for i in range(50) if i not in TRAIN]; rng.shuffle(elig); elig.sort(key=lambda i: (len(u.get(str(i), [])) + (1 if i in KNOWN else 0)))  # stable: shuffled ties
    conf, dev, coll = elig[:15], elig[15:21], elig[21:]  # least-used scenes go to the confirmation list, then development, the rest collection
    free = inv[str(t)]['free']; out['per_task'][str(t)] = dict(never_used_and_not_training=free, n_never_used=len(free), conf=sorted(conf), dev=sorted(dev), coll=sorted(coll),
                                                                 conf_prior_use=[len(u.get(str(i), [])) for i in sorted(conf)], dev_prior_use=[len(u.get(str(i), [])) for i in sorted(dev)])
    for i in conf: out['cells']['conf'].append([t, i, BASE + 10000 * 3 + 100 * t + i])
    for i in dev: out['cells']['dev'].append([t, i, BASE + 10000 * 2 + 100 * t + i])
    for i in coll: out['cells']['coll_mov'].append([t, i, BASE + 100 * t + i]); out['cells']['coll_s0'].append([t, i, BASE + 10000 + 100 * t + i])
    out['unfilled'][str(t)] = dict(never_used_scenes_for_conf=f'{min(15, len(free))} of 15', never_used_scenes_for_dev=f'{max(0, min(6, len(free) - 15))} of 6')
out['counts'] = {k: len(v) for k, v in out['cells'].items()}; assert out['counts']['dev'] == 60 and out['counts']['conf'] == 150
for a in SPL:
    for b in SPL:
        if a < b: assert not ({tuple(c) for c in out['cells'][a]} & {tuple(c) for c in out['cells'][b]})
for k in ('dev', 'conf'):  # scene-level disjointness between the lists that score and the list that trains
    assert not ({(c[0], c[1]) for c in out['cells'][k]} & {(c[0], c[1]) for c in out['cells']['coll_mov']})
body = json.dumps(out, sort_keys=True, indent=1); out['sha256_of_lists'] = hashlib.sha256(json.dumps(out['cells'], sort_keys=True).encode()).hexdigest()
json.dump(out, open('experiments/E-0058/results/cells.json', 'w'), indent=1); print(out['counts'], out['sha256_of_lists'], 'max earlier seed+1000', mx)
for t in range(10): print(t, 'never used', out['per_task'][str(t)]['n_never_used'], 'conf prior use', out['per_task'][str(t)]['conf_prior_use'], 'dev prior use', out['per_task'][str(t)]['dev_prior_use'])
