# Runs on the Pi (~/hailo-venv/bin/python): the whole policy on the board. Needs npu_server.py x4d running (Hailo encoder).
# A client (the GS11 simulator, rt_eval.py --policy pi) sends task id, flow steps, 4 uint8 frames (2 cameras x [now, previous])
# and the raw robot state for both steps. Reply: 16x7 action chunk + timings in ms (encode now-frames, encode previous frames, head).
# In a live robot the previous frames are already encoded, so the board latency is encode-now + head.
#   python pi_policy_server.py x4d_pi_full.pt   (port 9912, stops after PI_SERVER_HOURS, default 3)
import sys,os,time,socket,struct,numpy as np,torch,torch.nn as nn
sys.path.insert(0,os.environ.get('E31_LIB',os.path.expanduser('~/llm_cost/vla_rt'))); from common import Block; from npu_client import NPU
torch.set_num_threads(1); H,A=16,7
class SpPolicy(nn.Module):
    def __init__(s,ch=64,kp=32,state=8,w=1024,blocks=4,tsa=0):
        super().__init__(); s.H,s.A=H,A; s.tsa=tsa; s.c=nn.Sequential(nn.Linear(ch,128),nn.GELU(),nn.Linear(128,kp)); s.v=nn.Linear(ch,128)
        y,x=torch.meshgrid(torch.linspace(-1,1,7),torch.linspace(-1,1,7),indexing='ij'); s.register_buffer('xy',torch.stack([x.flatten(),y.flatten()],-1))
        s.txt=nn.Sequential(nn.Linear(1024,256),nn.GELU(),nn.Linear(256,256)); s.state=nn.Sequential(nn.Linear(state*2,128),nn.GELU())
        # tsa (P-TSA / P-GND heads, 2026-11-29): text-conditioned attention over the 7x7 cells of every view / frame, appended after the state
        if tsa: s.tq=nn.Linear(256,64); s.tk=nn.Linear(ch,64); s.tv=nn.Linear(ch,128)
        s.inp=nn.Linear((kp*2+128)*2*2+128+(128*2*2 if tsa else 0)+H*A+64,w); s.b=nn.ModuleList(Block(w,256) for _ in range(blocks)); s.out=nn.Sequential(nn.LayerNorm(w),nn.Linear(w,H*A))
    def cam(s,f):
        a=s.c(f).softmax(-2); kp=(a[...,None]*s.xy[:,None]).sum(-3).flatten(-2); return torch.cat([kp,s.v(f.mean(-2))],-1)
    def pre(s,img,st,c=None):
        x=[s.cam(img).reshape(1,-1),s.state(st.reshape(1,-1))]
        if s.tsa: att=((s.tq(c)[:,None,None,None,:]*s.tk(img)).sum(-1)/8.0).softmax(-1); x.append((att[...,None]*s.tv(img)).sum(-2).reshape(1,-1))
        return torch.cat(x,-1)
Z=torch.load(os.path.join(os.environ.get('E31_CKPT_DIR',os.path.expanduser('~/llm_cost/vla_rt')),sys.argv[1]),map_location='cpu',weights_only=False); TSA=int('tq.weight' in Z['sd']); p=SpPolicy(tsa=TSA).eval(); p.load_state_dict(Z['sd'])
Is=float(Z['Is']); smean,sstd,amin,amax=[np.asarray(Z[k],np.float32) for k in ('smean','sstd','amin','amax')]; TXT=Z['T']
N=lambda m:(m.weight.detach().numpy().T.copy(),m.bias.detach().numpy().copy())
Wi,bi=N(p.inp); B=[(N(b.a),N(b.b),N(b.f),b.n.weight.detach().numpy().copy(),b.n.bias.detach().numpy().copy()) for b in p.b]; Wo,bo=N(p.out[1]); lo=(p.out[0].weight.detach().numpy().copy(),p.out[0].bias.detach().numpy().copy())
k=np.arange(32,dtype=np.float32); fr=(2**(k/4)*3).astype(np.float32); nfix=(64+128)*4+128+(128*4 if TSA else 0); Wv=Wi[nfix:]
gelu=lambda x:torch.nn.functional.gelu(torch.from_numpy(x)).numpy(); FT={}
def ln(x,w,b): return (x-x.mean())/np.sqrt(x.var()+1e-5)*w+b
def film(tid):
    if tid not in FT:
        with torch.inference_mode(): c=p.txt(TXT[tid:tid+1]).numpy()[0]
        FT[tid]=[c@b[2][0]+b[2][1] for b in B]
    return FT[tid]
