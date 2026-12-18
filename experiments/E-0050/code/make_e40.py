# builds rt_eval_e40.py from the E-0035 evaluator (rt_eval_e35.py, unchanged copy) by exact-string patches (each must match once).
import sys
src=open('../../E-0035/code/rt_eval_e35.py').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(src.count(old),old[:80]); src=src.replace(old,new)
# 1 args
rep("a.add_argument('--rtraj',type=int,default=0); A=a.parse_args()","a.add_argument('--rtraj',type=int,default=0); a.add_argument('--tport',type=int,default=0); a.add_argument('--settle_v',type=float,default=0.02); a.add_argument('--settle_n',type=int,default=5); a.add_argument('--arms',default='bc'); A=a.parse_args()")
# 2 policies + snapshot machinery after policy creation
rep("P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()\n","""P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()
NP=P; DD_LO0=A.dd_lo; DD_MIX0=A.dd_mix; TP=None
if 'b' in A.arms:  # pi0.5 teacher (E-0034 serve_pi05.py) on --tport, same RemoteP client as E-0034 PI0
    _rp0=A.rport; A.rport=A.tport; TP=RemoteP(); A.rport=_rp0
""")
# 3 loop head
rep("for ep in range(A.eps):\n","""import copy,ast
_EXC={'ep','MODE','rows','REC','RL','FP','FR','CAMTH','PROF','SNAP','QUE','SKIP','P','NP','TP','ACTL','TW0','SNAPN'}
def _loopnames():
    tr=ast.parse(open(__file__).read()); out=set()
    def walk(n):
        for c in ast.iter_child_nodes(n):
            if isinstance(c,(ast.FunctionDef,ast.Lambda,ast.ClassDef)): continue
            if isinstance(c,ast.Name) and isinstance(c.ctx,ast.Store): out.add(c.id)
            walk(c)
    for n in ast.walk(tr):
        if isinstance(n,ast.While) and isinstance(n.test,ast.Name) and n.test.id=='QUE': walk(n)
    return out-_EXC
SNAPN=_loopnames(); SKIP=set(); SNAP={}
_OK=(int,float,bool,str,type(None),list,tuple,dict,np.ndarray,np.generic,np.random.Generator,np.random.RandomState)
def _objs():
    o=[]
    for rb in R.robots:
        o.append(rb)
        c=rb.controller; o+= list(c.values()) if isinstance(c,dict) else [c]
        g=getattr(rb,'gripper',None); o+= list(g.values()) if isinstance(g,dict) else ([g] if g is not None else [])
        gc=getattr(rb,'gripper_controller',None)
        if gc is not None: o+= list(gc.values()) if isinstance(gc,dict) else [gc]
    return o
def _snap():
    S_={'g':{}}
    for k_ in SNAPN:
        if k_ in globals() and isinstance(globals()[k_],_OK):
            try: S_['g'][k_]=copy.deepcopy(globals()[k_])
            except Exception: SKIP.add(k_)
    S_['sim']=R.sim.get_state().flatten().copy(); S_['ws']=R.sim.data.qacc_warmstart.copy(); S_['ctrl']=R.sim.data.ctrl.copy(); S_['qacc']=R.sim.data.qacc.copy()
    S_['R']={k_:copy.deepcopy(getattr(R,k_)) for k_ in ('timestep','cur_time','done') if hasattr(R,k_)}
    S_['ob']=[]
    for o_ in _objs():
        d_={}
        for k_,v_ in vars(o_).items():
            if k_ in ('sim',) or not isinstance(v_,_OK): continue
            try: d_[k_]=copy.deepcopy(v_)
            except Exception: pass
        S_['ob'].append(d_)
    S_['np']=np.random.get_state(); S_['th']=torch.get_rng_state(); S_['cu']=torch.cuda.get_rng_state_all() if torch.cuda.is_available() else None
    S_['t']=globals()['t']
    return S_
def _restore(S_):
    for k_,v_ in S_['g'].items(): globals()[k_]=copy.deepcopy(v_)
    R.sim.set_state_from_flattened(S_['sim']); R.sim.data.qacc_warmstart[:]=S_['ws']; R.sim.data.ctrl[:]=S_['ctrl']; R.sim.data.qacc[:]=S_['qacc']
    for k_,v_ in S_['R'].items(): setattr(R,k_,copy.deepcopy(v_))
    for o_,d_ in zip(_objs(),S_['ob']):
        for k_,v_ in d_.items():
            try: setattr(o_,k_,copy.deepcopy(v_))
            except Exception: pass
    R.sim.forward()
    np.random.set_state(S_['np']); torch.set_rng_state(S_['th'])
    if S_['cu'] is not None: torch.cuda.set_rng_state_all(S_['cu'])
    NEED31[0]=True; _lzc.clear()
QUE=[(e_,'a') for e_ in range(A.eps)]; ACTL=[]; TW0=0.0; SETC=[0]
while QUE:
    ep,MODE=QUE.pop(0); P=NP; A.dd_lo=DD_LO0; A.dd_mix=DD_MIX0; ACTL=[]; SETC[0]=0
""")
# 4 restore before the loop
rep("    PROF['t_loop0']=time.time()\n","""    if MODE!='a':
        _restore(SNAP[ep])
        if MODE=='b': P=TP; A.dd_lo=2; A.dd_mix=0.414   # pi0.5 from the next request boundary, E-0034 PI0 delay law (2 or 3 steps, mean 2.414)
        if MODE in ('c','d'): P=NP
        BRN=SNAP[ep]['g']['ninf']
    TW0=time.time()
    PROF['t_loop0']=time.time()
""")
# 5 snapshot at the first settled request boundary after the first lifted release
rep("        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None)\n","""        if MODE=='a' and ep not in SNAP:
            if E33['rheld']:
                _sp=float(np.linalg.norm(R.sim.data.qvel[va:va+3])); SETC[0]=SETC[0]+1 if _sp<A.settle_v else 0
                if SETC[0]>=A.settle_n and pend is None and t>=nxt and not ok: SNAP[ep]=_snap(); BRN=ninf; print('BRANCH SNAP ep',ep,'t',t,flush=True)
        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None)
""",)
# 6 action log after the branch point
rep("        prev=obs; NEED31[0]=(t+1>=nxt-A.hgap-1) or t<4;","        if ep in SNAP: ACTL.append((t,[round(float(x),6) for x in act[:7]]))\n        prev=obs; NEED31[0]=(t+1>=nxt-A.hgap-1) or t<4;")
# 7 row fields
rep("    rows.append(dict(e33=E33R,","    rows.append(dict(mode=MODE,t_branch=(SNAP[ep]['t'] if ep in SNAP else None),n_q_after=(ninf-BRN if ep in SNAP else None),loop_s=round(time.time()-TW0,2),actlog=ACTL,tobj=[round(float(x),4) for x in R.sim.data.body_xpos[bid]],trec=([round(float(x),4) for x in R.sim.data.body_xpos[E33['rbid']]] if E33.get('rbid') is not None else None),e33=E33R,")
# 8 queue branches after arm a
rep("    if A.rtraj: rows[-1]['tr2']=TR2; rows[-1]['armnom']=int(A.armnom)\n","""    if A.rtraj: rows[-1]['tr2']=TR2; rows[-1]['armnom']=int(A.armnom)
    if MODE=='a' and ep in SNAP: QUE[0:0]=[(ep,m_) for m_ in A.arms]
    if MODE==A.arms[-1] and ep in SNAP: SNAP.pop(ep)
""")
rep("print('RATE',np.mean([r['ok'] for r in rows]))","print('RATE',np.mean([r['ok'] for r in rows if r['mode']=='a']),'SKIPPED',sorted(SKIP))")
open('rt_eval_e40.py','w').write(src); print('ok')
