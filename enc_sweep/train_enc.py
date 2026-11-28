# Train the spatial flow head on one encoder variant's features (same recipe as vla_gate/train_sp.py).
#   python train_enc.py rn50l3 cuda:2      -> /SSD/dl_imp_vla/ckpt/enc_rn50l3_flow.pt
import os,sys; os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
import numpy as np,pandas as pd,glob,torch,torch.nn as nn,time,open_clip
from train_sp import SpPolicy,MODE
from enc import V
FEAT=sys.argv[1]; G=V[FEAT][3]; S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; dev=sys.argv[2]; SEED=int(os.environ.get('SEED',0)); UPW=float(os.environ.get('UPW',1)); torch.manual_seed(SEED); np.random.seed(SEED); K,ITERS=2,60000  # env SEED, UPW: sample LIBERO-10 frames (task_index 0-9) UPW x more often, as MINERVA's training does (upweight_factor 3)
H=int(sys.argv[3]) if len(sys.argv)>3 else 16   # action-chunk horizon (steps)
def grid_policy(G):
    p=SpPolicy(H=H); y,x=torch.meshgrid(torch.linspace(-1,1,G),torch.linspace(-1,1,G),indexing='ij'); p.xy=torch.stack([x.flatten(),y.flatten()],-1); return p
if True:
    df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
    st=np.stack(df['observation.state'].values).astype(np.float32); ac=np.stack(df['action'].values).astype(np.float32); ep=df['episode_index'].values; fi=df['frame_index'].values; ti=df['task_index'].values
    I=torch.from_numpy(np.stack([np.load(f'{S}/feat/{FEAT}_image.npy'),np.load(f'{S}/feat/{FEAT}_image2.npy')],1)).to(dev).half()
    tasks=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(tasks.index)
    m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
    with torch.no_grad(): T=nn.functional.normalize(m.encode_text(tok(names).to(dev)).float(),dim=-1)
    del m; Is=I[::97].float().std().item(); smean,sstd=st.mean(0),st.std(0)+1e-6; st=(st-smean)/sstd; amin,amax=ac.min(0),ac.max(0); ac=2*(ac-amin)/(amax-amin+1e-6)-1
    eps=np.unique(ep); rng=np.random.RandomState(0); isval=np.isin(ep,list(rng.choice(eps,len(eps)//20,replace=False))); end={e:np.where(ep==e)[0].max() for e in eps}; endidx=np.array([end[e] for e in ep]); tr=np.where(~isval)[0]; va=np.where(isval)[0]
    st,ac=torch.tensor(st,device=dev),torch.tensor(ac,device=dev); fi_t,ti_t,endt=torch.tensor(fi,device=dev),torch.tensor(ti,device=dev),torch.tensor(endidx,device=dev)
    def batch(ix):
        ix=torch.as_tensor(ix,device=dev); h=torch.stack([ix-torch.minimum(fi_t[ix],torch.tensor(k,device=dev)) for k in range(K)],1); fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),endt[ix][:,None]); return I[h].float()/Is,st[h],T[ti_t[ix]],ac[fut]
    PW=np.where(ti[tr]<10,UPW,1.0); PW=PW/PW.sum()
    p=grid_policy(G).to(dev); op=torch.optim.AdamW(p.parameters(),3e-4,weight_decay=1e-4); sc=torch.optim.lr_scheduler.CosineAnnealingLR(op,ITERS); t0=time.time(); print('params M',sum(x.numel() for x in p.parameters())/1e6,flush=True)
    for it in range(ITERS):
        im,s,t,y=batch(tr[np.random.randint(0,len(tr),512)] if UPW==1 else np.random.choice(tr,512,p=PW))
        if MODE=='l1': l=(p(im,s,t)-y).abs().mean()
        else:
            tt=torch.rand(len(y),device=dev); n=torch.randn_like(y); x=n+(y-n)*tt[:,None,None]; l=((p.vel(im,s,t,x,tt)-(y-n))**2).mean()
        op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step()
        if it%5000==0 or it==ITERS-1:
            with torch.no_grad(): im,s,t,y=batch(va[:4096]); print(it,round(l.item(),4),'val',round((p.act(im,s,t)-y).abs().mean().item(),4),round(time.time()-t0),flush=True)
    torch.save(dict(sd=p.state_dict(),Is=Is,smean=smean,sstd=sstd,amin=amin,amax=amax,feat=FEAT,grid=G,H=H),f'{S}/ckpt/enc_{FEAT}'+(f'_H{H}' if H!=16 else '')+(f'_upw{UPW:g}' if UPW!=1 else '')+(f'_s{SEED}' if SEED else '')+'_flow.pt')
