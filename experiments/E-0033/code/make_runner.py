# Builds code/rt_eval_e33.py from rt_gate/rt_eval_exp31.py (E-0031 fast-chain runner) by inserting the F2/F3/F4 flags and per-episode signals.
# Usage (from project root): python experiments/E-0033/code/make_runner.py
import re
src=open('rt_gate/rt_eval_exp31.py').read()
def rep(old,new,count=1):
    global src
    assert src.count(old)>=1,old[:80]
    if count==1: assert src.count(old)==1,(src.count(old),old[:80])
    src=src.replace(old,new)
# 1. flags
rep("a.add_argument('--dd_mix',type=float,default=0.0);",
    "a.add_argument('--dd_mix',type=float,default=0.0); a.add_argument('--f2',default=''); a.add_argument('--recbelt',type=int,default=0); a.add_argument('--f4',default='');")
# 2. per-episode state: after DMR line
rep("    DMR=np.random.default_rng(A.seed*1000+ep+19)\n",
"""    DMR=np.random.default_rng(A.seed*1000+ep+19)
    # ---- E-0033 state ----
    E33=dict(arr=[],tpos=[],rpos=[],fired=None,t_ev=None,close_t=None,sw_t=None,sw_obj=None,ok_new=False,zmax=0.0,drmin=9.0)
    ER=np.random.RandomState(A.seed*1000+ep+3303); E33['ev_off']=int(ER.randint(5,41)); E33['f2_cm']=0.0; E33['f2_u']=None
    if A.f2: _lo,_hi=[float(x) for x in A.f2.split(',')]; E33['f2_cm']=float(ER.uniform(_lo,_hi))/100; _th=float(ER.uniform(0,2*np.pi)); E33['f2_u']=np.array([np.cos(_th),np.sin(_th)])
    E33['rsign']=int(ER.choice([-1,1])); E33['roff']=0.0; E33['rheld']=False; E33['t_arr0']=None
    if A.recbelt: vr=v; v=0.0
    else: vr=0.0
    if A.f4:
        _cand=[k_ for k_ in R.obj_body_id if k_!=name and not k_.startswith('basket') and not k_.startswith('main_table') and k_ not in R.obj_of_interest[1:]]
        E33['sw_obj']=_cand[int(ER.randint(len(_cand)))] if _cand else None
""")
# 3. arrival log
rep("            if pend is not None and t==pend[0]+(pend[6] if A.dauto else A.d):\n",
    "            if pend is not None and t==pend[0]+(pend[6] if A.dauto else A.d):\n                E33['arr'].append((pend[0],t)); E33['t_arr0']=t if E33['t_arr0'] is None else E33['t_arr0']\n")
