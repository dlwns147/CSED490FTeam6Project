# E-0059 p3 part 3: reset check without a policy for every cell of the panel (210) list (the 70 development cells: file-level check only, p3_initfiles.py), gs09 container, same env factory and reset call as rt_eval_exp.py (init_state_id pinned, reset(seed=[5000])).
# per cell: reset works; scene vector (arm joints, gripper, all object positions) at the cell's init; the same variant's scenes at every init it was used at (marks.json + collection inits 0,1); max abs difference; a second reset of the cell in the same env (determinism).
# usage: p3_resetall.py SHARD NSHARD OUT.jsonl
import sys,json,os,numpy as np
sh,ns,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; W='/SSD/dl_imp_vla/e59p3/'
c=json.load(open(W+'cells_d1.json')); m=json.load(open(W+'marks.json')); used={}
for k in m: t,i=map(int,k.split('_')); used.setdefault(t,set()).add(i)
cells=[dict(x,list=l) for l in ('panel210',) for x in c[l]]; cells=sorted(cells,key=lambda x:(x['task'],x['init'],x['list']))
import glob
done=set()   # cells already reset by any shard of this call (all reset_*.jsonl beside OUT)
for f_ in glob.glob(os.path.join(os.path.dirname(OUT),'reset_*.jsonl')): done|={(json.loads(l)['task'],json.loads(l)['init']) for l in open(f_)}
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
def vec(R):
    q=R.sim.data.qpos; ai=np.asarray(R.robots[0]._ref_joint_pos_indexes); gi=np.asarray(R.robots[0]._ref_gripper_joint_pos_indexes)
    return np.concatenate([q[ai],q[gi]]+[np.asarray(R.sim.data.body_xpos[R.obj_body_id[k]][:3]) for k in sorted(R.objects_dict)]),sorted(R.objects_dict)
seen=set()
for j,x in enumerate(cells):
    if j%ns!=sh or (x['task'],x['init']) in done or (x['task'],x['init']) in seen: continue
    seen.add((x['task'],x['init'])); t,i=x['task'],x['init']; row=dict(task=t,init=i,list=x['list'],family=x['family'],base=x['base'])
    try:
        cfg=LiberoEnv(task='libero_spatial',task_ids=[t],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)['libero_spatial'][t]; w=env.envs[0]; R=w._env.env
        def at(init):
            w.init_state_id=init; env.reset(seed=[5000]); v,_=vec(R); return v
        v0=at(i); row['reset_ok']=True; row['desc']=env.call('task_description')[0]; row['dim']=len(v0); row['vec_sha']=__import__('hashlib').sha256(np.round(v0,6).tobytes()).hexdigest()[:16]
        others=sorted(o for o in used.get(t,set()) if o!=i and o<50)   # inits of this variant with any stored use (marks.json: training, collection incl. inferred drift, evaluation, dev)
        d={o:float(np.abs(at(o)-v0).max()) for o in others}; row['used_inits_checked']=others; row['min_diff_to_used']=min(d.values()) if d else None; row['diff_by_init']={str(k):round(v,5) for k,v in d.items()}
        v1=at(i); row['repeat_diff']=float(np.abs(v1-v0).max())
        env.close()
    except Exception as e: row['reset_ok']=False; row['err']=repr(e)[:300]
    open(OUT,'a').write(json.dumps(row)+'\n'); print(j,t,i,row.get('reset_ok'),row.get('min_diff_to_used'),row.get('repeat_diff'),flush=True)
