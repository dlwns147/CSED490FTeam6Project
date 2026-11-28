# P-H0 (QUEUE 2026-11-25 19:38 UTC): offline probe for an uncertainty-triggered Pi <-> pi0.5 hybrid.
# Does the head's own flow-sample spread (u) flag the states where pi0.5's action differs most from ours (e)?
# Data: dagger_r3 records (driven by t2_ours_dagger2.pt, which never trained on them), each with pi0.5's label chunk.
# Inputs are assembled exactly as train_t2.dbatch does: two history records (this one and the previous one of the same episode),
# features / Is, normalised state, CLIP-RN50 text of the instruction; actions in the head's normalised units.
#   python hybrid_probe.py cuda:N [ckpt] [glob]
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
from train_sp import SpPolicy; import open_clip
dev=sys.argv[1]; CK=sys.argv[2] if len(sys.argv)>2 else 't2_ours_dagger2.pt'; G=sys.argv[3] if len(sys.argv)>3 else '/SSD/dl_imp_vla/turbo_ft/dagger_r3/*.npz'
S='/SSD/dl_imp_vla'; NS,KE=int(os.environ.get('NS',16)),5; torch.manual_seed(0); rng=np.random.default_rng(0)
C=torch.load(f'{S}/ckpt/{CK}',weights_only=False,map_location='cpu'); H=C.get('H',16)
p=SpPolicy(H=H,w=C.get('w',1024),blocks=C.get('blocks',4)).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss,amin,amax,Is=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd','amin','amax','Is')]
LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
nac=lambda x:torch.clamp(2*(x-amin)/(amax-amin+1e-6)-1,-1,1)
U,E,TI,GR,EP,OK=[],[],[],[],[],[]; gid=0
for f in sorted(glob.glob(G)):
    z=np.load(f); n=len(z['st']); e=z['ep']
    with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1)
    idx=np.arange(n); prev=np.array([i-1 if i>0 and e[i-1]==e[i] else i for i in idx])
    first={x:idx[e==x].min() for x in np.unique(e)}; tix=np.array([i-first[x] for i,x in zip(idx,e)])
    Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss; L=nac(torch.tensor(z['lbl']))
    for b in range(0,n,64):
        ii=idx[b:b+64]; h=np.stack([ii,prev[ii]],1)
        img=(Fz[h]/Is).to(dev); st=St[h].to(dev); tx=txt.repeat(len(ii),1)
        A=torch.stack([p.act(img,st,tx,steps=4) for _ in range(NS)]).cpu()   # NS x n x H x 7, normalised
        u=A[:,:,:KE].std(0).mean((1,2)); mu=A[:,:,:KE].mean(0)
        err=((mu-L[ii,:KE])**2).sum(-1).sqrt().mean(-1)
        U.append(u.numpy()); E.append(err.numpy())
    TI.append(tix); GR.append(z['st'][:,6]); EP.append(e+gid); OK.append(z['ok'][e-e.min()]); gid+=e.max()+1
U,E,TI,GR,EP,OK=map(np.concatenate,(U,E,TI,GR,EP,OK))
np.savez(f'{S}/turbo_ft/hybrid_probe_{CK[:-3]}'+('' if NS==16 else f'_ns{NS}')+'.npz',U=U,E=E,TI=TI,GR=GR,EP=EP,OK=OK)
def auroc(s,y):
    r=np.argsort(np.argsort(s))+1; npos=y.sum(); nn_=len(y)-npos
    return (r[y].sum()-npos*(npos+1)/2)/(npos*nn_)
Y=E>=np.quantile(E,0.75); eps=np.unique(EP); grp={x:np.where(EP==x)[0] for x in eps}
def boot(fn,B=2000):
    out=[]
    for _ in range(B):
        ix=np.concatenate([grp[x] for x in rng.choice(eps,len(eps))]); out.append(fn(ix))
    return np.percentile(out,[2.5,97.5])
sig={'u (flow-sample spread)':U,'time index':TI.astype(float),'gripper state':GR,'-time index':-TI.astype(float)}
print('records',len(U),'episodes',len(eps),'spearman(u,e)',round(float(np.corrcoef(np.argsort(np.argsort(U)),np.argsort(np.argsort(E)))[0,1]),3))
for k,s in sig.items():
    a=auroc(s,Y); lo,hi=boot(lambda ix:auroc(s[ix],Y[ix])); print(f'{k:24s} AUROC {a:.3f} [{lo:.3f}, {hi:.3f}]')
d=boot(lambda ix:auroc(U[ix],Y[ix])-max(auroc(TI[ix].astype(float),Y[ix]),auroc(-TI[ix].astype(float),Y[ix]),auroc(GR[ix],Y[ix]),auroc(-GR[ix],Y[ix])))
print('u minus best comparator (either sign) CI',np.round(d,3))
eu=np.array([U[EP==x].mean() for x in eps]); ef=np.array([not OK[EP==x][0] for x in eps])
print('episode mean u -> failure AUROC',round(auroc(eu,ef),3),'fail rate',round(ef.mean(),3))
for q in (0.1,0.25,0.5):
    th=np.quantile(U,1-q); print(f'budget {q:.2f}: share of top-quartile-e states caught {Y[U>=th].sum()/Y.sum():.3f} (random {q:.2f})')
