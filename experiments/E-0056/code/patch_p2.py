# E-0046 p2: rt_eval_p1.py (E-0045 p1 harness, unmodified copy) -> rt_eval_p2.py with the keyed two-stream joint / product / ident arms. Usage: python patch_p2.py
import os
here=os.path.dirname(os.path.abspath(__file__)); s=open(here+'/rt_eval_p1.py').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:70],s.count(old)); s=s.replace(old,new)
rep("a.add_argument('--e45',type=int,default=0);","a.add_argument('--e45',type=int,default=0); a.add_argument('--e46',default=''); a.add_argument('--e46_ns',default='dev46'); a.add_argument('--e46_npz',default='');")
rep("import sys,os,json,argparse,numpy as np,torch,time","import sys,os,json,argparse,numpy as np,torch,time,hashlib")
helpers='''
# ---- E-0046 p2: keyed two-stream draws. key = sha256(namespace|Plus cell id|replan index|stream label); the arm label does not enter the key. ----
E46=dict(plans=[],ticks=[],land=[],feat_ms=[],chk=[]); E46X=dict(exp=None)
def E46_key(lab,k=None): return int.from_bytes(hashlib.sha256(f"{A.e46_ns}|{A.task}|{ninf if k is None else k}|{lab}".encode()).digest()[:8],'big')%(2**63-1)
def E46_one(s,img,S_,lab,k=None):
    torch.manual_seed(E46_key(lab,k)); return s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
def E46_draw(s,img,S_):
    dv=img.device; pc=torch.get_rng_state(); pg=torch.cuda.get_rng_state(dv); ms={}; o={}
    for lab in ('z','w'):
        torch.cuda.synchronize(dv); t0=time.time(); o[lab]=E46_one(s,img,S_,lab); torch.cuda.synchronize(dv); ms[lab]=1e3*(time.time()-t0)
    z,w=o['z'],o['w']; chk={}
    if len(E46['plans'])<3:   # in-run sanity: same-key replay, label swap, componentwise equality to the source chunks
        chk['replay_z']=bool(torch.equal(E46_one(s,img,S_,'z'),z)); chk['replay_w']=bool(torch.equal(E46_one(s,img,S_,'w'),w))
        zs,ws=E46_one(s,img,S_,'w'),E46_one(s,img,S_,'z')   # labels exchanged: the stream called z now carries the w key
        pS=torch.cat([zs[...,:6],ws[...,6:7]],-1); chk['swap_arm_eq_w']=bool(torch.equal(pS[...,:6],w[...,:6])); chk['swap_grip_eq_z']=bool(torch.equal(pS[...,6:7],z[...,6:7]))
    chk['keys_distinct']=E46_key('z')!=E46_key('w')
    arm=A.e46
    if arm=='joint': pl=z.clone()
    elif arm=='ident': pl=torch.cat([z[...,:6],z[...,6:7]],-1)
    elif arm=='product': pl=torch.cat([z[...,:6],w[...,6:7]],-1)
    else: raise SystemExit('bad --e46')
    dec=lambda x:((x[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
    E46X['exp']=dec(pl)
    E46['plans'].append(dict(k=int(ninf),t=int(t),keyz=E46_key('z'),keyw=E46_key('w'),ms_z=round(ms['z'],2),ms_w=round(ms['w'],2),arm_eq_z=bool(torch.equal(pl[...,:6],z[...,:6])),
        grip_src=('w' if arm=='product' else 'z'),ident_eq_z=bool(torch.equal(torch.cat([z[...,:6],z[...,6:7]],-1),z)),ndiffH=int((np.sign(dec(z)[:,6])!=np.sign(dec(w)[:,6])).sum()),**chk))
    E46['zc'].append(dec(z)); E46['wc'].append(dec(w))
    return pl
def E46_land(plan):
    E46['land'].append(bool(E46X['exp'] is not None and np.array_equal(plan,E46X['exp'])))
def E46_step(t,act):
    q=R.sim.data.qpos; v=R.sim.data.qvel; rb=R.robots[0]; gi=rb._ref_gripper_joint_pos_indexes
    E46['ticks'].append(dict(t=int(t),act=[float(x) for x in act[:7]],sh=hashlib.sha1(q.tobytes()+v.tobytes()).hexdigest()[:12],fw=round(float(q[gi[0]]-q[gi[1]]),5),oz=round(float(q[qa+2]),4),
        eef=[round(float(x),4) for x in R.sim.data.site_xpos[rb.eef_site_id]]))
def E46_post(t_):
    E46['ticks'][-1]['ctrl']=[round(float(x),5) for x in R.sim.data.ctrl]
'''
rep("class SmolP:",helpers+"class SmolP:")
rep("""                pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
                if A.e45: torch.cuda.synchronize(img.device); E45_second_draw(s,img,S_,pl,_cs,_gs,1e3*(time.time()-_t0))
""","""                pl=E46_draw(s,img,S_) if A.e46 else s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
                if A.e45: torch.cuda.synchronize(img.device); E45_second_draw(s,img,S_,pl,_cs,_gs,1e3*(time.time()-_t0))
""")
rep("f=f or (s.feat(o1),s.feat(o0))","""
        if A.e46: torch.cuda.synchronize(dev); _tf=time.time()
        f=f or (s.feat(o1),s.feat(o0))
        if A.e46: torch.cuda.synchronize(dev); E46['feat_ms'].append(round(1e3*(time.time()-_tf),2))""")
rep("DD.clear(); E45=dict(","DD.clear(); E46.update(plans=[],ticks=[],land=[],feat_ms=[],zc=[],wc=[]); E45=dict(")
rep("ninf+=1; ALT=getattr(P,'alt',None) if A.e45 else None; E45_land(plan)","ninf+=1; ALT=getattr(P,'alt',None) if A.e45 else None; E45_land(plan)\n                if A.e46: E46_land(plan)")
rep("        prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1\n","        if A.e46: E46_step(t,act)\n        prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1\n        if A.e46: E46_post(t)\n")
rep("    if A.e45: rows[-1]['e45']=E45\n","""    if A.e45: rows[-1]['e45']=E45
    if A.e46:
        import platform,subprocess; _tk=E46['ticks']
        rows[-1]['e46']=dict(arm=A.e46,ns=A.e46_ns,cell=A.task,plans=E46['plans'],land_eq=E46['land'],feat_ms=E46['feat_ms'],nticks=len(_tk),tick_hash=hashlib.sha1(json.dumps(_tk).encode()).hexdigest(),
            ran_on=dict(host=platform.node(),device=torch.cuda.get_device_name(dev),cuda=torch.version.cuda,torch=torch.__version__,py=sys.executable,gpu_index=str(dev),mujoco=mujoco.__version__))
        if A.e46_npz: np.savez_compressed(A.e46_npz,zc=np.stack(E46['zc']),wc=np.stack(E46['wc']),ticks=np.array([json.dumps(x) for x in _tk]))
""")
open(here+'/rt_eval_p2.py','w').write(s); print('ok')
