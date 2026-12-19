# p3 Part B tables: settled-pose shift between our stack (3.8.1) and the release env (2.3.7), same init states, no policy. Line fixed in p2 before reading:
# shift = Euclidean distance of the settled position of the same object in the two stacks; "shifts" = more than 0.01 m.
import json, glob, os, numpy as np, sys
D = sys.argv[1] if len(sys.argv) > 1 else '/SSD/dl_imp_vla/work/E-0058/p2b'
RELP = sys.argv[2] if len(sys.argv) > 2 else 'rel'; FIRST = sys.argv[3] if len(sys.argv) > 3 else 'ours'; OUTN = sys.argv[4] if len(sys.argv) > 4 else 'p3_partb_table.json'   # file prefix of the release-env poses: rel (OSMesa) or relegl (hardware EGL)
def load(stack, t):
    u, meta = {}, None
    fs = [f'{D}/{stack}_t{t}.json'] + sorted(glob.glob(f'{D}/{stack}_t{t}_s*.json'))
    for f in fs:
        if os.path.exists(f):
            j = json.load(open(f)); meta = meta or {k: j[k] for k in ('mujoco', 'desc', 'target', 'dest')}
            for i, v in j['units'].items(): u[int(i)] = v
    return u, meta
out, rows = {}, []
print('task | n inits | target: median / max (cm) | dest: median / max | others: median / max | inits with any object > 1 cm | target > 1 cm | pre-settle (p0) any > 1 cm')
for t in range(10):
    a, ma = load(FIRST, t); b, mb = load(RELP, t); k = sorted(set(a) & set(b))
    if not k: print(t, 'missing', len(a), len(b)); continue
    tg, ds, ot, anyc, tgc, p0c = [], [], [], 0, 0, 0
    per = {}
    for i in k:
        sh = {n: float(np.linalg.norm(np.array(a[i]['p1'][n][:3]) - np.array(b[i]['p1'][n][:3]))) * 100 for n in a[i]['p1'] if n in b[i]['p1']}
        s0 = {n: float(np.linalg.norm(np.array(a[i]['p0'][n][:3]) - np.array(b[i]['p0'][n][:3]))) * 100 for n in a[i]['p0'] if n in b[i]['p0']}
        tgt, dst = ma['target'].strip(')'), ma['dest'].strip(')')
        tg.append(sh[tgt]); ds.append(sh[dst]); o = [v for n, v in sh.items() if n not in (tgt, dst)]; ot += o
        anyc += max(sh.values()) > 1; tgc += sh[tgt] > 1; p0c += max(s0.values()) > 1
        per[i] = dict(target=sh[tgt], dest=sh[dst], max_other=max(o) if o else None, p0_max=max(s0.values()))
    f = lambda x: f'{np.median(x):.2f} / {np.max(x):.2f}' if len(x) else '-'
    print(f'{t} | {len(k)} | {f(tg)} | {f(ds)} | {f(ot)} | {anyc} | {tgc} | {p0c}   [{ma["mujoco"]} vs {mb["mujoco"]}; target {ma["target"]}, dest {ma["dest"]}]')
    out[t] = per
json.dump(out, open(f'{D}/{OUTN}', 'w'))
