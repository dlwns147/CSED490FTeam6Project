# E-0038 measurement for the PI (not used by the runner): free y travel of the M2 bowl before it touches anything but the table (plate, other
# objects, fixtures). Panel tasks x init 0-19, arm at home, bowl moved in 2.5 mm qpos steps, one no-op env step each, cap 10 cm. Usage: clearance_m2.py OUT.json
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
def hit():
    d = R.sim.data
    for i in range(d.ncon):
        c = d.contact[i]
        for a, b in ((int(c.geom1), int(c.geom2)), (int(c.geom2), int(c.geom1))):
            if a in C.G['bowl'] and b not in C.G['bowl'] and b not in C.G['table'] and b not in C.G['grip']: return bn[R.sim.model.geom_bodyid[b]]
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; out = {}
for t in (0, 1, 2, 6, 8):
    env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
    w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); P = []
    for i in range(20):
        w.init_state_id = i; env.reset(seed=[12000 + 100 * t + i])
        for _ in range(10): env.step(noop)
        j = R.get_object(name).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]; C.build(); bn = MF.body_names(R)
        s0 = R.sim.get_state().flatten().copy(); q0 = R.sim.data.qpos[qa:qa + 7].copy(); lim = []; why = []
        oth = {o: b for o, b in R.obj_body_id.items() if o != name}; ref = {o: R.sim.data.body_xpos[b].copy() for o, b in oth.items()}
        for sg in (-1, 1):
            R.sim.set_state_from_flattened(s0); R.sim.forward(); L = 0.10; h = None
            for k in range(1, 41):
                d = R.sim.data; q = q0.copy(); q[1] += sg * k * 0.0025; d.qpos[qa:qa + 7] = q; d.qvel[va:va + 6] = 0; R.sim.forward(); h = hit(); env.step(noop); h = h or hit()  # also on the written pose: after the step the solver may already have thrown the bowl clear
                mv = max((float(np.linalg.norm(R.sim.data.body_xpos[b] - ref[o])), o) for o, b in oth.items()); dev = float(np.linalg.norm(R.sim.data.qpos[qa:qa + 3] - q[:3]))
                if not h and mv[0] > 0.003: h = 'moved:' + mv[1]
                if not h and dev > 0.005: h = 'bowl_ejected'
                if h: L = (k - 1) * 0.0025; break
            lim.append(round(sg * L, 4)); why.append(h)
        P.append(dict(init=i, lo=lim[0], hi=lim[1], stop=why))
    env.close(); lo = max(p['lo'] for p in P); hi = min(p['hi'] for p in P); sp = [p['hi'] - p['lo'] for p in P]
    out[t] = dict(lo=lo, hi=hi, span=round(hi - lo, 4), per_init=P)
    print('task', t, 'intersection', lo, hi, '| per-init span cm min/median', round(100 * min(sp), 1), round(100 * float(np.median(sp)), 1), '| inits with full +-10 cm', sum(s > 0.199 for s in sp), '| inits with span < 5 cm', [p['init'] for p, s in zip(P, sp) if s < 0.05], '| stops', sorted({str(x) for p in P for x in p['stop'] if x}), flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
