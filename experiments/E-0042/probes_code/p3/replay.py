# p3 harness v1, part 1: replay the logged CC episodes of one Camera cell (logged commands, no policy), and at selected decisions draw the pictures of the same
# simulator state in the moved view (P: the cell's camera) and the clean view (C: nominal camera), for the current and the previous frame.
# usage: E42CODE=<code dir> python replay.py CELL TRACES OUT
import sys, os, json, numpy as np
sys.path.insert(0, os.environ['E42CODE']); from scene import Scene, CAMS
cell, TR, OUT = int(sys.argv[1]), sys.argv[2], sys.argv[3]; os.makedirs(OUT, exist_ok=True); PER = 4  # states per phase category and episode, besides t=0
S = Scene(cell); assert S.sev == 0, 'Camera cells carry no sensor corruption'
rs_of = lambda raw: np.concatenate([raw['robot0_eef_pos'], raw['robot0_eef_quat'], raw['robot0_gripper_qpos']])
R = dict(meta=[], P=[], C=[], WP=[], WC=[], rs=[]); chk = []
for init in (0, 1):
    z = np.load(f'{TR}/c{cell}_i{init}_CC.npz'); seed = 5000 + init; dec, near, held, plan_t, act = z['dec'], z['near'], z['held'], z['plan_t'], z['act']; T = len(act)
    ok = lambda t: t + 7 < T and all(plan_t[t + 2:t + 8] == t) and bool(z['forced'][t + 2 - 2] or True)
    cand = [int(r[0]) for r in dec if r[2] == 1 and ok(int(r[0]))]; cat = lambda t: 2 if held[t].any() else (1 if near[t] else 0)  # 0 approach, 1 grasp (NEAR, nothing held), 2 place (an object held)
    sel = [0] if 0 in cand else []
    for c in (0, 1, 2):
        ts = [t for t in cand if t > 0 and cat(t) == c]; sel += [ts[int(round(i))] for i in np.linspace(0, len(ts) - 1, min(PER, len(ts)))] if ts else []
    sel = sorted(set(sel)); raw = S.reset(init, seed); rs = {0: rs_of(raw)}
    for t in range(T):
        if t in sel:
            k0 = max(t - 1, 0); pics = {v: [S.draw(k, v, None) for k in (t, k0)] for v in 'PC'}
            R['meta'].append(dict(cell=cell, init=init, t=t, seed=seed, near=int(near[t]), cat=cat(t), forced=int(dec[dec[:, 0] == t][0, 3]), logged=act[t + 2:t + 8].tolist(), nlog=6))
            R['P'].append(np.stack([p[CAMS[0]] for p in pics['P']])); R['C'].append(np.stack([p[CAMS[0]] for p in pics['C']])); R['WP'].append(np.stack([p[CAMS[1]] for p in pics['P']])); R['WC'].append(np.stack([p[CAMS[1]] for p in pics['C']])); R['rs'].append(np.stack([rs[t], rs[k0]]))
        st = S.state(); chk.append(float(np.abs(st['hand'] - z['hand'][t]).max())); raw, term = S.step(act[t]); rs[t + 1] = rs_of(raw)
        if term: break
    print(cell, init, 'T', T, 'selected', len(sel), 'replay hand max abs err', max(chk[-T:]), flush=True)
np.savez_compressed(f'{OUT}/c{cell}.npz', P=np.array(R['P']), C=np.array(R['C']), WP=np.array(R['WP']), WC=np.array(R['WC']), rs=np.array(R['rs']), meta=json.dumps(R['meta']), replay_err=max(chk))
print('CELL', cell, 'states', len(R['meta']), 'replay err', max(chk), 'wrist equal P/C', bool((np.array(R['WP']) == np.array(R['WC'])).all()), flush=True)
