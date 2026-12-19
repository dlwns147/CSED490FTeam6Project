# p3 D1 question: the 18 on-the-ramekin cells of E-0059's used 210, init 0, no policy. Bowl (goal object) pose at the init state (p0) and after the 10 waits (p1), our stack (3.8.1) and the release env (2.3.7).
import json, numpy as np, sys
W = '/SSD/dl_imp_vla/work/E-0058'; O = json.load(open(f'{W}/p3_plus_ours.json')); R = json.load(open(f'{W}/p3_plus_{sys.argv[1] if len(sys.argv) > 1 else "relegl"}.json'))
U = json.load(open('/SSD/dl_imp_vla/work/E-0058/used210_fam.json'))
print('mujoco', O['mujoco'], R['mujoco']); print('task | family | ours: bowl moved from init (cm) / xy off ramekin (cm) / z above ramekin (cm) | release: same | ours-vs-release bowl shift (cm)')
rows = []
for t in sorted(O['units'], key=int):
    a, b = O['units'][t], R['units'][t]; tg = a['target']; ram = [n for n in a['p1'] if 'ramekin' in n][0]
    f = lambda u: (100 * np.linalg.norm(np.array(u['p1'][tg][:3]) - np.array(u['p0'][tg][:3])), 100 * np.linalg.norm(np.array(u['p1'][tg][:2]) - np.array(u['p1'][ram][:2])), 100 * (u['p1'][tg][2] - u['p1'][ram][2]))
    fa, fb = f(a), f(b); sh = 100 * np.linalg.norm(np.array(a['p1'][tg][:3]) - np.array(b['p1'][tg][:3]))
    rows.append(dict(task=int(t), family=U.get(t), ours=fa, rel=fb, shift=sh, target=tg, ramekin=ram, name=a['name']))
    print(t, U.get(t), '|', ' / '.join(f'{x:.2f}' for x in fa), '|', ' / '.join(f'{x:.2f}' for x in fb), '|', f'{sh:.2f}')
for k in ('ours', 'rel'):
    m = np.array([r[k] for r in rows]); print(k, 'median moved / xy off / z:', np.median(m, 0).round(2), 'max:', m.max(0).round(2))
s = np.array([r['shift'] for r in rows]); print('ours-vs-release shift: median', np.median(s).round(2), 'max', s.max().round(2), 'n >1 cm', int((s > 1).sum()), 'of', len(s))
json.dump(rows, open(f'{W}/p3_plus_read.json', 'w'))
