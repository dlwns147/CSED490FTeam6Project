# Distils the 8-step flow head into an n-step head. Student and teacher share weights at the start; the student learns the teacher's ODE map from the same noise, so the action distribution is kept rather than averaged.
import numpy as np,pandas as pd,glob,torch,sys,os,time,argparse
os.environ['MODE']='flow'; G='/NAS/SJ/POSTECH/dl_imp/project/vla_gate'; sys.path.insert(0,G)
a=argparse.ArgumentParser(); a.add_argument('--kind',default='sp'); a.add_argument('--n',type=int,default=1); a.add_argument('--iters',type=int,default=30000); a.add_argument('--dev',default='cuda:0'); a.add_argument('--lr',type=float,default=1e-4); A=a.parse_args()
S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; dev=A.dev; torch.manual_seed(0); np.random.seed(0); H,K,TS=16,2,8
df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
st=np.stack(df['observation.state'].values).astype(np.float32); ac=np.stack(df['action'].values).astype(np.float32); ep=df['episode_index'].values; fi=df['frame_index'].values; ti=df['task_index'].values
if A.kind=='sp':
    from train_sp import SpPolicy; C=torch.load(f'{S}/ckpt/sp_RN50_flow_s0.pt',weights_only=False,map_location='cpu'); mk=lambda:SpPolicy()
    I=torch.from_numpy(np.stack([np.load(f'{S}/feat/rn50sp_image.npy'),np.load(f'{S}/feat/rn50sp_image2.npy')],1)).to(dev).half(); get=lambda h:I[h].float()/C['Is']
else:
    from common import Policy; C=torch.load(f'{S}/ckpt/gate_RN50_flow_s0.pt',weights_only=False,map_location='cpu'); mk=lambda:Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode'],views=C.get('views',2))
    I=np.stack([np.load(f'{S}/feat/RN50_image.npy'),np.load(f'{S}/feat/RN50_image2.npy')],1).astype(np.float32); I=torch.tensor((I-C['Imean'])/C['Istd'],device=dev); get=lambda h:I[h]
tasks=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(tasks.index); import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): T=torch.nn.functional.normalize(m.encode_text(tok(names).to(dev)).float(),dim=-1)
del m; st=(st-C['smean'])/C['sstd']; amin,amax=C['amin'],C['amax']; ac=2*(ac-amin)/(amax-amin+1e-6)-1
eps=np.unique(ep); rng=np.random.RandomState(0); isval=np.isin(ep,list(rng.choice(eps,len(eps)//20,replace=False))); end={e:np.where(ep==e)[0].max() for e in eps}; endidx=np.array([end[e] for e in ep]); tr=np.where(~isval)[0]; va=np.where(isval)[0]
st,ac=torch.tensor(st,device=dev),torch.tensor(ac,device=dev); fi_t,ti_t,endt=torch.tensor(fi,device=dev),torch.tensor(ti,device=dev),torch.tensor(endidx,device=dev)
def batch(ix):
    ix=torch.as_tensor(ix,device=dev); h=torch.stack([ix-torch.minimum(fi_t[ix],torch.tensor(k,device=dev)) for k in range(K)],1); fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),endt[ix][:,None]); return get(h),st[h],T[ti_t[ix]],ac[fut]
te=mk().to(dev).eval(); te.load_state_dict(C['sd']); [q.requires_grad_(False) for q in te.parameters()]
p=mk().to(dev); p.load_state_dict(C['sd']); op=torch.optim.AdamW(p.parameters(),A.lr,weight_decay=1e-4); sc=torch.optim.lr_scheduler.CosineAnnealingLR(op,A.iters); t0=time.time()
def traj(im,s,t,z):
    X=[z]; x=z
    with torch.no_grad():
        for i in range(TS):
            x=x+te.vel(im,s,t,x,torch.full((len(z),),i/TS,device=dev))/TS; X.append(x)
    return X
seg=TS//A.n
for it in range(A.iters):
    im,s,t,y=batch(tr[np.random.randint(0,len(tr),512)]); z=torch.randn_like(y); X=traj(im,s,t,z); l=0
    for i in range(A.n):
        x0,x1=X[i*seg],X[(i+1)*seg]; l=l+((p.vel(im,s,t,x0,torch.full((len(z),),i/A.n,device=dev))-(x1-x0)*A.n)**2).mean()
    op.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step()
    if it%5000==0 or it==A.iters-1:
        with torch.no_grad():
            im,s,t,y=batch(va[:4096]); z=torch.randn_like(y); X=traj(im,s,t,z); x=z
            for i in range(A.n): x=x+p.vel(im,s,t,x,torch.full((len(z),),i/A.n,device=dev))/A.n
            naive=z.clone()
            for i in range(A.n): naive=naive+te.vel(im,s,t,naive,torch.full((len(z),),i/A.n,device=dev))/A.n
            print(it,'loss',round(l.item(),5),'L1 vs expert: student',round((x-y).abs().mean().item(),4),'teacher8',round((X[-1]-y).abs().mean().item(),4),f'teacher{A.n}',round((naive-y).abs().mean().item(),4),'student-teacher',round((x-X[-1]).abs().mean().item(),4),round(time.time()-t0),flush=True)
C=dict(C); C['sd']={k:v.cpu() for k,v in p.state_dict().items()}; C['nfe']=A.n; torch.save(C,f'{S}/ckpt/dist_{A.kind}_n{A.n}.pt'); print('SAVED')
