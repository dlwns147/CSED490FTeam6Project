# builds rt_eval_e42b.py from rt_eval_e42.py (p2 harness) by exact-string patches (each must match once).
# E-0042 probe p3 (reused by E-0043): native run with a ring of in-process snapshots at every request, logged request ticks and the request
# (t_plan) that produced each executed command; at the first lifted open command (E33['rheld']) the snapshot of that request is kept (SNAP[ep]),
# the native run stops --p3_tail ticks later. Arms (restored from the k* snapshot, all chunks from the same seeded flow noise):
#   R render / plan pass (discarded), N native chunk, S truthful re-render (both frames), C continued-motion re-render (arm dims S, gripper dim C),
#   V native frames with state frame r-1 := r (arm dims S, gripper dim V).
src=open('rt_eval_e42.py').read()
def rep(old,new):
    global src
    assert src.count(old)==1,(src.count(old),old[:90]); src=src.replace(old,new)
rep("a.add_argument('--p2',type=int,default=0);","a.add_argument('--p2',type=int,default=0); a.add_argument('--p3',type=int,default=0); a.add_argument('--p3_win',type=int,default=12); a.add_argument('--p3_tail',type=int,default=10); a.add_argument('--p3_ring',type=int,default=3);")
FUN='''
def _p3_start(): globals()['P3']=dict(cmds=[],rel=None,t_end=None,t_stop=None,plans={},ring=[],hooked=False,reject=None,nreq=0,kinfo=None)
def _p3_seed(ep_,t_): return A.seed*131+ep_*1000+t_+17
def _p3_top():
    g=globals(); mode=g['MODE']; ep_=g['ep']; t_=g['t']
    if mode=='R': _p3_render_all(); return
    if mode!='a':
        if P3['t_end'] is None: P3['t_end']=t_+A.p3_win
        if t_>=P3['t_end']: g['acts']=maxs
        return
    g['BRN']=g['ninf']; P2['st_prev']=P2['st_cur']; P2['st_cur']=R.sim.get_state().flatten().copy()
    if P3['rel'] is not None:
        if t_>=P3['t_stop']: g['acts']=maxs
        return
    if g['ok'] or t_>=A.wallcap-2: P3['reject']='ok' if g['ok'] else 'cap'; g['acts']=maxs; return
    if g['pend'] is None and t_>=g['nxt'] and E33.get('rqa') is not None and 'rbid' in E33:
        S_=_snap(); S_['p3']=dict(t=int(t_)); P3['ring'].append(S_); P3['ring']=P3['ring'][-A.p3_ring:]; P3['nreq']+=1
def _p3_hook(a1,a2):
    g=globals(); ep_=g['ep']; M=g['MODE']; t_=g['t']
    if not A.p3: return _p2_hook(a1,a2)
    if M not in ('a','R') and ep_ in SNAP and not P3['hooked']:
        P3['hooked']=True; return SNAP[ep_]['p3']['chunks'][M].copy()
    torch.manual_seed(_p3_seed(ep_,t_)); pl=np.array(P.plan(a1,a2),dtype=np.float32,copy=True)
    if M=='a': P3['plans'][int(t_)]=pl
    return pl
def _p3_post():
    if not A.p3: return
    g=globals(); t_=g['t']; mode=g['MODE']; act_=g['act']; tp=int(g['t_plan']); i=(t_-1)-tp; src='p' if (g['plan'] is not None and 0<=i<P.H) else 'h'
    P3['cmds'].append((int(t_-1),round(float(act_[6]),4),tp,src,bool(g['t_lift'] is not None)))
    if E33['rheld'] and P3['rel'] is None:
        ob=R.sim.data.body_xpos[bid]; rc=R.sim.data.body_xpos[E33['rbid']]
        rel=dict(t=int(t_-1),src=src,kstar=tp,idx=int(i),obj=[round(float(x),4) for x in ob],rec=[round(float(x),4) for x in rc],offsup=bool(np.linalg.norm(ob[:2]-rc[:2])>=0.07),grip=round(float(act_[6]),4))
        P3['rel']=rel; P3['t_stop']=int(t_-1)+A.p3_tail
        if mode!='a': g['acts']=maxs; return
        # native: choose the snapshot of the request that produced this command and the latest reversal at or before the release
        ent=[S_ for S_ in P3['ring'] if S_['p3']['t']==tp] if src=='p' else []
        revs=[r_ for r_ in P2['rev'] if r_['t']<=t_-1]; rv=revs[-1] if revs else None
        ki=dict(kstar=tp,src=src,rel_t=rel['t'],snap_found=bool(ent),rev=rv,rel_minus_rev=(rel['t']-rv['t'] if rv else None),frames_post=(bool(tp-A.hgap>=rv['t']+1) if rv else None),
                ring_ticks=[S_['p3']['t'] for S_ in P3['ring']],roff_at_rel=float(E33['roff']))
        ki['eligible']=bool(ent and rv and rel['t']-rv['t']<=10 and rel['t']-rv['t']>=0 and tp-A.hgap>=rv['t']+1 and ent[0]['sim'] is not None and P2['st_prev'] is not None and ent[0]['g']['P2']['st_prev'] is not None)
        P3['kinfo']=ki
        if ki['eligible']:
            S_=ent[0]; S_['p3'].update(rv=rv,rel=rel,native_chunk=P3['plans'].get(tp),roffh=list(P2['roffh']))
            SNAP[ep]=S_
def _p3_render_all():  # mode R: at the restored k* state render the frames of each arm, plan the chunks, store them in the snapshot, end the pass
    g=globals(); S_=SNAP[g['ep']]; c=S_['p3']; rv=c['rv']; t_=g['t']; obs_=g['obs']; o0=g['OB'][max(t_-A.hgap,0)]; step=vr/100*dt; roffd=dict(c['roffh']); seed=_p3_seed(g['ep'],t_)
    def offc(tau): return rv['off_before']+rv['do']*step*(tau-rv['t'])
    d1=offc(t_)-float(E33['roff']); tau0=t_-A.hgap; d0=(offc(tau0)-roffd[tau0-1]) if (tau0>=rv['t']+1 and (tau0-1) in roffd) else 0.0
    h0=_p2_simhash()
    k1=_p2_render(None,0.0); k0=_p2_render(P2['st_prev'],0.0); c1=_p2_render(None,d1); c0=_p2_render(P2['st_prev'],d0); h1=_p2_simhash()
    mk=lambda o,px:{**o,'pixels':px}
    pp=lambda o:pre(preprocess_observation(o))
    def plan2(a1,a2):
        torch.manual_seed(seed); return np.array(P.plan(a1,a2),dtype=np.float32,copy=True)
    a1=pp(obs_); a0=pp(o0)
    cN=plan2(a1,a0); cS=plan2(pp(mk(obs_,k1)),pp(mk(o0,k0))); cCf=plan2(pp(mk(obs_,c1)),pp(mk(o0,c0)))
    a0v=dict(a0); a0v['observation.state']=a1['observation.state'].clone(); cVf=plan2(a1,a0v)
    cC=cS.copy(); cC[:,6]=cCf[:,6]; cV=cS.copy(); cV[:,6]=cVf[:,6]
    imd=lambda a,b:{k:float(np.abs(a[k].astype(np.int16)-b[k].astype(np.int16)).max()) for k in a}
    imm=lambda a,b:{k:float(np.abs(a[k].astype(np.int16)-b[k].astype(np.int16)).mean()) for k in a}
    nc=c.get('native_chunk')
    L=lambda x:[round(float(v),4) for v in x]
    c['chunks']=dict(N=cN,S=cS,C=cC,V=cV)
    c['diag']=dict(d1=d1,d0=d0,seed=seed,native_vs_N=(float(np.abs(nc-cN).max()) if nc is not None else None),N_vs_S_arm=float(np.abs(cN[:,:6]-cS[:,:6]).max()),N_vs_S_grip=float(np.abs(cN[:,6]-cS[:,6]).max()),
        S_vs_C_arm=float(np.abs(cS[:,:6]-cCf[:,:6]).max()),S_vs_C_grip=float(np.abs(cS[:,6]-cCf[:,6]).max()),S_vs_V_grip=float(np.abs(cS[:,6]-cVf[:,6]).max()),
        img_S_vs_native_mean=imm(k1,obs_['pixels']),img_C_vs_S_mean=imm(c1,k1),img_C_vs_S_max=imd(c1,k1),img_C0_vs_S0_mean=imm(c0,k0),simhash_equal=bool(h0==h1),
        grip_N=L(cN[:,6]),grip_S=L(cS[:,6]),grip_C=L(cCf[:,6]),grip_V=L(cVf[:,6]),state_r=L(a1['observation.state'].reshape(-1)[:8]),state_r1=L(a0['observation.state'].reshape(-1)[:8]))
    g['acts']=maxs
def _p3row():
    return json.loads(json.dumps(dict(mode=MODE,ep=ep,wall_s=round(time.time()-_P2T[0],2),reject=P3.get('reject'),rel=P3.get('rel'),kinfo=P3.get('kinfo'),nreq=P3.get('nreq'),cmds=P3.get('cmds'),t_end=P3.get('t_end'),
          diag=(SNAP[ep]['p3'].get('diag') if (MODE=='R' and ep in SNAP) else None),rev_all=(P2['rev'] if MODE=='a' else None)),default=lambda o:o.tolist() if hasattr(o,'tolist') else str(o)))
'''
rep("QUE=[(e_,'a') for e_ in range(A.init0,A.init0+A.eps)]; ACTL=[]; TW0=0.0; SETC=[0]",FUN+"QUE=[(e_,'a') for e_ in range(A.init0,A.init0+A.eps)]; ACTL=[]; TW0=0.0; SETC=[0]")
rep("_p2_start(); P2=_p2_new(); DLOG=[];","_p2_start(); _p3_start(); P2=_p2_new(); DLOG=[];")
rep("        if A.p2: _p2_top()\n","        if A.p3: _p3_top()\n        elif A.p2: _p2_top()\n")
rep("pl_=_p2_hook(_a1,_a2);","pl_=_p3_hook(_a1,_a2);")
rep("        _p2_post()\n","        _p2_post(); _p3_post()\n")
rep("rows.append(dict(p2=(_p2row() if A.p2 else None),","rows.append(dict(p3=(_p3row() if A.p3 else None),p2=(_p2row() if A.p2 else None),")
open('rt_eval_e42b.py','w').write(src); print('ok')
