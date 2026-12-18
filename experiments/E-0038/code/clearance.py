# E-0038 sanity (0): M1 clearance dry run (plate on the M1 carriage, mfam.make_carriage). For each LIBERO-Spatial task and init state 0-9 (the run's inits), move the plate along y in
# 2.5 mm qpos steps (one no-op env step each, arm at home) until it touches another object (incl. the target bowl) or moves one > 3 mm;
# back off 7.5 mm; cap 10 cm (after 10 no-op settle steps). Per task: lo = max over inits of lo, hi = min of hi (the prereg's per-task range);
# a task with hi - lo < 5 cm is dropped. Also written: per-init ranges and the seeds that a per-seed rule would drop (alternative for the PI).
# Usage: clearance.py OUT.json
import sys,json,numpy as np
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
out={'method':'plate qpos sweep along y, 2.5 mm steps, 1 no-op env step each, stop at plate contact with another object or the target bowl or any other object moved > 3 mm; back off 3 steps; cap 0.10 m; inits 0-9; per task the intersection over inits; drop if hi-lo < 0.05 m; settle 10 no-op steps first','tasks':{},'dropped':[]}
noop=np.zeros((1,7)); noop[0,6]=-1.0
for task in range(10):
    cfg=LiberoEnv(task='libero_spatial',task_ids=[task],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)['libero_spatial'][task]; w=env.envs[0]; R=w._env.env; R.horizon=10**8
    per=[]
    for init in range(10):
        w.init_state_id=init; env.reset(seed=[12000+100*task+init])
        name,rn=R.obj_of_interest[0],R.obj_of_interest[1]; j=R.get_object(rn).joints[-1]; qa=R.sim.model.get_joint_qpos_addr(j)[0]; va=R.sim.model.get_joint_qvel_addr(j)[0]
        C=MF.Contacts(R,name,rn); MF.make_carriage(R,R.obj_body_id[rn],C.G['plate'],C.G['table']); lo,hi,info=MF.free_range(R,env,qa,va,R.obj_body_id[rn],C,noop=noop); per.append(dict(init=init,lo=round(lo,4),hi=round(hi,4),stop=info))
    lo=max(p['lo'] for p in per); hi=min(p['hi'] for p in per)
    out['tasks'][str(task)]=dict(lo=round(lo,4),hi=round(hi,4),span=round(hi-lo,4),per_init=per)
    if hi-lo<0.05: out['dropped'].append(task)
    print(task,round(lo,4),round(hi,4),[p['stop'] for p in per[:3]],flush=True); env.close()
out['per_seed_alternative']=dict(dropped_seeds=[[int(t),p['init']] for t,v in out['tasks'].items() for p in v['per_init'] if p['hi']-p['lo']<0.05])
json.dump(out,open(sys.argv[1],'w'),indent=1)
