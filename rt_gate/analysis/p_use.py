# P-USE (QUEUE 2026-12-01, Codex round 17): does the frozen Object head use the exchanged candidate features for its initial reach?
# Sim float replay (development) on --seldump frames; the decision uses matched HEF frames on the board.
import glob,sys,os,json,numpy as np,torch,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g345'; CK=sys.argv[2] if len(sys.argv)>2 else 't2_obj_dagger3bcall.pt'; dev='cuda:0'
# board decision (argv[3] = p_use_hef.py output): replace both views' features by the real Hailo-8L features of the same frame; only those frames
HEF={}
if len(sys.argv)>3: _h=np.load(sys.argv[3]); HEF={str(f):F for f,F in zip(_h['files'],_h['F_hef'])}
C=torch.load(f'/SSD/dl_imp_vla/ckpt/{CK}',weights_only=False,map_location='cpu')
p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',8)).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss=torch.tensor(C['smean']).float().to(dev),torch.tensor(C['sstd']).float().to(dev)
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer('RN50')
def txt(n):
    s='pick up the '+n.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok([s]).to(dev)).float(),dim=-1)
def act(Fb,st,T,seeds=8):
    img=torch.tensor(np.stack([Fb,Fb])[None],device=dev); S_=((torch.tensor(st,device=dev)-sm)/ss)[None,None].repeat(1,2,1); out=[]
    for k in range(seeds):
        torch.manual_seed(7000+k)
        with torch.no_grad(): out.append(p.act(img,S_,T,steps=4)[0,:8,:2].cpu().numpy())
    a=np.mean(out,0); amin,amax=np.asarray(C['amin'])[:2],np.asarray(C['amax'])[:2]; return ((a+1)/2*(amax-amin)+amin).mean(0)  # env units, mean xy over 8 steps
rows=[]
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); lbl=z['lbl']; A,B=str(z['A']),str(z['B'])
    npx={n:int((lbl==i).sum()) for i,n in enumerate(names)}
    if npx.get(A,0)<20 or npx.get(B,0)<20: rows.append(dict(f=f,excl='visibility')); continue
    M=z['masks']; cA,cB=int(M[names.index(A)].argmax()),int(M[names.index(B)].argmax())
    if cA==cB: rows.append(dict(f=f,excl='same core cell')); continue
    if HEF and f not in HEF: rows.append(dict(f=f,excl='no HEF frame')); continue
    Fb=(HEF[f] if HEF else z['Fboth']).astype(np.float32); st=z['state'].astype(np.float32); pos={n:z['pos'][i][:2] for i,n in enumerate(names)}
    occ=set(np.where(M.sum(0)>0)[0]); g=lambda c:np.array([c//7,c%7]); dAB=np.linalg.norm(g(cA)-g(cB)); fAB=np.linalg.norm(Fb[0,cA]-Fb[0,cB])
    cand=[(i,j) for i in range(49) for j in range(i+1,49) if i not in occ and j not in occ and abs(np.linalg.norm(g(i)-g(j))-dAB)<1e-6]
    if not cand: rows.append(dict(f=f,excl='no matched control')); continue
    ci,cj=min(cand,key=lambda q:abs(np.linalg.norm(Fb[0,q[0]]-Fb[0,q[1]])-fAB))
    def ex(F,a,b): F=F.copy(); F[0,[a,b]]=F[0,[b,a]]; return F
    sc={}
    for nm,src,dst in ((A,A,B),(B,B,A)):
        T=txt(nm); a0=act(Fb,st,T); a0b=act(Fb,st,T); ax=act(ex(Fb,cA,cB),st,T); ac=act(ex(Fb,ci,cj),st,T)
        u=pos[dst]-pos[src]; u=u/np.linalg.norm(u); sc[nm]=dict(noop=float(np.abs(a0-a0b).max()),s=float((ax-a0)@u-(ac-a0)@u),dx=float(np.linalg.norm(ax-a0)),dc=float(np.linalg.norm(ac-a0)))
    t=int(f.split('_t')[1].split('_')[0]); rows.append(dict(f=f,t=t,swap=str(z['swap']),sA=sc[A]['s'],sB=sc[B]['s'],noop=max(sc[A]['noop'],sc[B]['noop']),dx=(sc[A]['dx']+sc[B]['dx'])/2,dc=(sc[A]['dc']+sc[B]['dc'])/2))
ok=[r for r in rows if 'excl' not in r]; print('frames',len(rows),'eligible',len(ok),'exclusions',{e:sum(r.get('excl')==e for r in rows) for e in ('visibility','same core cell','no matched control')},'max no-op diff',max(r['noop'] for r in ok))
rng=np.random.default_rng(20261201)
for sw in '01':
    R=[r for r in ok if r['swap']==sw]; tasks=sorted({r['t'] for r in R}); by={t:[(r['sA']+r['sB'])/2 for r in R if r['t']==t] for t in tasks}
    bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]
    print('layout',sw,'n',len(R),'name A score %.4f name B %.4f mean %.4f CI %s | |exchange shift| %.4f vs |control shift| %.4f'%(np.mean([r['sA'] for r in R]),np.mean([r['sB'] for r in R]),np.mean(sum(by.values(),[])),np.round(np.percentile(bs,[2.5,97.5]),4),np.mean([r['dx'] for r in R]),np.mean([r['dc'] for r in R])))
