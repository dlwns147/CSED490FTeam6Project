import numpy as np,pandas as pd,glob,torch,sys,json,time,open_clip,argparse,os
sys.path.insert(0,os.path.dirname(__file__)); from common import Policy
a=argparse.ArgumentParser(); a.add_argument('--clip',default='RN50'); a.add_argument('--mode',default='l1'); a.add_argument('--iters',type=int,default=60000); a.add_argument('--seed',type=int,default=0); a.add_argument('--H',type=int,default=16); a.add_argument('--hist',type=int,default=2); a.add_argument('--tag',default='gate'); a.add_argument('--tiles',type=int,default=0); A=a.parse_args()
S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; dev='cuda'; torch.manual_seed(A.seed); np.random.seed(A.seed)
df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
assert (df['index'].values==np.arange(len(df))).all()
st=np.stack(df['observation.state'].values).astype(np.float32); ac=np.stack(df['action'].values).astype(np.float32); ep=df['episode_index'].values; fi=df['frame_index'].values; ti=df['task_index'].values
I=np.stack([np.load(f'{S}/feat/{A.clip}_image.npy'),np.load(f'{S}/feat/{A.clip}_image2.npy')],1).astype(np.float32); assert len(I)==len(df),(len(I),len(df))
if A.tiles: I=np.concatenate([I,np.load(f'{S}/feat/RN50_tiles.npy')],1)
tasks=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(tasks.index)
m,_,_=open_clip.create_model_and_transforms(A.clip,pretrained='openai',device=dev); tok=open_clip.get_tokenizer(A.clip)
with torch.no_grad(): T=m.encode_text(tok(names).to(dev)).float().cpu(); del m
Imean,Istd=I.mean((0,1)),I.std((0,1))+1e-6; I=(I-Imean)/Istd; Tn=torch.nn.functional.normalize(T,dim=-1)
smean,sstd=st.mean(0),st.std(0)+1e-6; st=(st-smean)/sstd
amin,amax=ac.min(0),ac.max(0); ac=2*(ac-amin)/(amax-amin+1e-6)-1
# hold out 5% of episodes per task for an offline check
eps=np.unique(ep); rng=np.random.RandomState(0); val=set(rng.choice(eps,len(eps)//20,replace=False)); 
isval=np.isin(ep,list(val)); end={}; 
for e in eps: end[e]=np.where(ep==e)[0].max()
endidx=np.array([end[e] for e in ep]); tr=np.where(~isval)[0]; va=np.where(isval)[0]
I,st,ac,Tn=torch.tensor(I,device=dev),torch.tensor(st,device=dev),torch.tensor(ac,device=dev),Tn.to(dev); ep_t=torch.tensor(ep,device=dev); fi_t=torch.tensor(fi,device=dev); ti_t=torch.tensor(ti,device=dev); endt=torch.tensor(endidx,device=dev)
H,K=A.H,A.hist
def batch(ix):
    ix=torch.as_tensor(ix,device=dev); hist=torch.stack([ix-torch.minimum(fi_t[ix],torch.tensor(k,device=dev)) for k in range(K)],1)
    fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),endt[ix][:,None]); return I[hist],st[hist],Tn[ti_t[ix]],ac[fut]
p=Policy(dim=I.shape[-1],hist=K,H=H,mode=A.mode,views=I.shape[1]).to(dev); opt=torch.optim.AdamW(p.parameters(),3e-4,weight_decay=1e-4); sch=torch.optim.lr_scheduler.CosineAnnealingLR(opt,A.iters)
print('params M',sum(x.numel() for x in p.parameters())/1e6,'frames',len(df),flush=True); t0=time.time()
for it in range(A.iters):
    ix=tr[np.random.randint(0,len(tr),512)]; im,s,t,y=batch(ix)
    if A.mode=='l1': loss=(p(im,s,t)-y).abs().mean()
    else:
        tt=torch.rand(len(ix),device=dev); n=torch.randn_like(y); x=n+(y-n)*tt[:,None,None]; loss=((p.vel(im,s,t,x,tt)-(y-n))**2).mean()
    opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(p.parameters(),5); opt.step(); sch.step()
    if it%5000==0 or it==A.iters-1:
        with torch.no_grad():
            im,s,t,y=batch(va[:4096]); pr=p.act(im,s,t); print(it,'loss',round(loss.item(),4),'val L1 a0',round((pr[:,0]-y[:,0]).abs().mean().item(),4),'chunk',round((pr-y).abs().mean().item(),4),round(time.time()-t0),flush=True)
os.makedirs(S+'/ckpt',exist_ok=True)
torch.save(dict(sd=p.state_dict(),tiles=A.tiles,views=I.shape[1],clip=A.clip,mode=A.mode,H=H,hist=K,dim=I.shape[-1],Imean=Imean,Istd=Istd,smean=smean,sstd=sstd,amin=amin,amax=amax,names=names,T=Tn.cpu()),f'{S}/ckpt/{A.tag}_{A.clip}_{A.mode}_s{A.seed}.pt')
