# Whole policy on the Pi with the real NPU: two camera frames through the Hailo-8L, calibration, then the fast head. Times each stage from the moment frames are ready to the moment actions exist.
import sys,os,time,json,numpy as np,torch
sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt')); from common import Policy
T=int(sys.argv[1]); torch.set_num_threads(T)
C=torch.load(os.path.expanduser('~/llm_cost/vla_rt/gate_RN50_flow_s0.pt'),weights_only=False,map_location='cpu'); p=Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode']).eval(); p.load_state_dict(C['sd'])
g=torch.Generator().manual_seed(0); img=torch.randn(1,2,2,1024,generator=g); st=torch.randn(1,2,8,generator=g); txt=torch.nn.functional.normalize(torch.randn(1,1024,generator=g),dim=-1); z=torch.randn(1,16,7,generator=g)
def ref(steps):
    a=z.clone(); dt=1/steps
    for i in range(steps): a=a+dt*p.vel(img,st,txt,a,torch.full((1,),i*dt))
    return a
N=lambda m:(m.weight.detach().numpy().T.copy(),m.bias.detach().numpy().copy())
Wi,bi=N(p.inp); B=[(N(b.a),N(b.b),N(b.f),b.n.weight.detach().numpy().copy(),b.n.bias.detach().numpy().copy()) for b in p.b]; Wo,bo=N(p.out[1]); lo=(p.out[0].weight.detach().numpy().copy(),p.out[0].bias.detach().numpy().copy())
k=np.arange(32,dtype=np.float32); fr=(2**(k/4)*3).astype(np.float32); nfix=256*2*2+128
gelu=lambda x:torch.nn.functional.gelu(torch.from_numpy(x)).numpy()
def ln(x,w,b):
    m=x.mean(); v=x.var(); return (x-m)/np.sqrt(v+1e-5)*w+b
def fast(steps):
    with torch.inference_mode(): c=p.txt(txt).numpy()[0]; f0=torch.cat([p.img(img).reshape(1,-1),p.state(st.reshape(1,-1))],-1).numpy()[0]
    fixed=f0@Wi[:nfix]+bi; Wv=Wi[nfix:]; F=[c@b[2][0]+b[2][1] for b in B]  # image, state, text and FiLM parts are the same for every flow step, so they run once
    a=z.numpy()[0].reshape(-1).copy(); dt=1/steps
    for i in range(steps):
        t=np.float32(i*dt); e=np.concatenate([np.sin(t*fr),np.cos(t*fr)]); h=fixed+np.concatenate([a,e])@Wv
        for (ba,bb,_,nw,nb),f in zip(B,F):
            gm,be=f[:1024],f[1024:]; u=(ln(h,nw,nb)@ba[0]+ba[1])*(1+gm)+be; h=h+gelu(u)@bb[0]+bb[1]
        a=a+dt*(ln(h,*lo)@Wo+bo)
    return a.reshape(16,7)

from npu_client import NPU
Mp=np.load(os.path.expanduser('~/llm_cost/vla_rt/npu_map.npz')); npu=NPU(); Im,Is=C['Imean'].numpy(),C['Istd'].numpy()
fr2=[np.random.randint(0,255,(224,224,3),dtype=np.uint8) for _ in range(2)]; R=[]
W,mE,Sd,mT=[Mp[k].astype(np.float32) for k in ('W','Sd','mE','mT')][0],Mp['mE'].astype(np.float32),Mp['Sd'].astype(np.float32),Mp['mT'].astype(np.float32)
prev=None
for steps in (8,4,1):
    A=[];Bm=[];Cc=[];end=time.time()+15
    while time.time()<end:
        t0=time.perf_counter(); e=[npu.embed(f) for f in fr2]; t1=time.perf_counter()
        v=np.stack([(((x-mE)/Sd)@W+mT-Im)/Is for x in e]); I=torch.from_numpy(v.astype(np.float32))[None]
        img[:]=torch.stack([I[0],prev if prev is not None else I[0]],0)[None]; prev=I[0].clone(); t2=time.perf_counter()
        a=fast(steps); t3=time.perf_counter(); A.append(t1-t0);Bm.append(t2-t1);Cc.append(t3-t2)
    R.append(dict(threads=T,steps=steps,runs=len(A),npu_ms=round(1e3*np.median(A),1),calib_ms=round(1e3*np.median(Bm),1),head_ms=round(1e3*np.median(Cc),1),total_ms=round(1e3*np.median(np.array(A)+np.array(Bm)+np.array(Cc)),1),p95_ms=round(1e3*np.percentile(np.array(A)+np.array(Bm)+np.array(Cc),95),1)))
    print(json.dumps(R[-1]),flush=True)
