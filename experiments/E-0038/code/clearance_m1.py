# E-0038 check of the registered M1 ranges (results/m1_ranges.json, per task from inits 0-9) with a stricter test, and the choice of off-panel inits for
# the gates. The plate is moved over the registered range (2.5 mm steps, carriage, one no-op env step each, arm at home); a hit = plate contact with
# anything but the gripper / table on the written pose or after the step (fixtures included, which the exec_1 sweep did not test), or another object
# moved > 3 mm. Inits 0-9 (panel) and 20-31 (gates). Usage: clearance_m1.py OUT.json M1_RANGES.json TASK
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; t = int(sys.argv[3]); rg = json.load(open(sys.argv[2]))['tasks'][str(t)]; P = []
env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn)
def hit():
    d = R.sim.data; gb = R.sim.model.geom_bodyid
    for i in range(d.ncon):
        a, b = int(d.contact[i].geom1), int(d.contact[i].geom2)
        for x, y in ((a, b), (b, a)):
            if x in C.G['plate'] and y not in C.G['plate'] and y not in C.G['table'] and y not in C.G['grip']: return bn[gb[y]]
for i in list(range(10)) + list(range(20, 32)):
    w.init_state_id = i; env.reset(seed=[(13000 if i < 10 else 16000) + 100 * t + i]); C.build(); bn = MF.body_names(R); bid = R.obj_body_id[rn]
    j = R.get_object(rn).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]
    MF.make_carriage(R, bid, C.G['plate'], C.G['table']); mg = float(R.sim.model.body_mass[bid]) * 9.81; q0 = R.sim.data.qpos[qa:qa + 7].copy()
    def pin(o):
        d = R.sim.data; q = q0.copy(); q[1] += o; d.qpos[qa:qa + 7] = q; d.qvel[va:va + 6] = 0; d.xfrc_applied[bid, :] = 0; d.xfrc_applied[bid, 2] = mg; R.sim.forward()
    for _ in range(10): pin(0.0); env.step(noop)
    s0 = R.sim.get_state().flatten().copy(); ref = {o: R.sim.data.body_xpos[b].copy() for o, b in R.obj_body_id.items() if o != rn}; hits = []
    for end in (rg['lo'], rg['hi']):
        R.sim.set_state_from_flattened(s0); R.sim.forward()
        for o in np.linspace(0, end, int(round(abs(end) / 0.0025)) + 1):
            pin(o); h = hit(); env.step(noop); h = h or hit(); mv = max((float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[k]] - v)), k) for k, v in ref.items())
            if not h and mv[0] > 0.003: h = 'moved:' + mv[1]
            if h: hits.append([round(float(o), 4), h]); break
    P.append(dict(init=i, hits=hits))
env.close(); json.dump(P, open(sys.argv[1], 'w')); print('task', t, rg['lo'], rg['hi'], 'panel inits with a hit', [(p['init'], p['hits']) for p in P if p['hits'] and p['init'] < 10], '| gate inits with a hit', [(p['init'], p['hits']) for p in P if p['hits'] and p['init'] >= 20], flush=True)