def head(img,st,tid,steps,rng):
    with torch.inference_mode(): f0=p.pre(img,st,p.txt(TXT[tid:tid+1]) if TSA else None).numpy()[0]
    fixed=f0@Wi[:nfix]+bi; a=rng.standard_normal(H*A).astype(np.float32); dt=1/steps; F=film(tid)
    for i in range(steps):
        t=np.float32(i*dt); e=np.concatenate([np.sin(t*fr),np.cos(t*fr)]); h=fixed+np.concatenate([a,e])@Wv
        for (ba,bb,_,nw,nb),f in zip(B,F): u=(ln(h,nw,nb)@ba[0]+ba[1])*(1+f[:1024])+f[1024:]; h=h+gelu(u)@bb[0]+bb[1]
        a=a+dt*(ln(h,*lo)@Wo+bo)
    a=a.reshape(H,A); return (a+1)/2*(amax-amin)+amin
class FakeNPU:  # sim mode only: 32-px block means of the frame -> fixed random (3,64) map; deterministic, NOT the Hailo encoder
    def __init__(s): s.W=np.random.RandomState(1).standard_normal((3,64)).astype(np.float32)
    def embed(s,a): m=a.reshape(7,32,7,32,3).mean((1,3))/255.0-0.5; return np.tanh(m.reshape(49,3)@s.W*2).astype(np.float32).reshape(-1)
ENC=os.environ.get('E38_ENC','hef')
class FloatEnc:  # E-0038: the x4dn3 encoder before Hailo compilation (x4dn3_raw.onnx = trunk + PCA 1x1 conv), CLIP normalisation done here (the HEF has it inside)
    def __init__(s):
        import onnxruntime as ort; so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('E38_THREADS','4')); so.inter_op_num_threads=1
        s.s=ort.InferenceSession(os.environ.get('E38_ONNX',os.path.expanduser('~/llm_cost/e38/x4dn3_raw.onnx')),so,providers=['CPUExecutionProvider'])
        s.m=np.array([0.48145466,0.4578275,0.40821073],np.float32).reshape(1,3,1,1); s.sd=np.array([0.26862954,0.26130258,0.27577711],np.float32).reshape(1,3,1,1)
    def embed(s,a):
        x=((a.astype(np.float32).transpose(2,0,1)[None]/255.0)-s.m)/s.sd
        y=s.s.run(None,{'input':np.ascontiguousarray(x,dtype=np.float32)})[0]  # (1,64,7,7)
        return np.ascontiguousarray(y[0].transpose(1,2,0).reshape(49*64)).astype(np.float32)
