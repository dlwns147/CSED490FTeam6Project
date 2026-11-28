# Whole spatial policy on the Pi with the real chip: two frames through the compiled encoder, channel map, keypoints, flow head. The previous step's frames are encoded ahead of time, so they are not on this path.
import sys,os,time,json,numpy as np,torch,torch.nn as nn
sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt')); from common import Block; from npu_client import NPU
T=int(sys.argv[1]); torch.set_num_threads(T); H,A=16,7
class SpPolicy(nn.Module):
    def __init__(s,ch=64,kp=32,state=8,w=1024,blocks=4):
        super().__init__(); s.H,s.A=H,A; s.c=nn.Sequential(nn.Linear(ch,128),nn.GELU(),nn.Linear(128,kp)); s.v=nn.Linear(ch,128)
        y,x=torch.meshgrid(torch.linspace(-1,1,7),torch.linspace(-1,1,7),indexing='ij'); s.register_buffer('xy',torch.stack([x.flatten(),y.flatten()],-1))
        s.txt=nn.Sequential(nn.Linear(1024,256),nn.GELU(),nn.Linear(256,256)); s.state=nn.Sequential(nn.Linear(state*2,128),nn.GELU())
        s.inp=nn.Linear((kp*2+128)*2*2+128+H*A+64,w); s.b=nn.ModuleList(Block(w,256) for _ in range(blocks)); s.out=nn.Sequential(nn.LayerNorm(w),nn.Linear(w,H*A))
    def cam(s,f):
        a=s.c(f).softmax(-2); kp=(a[...,None]*s.xy[:,None]).sum(-3).flatten(-2); return torch.cat([kp,s.v(f.mean(-2))],-1)
    def pre(s,img,st): return torch.cat([s.cam(img).reshape(1,-1),s.state(st.reshape(1,-1))],-1)
    def vel(s,img,st,txt,a,t):
        k=torch.arange(32).float(); e=torch.cat([torch.sin(t[:,None]*2**(k/4)*3),torch.cos(t[:,None]*2**(k/4)*3)],-1); c=s.txt(txt)
        h=s.inp(torch.cat([s.pre(img,st),a.reshape(1,-1),e],-1))
        for b in s.b: h=b(h,c)
        return s.out(h).reshape(1,H,A)
Z=torch.load(os.path.expanduser('~/llm_cost/vla_rt/x4si_pi.pt'),map_location='cpu'); p=SpPolicy().eval(); p.load_state_dict(Z['sd']); Mp=np.load(os.path.expanduser('~/llm_cost/vla_rt/sp_npu_map.npz')); W,mx,my=Mp['W'],Mp['mx'],Mp['my']; Is=float(Z['Is'])
g=torch.Generator().manual_seed(0); img=torch.randn(1,2,2,49,64,generator=g); st=torch.randn(1,2,8,generator=g); txt=torch.nn.functional.normalize(torch.randn(1,1024,generator=g),dim=-1); z=torch.randn(1,H,A,generator=g)
N=lambda m:(m.weight.detach().numpy().T.copy(),m.bias.detach().numpy().copy())
Wi,bi=N(p.inp); B=[(N(b.a),N(b.b),N(b.f),b.n.weight.detach().numpy().copy(),b.n.bias.detach().numpy().copy()) for b in p.b]; Wo,bo=N(p.out[1]); lo=(p.out[0].weight.detach().numpy().copy(),p.out[0].bias.detach().numpy().copy())
k=np.arange(32,dtype=np.float32); fr=(2**(k/4)*3).astype(np.float32); nfix=(64+128)*4+128
with torch.inference_mode(): C0=p.txt(txt).numpy()[0]; F=[C0@b[2][0]+b[2][1] for b in B]  # the instruction is fixed for an episode, so its FiLM terms are computed once
gelu=lambda x:torch.nn.functional.gelu(torch.from_numpy(x)).numpy()
def ln(x,w,b):
    return (x-x.mean())/np.sqrt(x.var()+1e-5)*w+b
def fast(steps,im):
    with torch.inference_mode(): f0=p.pre(im,st).numpy()[0]
    fixed=f0@Wi[:nfix]+bi; Wv=Wi[nfix:]; a=z.numpy()[0].reshape(-1).copy(); dt=1/steps
    for i in range(steps):
        t=np.float32(i*dt); e=np.concatenate([np.sin(t*fr),np.cos(t*fr)]); h=fixed+np.concatenate([a,e])@Wv
        for (ba,bb,_,nw,nb),f in zip(B,F):
            u=(ln(h,nw,nb)@ba[0]+ba[1])*(1+f[:1024])+f[1024:]; h=h+gelu(u)@bb[0]+bb[1]
        a=a+dt*(ln(h,*lo)@Wo+bo)
    return a.reshape(H,A)
with torch.inference_mode():
    for s in (1,8):
        a=z.clone()
        for i in range(s): a=a+p.vel(img,st,txt,a,torch.full((1,),i/s))/s
        print('steps',s,'maxdiff vs PyTorch',float(np.abs(a[0].numpy()-fast(s,img)).max()),flush=True)
npu=NPU(n=49*64*4); frames=[np.random.randint(0,255,(224,224,3),dtype=np.uint8) for _ in range(2)]
for steps in (8,4,2):
    a1=[];a2=[];a3=[];end=time.time()+12
    while time.time()<end:
        t0=time.perf_counter(); e=[npu.embed(f).reshape(49,64) for f in frames]; t1=time.perf_counter()
        v=torch.from_numpy(np.stack([((x-mx)@W+my)/Is for x in e]).astype(np.float32)); im=img.clone(); im[0,0]=v; t2=time.perf_counter()
        fast(steps,im); t3=time.perf_counter(); a1.append(t1-t0);a2.append(t2-t1);a3.append(t3-t2)
    s=np.array(a1)+np.array(a2)+np.array(a3); print(json.dumps(dict(threads=T,steps=steps,runs=len(s),npu_ms=round(1e3*np.median(a1),1),map_ms=round(1e3*np.median(a2),1),head_ms=round(1e3*np.median(a3),1),total_ms=round(1e3*np.median(s),1),p95_ms=round(1e3*np.percentile(s,95),1))),flush=True)
