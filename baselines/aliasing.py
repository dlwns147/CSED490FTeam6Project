# Realizability / aliasing probe (CritiQ, arXiv 2505.09546: DAgger plateaus when teacher labels at aliased student observations conflict).
# Estimate label inconsistency among near-identical STUDENT inputs: for each record, its nearest neighbour (student features of both
# history frames + normalised state, cosine on the concatenation) taken from a DIFFERENT episode; report mean |label diff| (first 8 actions,
# normalised units) as a function of neighbour distance, for (a) human demos and (b) pi0.5 labels on DAgger rounds 1-3.
# If teacher labels at close student inputs disagree more than demo labels do, and more in later rounds, aliasing caps DAgger.
import glob,numpy as np,torch,pandas as pd
S='/SSD/dl_imp_vla'; dev='cuda:0'; rng=np.random.default_rng(0); N=20000
def norm(x): return torch.nn.functional.normalize(x,dim=1)
C=torch.load(f'{S}/ckpt/t2_ours_demo.pt',map_location='cpu',weights_only=False)
nac=lambda x:np.clip(2*(x-C['amin'])/(C['amax']-C['amin']+1e-6)-1,-1,1); nst=lambda x:(x-C['smean'])/C['sstd']
def probe(F,ST,Y,EP,name):
    i=rng.choice(len(Y),min(N,len(Y)),replace=False); F,ST,Y,EP=F[i],ST[i],Y[i],EP[i]
    X=norm(torch.cat([norm(torch.tensor(F.reshape(len(F),-1),dtype=torch.float32,device=dev)),0.5*norm(torch.tensor(nst(ST),dtype=torch.float32,device=dev))],1))
    Yt=torch.tensor(nac(Y[:,:8]).reshape(len(Y),-1),dtype=torch.float32,device=dev); E=torch.tensor(EP,device=dev)
    d=[];l=[]
    for a in range(0,len(X),2048):
        s=X[a:a+2048]@X.T; s[E[a:a+2048,None]==E[None,:]]=-9; v,j=s.max(1); d.append(1-v); l.append((Yt[a:a+2048]-Yt[j]).abs().mean(1))
    d=torch.cat(d).cpu().numpy(); l=torch.cat(l).cpu().numpy(); q=np.quantile(d,[0.1,0.5])
    B=[0,0.02,0.04,0.06,0.09,0.15]; bins=' '.join(f'[{B[k]:.2f},{B[k+1]:.2f}) {l[(d>=B[k])&(d<B[k+1])].mean():.3f}/n{((d>=B[k])&(d<B[k+1])).sum()}' for k in range(len(B)-1))
    print(f'{name:16s} n {len(Y)}  NN dist median {q[1]:.4f}  label |diff| by NN distance: {bins}')
# (a) demos, Spatial (our features, same rows as train_t2)
D=S+'/data/lerobot_libero'; df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
M=np.load(f'{S}/turbo_ft/spatial_meta.npy',allow_pickle=True).item(); rows=np.concatenate([np.where(df.episode_index.values==e)[0] for e in M['episodes']])
ep=df.episode_index.values[rows]; ac=np.stack(df['action'].values[rows]).astype(np.float32); st=np.stack(df['observation.state'].values[rows]).astype(np.float32)
end={e:np.where(ep==e)[0].max() for e in np.unique(ep)}; idx=np.arange(len(ep)); fut=np.minimum(idx[:,None]+np.arange(16),np.array([end[e] for e in ep])[:,None])
F=np.stack([np.load(f'{S}/feat/rn50x4_image.npy',mmap_mode='r')[rows],np.load(f'{S}/feat/rn50x4_image2.npy',mmap_mode='r')[rows]],1)*1.0
probe(F/C['Is'],st,ac[fut],ep,'demos')
for r in (1,2,3):
    Fs,Ss,Ls,Es=[],[],[],[]
    for k,f in enumerate(sorted(glob.glob(f'{S}/turbo_ft/dagger_r{r}/*.npz'))):
        z=np.load(f); Fs.append(z['F']); Ss.append(z['st']); Ls.append(z['lbl']); Es.append(z['ep']+1000*k)
    probe(np.concatenate(Fs).astype(np.float32)/C['Is'],np.concatenate(Ss),np.concatenate(Ls),np.concatenate(Es),f'dagger r{r} (pi0.5)')
