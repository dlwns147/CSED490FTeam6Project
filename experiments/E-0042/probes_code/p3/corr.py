# p3 stage 2 (harness v1): leave-one-task-out low-rank / shuffled low-rank correction of the external feature (oracle), commands, and the nominal-feature projection.
import sys, time; from p3common import *; import policy
t0 = time.time(); torch.cuda.set_device(int(DEV.split(':')[1])); S = load_states(); R = json.load(open(f'{W}/rows1.json')); F = np.load(f'{W}/feats.npz'); ZM, ZC = F['ZM'], F['ZC']; n = len(S)
H = policy.Head(desc_of(CELLS[0]), DEV); txts = {}; rng = np.random.default_rng(20261218); task = np.array([m['task'] for m in S]); NS = 424242; DT = 'cuda'
folds = {}
for T in TASKS:
    tr = np.nonzero(task != T)[0]; D = (ZM[tr, 0] - ZC[tr, 0]).reshape(len(tr), -1).astype(np.float64); _, s, Vt = np.linalg.svd(D, full_matrices=False); ev = np.cumsum(s ** 2) / (s ** 2).sum(); r90 = int(np.searchsorted(ev, 0.9) + 1)
    part = {}
    for T2 in sorted(set(task[tr])):
        L = [i for i in tr if task[i] == T2]; k = int(rng.integers(1, len(L)))
        for j, i in enumerate(L): part[i] = L[(j + k) % len(L)]
    Ds = np.array([(ZM[i, 0] - ZC[part[i], 0]).reshape(-1) for i in tr], np.float64); _, ss, Vts = np.linalg.svd(Ds, full_matrices=False); evs = np.cumsum(ss ** 2) / (ss ** 2).sum()
    folds[T] = dict(tr=tr, V=Vt.astype(np.float32), Vs=Vts.astype(np.float32), r90=r90, r90_shuf=int(np.searchsorted(evs, 0.9) + 1), ev=[float(ev[r - 1]) for r in (1, 4, 16, 64)], evs=[float(evs[r - 1]) for r in (1, 4, 16, 64)], mu=ZC[tr, 0].mean(0).reshape(-1))
    print(T, 'train states', len(tr), 'rank for 90%: paired', folds[T]['r90'], 'shuffled', folds[T]['r90_shuf'], 'variance at 1,4,16,64: paired', np.round(folds[T]['ev'], 3), 'shuffled', np.round(folds[T]['evs'], 3), flush=True)
json.dump({T: {k: v for k, v in f.items() if k in ('r90', 'r90_shuf', 'ev', 'evs')} | dict(n_train=len(f['tr'])) for T, f in folds.items()}, open(f'{W}/folds.json', 'w'))
g = lambda x: torch.tensor(x, device=DT)
for i, m in enumerate(S):
    T = m['task']; f = folds[T]; d = txts.get(m['cell']) or txts.setdefault(m['cell'], desc_of(m['cell'])); H.txt = H.enc_txt(d); sd = seed_of(m)
    om = obs(H, m['P'], m['WP'], m['rs']); oc = obs(H, m['C'], m['WC'], m['rs']); Zm, st = H.inputs(*om); Zc, _ = H.inputs(*oc); r = R[i]; r['r90'] = f['r90']; r['r90_shuf'] = f['r90_shuf']; r['corr'] = {}; r['resid'] = {}; r['pres'] = {}
    r['a_c_ns'] = command(H, Zc, st, NS).tolist()
    for meth, V, rk in (('low', f['V'], [1, 4, 16, 64, 256, f['r90']]), ('shuf', f['Vs'], [1, 4, 16, 64, 256, f['r90']])):
        for k in sorted(set(rk)):
            Vk = g(V[:k]); Z = Zm.clone(); Zp = Zc.clone(); rr = []
            for fr in (0, 1):
                dd = (Zm[0, fr, 0] - Zc[0, fr, 0]).reshape(-1); proj = Vk.T @ (Vk @ dd); Z[0, fr, 0] = (Zm[0, fr, 0].reshape(-1) - proj).reshape(Zm[0, fr, 0].shape)
                if fr == 0: rr = float(((dd - proj) ** 2).sum() / (dd ** 2).sum())
                z = Zc[0, fr, 0].reshape(-1) - g(f['mu']); Zp[0, fr, 0] = (g(f['mu']) + z - Vk.T @ (Vk @ z)).reshape(Zc[0, fr, 0].shape)  # nominal feature with the subspace (about the training mean) removed
            r['corr'][f'{meth}_{k}'] = command(H, Z, st, sd).tolist(); r['resid'][f'{meth}_{k}'] = rr; r['pres'][f'{meth}_{k}'] = command(H, Zp, st, NS).tolist()
    if i % 50 == 0: print(i, round(time.time() - t0), 's', flush=True)
json.dump(R, open(f'{W}/rows2.json', 'w')); print('done', round(time.time() - t0), 's, peak GPU MB', torch.cuda.max_memory_allocated() // 2 ** 20)
