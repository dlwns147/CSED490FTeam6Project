# release env settled poses: OSMesa (p2b/rel_t*.json) against hardware EGL (p2b/relegl_t*.json), same inits: largest position / quaternion difference over objects and inits
import json, sys, numpy as np
D = '/SSD/dl_imp_vla/work/E-0058/p2b'
for t in (0, 1):
    a = json.load(open(f'{D}/rel_t{t}.json'))['units']; b = json.load(open(f'{D}/relegl_t{t}.json'))['units']; mp = mq = 0.0; n = 0
    for i in a:
        for k in ('p0', 'p1'):
            for o in a[i][k]:
                x = np.array(a[i][k][o]); y = np.array(b[i][k][o]); mp = max(mp, float(np.abs(x[:3] - y[:3]).max())); mq = max(mq, float(np.abs(x[3:] - y[3:]).max())); n += 1
    print(f'task {t}: {len(a)} inits, {n} object poses; max |dpos| {mp:.3e} m, max |dquat| {mq:.3e}')
