# E-0057 step 1: freeze the unit manifests (run in the dlimp container, env_plus). Writes manifest.json (verdict), dev_manifest.json, manifest_report.json, manifest.sha256.
# Sampling: sha256("20261219|<identity>") orders candidates; episode seeds: sha256("epseed|20261219|<identity>") (distinct namespace).
import json, re, hashlib, collections, sys, os, numpy as np
from libero.libero import benchmark, get_libero_path
SEED = 20261219; W = os.environ.get('E57', '/SSD/dl_imp_vla/work/E-0057'); OUT = W + '/results'; os.makedirs(OUT, exist_ok=True)
H = lambda s: hashlib.sha256(s.encode()).hexdigest()
cat = json.load(open(W + '/catalog_raw.json')); excl = json.load(open(W + '/exclusions.json')); std = json.load(open(W + '/std_ref.json')); X = set(excl['union'])
FAM = ['Background Textures', 'Camera Viewpoints', 'Light Conditions', 'Sensor Noise', 'Language Instructions', 'Robot Initial States', 'Objects Layout']
bases = {}
for s in std: bases[re.split(r'_table_\d|_tb_\d', s['name'])[0] if False else s['name']] = s['task']
B = benchmark.get_benchmark_dict()['libero_10'](); D = get_libero_path('bddl_files'); IDIR = get_libero_path('init_states')
def sub(r):
    n = r['name']; b = r['base_raw']; return n[len(b) + 1:]
_IC = {}
def init_sha(tid):
    if tid in _IC: return _IC[tid]
    S = B.get_task_init_states(tid); _IC[tid] = [hashlib.sha256(np.ascontiguousarray(np.asarray(S[k], np.float64)).tobytes()).hexdigest() for k in range(len(S))]; return _IC[tid]
def _unused(tid): S = B.get_task_init_states(tid); return [hashlib.sha256(np.ascontiguousarray(np.asarray(S[k], np.float64)).tobytes()).hexdigest() for k in range(len(S))]
def bddl_sha(r):  # Camera / Sensor / Robot / Language variants have no bddl file of their own: the fork derives them from the name, so the scene identity is base bddl + variant suffix
    f = f"{D}/libero_10/{r['bddl']}"
    if os.path.exists(f): return hashlib.sha256(open(f, 'rb').read()).hexdigest()
    return hashlib.sha256((hashlib.sha256(open(f"{D}/libero_10/{r['base_raw']}.bddl", 'rb').read()).hexdigest() + '|' + r['sub']).encode()).hexdigest()
rep = dict(quota={}, identity_camera_excluded=0, std_vs_plus={})
cells = collections.defaultdict(list)
for r in cat:
    r['task'] = bases[r['base_raw']]; r['sub'] = sub(r)
    if r['cls'] == 'Camera Viewpoints':
        m = re.search(r'view_(\d+)_(\d+)_(\d+)_(\d+)_(\d+)', r['name']); r['view'] = [int(x) for x in m.groups()]; r['identity_cam'] = r['view'] == [0, 0, 100, 0, 0]
    else: r['identity_cam'] = False
    cells[(r['task'], r['cls'])].append(r)
rep['identity_camera_excluded'] = sum(r['identity_cam'] for r in cat); rep['catalog_n'] = len(cat); rep['excluded_prior_n'] = len(X)
used = collections.defaultdict(set)  # (task, family): init content hashes already used by any dev or verdict unit
def pick_init(r, rng_idx, tag):
    sh = init_sha(r['id']); order = sorted([k for k in rng_idx if k < len(sh)], key=lambda k: H(f"{SEED}|init|{r['name']}|{k}"))
    for k in order:
        if sh[k] not in used[(r['task'], r['cls'])]: used[(r['task'], r['cls'])].add(sh[k]); return k, sh[k]
    return None, None
def unit(r, split, kind, k, sha, prior):
    ident = f"{r['name']}|init{k}"
    return dict(unit=ident, setting='perturbed', split=split, family=r['cls'], task=r['task'], cell=r['id'], name=r['name'], subtype=r['sub'], view=r.get('view'), lang=r['lang'], init=k, init_sha=sha, bddl_sha=bddl_sha(r), prior_exposed=prior, ep_seed=int(H(f"epseed|{SEED}|{ident}")[:8], 16) % (2 ** 31), rank=H(f"{SEED}|{r['name']}")[:12])
dev, ver = [], []; fail = []
NV = lambda t, f: 2 if (t == 7 and f in ('Background Textures', 'Light Conditions')) else 3  # prereg Revision 1: two verdict variants in task 7 Background and Light
for f in FAM:
    for t in range(10):
        need = 1 if f == 'Objects Layout' else 20  # Object: the sole native state (index 0); others: indices 6-19 must exist
        C = sorted([r for r in cells[(t, f)] if not r['identity_cam'] and len(init_sha(r['id'])) >= need], key=lambda r: H(f"{SEED}|{r['name']}")); prior = [r for r in C if r['name'] in X]; fresh = [r for r in C if r['name'] not in X]
        v = fresh[:NV(t, f)]  # verdict first, from fresh variants in hash order
        rest_fresh = [r for r in fresh if r not in v]
        d = (rest_fresh if f == 'Objects Layout' else prior + rest_fresh)[:2]  # development: Object from remaining fresh; others exposed first, then fresh
        rep['quota'][f'{t}|{f}'] = dict(total=len(cells[(t, f)]), identity_cam=sum(r['identity_cam'] for r in cells[(t, f)]), short_init=sum(len(init_sha(r['id'])) < need for r in cells[(t, f)]), prior=len(prior), fresh=len(fresh), n_init_values=sorted({len(init_sha(r['id'])) for r in cells[(t, f)]}), dev=[(r['name'], r['name'] in X) for r in d], dev_prior=sum(r['name'] in X for r in d), n_verdict=len(v), want_verdict=NV(t, f))
        if len(v) < NV(t, f) or len(d) < 2: fail.append((t, f, 'variants'))
        for r, split, lst in [(x, 'verdict', ver) for x in v] + [(x, 'dev', dev) for x in d]:
            k, sha = pick_init(r, [0] if f == 'Objects Layout' else range(6, 20), split)
            if k is None: fail.append((t, f, 'init', r['name'])); continue
            lst.append(unit(r, split, 'p', k, sha, r['name'] in X))
