# Runs on the Pi (~/hailo-venv/bin/python): the whole policy on the board. Needs npu_server.py x4d running (Hailo encoder).
# A client (the GS11 simulator, rt_eval.py --policy pi) sends task id, flow steps, 4 uint8 frames (2 cameras x [now, previous])
# and the raw robot state for both steps. Reply: 16x7 action chunk + timings in ms (encode now-frames, encode previous frames, head).
# In a live robot the previous frames are already encoded, so the board latency is encode-now + head.
#   python pi_policy_server.py x4d_pi_full.pt   (port 9912, stops after PI_SERVER_HOURS, default 3)
import sys,os,time,socket,struct,json,zlib,numpy as np,torch,torch.nn as nn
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
npu=FakeNPU() if os.environ.get('E31_FAKE_NPU')=='1' else NPU(n=49*64*4); FR=256*256*3; MSG=8+4*FR+16*4; rng=np.random.default_rng(0)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',int(os.environ.get('E31_PORT','9912')))); srv.listen(8); srv.settimeout(30); print('ready',flush=True)
end=time.time()+float(os.environ.get('PI_SERVER_HOURS','3'))*3600
import threading
LOCK=threading.Lock(); LOGF=open(os.environ['E43_LOG'],'a',buffering=1); HZ=lambda: int(open('/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq').read())//1000; TC=lambda: int(open('/sys/class/thermal/thermal_zone0/temp').read())/1000
def rsz(a):
    x=torch.from_numpy(a.copy()).permute(2,0,1)[None].float()/255
    return (torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()[0]
for _ in range(5): rsz(np.zeros((256,256,3),np.uint8))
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
            fr4=[np.frombuffer(m[8+i*FR:8+(i+1)*FR],dtype=np.uint8).reshape(256,256,3) for i in range(4)]
            st=np.frombuffer(m[8+4*FR:],dtype=np.float32).reshape(2,8)
            r0=time.perf_counter(); raw4=fr4; fr4=[rsz(f) for f in raw4[:2]]; r1=time.perf_counter(); fr4+=[rsz(f) for f in raw4[2:]]; r2=time.perf_counter()
            t0=time.perf_counter(); now=[npu.embed(f).reshape(49,64) for f in fr4[:2]]; t1=time.perf_counter(); prev=[npu.embed(f).reshape(49,64) for f in fr4[2:]]; t2=time.perf_counter()
            img=torch.from_numpy(np.stack([np.stack(now),np.stack(prev)])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32))
            tp=time.perf_counter(); act=head(img,stn,tid,steps,rng_); t3=time.perf_counter()
            rep_=act.astype(np.float32).tobytes()+np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes()+(np.array([1e3*(t0-tm0)-1e3*(r2-r0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0),wait_ms,1e3*(r1-r0),1e3*(r2-r1)],dtype=np.float32).tobytes()+np.array([zlib.crc32(f.tobytes()) for f in fr4[:2]],np.uint32).tobytes() if ext else b'')
        finally: LOCK.release()
        c.sendall(rep_)
        y_=np.frombuffer(rep_[448:484],np.float32); LOGF.write(json.dumps(dict(t=round(time.time(),3),policy='ours',task=tid,key=[sd,ix] if ext else None,raw_crc=zlib.crc32(m[8:8+2*FR]),chunk_crc=zlib.crc32(rep_[:448]),enc_now=round(float(y_[0]),2),enc_prev=round(float(y_[1]),2),head=round(float(y_[2]),2),pre=round(float(y_[3]),2),total=round(float(y_[5]),2),wait=round(float(y_[6]),2),resize_now=round(float(y_[7]),2),resize_prev=round(float(y_[8]),2),temp=TC(),mhz=HZ()))+'\n')
while time.time()<end:
    try: c,_=srv.accept()
    except socket.timeout: continue
    threading.Thread(target=serve,args=(c,),daemon=True).start()
