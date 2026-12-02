# P-REACH (QUEUE 2026-12-01 23:25, Codex round 21 rule): action-level identity probe with zero rollouts. On the g345 reset dumps (both views +
# state + object positions), query each head's first 8 planned actions under instruction A and under instruction B (4 fixed flow-noise draws)
# and score the net commanded xy displacement (clipped to [-1, 1], 1 unit = 5 cm): hit = |d| >= 2 mm, cos(d, u_named) > 0 and
# cos(d, u_named) - cos(d, u_other) > 0. Positive control: ExpertP's first 8 executed actions from the same resets (g353 --rec).
# argv: dump dir, heads (comma list), expert rec dir
import glob,sys,os,json,numpy as np,torch,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
G=sys.argv[1]; CKS=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else []; XD=sys.argv[3] if len(sys.argv)>3 else ''; K=8; dev='cuda:0'; SEEDS=[7000,7001,7002,7003]
# E-0013: REACH_HEF=<npz from rt_gate/pi_hef_panel.py> replaces both views' features by the real Hailo-8L features of the same frame
HEF={}
if os.environ.get('REACH_HEF'): _h=np.load(os.environ['REACH_HEF']); HEF={str(f):F for f,F in zip(_h['files'],_h['F_hef'])}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer('RN50')
def txt(n):
    s='pick up the '+n.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok([s]).to(dev)).float(),dim=-1)
cos=lambda u,v:float(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-12))
FR=[]; EXC={}
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); A,B=str(z['A']),str(z['B']); st=z['state'].astype(np.float32); ee=st[:2]; pos={n:z['pos'][i][:2] for i,n in enumerate(names)}
    t=int(f.split('_t')[1].split('_')[0]); sw=str(z['swap']); ep=int(f.split('_ep')[1].split('.')[0])
    uA,uB=pos[A]-ee,pos[B]-ee; ang=np.degrees(np.arccos(np.clip(cos(uA,uB),-1,1))) if min(np.linalg.norm(uA),np.linalg.norm(uB))>1e-6 else 0.0
    if ang<15: EXC[(t,sw)]=EXC.get((t,sw),0)+1; continue
    FR.append(dict(f=f,t=t,swap=sw,ep=ep,A=A,B=B,ee=ee,st3=st[:3],u={A:uA,B:uB},Fb=(HEF[f] if HEF else z['Fboth']).astype(np.float32),st=st))
    if HEF and f not in HEF: FR.pop(); EXC[('nohef',sw)]=EXC.get(('nohef',sw),0)+1
print('frames eligible',len(FR),'| geometry exclusions (< 15 deg) by (task, layout):',EXC,flush=True)
def score(d,n,o,u):  # d: (draws, 2) net displacement in metres
    return [float(np.linalg.norm(x)>=0.002 and cos(x,u[n])>0 and cos(x,u[n])-cos(x,u[o])>0) for x in d]
def disp(a): return np.clip(a,-1,1).sum(0)*0.05
OUT={}; TX={}
for CK in CKS:
    C=torch.load(f'/SSD/dl_imp_vla/ckpt/{CK}',weights_only=False,map_location='cpu')
    p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',8)).eval(); p.load_state_dict(C['sd']); p.to(dev)
    sm,ss=torch.tensor(C['smean']).float().to(dev),torch.tensor(C['sstd']).float().to(dev); amin,amax=np.asarray(C['amin'])[:2],np.asarray(C['amax'])[:2]
    def plan(d,n):
        if n not in TX: TX[n]=txt(n)
        img=torch.tensor(np.stack([d['Fb'],d['Fb']])[None],device=dev); S_=((torch.tensor(d['st'],device=dev)-sm)/ss)[None,None].repeat(1,2,1); out=[]
        for sd in SEEDS:
            torch.manual_seed(sd)
            with torch.no_grad(): a=p.act(img,S_,TX[n],steps=4)[0,:K,:2].cpu().numpy()
            out.append(disp((a+1)/2*(amax-amin)+amin))
        return np.array(out)
    d0=FR[0]; noop=float(np.abs(plan(d0,d0['A'])-plan(d0,d0['A'])).max()); rows=[]
    for d in FR:
        dA,dB=plan(d,d['A']),plan(d,d['B']); hA,hB=score(dA,d['A'],d['B'],d['u']),score(dB,d['B'],d['A'],d['u'])
        rows.append(dict(t=d['t'],swap=d['swap'],ep=d['ep'],hA=float(np.mean(hA)),hB=float(np.mean(hB)),C=float(np.mean([x*y for x,y in zip(hA,hB)])),mm=float(1000*np.mean([np.linalg.norm(x) for x in np.concatenate([dA,dB])])),same=float(np.mean([cos(x,y) for x,y in zip(dA,dB)]))))
    OUT[CK]=rows; print(CK,'no-op replay max diff',noop,flush=True)
