# builds rt_eval_e42.py from E-0041's rt_eval_e41.py (copied unchanged as rt_eval_e41_base.py) by exact-string patches (each must match once).
# E-0042 p2: at the first request after a receptacle reversal that meets the p1(c) eligibility, snapshot (E-0041 machinery), render true / sham / continued-motion
# frames, plan three chunks from the same flow noise, then replay the request from the snapshot as branch A (truthful chunk) and B (truthful arm, gripper from the continued-motion chunk); native 'a' runs the same chunk.
src=open('rt_eval_e41_base.py').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(src.count(old),old[:90]); src=src.replace(old,new)
rep("a.add_argument('--arms',default='bc'); A=a.parse_args()","a.add_argument('--arms',default='bc'); a.add_argument('--p2',type=int,default=0); a.add_argument('--p2_max',type=int,default=2); a.add_argument('--p2_tail',type=int,default=10); a.add_argument('--p2_cap',type=int,default=700); A=a.parse_args()")
FUN='''
P2N=[0]; _P2T=[0.0]
def _p2_new(): return dict(rev=[],roffh=[],pd=0,evald=-1,st_cur=None,st_prev=None,rel=None,t_end=None,hooked=False,reject=None,rv=None,elig=None)
def _p2_start(): _P2T[0]=time.time()
def _p2_belt(s_):  # called right after the receptacle moved at iteration t (E33['roff'] is the offset after this iteration)
    g=globals(); t_=g['t']; d_=int(np.sign(s_))
    P2['roffh'].append((t_,float(E33['roff'])))
    if d_!=0:
        if P2['pd'] and d_!=P2['pd']: P2['rev'].append(dict(t=int(t_),dn=d_,do=P2['pd'],off_before=float(E33['roff'])-s_))
        P2['pd']=d_
def _p2_render(state,delta):  # render all policy cameras at `state` (None = current) with the receptacle shifted by `delta` along the belt axis, then restore the exact sim state
    cur=R.sim.get_state().flatten().copy(); ws=R.sim.data.qacc_warmstart.copy(); ct=R.sim.data.ctrl.copy(); qa_=R.sim.data.qacc.copy()
    if state is not None: R.sim.set_state_from_flattened(state)
    R.sim.data.qpos[E33['rqa']+A.axis]+=delta; R.sim.forward(); NEED31[0]=True
    o_=w._format_raw_obs(R._get_observations(force_update=True))
    R.sim.set_state_from_flattened(cur); R.sim.data.qacc_warmstart[:]=ws; R.sim.data.ctrl[:]=ct; R.sim.data.qacc[:]=qa_; R.sim.forward(); NEED31[0]=True
    return {k:np.asarray(v)[None].copy() for k,v in o_['pixels'].items()}
def _p2_plan(o1,o0,seed):
    torch.manual_seed(seed); a1=pre(preprocess_observation(o1)); a2=pre(preprocess_observation(o0)); return np.array(P.plan(a1,a2),dtype=np.float32,copy=True)
def _p2_snapshot(rv):  # native episode 'a': snapshot, plan the truthful chunk (deterministic seed), restore RNG; NO rendering here (sim untouched)
    g=globals(); t_=g['t']; ep_=g['ep']; obs_=g['obs']; o0=g['OB'][max(t_-A.hgap,0)]
    P2['t_end']=t_+A.p2_tail; P2['rv']=rv
    S_=_snap(); SNAP[ep_]=S_; g['BRN']=g['ninf']; P2N[0]+=1
    seed=A.seed*131+ep_+17
    cT=_p2_plan(obs_,o0,seed); cT2=_p2_plan(obs_,o0,seed)
    S_['p2']=dict(cT=cT,cT2=cT2,seed=seed,t=int(t_),rv=rv,chunk_det=float(np.abs(cT-cT2).max()),grip_T=[round(float(x),4) for x in cT[:,6]],
        state=dict(obj=[round(float(x),4) for x in R.sim.data.body_xpos[bid]],rec=[round(float(x),4) for x in R.sim.data.body_xpos[E33['rbid']]],grip=float(g['grip']),t_lift=g['t_lift']))
    np.random.set_state(S_['np']); torch.set_rng_state(S_['th'])
    if S_['cu'] is not None: torch.cuda.set_rng_state_all(S_['cu'])
    print('P2 SNAP ep',ep_,'t',t_,'t_rev',rv['t'],flush=True)
def _p2_simhash():
    d=R.sim.data; h=lambda x:hashlib.sha1(np.ascontiguousarray(x).tobytes()).hexdigest()[:10]
    return dict(qpos=h(d.qpos),qvel=h(d.qvel),body_xpos=h(d.body_xpos),geom_xpos=h(d.geom_xpos),time=float(d.time))
def _p2_render_plain():  # the native render path: no state change, no forward
    NEED31[0]=True; o_=w._format_raw_obs(R._get_observations(force_update=True)); NEED31[0]=True
    return {k:np.asarray(v)[None].copy() for k,v in o_['pixels'].items()}
def _p2_render_all():  # mode 'R' (restored copy that is discarded): sham / control / continued-motion frames and their chunks
    g=globals(); S_=SNAP[g['ep']]; c=S_['p2']; rv=c['rv']; t_=g['t']; obs_=g['obs']; o0=g['OB'][max(t_-A.hgap,0)]; step=vr/100*dt; roffd=dict(P2['roffh']); seed=c['seed']
    def offc(tau): return rv['off_before']+rv['do']*step*(tau-rv['t'])
    d1=offc(t_)-float(E33['roff']); tau0=t_-A.hgap; d0=(offc(tau0)-roffd[tau0-1]) if (tau0>=rv['t']+1 and (tau0-1) in roffd) else 0.0
    pix1=obs_['pixels']; pix0=o0['pixels']; h0=_p2_simhash()
    sh1=_p2_render_plain(); sh1b=_p2_render_plain(); R.sim.forward(); sh1c=_p2_render_plain()
    c['diag']=dict(plain_vs_plain=float(max(np.abs(sh1[k].astype(np.int16)-sh1b[k].astype(np.int16)).max() for k in sh1)),plain_vs_forwarded=float(max(np.abs(sh1[k].astype(np.int16)-sh1c[k].astype(np.int16)).max() for k in sh1)),
        native_vs_plain_nonzero_frac={k:float((sh1[k]!=pix1[k]).any(-1).mean()) for k in sh1},native_shape={k:list(pix1[k].shape) for k in pix1},native_dtype=str(pix1['image'].dtype),
        native_vs_prev_native_mean={k:float(np.abs(pix1[k].astype(np.int16)-pix0[k].astype(np.int16)).mean()) for k in pix1})
    k1=_p2_render(None,0.0); k0=_p2_render(P2['st_prev'],0.0); c1=_p2_render(None,d1); c0=_p2_render(P2['st_prev'],d0); h1=_p2_simhash()
    mk=lambda o,px:{**o,'pixels':px}
    cS=_p2_plan(mk(obs_,sh1),o0,seed); cK=_p2_plan(mk(obs_,k1),mk(o0,k0),seed); cC=_p2_plan(mk(obs_,c1),mk(o0,c0),seed)
    imd=lambda a,b:{k:float(np.abs(a[k].astype(np.int16)-b[k].astype(np.int16)).max()) for k in a}
    imm=lambda a,b:{k:float(np.abs(a[k].astype(np.int16)-b[k].astype(np.int16)).mean()) for k in a}
    cT=c['cT']
    c.update(cS=cS,cK=cK,cC=cC,d1=d1,d0=d0,sham_exact_img_max=imd(sh1,pix1),sham_exact_img_mean=imm(sh1,pix1),
        ctrl_vs_native=dict(cur_max=imd(k1,pix1),cur_mean=imm(k1,pix1),prev_max=imd(k0,pix0),prev_mean=imm(k0,pix0)),
        cont_vs_ctrl=dict(cur_max=imd(c1,k1),cur_mean=imm(c1,k1),prev_max=imd(c0,k0),prev_mean=imm(c0,k0)),
        simhash_before=h0,simhash_after=h1,
        chunk_sham=float(np.abs(cT-cS).max()),chunk_ctrl=float(np.abs(cT-cK).max()),chunk_cont_vs_ctrl_arm=float(np.abs(cK[:,:6]-cC[:,:6]).max()),chunk_cont_vs_ctrl_grip=float(np.abs(cK[:,6]-cC[:,6]).max()),
        chunk_cont_vs_true_arm=float(np.abs(cT[:,:6]-cC[:,:6]).max()),chunk_cont_vs_true_grip=float(np.abs(cT[:,6]-cC[:,6]).max()),
        grip_S=[round(float(x),4) for x in cS[:,6]],grip_K=[round(float(x),4) for x in cK[:,6]],grip_C=[round(float(x),4) for x in cC[:,6]])
    g['acts']=maxs
def _p2_top():
    if not A.p2: return
    g=globals(); mode=g['MODE']; ep_=g['ep']; t_=g['t']
    if mode=='R': _p2_render_all(); return
    if mode!='a': return
    P2['st_prev']=P2['st_cur']; P2['st_cur']=R.sim.get_state().flatten().copy()
    if ep_ in SNAP: return
    if g['ok'] or E33['rheld'] or t_>=A.p2_cap: P2['reject']='ok' if g['ok'] else 'release' if E33['rheld'] else 'cap'; g['acts']=maxs; return
    if g['pend'] is None and t_>=g['nxt'] and E33.get('rqa') is not None and g['t_lift'] is not None and g['grip']>0 and P2['rev']:
        i=len(P2['rev'])-1; rv=P2['rev'][i]
        if rv['t']+1<=t_ and P2['evald']<i:
            P2['evald']=i; ob=R.sim.data.body_xpos[bid]; rc=R.sim.data.body_xpos[E33['rbid']]
            toward=bool(rv['dn']*(ob[A.axis]-rc[A.axis])>0); offs=bool(np.linalg.norm(ob[:2]-rc[:2])>=0.07); held=bool(ob[2]-g['z0']>0.02)
            P2['elig']=dict(t=int(t_),t_rev=rv['t'],toward=toward,offsup=offs,held=held)
            if toward and offs and held and t_-rv['t']<=8 and P2['st_prev'] is not None: _p2_snapshot(rv)
def _p2_hook(a1,a2):
    g=globals(); ep_=g['ep']; M=g['MODE']
    if A.p2 and ep_ in SNAP and 'p2' in SNAP[ep_] and not P2['hooked']:
        P2['hooked']=True; c=SNAP[ep_]['p2']; pl=c['cT'].copy()
        if M=='B': pl[:,6]=c['cC'][:,6]
        return pl
    return P.plan(a1,a2)
def _p2_post():
    if not A.p2 or P2['t_end'] is None: return
    g=globals(); t_=g['t']
    if E33['rheld'] and P2['rel'] is None:
        ob=R.sim.data.body_xpos[bid]; rc=R.sim.data.body_xpos[E33['rbid']]
        P2['rel']=dict(t=int(t_-1),obj=[round(float(x),4) for x in ob],rec=[round(float(x),4) for x in rc],offsup=bool(np.linalg.norm(ob[:2]-rc[:2])>=0.07))
    if t_>=P2['t_end'] or E33['rheld']: g['acts']=maxs
def _p2row():
    return json.loads(json.dumps(dict(mode=MODE,ep=ep,wall_s=round(time.time()-_P2T[0],2),reject=P2.get('reject'),elig=P2.get('elig'),rel=P2.get('rel'),t_end=P2.get('t_end'),rv=P2.get('rv'),
                chunks=(SNAP[ep].get('p2') if (MODE in ('a','R') and ep in SNAP) else None),roffh_tail=P2['roffh'][-12:]),default=lambda o:o.tolist() if hasattr(o,'tolist') else str(o)))
'''
rep("QUE=[(e_,'a') for e_ in range(A.init0,A.init0+A.eps)]; ACTL=[]; TW0=0.0; SETC=[0]",FUN+"QUE=[(e_,'a') for e_ in range(A.init0,A.init0+A.eps)]; ACTL=[]; TW0=0.0; SETC=[0]")
rep("    ep,MODE=QUE.pop(0); DLOG=[];","    ep,MODE=QUE.pop(0)\n    if A.p2 and MODE=='a' and P2N[0]>=A.p2_max: continue\n    _p2_start(); P2=_p2_new(); DLOG=[];")
rep("""        if MODE=='a' and ep not in SNAP:
            if E33['rheld']:
                _sp=float(np.linalg.norm(R.sim.data.qvel[va:va+3])); SETC[0]=SETC[0]+1 if _sp<A.settle_v else 0
                if SETC[0]>=A.settle_n and pend is None and t>=nxt and not ok: SNAP[ep]=_snap(); BRN=ninf; print('BRANCH SNAP ep',ep,'t',t,flush=True)
""","""        if A.p2: _p2_top()
        elif MODE=='a' and ep not in SNAP:
            if E33['rheld']:
                _sp=float(np.linalg.norm(R.sim.data.qvel[va:va+3])); SETC[0]=SETC[0]+1 if _sp<A.settle_v else 0
                if SETC[0]>=A.settle_n and pend is None and t>=nxt and not ok: SNAP[ep]=_snap(); BRN=ninf; print('BRANCH SNAP ep',ep,'t',t,flush=True)
""")
rep("R.sim.data.qvel[E33['rva']+A.axis]=_s/dt; R.sim.forward()\n","R.sim.data.qvel[E33['rva']+A.axis]=_s/dt; R.sim.forward()\n                _p2_belt(_s)\n")
rep("pl_=P.plan(_a1,_a2); PROF['pre']","pl_=_p2_hook(_a1,_a2); PROF['pre']")
rep("        done=bool(term[0] or trunc[0])\n","        done=bool(term[0] or trunc[0])\n        _p2_post()\n")
rep("    rows.append(dict(chk=","    rows.append(dict(p2=(_p2row() if A.p2 else None),chk=")
open('rt_eval_e42.py','w').write(src); print('ok')