if os.environ.get('E31_FAKE_NPU')=='1': npu=FakeNPU()
elif ENC=='float': npu=FloatEnc()
else: npu=NPU(n=49*64*4)
DUMP=open(os.environ['E38_DUMP'],'ab') if os.environ.get('E38_DUMP') else None
FR=224*224*3; MSG=8+4*FR+16*4; rng=np.random.default_rng(0)
# FR=224*224*3; MSG=8+4*FR+16*4; rng=np.random.default_rng(0)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
if os.environ.get('E38_REPLAY'):  # replay a dump: same frames, same state, same head noise through the HEF and the float encoder; save features and actions
    fn=os.environ['E38_REPLAY']; REC=MSG+16; N=os.path.getsize(fn)//REC; sel=[int(x) for x in os.environ['E38_SEL'].split(',')] if os.environ.get('E38_SEL') else list(range(N)); fl=FloatEnc(); out=[]; fd=open(fn,'rb')
    for k in sel:
        fd.seek(k*REC); m=fd.read(REC); tid,steps=struct.unpack('ii',m[:8]); steps&=0xFFFF; sd,ix=struct.unpack('<qq',m[MSG:MSG+16])
        fr4=[np.frombuffer(m[8+i*FR:8+(i+1)*FR],dtype=np.uint8).reshape(224,224,3) for i in range(4)]; st=np.frombuffer(m[8+4*FR:MSG],dtype=np.float32).reshape(2,8); r={'k':k,'tid':tid,'sd':sd,'ix':ix}
        tt=time.perf_counter(); h1=[npu.embed(f) for f in fr4]; r['t_hef']=(time.perf_counter()-tt)/4*1e3; h2=[npu.embed(f) for f in fr4]  # second HEF pass: repeatability
        tt=time.perf_counter(); f1=[fl.embed(f) for f in fr4]; r['t_float']=(time.perf_counter()-tt)/4*1e3
        r['hef']=np.stack(h1); r['hef2']=np.stack(h2); r['flt']=np.stack(f1); acts=[]
        stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32))
        for feats in (h1,f1):
            now=[x.reshape(49,64) for x in feats[:2]]; prev=[x.reshape(49,64) for x in feats[2:]]
            img=torch.from_numpy(np.stack([np.stack(now),np.stack(prev)])[None].astype(np.float32)/Is); acts.append(head(img,stn,tid,steps,np.random.default_rng([sd,ix])))
        r['act_hef']=acts[0]; r['act_flt']=acts[1]; out.append(r)
    np.save(os.environ['E38_REPLAY_OUT'],np.array(out,dtype=object),allow_pickle=True); print('replayed',len(out),flush=True); sys.exit(0)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',int(os.environ.get('E31_PORT','9912')))); srv.listen(8); srv.settimeout(30); print('ready',flush=True)
end=time.time()+float(os.environ.get('PI_SERVER_HOURS','3'))*3600
import threading
LOCK=threading.Lock()
def serve(c):
    c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        m=rd(c,MSG)
        if m is None: c.close(); break
        tw=time.perf_counter(); LOCK.acquire()
        try:
            tm0=time.perf_counter(); wait_ms=1e3*(tm0-tw); tid,steps=struct.unpack('ii',m[:8]); ext=bool(steps&0x10000); steps&=0xFFFF; rng_=rng
            if ext:
                x=rd(c,16)
                if x is None: c.close(); break
                sd,ix=struct.unpack('<qq',x); rng_=np.random.default_rng([sd,ix])  # noise keyed by (client seed, decision)
            if DUMP is not None: DUMP.write(m+(struct.pack('<qq',sd,ix) if ext else struct.pack('<qq',0,0))); DUMP.flush()
            fr4=[np.frombuffer(m[8+i*FR:8+(i+1)*FR],dtype=np.uint8).reshape(224,224,3) for i in range(4)]
            st=np.frombuffer(m[8+4*FR:],dtype=np.float32).reshape(2,8)
            t0=time.perf_counter(); now=[npu.embed(f).reshape(49,64) for f in fr4[:2]]; t1=time.perf_counter(); prev=[npu.embed(f).reshape(49,64) for f in fr4[2:]]; t2=time.perf_counter()
            img=torch.from_numpy(np.stack([np.stack(now),np.stack(prev)])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32))
            tp=time.perf_counter(); act=head(img,stn,tid,steps,rng_); t3=time.perf_counter()
            rep_=act.astype(np.float32).tobytes()+np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes()+(np.array([1e3*(t0-tm0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0),wait_ms],dtype=np.float32).tobytes() if ext else b'')
        finally: LOCK.release()
        c.sendall(rep_)
while time.time()<end:
    try: c,_=srv.accept()
    except socket.timeout: continue
    threading.Thread(target=serve,args=(c,),daemon=True).start()
