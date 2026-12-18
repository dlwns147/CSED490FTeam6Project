# p3 stage 1 (harness v1): features of moved / clean external pictures, commands of the incumbent head, reproduction of the logged commands, noise floor, full replacement.
import sys, time; from p3common import *; import policy
t0 = time.time(); torch.cuda.set_device(int(DEV.split(':')[1])); S = load_states(); print('states', len(S), flush=True)
H = policy.Head(desc_of(CELLS[0]), DEV); txt = {}; rows = []; ZM, ZC = [], []
for n, m in enumerate(S):
    d = txt.get(m['cell']) or txt.setdefault(m['cell'], desc_of(m['cell'])); H.txt = H.enc_txt(d)
    om = obs(H, m['P'], m['WP'], m['rs']); oc = obs(H, m['C'], m['WC'], m['rs']); Zm, st = H.inputs(*om); Zc, st2 = H.inputs(*oc); assert torch.equal(st, st2)
    sd = seed_of(m); a_m = command(H, Zm, st, sd); a_c = command(H, Zc, st, sd); a_c2 = command(H, Zc, st, sd + 7777); a_full = command(H, Zc, st, sd)  # full replacement: the clean feature in place of the whole external feature, the moved pair's wrist / text / state
    ex = Zm.clone(); ex[:, :, 0] = Zc[:, :, 0]; a_full = command(H, ex, st, sd)
    r = dict(i=n, cell=m['cell'], init=m['init'], t=m['t'], task=m['task'], near=m['near'], cat=m['cat'], a_m=a_m.tolist(), a_c=a_c.tolist(), a_c2=a_c2.tolist(), a_full=a_full.tolist(), logged=m['logged'])
    if m['t'] == 0:
        zp = np.load(f"{TR}/c{m['cell']}_i{m['init']}_PP.npz"); k = zp['plan_t'][2:8]; r['logged_PP'] = zp['act'][2:8].tolist(); r['PP_plan_t'] = k.tolist()
    rows.append(r); ZM.append(Zm[0, :, 0].cpu().numpy()); ZC.append(Zc[0, :, 0].cpu().numpy())
    if n % 50 == 0: print(n, round(time.time() - t0), 's', flush=True)
ZM, ZC = np.array(ZM), np.array(ZC); print('feature shape (states, frames, tokens, dim)', ZM.shape)
np.savez(f'{W}/feats.npz', ZM=ZM.astype(np.float32), ZC=ZC.astype(np.float32)); json.dump(rows, open(f'{W}/rows1.json', 'w'))
A = lambda k: np.array([r[k] for r in rows]); mx = lambda x, y: float(np.abs(x - y).max())
cam = [r for r in rows if r['t'] == 0]; nom = [r for r in rows if r['t'] > 0]
print('clean command vs logged CC, all states: max abs', mx(A('a_c'), A('logged')), ' camera states', mx(np.array([r['a_c'] for r in cam]), np.array([r['logged'] for r in cam])))
ok = [r for r in cam if all(p == 0 for p in r['PP_plan_t'])]; print('moved command vs logged PP (t=0, plan unreplaced, %d of %d states): max abs' % (len(ok), len(cam)), mx(np.array([r['a_m'] for r in ok]), np.array([r['logged_PP'] for r in ok])))
print('full replacement vs clean, max abs', mx(A('a_full'), A('a_c')), '| moved vs clean max abs', mx(A('a_m'), A('a_c')))
print('time', round(time.time() - t0), 's, peak GPU MB', torch.cuda.max_memory_allocated() // 2 ** 20)
