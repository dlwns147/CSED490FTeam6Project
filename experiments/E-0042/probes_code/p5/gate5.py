# p5 steps 1-2: the p4 command gate on three feature paths: p4 float (cached), the same pictures as uint8 through the float trunk, and the real Hailo-8L features (hef_embed.py). Heads: incumbent and plain; same rows, noise draws, flow steps.
# usage: runs5g.sh gate5.py OUT.json INCUMBENT_CKPT PLAIN_CKPT
import sys, os, json, glob, numpy as np, torch
import p4data
OUT, HEADS = sys.argv[1], sys.argv[2:]; DEV = os.environ.get('P4DEV', 'cuda:4'); W = '/SSD/dl_imp_vla/work/E-0042'; P4 = W + '/p4work'; P5 = W + '/p5work'; NFE = 4; SEED = 1000003
S = json.load(open(P5 + '/data/p4_split.json')); EP = {(e['file'], e['ep']): e for e in S['episodes']}
GROUPS = [g for g in [('main', P5 + '/frames', P5 + '/hef'), ('t8', P5 + '/frames_t8', P5 + '/hef_t8')] if g[0] in os.environ.get('P5GROUPS', 'main').split(',')]  # separate batches: the flow noise of a row depends on the batch it is in
ORD = {(e['file'], e['ep']): i for i, e in enumerate(S['episodes'])}  # rows in the order p4data.load_rows gives them (the noise is drawn per row index), so the float path reproduces p4's gate
D = dict(task=[], row=[], pose=[], phase=[], st=[], lbl=[], grp=[], epk=[], Fn={}, Fm={}); PATHS = ['float', 'u8float', 'hef']
for p in PATHS: D['Fn'][p] = []; D['Fm'][p] = []
descs = {}
for g, fd, hd in GROUPS:
    for fn in sorted(glob.glob(hd + '/*.npz'), key=lambda x: ORD[tuple([os.path.basename(x)[:-4].rsplit('_ep', 1)[0], int(os.path.basename(x)[:-4].rsplit('_ep', 1)[1])])]):
        b = os.path.basename(fn)[:-4]; file, ep = b.rsplit('_ep', 1); ep = int(ep); e = EP[(file, ep)]; descs[e['task']] = e['desc']
        h = np.load(fn); fr = np.load(f"{fd}/{b}.npz"); f = np.load(f"{P4}/feats/gate/{b}.npz"); z = np.load(f"{P5}/data/{e['set']}/{e['file']}.npz", allow_pickle=True); ix = np.where(z['ep'] == ep)[0]; F, st, lbl = z['F'][ix], z['st'][ix], z['lbl'][ix]
        rows = f['rows']; assert (rows == h['rows']).all() and (rows == fr['rows']).all(); prev = np.maximum(rows - 1, 0); R = len(rows); K = f['Fm'].shape[1]
        Fn = np.stack([F[rows], F[prev]], 1).astype(np.float32)  # (R, frame, view, 49, 64) p4's stored nominal features (the rollouts' own float path)
        Fm = np.repeat(Fn[:, None], K, 1).copy(); Fm[:, :, :, 0] = f['Fm'].astype(np.float32)
        Qn = np.stack([fr['Fq_n'], fr['Fq_w']], 2).astype(np.float32); Qm = np.repeat(Qn[:, None], K, 1).copy(); Qm[:, :, :, 0] = fr['Fq_m'].astype(np.float32)
        Hn = np.stack([h['Hn'], h['Hw']], 2).astype(np.float32); Hm = np.repeat(Hn[:, None], K, 1).copy(); Hm[:, :, :, 0] = h['Hm']
        for p, (a, c) in dict(float=(Fn, Fm), u8float=(Qn, Qm), hef=(Hn, Hm)).items(): D['Fn'][p].append(a); D['Fm'][p].append(c)
        D['task'].append(np.full(R, e['task'])); D['row'].append(rows); D['pose'].append(f['poses']); D['phase'].append(rows - e['t_close']); D['st'].append(np.stack([st[rows], st[prev]], 1)); D['lbl'].append(lbl[rows]); D['grp'].append(np.full(R, g)); D['epk'].append(np.full(R, hash(b) % 10 ** 6))
