# p3 A.3 read-out, tasks 0, 5, 8; inits 0-9. Controls: release env frozen run (p2, OSMesa, mujoco 2.3.7, torch 2.3.1), p1 our stack 3.8.1 (f381), p1 bare 2.3.7 swap (f237, hardware EGL). Writes work/E-0058/p3_a3.json.
import re, json, os, glob
R = '/SSD/dl_imp_vla/work/E-0058/rel'; pat = re.compile(r'task=(\d+) episode=(\d+) success=(True|False)')
def rd(f, off=0):
    d = {}
    if os.path.exists(f):
        for m in pat.finditer(open(f, errors='ignore').read()): d[(int(m.group(1)), off + int(m.group(2)))] = m.group(3) == 'True'
    return d
U = json.load(open('/SSD/dl_imp_vla/work/E-0058/p2_frozen_units.json'))
ctl = {tuple(map(int, k.split(','))): v for k, v in U['rel'].items()}; f381 = {tuple(map(int, k.split(','))): v for k, v in U['p381'].items()}; f237 = {tuple(map(int, k.split(','))): v for k, v in U['p237'].items()}
arms = {'control: release env (frozen p2)': ctl, 'p1 our stack 3.8.1': f381, 'p1 bare 2.3.7 in our stack': f237}
for t in (0, 5, 8):
    d = rd(f'{R}/p3_a3_egl_t{t}.log'); arms.setdefault('F1 release env + hardware EGL', {}).update(d)
    for v in ('mj337', 'torch271'):
        for o in (0, 5): arms.setdefault({'mj337': 'F2 release env + MuJoCo 3.3.7 (OSMesa)', 'torch271': 'F3 release env + torch 2.7.1 / transformers 4.57.6 (OSMesa)'}[v], {}).update(rd(f'{R}/p3_a3_{v}_t{t}_o{o}.log', o))
    for v, nm in (('mj337', 'F2e release env + MuJoCo 3.3.7 (hardware EGL)'), ('torch271', 'F3e release env + torch 2.7.1 / transformers 4.57.6 (hardware EGL)')): arms.setdefault(nm, {}).update(rd(f'{R}/p3_a3e_{v}_t{t}.log'))
    for a, nm in (('r0', 'R0 our stack + 2.3.7'), ('r1', 'R1 = R0 + Pillow 11.3'), ('r2', 'R2 = R0 + numpy 1.26 / opencv 4.6 / scipy 1.13'), ('r3', 'R3 = R0 + torch 2.3.1 / transformers 4.56 / timm 1.0.25'), ('r4', 'R4 = R0 + all four')):
        arms.setdefault(nm, {}).update(rd(f'{R}/p3_a3r_{a}_t{t}.log'))
print('arm | task0 | task5 | task8 | all (done/10 per task) | paired vs control (lost/gained, units both have)')
out = {}
for nm, d in arms.items():
    row, L, G, tot, n = [], 0, 0, 0, 0
    for t in (0, 5, 8):
        k = [i for i in range(10) if (t, i) in d]; s = sum(d[(t, i)] for i in k); row.append(f'{s}/{len(k)}'); tot += s; n += len(k)
        for i in k:
            if (t, i) in ctl: L += ctl[(t, i)] and not d[(t, i)]; G += (not ctl[(t, i)]) and d[(t, i)]
    print(nm, '|', ' | '.join(row), '|', f'{tot}/{n}', '|', f'-{L}/+{G}'); out[nm] = dict(per_task=row, total=f'{tot}/{n}', lost=int(L), gained=int(G), units={f'{t},{i}': d[(t, i)] for (t, i) in d if t in (0, 5, 8) and i < 10})
json.dump(out, open('/SSD/dl_imp_vla/work/E-0058/p3_a3.json', 'w'))
