# builds rt_eval_e44.py = rt_gate/rt_eval_exp.py + per-tick logging (flag --ptrace PATH): all object poses, goal predicates, contact pairs (change events).
src=open('rt_gate/rt_eval_exp.py').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(src.count(old),old[:80]); src=src.replace(old,new)
rep("a.add_argument('--trace',type=int,default=0);","a.add_argument('--trace',type=int,default=0); a.add_argument('--ptrace',default='');")
rep("CAMTH=[]\nfor ep in range(A.eps):","""CAMTH=[]
PT=dict(goals=[list(g_) for g_ in R.parsed_problem.get('goal_state',[])],ticks=[],pose=[],pred=[],cev=[],names=[])
_PNAMES=sorted(R.obj_body_id); PT['names']=_PNAMES
_PREV=[None]
def _rootname(b_):
    r_=int(R.sim.model.body_rootid[b_]); 
    for k_,v_ in R.obj_body_id.items():
        if int(R.sim.model.body_rootid[v_])==r_: return k_
    return R.sim.model.body_id2name(r_) or ('b%d'%r_)
_RN={}
def _ptick(t_,gcmd_):
    PT['ticks'].append(int(t_)); PT['pose'].append([[round(float(x),4) for x in list(R.sim.data.body_xpos[R.obj_body_id[k_]])+list(R.sim.data.body_xquat[R.obj_body_id[k_]])] for k_ in _PNAMES])
    pr_=[]
    for g_ in PT['goals']:
        try: pr_.append(bool(R._eval_predicate(g_)))
        except Exception as e_: pr_.append(None)
    PT['pred'].append(pr_)
    S_=set(); d_=R.sim.data
    for i_ in range(d_.ncon):
        c_=d_.contact[i_]; a_=int(R.sim.model.geom_bodyid[c_.geom1]); b_=int(R.sim.model.geom_bodyid[c_.geom2])
        if a_ not in _RN: _RN[a_]=_rootname(a_)
        if b_ not in _RN: _RN[b_]=_rootname(b_)
        x_,y_=_RN[a_],_RN[b_]
        if x_!=y_: S_.add('|'.join(sorted([x_,y_])))
    S_=sorted(S_)
    if S_!=_PREV[0]: PT['cev'].append((int(t_),S_)); _PREV[0]=S_
for ep in range(A.eps):""")
rep("        if A.trace: TR.append([t]+","        if A.ptrace: _ptick(t,float(act[6]))\n        if A.trace: TR.append([t]+")
rep("A.dev=_dev_req\nif A.policy=='pi'","""if A.ptrace:
    import gzip; PT['desc']=desc; PT['rows']=[dict(ok=bool(r_['ok']),t=r_['t']) for r_ in rows]; PT['gripper_robot_geoms']=None
    gzip.open(A.ptrace,'wt').write(json.dumps(PT))
A.dev=_dev_req
if A.policy=='pi'""")
open('experiments/E-0044/code/rt_eval_e44.py','w').write(src); print('ok')
