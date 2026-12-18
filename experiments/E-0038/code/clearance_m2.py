# E-0038 M2 clearance dry run (prereg revision after exec_2): per (task, init) the largest collision-free range of +-10 cm along y around the bowl start.
# No policy, arm at home. The bowl is written along y in 2.5 mm steps, one no-op env step each, until it touches anything but the table (tested on the
# written pose and after the step), another object moves > 3 mm, or the solver throws the bowl > 5 mm off the pose. The limit on that side is the last
# free step minus a 5 mm margin (never past the start). Dropped = span < 5 cm. Panel = init 0-19 (seed 13000+100*task+init); inits 20-49 are
# computed for the sanity and smoke runs. Usage: clearance_m2.py OUT.json TASK   |   clearance_m2.py OUT.json merge PART...
import sys, json
if sys.argv[2] == 'merge':
    o = dict(method='see code/clearance_m2.py', panel_inits=list(range(20)), min_span=0.05, margin=0.005, tasks={})
    for f in sys.argv[3:]: o['tasks'].update(json.load(open(f)))
    o['dropped'] = [[int(t), p['init']] for t, v in sorted(o['tasks'].items()) for p in v['per_init'] if p['init'] < 20 and p['hi'] - p['lo'] < 0.05]
    json.dump(o, open(sys.argv[1], 'w'), indent=1); print('dropped', o['dropped'], 'units left', 20 * len(o['tasks']) - len(o['dropped'])); sys.exit()
import numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
def hit():
    d = R.sim.data
    for i in range(d.ncon):
        c = d.contact[i]
        for a, b in ((int(c.geom1), int(c.geom2)), (int(c.geom2), int(c.geom1))):
            if a in C.G['bowl'] and b not in C.G['bowl'] and b not in C.G['table'] and b not in C.G['grip']: return bn[R.sim.model.geom_bodyid[b]]
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; out = {}
for t in (int(sys.argv[2]),):
    env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
    w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); P = []
    for i in range(50):
        w.init_state_id = i; env.reset(seed=[13000 + 100 * t + i])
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
                if h: L = max((k - 1) * 0.0025 - 0.005, 0.0); break
            lim.append(round(sg * L, 4)); why.append(h)
        P.append(dict(init=i, lo=lim[0], hi=lim[1], stop=why))
    env.close(); out[str(t)] = dict(per_init=P); sp = np.array([p['hi'] - p['lo'] for p in P])
    print('task', t, 'span cm panel min/median', round(100 * sp[:20].min(), 2), round(100 * float(np.median(sp[:20])), 2), '| panel inits limited', int((sp[:20] < 0.199).sum()), '| span < 5 cm (all 50)', [p['init'] for p, x in zip(P, sp) if x < 0.05], flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
