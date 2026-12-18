# p4 harness v1, part 3: fine-tune the incumbent head on matched views. arms: plain (flow matching on both views of each state) / agree (the same + lam * mean (v_moved - v_nominal)^2 at the same noise and flow time).
# usage: runs.sh train_p4.py ARM OUTNAME [--lam 0.1] [--iters 4000] [--bs 256] [--lr 1e-4] [--seed 0] [--selftest 1]
import sys, os, json, time, argparse, numpy as np, torch, torch.nn as nn
a = argparse.ArgumentParser(); a.add_argument('arm', choices=['plain', 'agree']); a.add_argument('out'); a.add_argument('--lam', type=float, default=0.10); a.add_argument('--iters', type=int, default=4000); a.add_argument('--bs', type=int, default=256)
a.add_argument('--lr', type=float, default=1e-4); a.add_argument('--seed', type=int, default=0); a.add_argument('--selftest', type=int, default=0); a.add_argument('--maxrows', type=int, default=0); a.add_argument('--init', default='t2_l10_dagger3bcall.pt')
A = a.parse_args(); DEV = os.environ.get('P4DEV', 'cuda:4'); W = '/SSD/dl_imp_vla/work/E-0042/p4work'; S = '/SSD/dl_imp_vla'
import policy_std as policy; from train_sp import SpPolicy; import p4data, open_clip
torch.use_deterministic_algorithms(True, warn_only=True); torch.backends.cudnn.deterministic = True; torch.backends.cudnn.benchmark = False
D = p4data.load_rows(f'{W}/data/p4_split.json', f'{W}/feats/train', f'{W}/data', 'train'); N = len(D['row']) if not A.maxrows else A.maxrows; print('rows', len(D['row']), 'using', N, 'bad episodes', len(D['bad']), flush=True)
C = torch.load(f'{S}/ckpt/{A.init}', weights_only=False, map_location='cpu'); Is = float(C['Is']); smean, sstd, amin, amax = [np.asarray(C[k]) for k in ('smean', 'sstd', 'amin', 'amax')]
m, _, _ = open_clip.create_model_and_transforms('RN50', pretrained='openai', device=DEV); m.eval(); tok = open_clip.get_tokenizer('RN50'); tasks = sorted(D['descs'])
with torch.no_grad(): TX = torch.cat([torch.nn.functional.normalize(m.encode_text(tok([D['descs'][t]]).to(DEV)).float(), dim=-1) for t in tasks]); del m
tix = torch.tensor([tasks.index(t) for t in D['task'][:N]], device=DEV)
nst = lambda x: (x - smean) / sstd; nac = lambda x: np.clip(2 * (x - amin) / (amax - amin + 1e-6) - 1, -1, 1)
Fn = torch.tensor(D['Fn'][:N], device=DEV).half(); Fm = torch.tensor(D['Fm'][:N], device=DEV).half(); ST = torch.tensor(nst(D['st'][:N]).astype(np.float32), device=DEV); Y = torch.tensor(nac(D['lbl'][:N].reshape(-1, 7)).reshape(-1, 16, 7).astype(np.float32), device=DEV)
def build():
    p = SpPolicy(H=C['H'], w=C['w'], blocks=C['blocks'], tsa=C['tsa'], state=8); y, x = torch.meshgrid(torch.linspace(-1, 1, 7), torch.linspace(-1, 1, 7), indexing='ij'); p.xy = torch.stack([x.flatten(), y.flatten()], -1); p.load_state_dict(C['sd']); return p.to(DEV)
def step_loss(p, ix, k, tt, n, lam):
    y = Y[ix]; x = n + (y - n) * tt[:, None, None]; tgt = y - n; st = ST[ix]; tx = TX[tix[ix]]
    vn = p.vel(Fn[ix].float() / Is, st, tx, x, tt); vm = p.vel(Fm[ix, k].float() / Is, st, tx, x, tt); ln = ((vn - tgt) ** 2).mean(); lm = ((vm - tgt) ** 2).mean(); ag = ((vm - vn) ** 2).mean()
    return 0.5 * (ln + lm) + lam * ag, ln.detach(), lm.detach(), ag.detach()
def train(arm, lam, iters, out=None, log=True):
    torch.manual_seed(A.seed); p = build(); op = torch.optim.AdamW(p.parameters(), A.lr, weight_decay=1e-4); sc = torch.optim.lr_scheduler.CosineAnnealingLR(op, iters)
    gi = torch.Generator(device=DEV).manual_seed(A.seed + 11); gn = torch.Generator(device=DEV).manual_seed(A.seed + 22); t0 = time.time(); hist = []; K = Fm.shape[1]
    for it in range(iters):
        ix = torch.randint(0, N, (A.bs,), device=DEV, generator=gi); k = torch.randint(0, K, (A.bs,), device=DEV, generator=gi); tt = torch.rand(A.bs, device=DEV, generator=gn); n = torch.randn(A.bs, 16, 7, device=DEV, generator=gn)
        l, ln, lm, ag = step_loss(p, ix, k, tt, n, lam if arm == 'agree' else 0.0); op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(), 5); op.step(); sc.step(); hist.append([float(ln), float(lm), float(ag)])
        if log and (it % 500 == 0 or it == iters - 1): print(f'{arm} it {it} flow loss nominal {ln:.4f} moved {lm:.4f} agreement term {ag:.4f} t {time.time() - t0:.0f}s', flush=True)
    return p, np.array(hist)
if A.selftest:
    # known answers: (1) agreement term exactly 0 for identical views; (2) the agree arm at lam = 0 equals the plain arm bit for bit after 30 updates (same batches, noise); (3) the agree arm at lam 0.1 differs; (4) step-0 loss of the incumbent
    torch.manual_seed(0); p = build(); ix = torch.arange(64, device=DEV); tt = torch.rand(64, device=DEV); n = torch.randn(64, 16, 7, device=DEV); y = Y[ix]; x = n + (y - n) * tt[:, None, None]
    with torch.no_grad(): v1 = p.vel(Fn[ix].float() / Is, ST[ix], TX[tix[ix]], x, tt); v2 = p.vel(Fn[ix].float() / Is, ST[ix], TX[tix[ix]], x, tt)
    print('SELFTEST agreement for identical views', float(((v1 - v2) ** 2).mean()), flush=True)
    p0, h0 = train('plain', 0.0, 30, log=False); p1, h1 = train('agree', 0.0, 30, log=False); p2, h2 = train('agree', A.lam, 30, log=False)
    same = all(torch.equal(a_, b_) for a_, b_ in zip(p0.state_dict().values(), p1.state_dict().values())); diff = max(float((a_ - b_).abs().max()) for a_, b_ in zip(p0.state_dict().values(), p2.state_dict().values()))
    print('SELFTEST plain == agree(lam=0) bitwise:', same, '| plain vs agree(lam=%.2f) max weight diff %.3e' % (A.lam, diff), '| step-0 losses (nominal, moved, agreement) of the incumbent', h0[0].round(4).tolist(), flush=True); sys.exit(0)
p, h = train(A.arm, A.lam, A.iters)
sd = {k: v.cpu() for k, v in p.state_dict().items()}; C2 = dict(C); C2['sd'] = sd; C2['p4'] = dict(arm=A.arm, lam=A.lam, iters=A.iters, bs=A.bs, lr=A.lr, seed=A.seed, init=A.init, rows=int(N)); torch.save(C2, f'{S}/ckpt/{A.out}'); np.save(f'{W}/{A.out}.hist.npy', h); print('saved', A.out, 'mean last-500 losses (nominal, moved, agreement)', h[-500:].mean(0).round(4).tolist(), flush=True)
