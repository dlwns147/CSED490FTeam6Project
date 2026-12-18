# E-0031 round 2: render check. Builds the LIBERO env of task $1 exactly as the runner (reset seed 5000), steps zero actions, saves agentview+wrist images at several steps. Run once per GL backend; compare with imgcmp.py.
import sys,os,numpy as np
task=int(sys.argv[1]); out=sys.argv[2]
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
cfg=LiberoEnv(task='libero_spatial',task_ids=[task],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)['libero_spatial'][task]
obs,_=env.reset(seed=[5000]); R=env.envs[0]._env.env; R.horizon=10**8
ims=[]; 
def grab(): return {k:np.asarray(v) for k,v in obs['pixels'].items()}
G=[grab()]; 
for t in range(1,21):
    obs,*_=env.step(np.zeros((1,7),dtype=np.float32)); 
    if t in (5,20): G.append(grab())
np.savez(out,**{f'{k}_{i}':g[k] for i,g in enumerate(G) for k in g})
print('saved',out,[ (k,v.shape) for k,v in G[0].items()], os.environ.get('MUJOCO_EGL_DEVICE_ID'))
