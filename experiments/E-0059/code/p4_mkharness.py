# E-0059 p4: builds rt_eval_p4.py (harness tag p4-v1) from rt_eval_replay.py (p3-v1) with four additions, all off by default (an unset environment gives the p3 path line for line):
#  P4_POSE=rel|same + P4_POSE_FILE: after the reset (10 waits included) the target's free-joint pose is overwritten (rel: the pose of the file for this task; same: its own body pose read back), velocities zeroed, forward, pictures re-rendered (as p3_pose_shim.py)
#  P4_NODRAW=1: sim.render returns the last picture of that camera on ticks whose picture no decision reads (see the rule in the code)
#  P4_FORCE_ACT=N: env._check_success is replaced by a flag that turns true on the step that executes the N-th action (scripted state, no policy)
#  P4_HASH: always on: sha256 over every executed action and the full qpos / qvel after each step
import sys
s=open('rt_eval_replay.py').read()
def ins_after(s,anchor,new,count=1):
    assert s.count(anchor)==count,(anchor[:60],s.count(anchor)); return s.replace(anchor,anchor+new)
# setup, after the DD_REPLAY line
a="REPLAY_FALLBACK=(int(sorted(REPLAY)[len(REPLAY)//2]) if REPLAY else 0); REPLAY_OVER=[]\n"
setup='''import hashlib
P4_POSE=os.environ.get('P4_POSE',''); P4_TBL=json.load(open(os.environ['P4_POSE_FILE'])) if P4_POSE=='rel' else None; P4_OBJ=os.environ.get('P4_OBJ','akita_black_bowl_1'); P4_LOG=[]
P4_NODRAW=bool(int(os.environ.get('P4_NODRAW','0'))); P4_SKIP=dict(on=False,n=0,all=0,cache={},hits=0,calls=0,step_s=0.0,render_s=0.0); P4_FORCE_N=int(os.environ.get('P4_FORCE_ACT','0')); P4_FORCE=dict(on=False)
def P4_install():  # reset() builds a new MjSim (hard reset), so the render hook goes on after every reset
    if not P4_NODRAW: return
    _rend0=R.sim.render
    def _rend(*a_,**k_):
        key=repr((a_,sorted(k_.items()))); P4_SKIP['calls']+=1
        if P4_SKIP['on'] and key in P4_SKIP['cache']: P4_SKIP['hits']+=1; return P4_SKIP['cache'][key]
        _t_=time.time(); r_=_rend0(*a_,**k_); P4_SKIP['render_s']+=time.time()-_t_; P4_SKIP['cache'][key]=r_; return r_
    R.sim.render=_rend
'''
s=ins_after(s,a,setup)
# after the reset line
i=s.index("    obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]);"); j=s.index("\n",i)+1
pose='''    P4_install(); P4_SKIP['cache']={}
    if P4_FORCE_N: R._check_success=lambda *a_,**k_: bool(P4_FORCE['on'])
    P4_FORCE['on']=False; P4_H=hashlib.sha256(); P4_SKIP.update(n=0,all=0,hits=0,calls=0,step_s=0.0,render_s=0.0); P4_T0=time.time()
    if P4_POSE:
        _bi=R.obj_body_id[P4_OBJ]; _jj=R.sim.model.body_jntadr[_bi]; _qq=R.sim.model.jnt_qposadr[_jj]; _vv=R.sim.model.jnt_dofadr[_jj]
        _pb=[float(x) for x in R.sim.data.body_xpos[_bi]]+[float(x) for x in R.sim.data.body_xquat[_bi]]
        _pn=(P4_TBL[str(A.task)][P4_OBJ] if P4_POSE=='rel' else _pb)
        R.sim.data.qpos[_qq:_qq+7]=_pn[:7]; R.sim.data.qvel[_vv:_vv+6]=0; R.sim.forward()
        _o=w._format_raw_obs(R._get_observations(force_update=True))
        obs['pixels']={k:v[None] for k,v in _o['pixels'].items()}; obs['robot_state']={g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}
        z0=R.sim.data.qpos[qa+2]; start=R.sim.data.qpos[qa+A.axis]
        P4_LOG.append(dict(mode=P4_POSE,before=_pb,after=[float(x) for x in R.sim.data.body_xpos[_bi]]+[float(x) for x in R.sim.data.body_xquat[_bi]]))
'''
s=s[:j]+pose+s[j:]
# before / after the env.step of the main loop
a="        prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1\n"
assert s.count(a)==1
new='''        if P4_FORCE_N and acts>=P4_FORCE_N: P4_FORCE['on']=True
        if P4_NODRAW:  # a picture is read only by a decision at tick T (observation T and T-1, hgap 1); decisions are at ticks >= the arrival of the pending plan (sync: nxt=t+E, async: nxt>=t)
            _arr=(pend[0]+(pend[6] if A.dauto else A.d)) if pend is not None else nxt
            P4_SKIP['on']=not (t+1>=_arr-A.hgap); P4_SKIP['all']+=1; P4_SKIP['n']+=int(P4_SKIP['on'])
        P4_H.update(np.asarray(act,dtype=np.float64).tobytes())
        _ts_=time.time(); prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1; P4_SKIP['step_s']+=time.time()-_ts_; P4_SKIP['on']=False; P4_H.update(R.sim.data.qpos.tobytes()+R.sim.data.qvel.tobytes())
'''
s=s.replace(a,new)
a="    if A.initpos: rows[-1]['initpos']=IP\n"; assert s.count(a)==1
s=s.replace(a,"    rows[-1]['p4']=dict(hash=P4_H.hexdigest(),loop_s=round(time.time()-P4_T0,2),skipped=P4_SKIP['n'],ticks=P4_SKIP['all'],hits=P4_SKIP['hits'],render_calls=P4_SKIP['calls'],step_s=round(P4_SKIP['step_s'],2),render_s=round(P4_SKIP['render_s'],2),pose=(P4_LOG[-1] if P4_LOG else None),force=P4_FORCE_N,t_ok=t_ok)\n"+a)
open('rt_eval_p4.py','w').write(s); print('ok',len(s))