for k in ('task', 'row', 'pose', 'phase', 'st', 'lbl', 'grp', 'epk'): D[k] = np.concatenate(D[k])
for p in PATHS: D['Fn'][p] = np.concatenate(D['Fn'][p]); D['Fm'][p] = np.concatenate(D['Fm'][p])
N = len(D['row']); K = D['Fm']['float'].shape[1]; print('rows', N, 'tasks', sorted(set(D['task'].tolist())), flush=True)
TXm = p4data.text_emb(descs, DEV); TX = torch.cat([TXm[t] for t in D['task']])
def run(p, C, F, seed):
    smean, sstd, amin, amax = [np.asarray(C[k]) for k in ('smean', 'sstd', 'amin', 'amax')]; Is = float(C['Is']); st = torch.tensor(((D['st'] - smean) / sstd).astype(np.float32), device=DEV); torch.manual_seed(seed)
    with torch.no_grad(): a = p.act(torch.tensor(F, device=DEV).float() / Is, st, TX, steps=NFE).cpu().numpy()
    return ((a + 1) / 2 * (amax - amin) + amin)[:, 2:8]
lab = D['lbl'][:, 2:8]; R_ = {}
def err(c): return dict(trans=np.linalg.norm(c[:, :, :3] - lab[:, :, :3], axis=(1, 2)), rot=np.linalg.norm(c[:, :, 3:6] - lab[:, :, 3:6], axis=(1, 2)), grip=np.linalg.norm(c[:, :, 6] - lab[:, :, 6], axis=1))
CMD = {}
for h in HEADS:
    p, C = p4data.build(h, DEV); R_[h] = {}
    for path in PATHS:
        c = run(p, C, D['Fn'][path], SEED); c2 = run(p, C, D['Fn'][path], SEED + 7777); R_[h][f'{path}|nominal'] = err(c); CMD[(h, path, 'nominal')] = c
        R_[h][f'{path}|floor'] = dict(trans=np.linalg.norm(c[:, :, :3] - c2[:, :, :3], axis=(1, 2)))
        for k in range(K): cm = run(p, C, D['Fm'][path][:, k], SEED); R_[h][f'{path}|moved{k}'] = err(cm); CMD[(h, path, f'moved{k}')] = cm
    print('head', h, 'done', flush=True)
json.dump(dict(heads=HEADS, N=int(N), K=int(K), task=D['task'].tolist(), grp=D['grp'].tolist(), row=D['row'].tolist(), phase=D['phase'].tolist(), pose=D['pose'].tolist(), err={h: {k: {c: v.tolist() for c, v in d.items()} for k, d in R_[h].items()} for h in HEADS}), open(OUT, 'w'))
# command shift between paths (same head, same noise) and feature errors
np.savez(OUT.replace('.json', '_cmd.npz'), **{f'{h}|{p}|{v}'.replace('/', '_'): c for (h, p, v), c in CMD.items()})
feat = {}
for v, (A, B) in {'nominal': (D['Fn'], D['Fn']), 'moved': (D['Fm'], D['Fm'])}.items():
    for pa, pb in (('float', 'hef'), ('float', 'u8float'), ('u8float', 'hef')):
        d = A[pa] - B[pb]; feat[f'{pa}-{pb}|{v}'] = dict(rms_over_std=float(np.sqrt((d ** 2).mean()) / A['float'].std()), per_view=[float(np.sqrt((d[..., i, :, :] ** 2).mean()) / A['float'][..., i, :, :].std()) for i in range(2)])
np.savez(OUT.replace('.json', '_featerr.npz'), tok_nom=np.sqrt(((D['Fn']['float'] - D['Fn']['hef']) ** 2).mean((0, 1, -1))), tok_mov=np.sqrt(((D['Fm']['float'] - D['Fm']['hef']) ** 2).mean((0, 1, 2, -1))), std_view=np.array([D['Fn']['float'][:, :, i].std() for i in range(2)]))
json.dump(feat, open(OUT.replace('.json', '_feat.json'), 'w'), indent=1); print(json.dumps(feat, indent=1))
