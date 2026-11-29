import numpy as np,pandas as pd,glob,torch,torch.nn as nn,sys,time,open_clip,os
sys.path.insert(0,os.path.dirname(__file__)); from common import Block
MODE=os.environ.get('MODE','l1'); S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; dev='cuda:1'; torch.manual_seed(0); np.random.seed(0); H,K,ITERS=16,2,60000
def gnd_map(tg,sig=0.5,G=7):
    # P-GND (2026-11-29): target distribution over the GxG agentview cells for a target at (row, col) image fractions; Gaussian of sig cells
    tg=torch.as_tensor(tg,dtype=torch.float32); c=(torch.arange(G,dtype=torch.float32,device=tg.device)+0.5)/G
    d2=((tg[...,0,None,None]-c[:,None])**2+(tg[...,1,None,None]-c[None,:])**2)*G*G
    return (-d2/(2*sig*sig)).reshape(*tg.shape[:-1],G*G).softmax(-1)
class SpPolicy(nn.Module):
    """Same head as the global policy, but each camera gets spatial-softmax keypoints plus attention pooling over the 7x7 map."""
    def __init__(s,ch=64,kp=32,state=8,H=16,A=7,w=1024,blocks=4,tsa=0):
        super().__init__(); s.H,s.A=H,A; s.tsa=tsa; s.c=nn.Sequential(nn.Linear(ch,128),nn.GELU(),nn.Linear(128,kp)); s.v=nn.Linear(ch,128)
        y,x=torch.meshgrid(torch.linspace(-1,1,7),torch.linspace(-1,1,7),indexing='ij'); s.register_buffer('xy',torch.stack([x.flatten(),y.flatten()],-1))
        s.txt=nn.Sequential(nn.Linear(1024,256),nn.GELU(),nn.Linear(256,256)); s.state=nn.Sequential(nn.Linear(state*2,128),nn.GELU())
        # tsa=1 (P-TSA, 2026-11-29): text-conditioned spatial attention. The instruction embedding queries the 7x7 feature map of every view and
        # frame; the attended 128-d feature is appended to the input, so the head can look at the region the words refer to (FiLM alone sees no image)
        if tsa: s.tq=nn.Linear(256,64); s.tk=nn.Linear(ch,64); s.tv=nn.Linear(ch,128)
        s.inp=nn.Linear((kp*2+128)*2*2+128+(H*A+64 if MODE=='flow' else 0)+(128*2*2 if tsa else 0),w); s.b=nn.ModuleList(Block(w,256) for _ in range(blocks)); s.out=nn.Sequential(nn.LayerNorm(w),nn.Linear(w,H*A))
    def cam(s,f):
        a=s.c(f).softmax(-2); kp=(a[...,None]*s.xy[:,None]).sum(-3).flatten(-2); return torch.cat([kp,s.v(f.mean(-2))],-1)
    def forward(s,img,st,txt,extra=None):
        B=img.shape[0]; c=s.txt(txt); x=[s.cam(img).reshape(B,-1),s.state(st.reshape(B,-1))]
        if s.tsa:
            q=s.tq(c)[:,None,None,None,:]; att=((q*s.tk(img)).sum(-1)/8.0).softmax(-1); s.last_att=att
            # P-GND oracle arm: the harness may replace the agentview attention by the true target map (privileged, simulation only)
            if getattr(s,'att_override',None) is not None: att=att.clone(); att[:,:,0,:]=s.att_override.to(att)
            x.append((att[...,None]*s.tv(img)).sum(-2).reshape(B,-1))
        if extra is not None: x+=extra
        h=s.inp(torch.cat(x,-1))
        for b in s.b: h=b(h,c)
        return s.out(h).reshape(B,s.H,s.A)
    def vel(s,img,st,txt,a,t):
        k=torch.arange(32,device=t.device).float(); e=torch.cat([torch.sin(t[:,None]*2**(k/4)*3),torch.cos(t[:,None]*2**(k/4)*3)],-1)
        return s(img,st,txt,[a.reshape(a.shape[0],-1),e])
    @torch.no_grad()
    def act(s,img,st,txt,steps=8):
        if MODE=='l1': return s(img,st,txt)
        a=torch.randn(img.shape[0],s.H,s.A,device=img.device); dt=1/steps
        for i in range(steps):
            t=torch.full((img.shape[0],),i*dt,device=img.device); a=a+dt*s.vel(img,st,txt,a,t)
        return a
if __name__=='__main__':
    df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
    st=np.stack(df['observation.state'].values).astype(np.float32); ac=np.stack(df['action'].values).astype(np.float32); ep=df['episode_index'].values; fi=df['frame_index'].values; ti=df['task_index'].values
    I=torch.from_numpy(np.stack([np.load(f'{S}/feat/rn50sp_image.npy'),np.load(f'{S}/feat/rn50sp_image2.npy')],1)).to(dev).half()
    tasks=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(tasks.index)
    m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
    with torch.no_grad(): T=nn.functional.normalize(m.encode_text(tok(names).to(dev)).float(),dim=-1)
    del m; Is=I[::97].float().std().item(); smean,sstd=st.mean(0),st.std(0)+1e-6; st=(st-smean)/sstd; amin,amax=ac.min(0),ac.max(0); ac=2*(ac-amin)/(amax-amin+1e-6)-1
    eps=np.unique(ep); rng=np.random.RandomState(0); isval=np.isin(ep,list(rng.choice(eps,len(eps)//20,replace=False))); end={e:np.where(ep==e)[0].max() for e in eps}; endidx=np.array([end[e] for e in ep]); tr=np.where(~isval)[0]; va=np.where(isval)[0]
    st,ac=torch.tensor(st,device=dev),torch.tensor(ac,device=dev); fi_t,ti_t,endt=torch.tensor(fi,device=dev),torch.tensor(ti,device=dev),torch.tensor(endidx,device=dev)
    def batch(ix):
        ix=torch.as_tensor(ix,device=dev); h=torch.stack([ix-torch.minimum(fi_t[ix],torch.tensor(k,device=dev)) for k in range(K)],1); fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),endt[ix][:,None]); return I[h].float()/Is,st[h],T[ti_t[ix]],ac[fut]
    p=SpPolicy().to(dev); op=torch.optim.AdamW(p.parameters(),3e-4,weight_decay=1e-4); sc=torch.optim.lr_scheduler.CosineAnnealingLR(op,ITERS); t0=time.time(); print('params M',sum(x.numel() for x in p.parameters())/1e6,flush=True)
    for it in range(ITERS):
        im,s,t,y=batch(tr[np.random.randint(0,len(tr),512)])
        if MODE=='l1': l=(p(im,s,t)-y).abs().mean()
        else:
            tt=torch.rand(len(y),device=dev); n=torch.randn_like(y); x=n+(y-n)*tt[:,None,None]; l=((p.vel(im,s,t,x,tt)-(y-n))**2).mean()
        op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step()
        if it%5000==0 or it==ITERS-1:
            with torch.no_grad(): im,s,t,y=batch(va[:4096]); print(it,round(l.item(),4),'val',round((p.act(im,s,t)-y).abs().mean().item(),4),round(time.time()-t0),flush=True)
    torch.save(dict(sd=p.state_dict(),Is=Is,smean=smean,sstd=sstd,amin=amin,amax=amax),f'{S}/ckpt/sp_RN50_{MODE}_s0.pt')
