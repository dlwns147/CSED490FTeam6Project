# E-0058 A2: which released-path step's image equals ours (task 5 init 0)? and where do the pixels differ?
import sys, os, json, numpy as np
sys.path.insert(0, '/SSD/dl_imp_vla/baselines/turbovla')
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
t, i = int(sys.argv[2]), int(sys.argv[3])
bm = benchmark.get_benchmark_dict()['libero_spatial'](); task = bm.get_task(t); f = os.path.join(get_libero_path('bddl_files'), task.problem_folder, task.bddl_file)
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
cfg = LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][t]; pre, _ = make_env_pre_post_processors(cfg, None)
w = env.envs[0]; w.init_state_id = i; obs, _ = env.reset(seed=[1000 + i]); o = pre(preprocess_observation(obs)); A = (o['observation.images.image'][0].permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)
E = OffScreenRenderEnv(bddl_file_name=f, camera_heights=256, camera_widths=256); E.seed(7); E.reset(); ob = E.set_init_state(bm.get_task_init_states(t)[i]); res = []
for k in range(0, 16):
    if k > 0: ob, _, _, _ = E.step([0, 0, 0, 0, 0, 0, -1])
    B = np.ascontiguousarray(ob['agentview_image'][::-1, ::-1]); d = np.abs(A.astype(int) - B.astype(int)); res.append((k, float(d.mean()), int(d.max())))
print('steps vs ours', res)
B = np.ascontiguousarray(E.set_init_state(bm.get_task_init_states(t)[i])['agentview_image'][::-1, ::-1])
print('lerobot wrapper: num_steps_wait', getattr(w, 'num_steps_wait', None), 'camera names', getattr(w, 'camera_name', None), 'obs keys', list(obs['pixels'].keys()) if 'pixels' in obs else list(obs.keys()))
import inspect, lerobot.envs.libero as L; src = inspect.getsource(L); import re
for m in re.finditer(r'.*(wait|flip|\[::-1|resize|init_state|dummy).*', src): print('  ', m.group(0).strip()[:160])
json.dump(res, open(sys.argv[1], 'w'))

import PIL.Image as I
for _ in range(10): ob, _, _, _ = (E.step([0,0,0,0,0,0,-1]) if False else (ob,0,0,0))
E.reset(); ob = E.set_init_state(bm.get_task_init_states(t)[i])
for _ in range(10): ob, _, _, _ = E.step([0, 0, 0, 0, 0, 0, -1])
B = np.ascontiguousarray(ob['agentview_image'][::-1, ::-1]); d = np.abs(A.astype(int) - B.astype(int)).max(-1)
ys, xs = np.where(d > 30); print('pixels >30:', len(ys), 'bbox', (ys.min(), ys.max(), xs.min(), xs.max()) if len(ys) else None)
D = np.clip(d * 4, 0, 255).astype(np.uint8); I.fromarray(np.concatenate([A, B, np.stack([D] * 3, -1)], 1)).save(sys.argv[1].replace('.json', '.png'))
