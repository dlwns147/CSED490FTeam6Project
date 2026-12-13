import re
s=open('rt_eval_p1.py').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(old[:60],s.count(old)); s=s.replace(old,new)
rep("A=a.parse_args()\n_dev_req","a.add_argument('--e45',type=int,default=0); a.add_argument('--e45_off',type=int,default=7919000); A=a.parse_args()\n_dev_req")
rep("G='/NAS/SJ/POSTECH/dl_imp/project/vla_gate'; sys.path.insert(0,G);","G='/NAS/SJ/POSTECH/dl_imp/project/vla_gate'; sys.path.insert(0,G); sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate');")
helpers='''
# ---- E-0045 p1 instrumentation (gripper channel = action dim 6; the deployed decoder maps the normalised chunk per dim with (x+1)/2*(amax-amin)+amin, the env closes on sign(act[6])>0) ----
E45=dict(np=0,ticks=0,diff=[],plans=[],first=None,nat_eq=0,nat_ne=0); ALT=None
def E45_second_draw(s,img,S_,pl,cs,gs,ms_n):
    global E45
    dv=img.device; info={}
    pc=torch.get_rng_state(); pg=torch.cuda.get_rng_state(dv)
    if E45['np']<3:  # same-key replay of the native draw
        torch.set_rng_state(cs); torch.cuda.set_rng_state(gs,dv); pr=s.p.act(img,S_,s.txt,steps=A.nfe).cpu(); info['replay_equal']=bool(torch.equal(pr,pl)); info['replay_maxabs']=float((pr-pl).abs().max())
    key=(A.seed*1000003+ep*10007+ninf*101+A.e45_off)%(2**31-1)
    torch.manual_seed(key); torch.cuda.synchronize(dv); t0=time.time(); alt=s.p.act(img,S_,s.txt,steps=A.nfe).cpu(); torch.cuda.synchronize(dv); ms_a=1e3*(time.time()-t0)
    rec=torch.cat([pl[...,:6],alt[...,6:7]],-1); ident=torch.cat([pl[...,:6],pl[...,6:7]],-1)
    info['ident_equal']=bool(torch.equal(ident,pl)); info['arm_kept']=bool(torch.equal(rec[...,:6],pl[...,:6]))
    dec=lambda x:((x[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
    s.alt=dec(rec); s.natdec=dec(ident); torch.set_rng_state(pc); torch.cuda.set_rng_state(pg,dv)
    gn=dec(pl)[:,6]; ga=s.alt[:,6]
    E45['plans'].append(dict(k=ninf,key=key,ms_n=round(ms_n,2),ms_a=round(ms_a,2),ndiffH=int((np.sign(gn)!=np.sign(ga)).sum()),gn=[round(float(x),3) for x in gn],ga=[round(float(x),3) for x in ga],**info)); E45['np']+=1
def E45_land(plan):
    if not A.e45: return
    if getattr(P,'natdec',None) is not None and np.array_equal(plan,P.natdec): E45['nat_eq']+=1
    else: E45['nat_ne']+=1
def E45_tick(t,i,act,alt):
    if not A.e45 or alt is None: return
    E45['ticks']+=1; gn=float(act[6]); ga=float(alt[i][6])
    if np.sign(gn)!=np.sign(ga):
        E45['diff'].append([int(t),int(i),round(gn,4),round(ga,4)])
        if E45['first'] is None: E45['first']=[int(t),int(i)]
'''
rep("class SmolP:",helpers+"class SmolP:")
rep("            else: pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()\n","""            else:
                if A.e45: _cs=torch.get_rng_state(); _gs=torch.cuda.get_rng_state(img.device); torch.cuda.synchronize(img.device); _t0=time.time()
                pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
                if A.e45: torch.cuda.synchronize(img.device); E45_second_draw(s,img,S_,pl,_cs,_gs,1e3*(time.time()-_t0))
""")
rep("    done=False; FC={}; OB={}; PL=[]; DD.clear()","    done=False; FC={}; OB={}; PL=[]; DD.clear(); E45=dict(np=0,ticks=0,diff=[],plans=[],first=None,nat_eq=0,nat_ne=0); ALT=None; P.natdec=None")
rep("ref=pend[4]))[1]; ninf+=1","ref=pend[4]))[1]; ninf+=1; ALT=getattr(P,'alt',None) if A.e45 else None; E45_land(plan)")
rep("act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1\n        else: act=np.array([0,0,0,0,0,0,grip]","act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1; E45_tick(t,i,act,ALT)\n        else: act=np.array([0,0,0,0,0,0,grip]")
i=s.index("    if A.trace: rows[-1].update(rise=")
j=s.index("\n",i)
s=s[:j+1]+"    if A.e45: rows[-1]['e45']=E45\n"+s[j+1:]
open('rt_eval_p1.py','w').write(s)
