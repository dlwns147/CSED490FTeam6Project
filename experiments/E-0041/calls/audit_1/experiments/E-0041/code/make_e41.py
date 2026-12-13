# builds rt_eval_e41.py from E-0040's rt_eval_e40.py (copied unchanged as rt_eval_e40_base.py) by exact-string patches (each must match once).
# changes: (1) episode index = init-state index (E-0035 seed streams: --seed 8000+100*task, ep = init); (2) branch-state check at the first request after restore
# (b and c) vs the snapshot; (3) teacher/N delay log per request and plan arrivals; (4) snapshot info (target / receptacle pose, release offset).
src=open('rt_eval_e40_base.py').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(src.count(old),old[:80]); src=src.replace(old,new)
rep("QUE=[(e_,'a') for e_ in range(A.eps)]","QUE=[(e_,'a') for e_ in range(A.init0,A.init0+A.eps)]")
rep("if not os.environ.get('RESET_DRIFT'): w.init_state_id=A.init0+ep","if not os.environ.get('RESET_DRIFT'): w.init_state_id=ep")
rep("'TW0','SNAPN'}","'TW0','SNAPN','DLOG'}")
rep("ep,MODE=QUE.pop(0); P=NP;","ep,MODE=QUE.pop(0); DLOG=[]; P=NP;")
rep("def _snap():\n","""import hashlib
CHKR={}
def _sha(x):
    h_=hashlib.sha1()
    def f_(y):
        if isinstance(y,dict):
            for k_ in sorted(y): f_(y[k_])
        else: h_.update(np.ascontiguousarray(np.asarray(y)).tobytes())
    f_(x); return h_.hexdigest()
def _chk():
    g_=globals()
    return dict(t=int(g_['t']),obs=_sha(g_['obs']),instr=str(desc),qpos=_sha(R.sim.data.qpos),qvel=_sha(R.sim.data.qvel),simt=float(R.sim.data.time),
        pend_none=bool(g_['pend'] is None),plan_none=bool(g_['plan'] is None),plan_idx=(int(g_['t']-g_['t_plan']) if g_['plan'] is not None else None),t_plan=int(g_['t_plan']),nxt=int(g_['nxt']))
def _snap():
""")
rep("    S_['t']=globals()['t']\n    return S_\n","""    S_['t']=globals()['t']
    S_['chk']=_chk()
    S_['info']=dict(tobj=[round(float(x),4) for x in R.sim.data.body_xpos[bid]],trec=[round(float(x),4) for x in R.sim.data.body_xpos[E33['rbid']]],roff=float(E33['roff']),n_arr=len(E33['arr']))
    return S_
""")
rep("                pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)\n","""                if MODE!='a' and (ep,MODE) not in CHKR:
                    _c1=_chk(); _c0=SNAP[ep]['chk']; CHKR[(ep,MODE)]=dict(snap=_c0,now=_c1,match=bool(_c0==_c1),diff=[k_ for k_ in _c0 if _c0[k_]!=_c1[k_]])
                pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)
""")
rep("pend=pend+(pl_,dd); DD.app","pend=pend+(pl_,dd); DLOG.append((int(t),int(dd))); DD.app")
rep("    rows.append(dict(mode=MODE,","    rows.append(dict(chk=CHKR.get((ep,MODE)),dlog=DLOG,arr=[(int(x_),int(y_)) for x_,y_ in E33['arr']],snapinfo=(SNAP[ep]['info'] if ep in SNAP else None),mode=MODE,")
open('rt_eval_e41.py','w').write(src); print('ok')
