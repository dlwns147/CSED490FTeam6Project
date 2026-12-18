# p5: tables of the gate on the three feature paths. usage: python analyze5.py gate5.json OUT.json (tiny, numpy only)
import sys, json, numpy as np
Z = json.load(open(sys.argv[1])); N, K = Z['N'], Z['K']; task = np.array(Z['task']); grp = np.array(Z['grp']); pose = np.array(Z['pose']); phase = np.array(Z['phase']); H = Z['heads']; INC, PLN = H
E = {h: {k: {c: np.array(v) for c, v in d.items()} for k, d in Z['err'][h].items()} for h in H}
main = grp == 'main'; tasks = sorted(set(task[main].tolist())); nt = len(tasks); IDX = np.random.RandomState(20261218).randint(0, nt, (20000, nt))
def moved(h, path, comp='trans'): return np.stack([E[h][f'{path}|moved{k}'][comp] for k in range(K)], 1)
def pt(x, m=main): return np.array([x[(task == u) & m].mean() for u in tasks])
def boot(v):  # v: per-task means -> mean, 95% interval (task bootstrap, 20000, seed 20261218), leave-one-task-out
    b = v[IDX].mean(1); return dict(mean=float(v.mean()), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)), loo={int(u): float(np.delete(v, i).mean()) for i, u in enumerate(tasks)})
FAM = lambda a, b, c: 'elevation' if b > 0 else 'azimuth' if a != 0 else 'distance' if c != 100 else 'other'
PF = np.array([[FAM(*pose[i, k]) for k in range(K)] for i in range(N)]); R = {}
for path in ('float', 'u8float', 'hef'):
    for h in H:
        R[f'{h}|{path}|nominal'] = boot(pt(E[h][f'{path}|nominal']['trans'])); R[f'{h}|{path}|moved'] = boot(pt(moved(h, path).mean(1))); R[f'{h}|{path}|floor'] = boot(pt(E[h][f'{path}|floor']['trans']))
        for f in ('azimuth', 'elevation', 'distance'):
            v = np.array([moved(h, path)[i][PF[i] == f].mean() if (PF[i] == f).any() else np.nan for i in range(N)]); mk = main & ~np.isnan(v); tt = sorted(set(task[mk].tolist()))
            R[f'{h}|{path}|moved|{f}'] = dict(mean=float(np.mean([v[(task == u) & mk].mean() for u in tt])), n_rows=int(mk.sum()), n_tasks=len(tt))
    for view in ('nominal', 'moved'):
        g = lambda h: E[h][f'{path}|nominal']['trans'] if view == 'nominal' else moved(h, path).mean(1)
        R[f'gain|{path}|{view}'] = boot(pt(g(PLN) - g(INC)))  # plain minus incumbent (negative = plain closer to the label)
for view in ('nominal', 'moved'):
    for pa in ('hef', 'u8float'):
        g = lambda h, path: E[h][f'{path}|nominal']['trans'] if view == 'nominal' else moved(h, path).mean(1)
        d = pt((g(PLN, pa) - g(INC, pa)) - (g(PLN, 'float') - g(INC, 'float'))); R[f'gain_path_diff|{pa}-float|{view}'] = boot(d)
# per-row paired shares and ratio
gf = pt(moved(PLN, 'float').mean(1) - moved(INC, 'float').mean(1)); gh = pt(moved(PLN, 'hef').mean(1) - moved(INC, 'hef').mean(1)); rb = (gh[IDX].mean(1)) / (gf[IDX].mean(1))
R['ratio_hef_over_float_gain_moved'] = dict(value=float(gh.mean() / gf.mean()), lo=float(np.percentile(rb, 2.5)), hi=float(np.percentile(rb, 97.5)), per_task=dict(zip(map(int, tasks), (gh / gf).tolist())), loo={int(u): float(np.delete(gh, i).mean() / np.delete(gf, i).mean()) for i, u in enumerate(tasks)})
# gain per pose family and per phase (pre-close / close), both paths
for path in ('float', 'hef'):
    for f in ('azimuth', 'elevation', 'distance'):
        v = {h: np.array([moved(h, path)[i][PF[i] == f].mean() if (PF[i] == f).any() else np.nan for i in range(N)]) for h in H}; mk = main & ~np.isnan(v[INC]); R[f'gain|{path}|moved|{f}'] = float(np.mean([(v[PLN] - v[INC])[(task == u) & mk].mean() for u in tasks if ((task == u) & mk).any()]))
    for nm, mk in (('pre-close', main & (phase < 0)), ('close', main & (phase >= 0))): R[f'gain|{path}|moved|{nm}'] = float(np.mean([(moved(PLN, path).mean(1) - moved(INC, path).mean(1))[(task == u) & mk].mean() for u in tasks if ((task == u) & mk).any()]))
# command shift float -> HEF of the same head (same noise), vs the two-draw floor; and the share of rows where the plain head is closer than the incumbent on each path
C = np.load(sys.argv[1].replace('.json', '_cmd.npz'))
for h in H:
    sh = np.stack([np.linalg.norm(C[f'{h}|hef|moved{k}'][:, :, :3] - C[f'{h}|float|moved{k}'][:, :, :3], axis=(1, 2)) for k in range(K)], 1).mean(1); R[f'cmd_shift_float_to_hef|{h}|moved'] = boot(pt(sh)); R[f'cmd_shift_float_to_hef|{h}|nominal'] = boot(pt(np.linalg.norm(C[f'{h}|hef|nominal'][:, :, :3] - C[f'{h}|float|nominal'][:, :, :3], axis=(1, 2))))
for path in ('float', 'hef'): R[f'share_plain_closer|{path}|moved'] = float((moved(PLN, path).mean(1)[main] < moved(INC, path).mean(1)[main]).mean())
R['n_rows_main'] = int(main.sum()); R['tasks_main'] = [int(t) for t in tasks]; R['rows_per_task'] = {int(u): int(((task == u) & main).sum()) for u in tasks}
json.dump(R, open(sys.argv[2], 'w'), indent=1)
for k, v in R.items():
    if isinstance(v, dict) and 'mean' in v and 'lo' in v: print(f"{k:60s} {v['mean']:.4f} [{v['lo']:.4f}, {v['hi']:.4f}]")
    elif isinstance(v, (float, int)): print(f"{k:60s} {v:.4f}")
    else: print(k, json.dumps(v)[:300])

if len(sys.argv) > 3:  # the t8 batch (task 8, the two held-out episodes that replay exactly), reported apart: gate5_t8.json
    Z8 = json.load(open(sys.argv[3])); T = {}
    for path in ('float', 'u8float', 'hef'):
        for h in H:
            e8 = Z8['err'][h]; T[f'{h}|{path}'] = dict(nominal=float(np.mean(e8[f'{path}|nominal']['trans'])), moved=float(np.mean([np.mean([e8[f'{path}|moved{k}']['trans'] for k in range(Z8['K'])], 0)])), n_rows=Z8['N'])
        T[f'gain|{path}'] = dict(nominal=T[f'{PLN}|{path}']['nominal'] - T[f'{INC}|{path}']['nominal'], moved=T[f'{PLN}|{path}']['moved'] - T[f'{INC}|{path}']['moved'])
    R['t8'] = T; json.dump(R, open(sys.argv[2], 'w'), indent=1); print('t8', json.dumps(T, indent=1))