# 4. loop-top: F4 text switch
rep("        if XSWAP and t==XSWAP: P.txt=XSW_TXT\n",
"""        if XSWAP and t==XSWAP: P.txt=XSW_TXT
        if A.f4 and E33['sw_t'] is None and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off'] and t_lift is None and E33['sw_obj']:
            import open_clip as _oc4
            _d4='pick up the '+E33['sw_obj'].rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
            with torch.no_grad(): P.txt=torch.nn.functional.normalize(P.m.encode_text(_oc4.get_tokenizer('RN50')([_d4]).to(dev)).float(),dim=-1)
            E33['sw_t']=t; E33['sw_desc']=_d4; print('F4 switch at',t,'->',_d4,flush=True)
""")
# 5. before vcur=0.0 (belt block): receptacle belt + F2 displacement + logging
rep("        vcur=0.0\n        if v>0 and not held:",
"""        # ---- E-0033: F3 receptacle belt, F2 displacement, signals ----
        _rn=R.obj_of_interest[1] if len(R.obj_of_interest)>1 else None
        if _rn is not None and 'rqa' not in E33:
            try: _rj=R.get_object(_rn).joints[-1]; E33['rqa']=R.sim.model.get_joint_qpos_addr(_rj)[0]; E33['rva']=R.sim.model.get_joint_qvel_addr(_rj)[0]; E33['rbid']=R.obj_body_id[_rn]
            except Exception as _e: E33['rqa']=None
        if vr>0 and E33.get('rqa') is not None and not E33['rheld']:
            if t_lift is not None and act[6]<0: E33['rheld']=True  # released the target after lifting: the receptacle stops (release belt)
            else:
                if A.belt=='rand' and ER.rand()<dt/A.tau: E33['rsign']=-E33['rsign']
                _s=vr/100*dt*E33['rsign']
                if not (lo<=E33['roff']+_s<=hi): E33['rsign']=-E33['rsign']; _s=-_s
                if not (lo<=E33['roff']+_s<=hi): _s=0.0
                E33['roff']+=_s; R.sim.data.qpos[E33['rqa']+A.axis]+=_s; R.sim.data.qvel[E33['rva']+A.axis]=_s/dt; R.sim.forward()
        if A.f2 and E33['fired'] is None and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off']:
            if t_lift is not None or act[6]>0: E33['fired']=False
            else:
                _p0=R.sim.data.body_xpos[bid][:2].copy(); _oth=[R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_!=name]
                _u=E33['f2_u']
                for _k in range(8):  # seeded direction; rotate by 45 deg steps until the new spot is >= 8 cm from every other object
                    _c=np.array([np.cos(np.arctan2(_u[1],_u[0])+_k*np.pi/4),np.sin(np.arctan2(_u[1],_u[0])+_k*np.pi/4)])
                    if all(np.linalg.norm(_p0+E33['f2_cm']*_c-q_)>=0.08 for q_ in _oth): _u=_c; break
                R.sim.data.qpos[qa:qa+2]+=E33['f2_cm']*_u; R.sim.data.qvel[va:va+6]=0; R.sim.forward(); E33['fired']=True; E33['t_ev']=t; E33['f2_u_used']=[float(_u[0]),float(_u[1])]
        E33['tpos'].append(R.sim.data.body_xpos[bid][:3].copy()); E33['zmax']=max(E33['zmax'],float(R.sim.data.body_xpos[bid][2]))
        if E33.get('rbid') is not None:
            E33['rpos'].append(R.sim.data.body_xpos[E33['rbid']][:3].copy()); E33['drmin']=min(E33['drmin'],float(np.linalg.norm(R.sim.data.body_xpos[bid][:2]-R.sim.data.body_xpos[E33['rbid']][:2])))
        if E33['close_t'] is None and act[6]>0: E33['close_t']=t
        if A.f4 and E33['sw_t'] is not None and E33['sw_obj'] and not E33['ok_new']:
            _bk=[k_ for k_ in R.obj_body_id if k_.startswith('basket')]
            if _bk:
                _o=R.sim.data.body_xpos[R.obj_body_id[E33['sw_obj']]]; _b=R.sim.data.body_xpos[R.obj_body_id[_bk[0]]]
                E33['sw_z0']=E33.get('sw_z0',float(_o[2])); E33['sw_zmax']=max(E33.get('sw_zmax',-9.0),float(_o[2]))
                if np.linalg.norm(_o[:2]-_b[:2])<0.07 and _o[2]<_b[2]+0.20 and E33['sw_zmax']-E33['sw_z0']>0.03: E33['ok_new']=True  # in the basket's contain region AND lifted >= 3 cm since the switch (an object that starts beside the basket does not count)
        if A.f4 and not E33.get('geom_orig'):  # calibration of the basket predicate on the ORIGINAL target (must agree with the env's own success)
            _bk=[k_ for k_ in R.obj_body_id if k_.startswith('basket')]
            if _bk:
                _o=R.sim.data.body_xpos[bid]; _b=R.sim.data.body_xpos[R.obj_body_id[_bk[0]]]
                if np.linalg.norm(_o[:2]-_b[:2])<0.07 and _o[2]<_b[2]+0.20: E33['geom_orig']=True
        vcur=0.0
        if v>0 and not held:""")
# 6. row record
rep("    rows.append(dict(takeover=TK,",
"""    _tp=np.array(E33['tpos']); _rp=np.array(E33['rpos']) if E33['rpos'] else None; _dd=[]
    def _disp(a_,b_,arr_):  # displacement of the tracked object between the observation step and the step its plan arrived
        return [float(np.linalg.norm(arr_[min(b,len(arr_)-1)][:2]-arr_[min(a,len(arr_)-1)][:2])) for a,b in zip(a_,b_)]
    _ao=[a for a,b in E33['arr']]; _ab=[b for a,b in E33['arr']]
    _dt=_disp(_ao,_ab,_tp) if len(_tp) else []; _dr=_disp(_ao,_ab,_rp) if _rp is not None and len(_rp) else []
    _dc=None
    if E33['close_t'] is not None and E33['arr']:
        _pa=[(a,b) for a,b in E33['arr'] if b<=E33['close_t']]
        if _pa: _a,_b=_pa[-1]; _dc=dict(tgt=_disp([_a],[_b],_tp)[0],rec=(_disp([_a],[_b],_rp)[0] if _rp is not None and len(_rp) else None))
    E33R=dict(fired=E33['fired'],t_ev=E33['t_ev'],f2_cm=E33['f2_cm'],t_arr0=E33['t_arr0'],close_t=E33['close_t'],sw_t=E33['sw_t'],sw_obj=E33['sw_obj'],ok_new=bool(E33['ok_new']),geom_orig=bool(E33.get('geom_orig',False)),zrise=float(E33['zmax']-z0),drmin=E33['drmin'],
              disp_tgt_mean=float(np.mean(_dt)) if _dt else None,disp_rec_mean=float(np.mean(_dr)) if _dr else None,disp_close=_dc,n_dec=len(E33['arr']),roff=E33['roff'],
              tfin=[round(float(x),4) for x in _tp[-1]] if len(_tp) else None,rfin=[round(float(x),4) for x in _rp[-1]] if _rp is not None and len(_rp) else None)
    rows.append(dict(e33=E33R,takeover=TK,""")
open('experiments/E-0033/code/rt_eval_e33.py','w').write(src); print('ok',len(src))
