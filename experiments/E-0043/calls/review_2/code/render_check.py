# E-0043: is the renderer bit-exact? One scene, scripted random arm motion; every state is drawn N times in the same process. Usage: render_check.py TASK INIT OUT.json
import sys, os, json, numpy as np
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
t, i, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; N, M = 20, 60; env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]; w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; w.init_state_id = i; env.reset(seed=[43000 + 100 * t + i]); g = np.random.default_rng(0); L = []
a = np.zeros((1, 7)); a[0, 6] = -1
for s in range(M):
    if s % 8 == 0: a[0, :3] = g.uniform(-.6, .6, 3)
    env.step(a)
    for c in ('agentview', 'robot0_eye_in_hand'):
        p = np.stack([R.sim.render(camera_name=c, width=256, height=256) for _ in range(N)]).astype(int); d = np.abs(p - p[0]); L.append(dict(step=s, cam=c, differ=int((d.reshape(N, -1).max(1) > 0).sum()), pixels=int((d.max(0).max(-1) > 0).sum()), levels=int(d.max())))
b = [x for x in L if x['differ']]; S = dict(task=t, init=i, states=len(L), states_with_a_difference=len(b), draws=len(L) * N, draws_different=sum(x['differ'] for x in b), max_pixels=max([x['pixels'] for x in b] or [0]), max_levels=max([x['levels'] for x in b] or [0]), cases=b); json.dump(S, open(out, 'w'), indent=1); print({k: v for k, v in S.items() if k != 'cases'}, b[:4]); env.close()
