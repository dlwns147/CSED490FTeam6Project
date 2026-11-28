# Checks simulator timing and how to move the target object, before building the real-time test.
import numpy as np,time
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
for su,tk in [('libero_spatial',0),('libero_object',0)]:
    cfg=LiberoEnv(task=su,task_ids=[tk],observation_height=256,observation_width=256); v=make_env(cfg,n_envs=1)[su][tk]
    w=v.envs[0]; r=w._env.env; obs=w.reset(seed=1000)
    print(su,type(v).__name__,'control_freq',r.control_freq,'control_timestep',r.control_timestep,'model_timestep',r.model_timestep,'sim dt',r.sim.model.opt.timestep,'horizon',r.horizon,'maxsteps',w._max_episode_steps)
    print(' desc',w.task_description); print(' interest',r.obj_of_interest); print(' objects',list(r.objects_dict.keys()),'fixtures',list(r.fixtures_dict.keys()))
    n=r.obj_of_interest[0]; o=r.get_object(n) if hasattr(r,'get_object') else r.objects_dict[n]; print(' joints',o.joints,'root',o.root_body)
    j=o.joints[-1]; a=r.sim.model.get_joint_qpos_addr(j); print(' addr',a,'qpos',r.sim.data.qpos[a[0]:a[1]].round(3))
    for m in r.obj_of_interest: 
        q=r.sim.data.body_xpos[r.obj_body_id[m]]; print(' ',m,q.round(3))
    print(' eef',r.sim.data.site_xpos[r.robots[0].eef_site_id].round(3))
    # sim-time check: 20 null steps should advance 1.0 s of simulated time
    t0=r.sim.data.time; c=time.time(); ac=np.array([0,0,0,0,0,0,-1.0])
    for _ in range(20): w.step(ac)
    print(' 20 steps -> sim seconds',round(r.sim.data.time-t0,4),'wall per step ms',round((time.time()-c)/20*1000,1))
    # moves the object at 5 cm/s for 1 s of simulated time, then checks the distance actually covered
    p0=r.sim.data.qpos[a[0]:a[1]].copy(); va=r.sim.model.get_joint_qvel_addr(j)
    for _ in range(20):
        r.sim.data.qpos[a[0]+1]+=0.05*r.control_timestep; r.sim.data.qvel[va[0]+1]=0.05; r.sim.forward(); w.step(ac)
    print(' moved',(r.sim.data.qpos[a[0]:a[0]+3]-p0[:3]).round(4))
    v.close()
