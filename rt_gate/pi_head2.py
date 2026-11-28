# Same trained head, three ways on the Pi: stock PyTorch, PyTorch with oneDNN off, and a NumPy path that reuses everything the flow steps share. Checks that outputs match before timing.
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
def tm(f,k=12):
    f(); L=[]
    for _ in range(k):
        c=time.perf_counter(); f(); L.append(time.perf_counter()-c)
    return round(1e3*float(np.median(L)),1)
R=dict(threads=T)
with torch.inference_mode():
    for s in (1,2,4,8):
        r=ref(s)[0].numpy(); R[f'maxdiff_{s}']=float(np.abs(r-fast(s)).max()); R[f'stock_{s}']=tm(lambda:ref(s)); R[f'fast_{s}']=tm(lambda:fast(s))
    with torch.backends.mkldnn.flags(enabled=False):
        R['nodnn_8']=tm(lambda:ref(8)); R['nodnn_1']=tm(lambda:ref(1))
print(json.dumps(R))