# nominal: canonical task, plus-package base bddl and init files; dev: 4 of indices 0-5; verdict: 10 of 6-19
for s in std:
    t = s['task']; p = f"{D}/libero_10/{s['name']}.bddl"; ps = hashlib.sha256(open(p, 'rb').read()).hexdigest(); S = B.get_task_init_states  # plus package files of the base task
    import torch; ip = f"{IDIR}/libero_10/{s['name']}.pruned_init"; Z = torch.load(ip, weights_only=False); psh = [hashlib.sha256(np.ascontiguousarray(np.asarray(Z[k], np.float64)).tobytes()).hexdigest() for k in range(len(Z))]
    rep['std_vs_plus'][s['name']] = dict(bddl_equal=(ps == s['bddl_sha']), init_equal=(psh == s['init_sha']), n_init=len(psh), unique_init_content=len(set(s['init_sha'])))
    for split, rng, n, lst in (('dev', range(0, 6), 4, dev), ('verdict', range(6, 20), 10, ver)):
        ks = sorted(rng, key=lambda k: H(f"{SEED}|nominal|{s['name']}|{k}")); ks = [k for k in ks]; seen = set(); sel = []
        for k in ks:
            if s['init_sha'][k] in seen: continue
            seen.add(s['init_sha'][k]); sel.append(k)
            if len(sel) == n: break
        for k in sel: ident = f"NOMINAL|{s['name']}|init{k}"; lst.append(dict(unit=ident, setting='nominal', split=split, family='Nominal', task=t, cell=None, name=s['name'], subtype='', view=None, lang=s['lang'], init=k, init_sha=s['init_sha'][k], bddl_sha=s['bddl_sha'], prior_exposed=(split == 'dev'), ep_seed=int(H(f"epseed|{SEED}|{ident}")[:8], 16) % (2 ** 31), rank=H(f"{SEED}|nominal|{s['name']}|{k}")[:12]))
        if len(sel) < n: fail.append((t, 'nominal', split))
# audit: identity of a verdict unit never equals a dev unit's (task, scene, instruction, init content), and unique units
key = lambda u: (u['task'], u['bddl_sha'], u['lang'], u['init_sha'])
dk = {key(u) for u in dev}; vk = [key(u) for u in ver]
rep['verdict_in_dev'] = sum(k in dk for k in vk); rep['verdict_dup'] = len(vk) - len(set(vk)); rep['dev_dup'] = len(dev) - len(dk); rep['verdict_prior_exposed'] = sum(u['prior_exposed'] for u in ver if u['setting'] == 'perturbed')
rep['verdict_name_in_exclusions'] = sum(u['name'] in X for u in ver if u['setting'] == 'perturbed'); rep['verdict_in_dev_names'] = len({u['name'] for u in ver} & {u['name'] for u in dev if u['setting'] == 'perturbed'})
rep['counts'] = dict(dev_perturbed=sum(u['setting'] == 'perturbed' for u in dev), dev_nominal=sum(u['setting'] == 'nominal' for u in dev), verdict_perturbed=sum(u['setting'] == 'perturbed' for u in ver), verdict_nominal=sum(u['setting'] == 'nominal' for u in ver))
rep['dev_prior_variants'] = sum(u['prior_exposed'] for u in dev if u['setting'] == 'perturbed'); rep['fail'] = fail; rep['sparse_dev'] = {k: v['dev'] for k, v in rep['quota'].items() if k in ('7|Background Textures', '7|Light Conditions')}; rep['verdict_per_stratum'] = dict(collections.Counter(f"{u['task']}|{u['family']}" for u in ver if u['setting'] == 'perturbed')); rep['dev_per_stratum'] = dict(collections.Counter(f"{u['task']}|{u['family']}" for u in dev if u['setting'] == 'perturbed'))
json.dump(rep, open(OUT + '/manifest_report.json', 'w'), indent=1)
if fail: print('QUOTA FAIL', fail); sys.exit(3)
for n, L in (('dev_manifest', dev), ('manifest', ver)): json.dump(dict(seed=SEED, units=L), open(f'{OUT}/{n}.json', 'w'), indent=0)
open(OUT + '/manifest.sha256', 'w').write(''.join(f"{hashlib.sha256(open(f'{OUT}/{n}.json','rb').read()).hexdigest()}  {n}.json\n" for n in ('manifest', 'dev_manifest'))); print(rep['counts'], {k: v for k, v in rep.items() if k not in ('quota', 'std_vs_plus')})
