# P-STAGE-PROBE (2026-11-30): can the subtask stage (completed grasp-release cycles, 0 / 1 / 2+) be read from the student's own inputs?
import numpy as np,glob,torch,torch.nn as nn,sys
dev='cuda:0'; rng=np.random.default_rng(0); X=[];S=[];Y=[];E=[]
files=sorted(glob.glob('/SSD/dl_imp_vla/turbo_ft/dagger_bcall_L10/*.npz'))
for fi,f in enumerate(files):
    z=np.load(f); e=z['ep']; g=z['act'][:,6]>0; F=z['F'].astype(np.float16); st=z['st']
    for x in np.unique(e):
        m=np.where(e==x)[0]; gg=g[m]; rel=np.r_[0,(~gg[1:]&gg[:-1]).astype(int)]; cyc=np.cumsum(rel)   # completed close->open transitions
        prev=np.r_[m[0],m[:-1]]
        X.append(np.concatenate([F[m].reshape(len(m),-1),F[prev].reshape(len(m),-1)],1)); S.append(np.concatenate([st[m],st[prev]],1)); Y.append(np.minimum(cyc,2)); E.append(np.full(len(m),fi*100+x))
X=np.concatenate(X); S=np.concatenate(S).astype(np.float32); Y=np.concatenate(Y); E=np.concatenate(E)
eps=np.unique(E); te=set(rng.choice(eps,len(eps)//5,replace=False)); mt=np.array([e in te for e in E])
print('frames',len(Y),'episodes',len(eps),'stage counts',np.bincount(Y),flush=True)
Xt=torch.tensor(X,device=dev); St=torch.tensor((S-S.mean(0))/(S.std(0)+1e-6),device=dev); Yt=torch.tensor(Y,device=dev)
net=nn.Sequential(nn.Linear(X.shape[1]+S.shape[1],512),nn.GELU(),nn.Linear(512,256),nn.GELU(),nn.Linear(256,3)).to(dev); op=torch.optim.AdamW(net.parameters(),1e-3,weight_decay=1e-4)
tr=np.where(~mt)[0]; ts=np.where(mt)[0]
for it in range(6000):
    b=torch.tensor(rng.choice(tr,512),device=dev); l=nn.functional.cross_entropy(net(torch.cat([Xt[b].float(),St[b]],1)),Yt[b]); op.zero_grad(); l.backward(); op.step()
with torch.no_grad():
    p=torch.cat([net(torch.cat([Xt[torch.tensor(ts[i:i+4096],device=dev)].float(),St[torch.tensor(ts[i:i+4096],device=dev)]],1)).argmax(1) for i in range(0,len(ts),4096)]).cpu().numpy()
y=Y[ts]; acc=(p==y).mean(); maj=np.bincount(Y[tr]).argmax()
print('held-out acc %.3f | majority baseline %.3f | per-class recall'%(acc,(y==maj).mean()),[round(float((p[y==c]==c).mean()),3) for c in range(3)])
