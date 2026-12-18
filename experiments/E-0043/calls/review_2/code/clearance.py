# E-0043 (E-0041 code, seeds 43000+100*task+init) plate clearance per (task, init), no policy. Method and code = E-0038 clearance.py / mfam.free_range (2.5 mm steps, back off 7.5 mm, cap 10 cm). Usage: clearance.py OUT.json TASKS INITS
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
out = dict(tasks={}); noop = np.zeros((1, 7)); noop[0, 6] = -1.0
for task in [int(x) for x in sys.argv[2].split(',')]:
    cfg = LiberoEnv(task='libero_spatial', task_ids=[task], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][task]; w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; per = []
    for init in [int(x) for x in sys.argv[3].split(',')]:
        w.init_state_id = init; env.reset(seed=[43000 + 100 * task + init]); name, rn = R.obj_of_interest[0], R.obj_of_interest[1]; j = R.get_object(rn).joints[-1]
        qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]; C = MF.Contacts(R, name, rn); MF.make_carriage(R, R.obj_body_id[rn], C.G['plate'], C.G['table'])
        lo, hi, info = MF.free_range(R, env, qa, va, R.obj_body_id[rn], C, noop=noop); per.append(dict(init=init, lo=round(lo, 4), hi=round(hi, 4), stop=info))
    out['tasks'][str(task)] = dict(per_init=per); print(task, per, flush=True); env.close(); json.dump(out, open(sys.argv[1], 'w'), indent=1)