if XD:  # ExpertP: one deterministic plan per (task, layout, name, reset); the first 8 executed actions of its recorded episode
    rows=[]; idx={}; bad=0
    for f in glob.glob(f'{XD}/x*_t*.npz'):
        c=os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0]); z=np.load(f); e=z['ep']
        for k,x in enumerate(np.unique(e)):
            j=np.where(e==x)[0][:K]; idx[(t,c[0],c[1],k)]=(z['act'][j,:2],z['st'][j[0],:3])
    for d in FR:
        r={}
        for n,o,nm in ((d['A'],d['B'],'A'),(d['B'],d['A'],'B')):
            key=(d['t'],d['swap'],nm,d['ep'])
            if key not in idx: r=None; break
            a,s0=idx[key]; bad+=int(np.abs(s0-d['st3']).max()>1e-3); r[nm]=score(disp(a)[None],n,o,d['u'])[0]; r[nm+'mm']=1000*np.linalg.norm(disp(a))
        if r: rows.append(dict(t=d['t'],swap=d['swap'],ep=d['ep'],hA=r['A'],hB=r['B'],C=r['A']*r['B'],mm=(r['Amm']+r['Bmm'])/2,same=np.nan))
    OUT['expert']=rows; print('expert frames matched',len(rows),'start-state mismatches (> 1 mm)',bad,flush=True)
rng=np.random.default_rng(20261201); tasks=sorted({d['t'] for d in FR}); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def agg(rows,key,sw,cell=None):  # resets within task, then tasks
    by={}
    for t in tasks:
        v=[(r['hA'] if cell=='A' else r['hB'] if cell=='B' else r[key]) if key=='H1' else r[key] for r in rows if r['t']==t and r['swap']==sw]
        if v: by[t]=np.mean(v)
    return by
def ci(by,ref=None):
    ks=[t for t in tasks if t in by and (ref is None or t in ref)]
    pt=np.mean([by[t]-(ref[t] if ref else 0) for t in ks])
    bs=[np.mean([by[ks[i]]-(ref[ks[i]] if ref else 0) for i in rng.choice(len(ks),len(ks))]) for _ in range(20000)]
    return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist(),len(ks)
for r_ in OUT.values():
    for r in r_: r['H']=(r['hA']+r['hB'])/2
R={}
for k,rows in OUT.items():
    for sw in '01':
        H,Cp=ci(agg(rows,'H',sw)),ci(agg(rows,'C',sw)); R[(k,sw)]=(H,Cp)
        cross='hB' if sw=='0' else 'hA'  # crossed cells: 0B (instruction B, nominal layout) and 1A (instruction A, swapped layout)
        print('%-28s layout %s  H %s  C_plan %s  crossed-cell H %.3f  |d| %.1f mm  cos(plan_A, plan_B) %.3f'%(k,sw,H,Cp,np.mean([r[cross] for r in rows if r['swap']==sw]),np.mean([r['mm'] for r in rows if r['swap']==sw]),np.nanmean([r['same'] for r in rows if r['swap']==sw])))
if 'expert' in OUT:
    q=all(R[('expert',sw)][0][0]>=0.75 and R[('expert',sw)][1][0]>=0.60 and R[('expert',sw)][1][2]>=8 for sw in '01'); print('expert horizon qualifies',q)
if len(CKS)==3:
    b,r1,r0=CKS; res={}
    for sw in '01':
        c0=agg(OUT[r0],'C',sw); d1=ci(c0,agg(OUT[r1],'C',sw)); db=ci(c0,agg(OUT[b],'C',sw)); res[sw]=(d1,db); print('layout',sw,'C_plan rho0 - rho1',d1,'| rho0 - BCall',db)
    cr=[np.mean([r['hB'] for r in OUT[r0] if r['swap']=='0'])-np.mean([r['hB'] for r in OUT[r1] if r['swap']=='0']),np.mean([r['hA'] for r in OUT[r0] if r['swap']=='1'])-np.mean([r['hA'] for r in OUT[r1] if r['swap']=='1'])]
    adv=all(R[(r0,sw)][0][0]>=0.75 and R[(r0,sw)][1][0]>=0.60 and R[(r0,sw)][0][1][0]>0.5 and res[sw][0][0]>=0.15 and res[sw][0][1][0]>0 and res[sw][1][0]>=0.15 and res[sw][1][1][0]>0 for sw in '01') and min(cr)>0
    print('crossed-cell H rho0 - rho1 (0B, 1A)',np.round(cr,3),'| ACQUIRED EARLY-PLAN BENEFIT',adv,'| material benefit excluded (if controls qualify and neither passes)',all(res[sw][0][1][1]<0.10 for sw in '01'))
json.dump({k:v for k,v in OUT.items()},open(f"{G}/p_reach.json","w"),default=float)
