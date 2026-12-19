# E-0059 p7 COPY of rt_gate/pi_policy_server.py (the repo's file and the Pi's own file are untouched). Changes, all marked P7:
#  - the flow noise is no longer one generator seeded at server start: the request carries (seed, position) and the k-th decision of an episode draws the k-th block of 112 values of np.random.default_rng(seed) (noise_rule.py);
#    for seed 0 and position 0 the block is the old server's first block (default_rng(0)). Order of episodes and server restarts no longer change a chunk.
#  - the message header grows from 'ii' to '<iiqi' (task id, flow steps, seed, position); the reply grows by '<dIqi' (arrival time of the request on the server clock, the Pi's cpu0 clock in kHz, seed, position).
#  - paths: P7_VLA_DIR (head file, common.py, npu_client.py; default ~/llm_cost/vla_rt), P7_PORT (default 9912), P7_FAKE_NPU=file.npz (host test: stored chip features keyed by the frame's sha256, in place of the Hailo chip), P7_LOG (jsonl, one line per decision, written after the reply is sent).
# Runs on the Pi (~/hailo-venv/bin/python): the whole policy on the board. Needs npu_server.py x4d running (Hailo encoder).
# A client (the GS11 simulator, rt_eval.py --policy pi) sends task id, flow steps, 4 uint8 frames (2 cameras x [now, previous])
# and the raw robot state for both steps. Reply: 16x7 action chunk + timings in ms (encode now-frames, encode previous frames, head).
# In a live robot the previous frames are already encoded, so the board latency is encode-now + head.
#   python pi_policy_server.py x4d_pi_full.pt   (port 9912, stops after PI_SERVER_HOURS, default 3)
import sys,os,time,json,socket,struct,numpy as np,torch,torch.nn as nn
VD=os.path.expanduser(os.environ.get('P7_VLA_DIR','~/llm_cost/vla_rt')); sys.path.insert(0,VD); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from common import Block; import noise_rule as NR  # P7
if not os.environ.get('P7_FAKE_NPU'): from npu_client import NPU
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
Z=torch.load(os.path.join(VD,sys.argv[1]),map_location='cpu',weights_only=False); TSA=int('tq.weight' in Z['sd']); p=SpPolicy(tsa=TSA).eval(); p.load_state_dict(Z['sd'])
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
def head(img,st,tid,steps,a0):   # P7: a0 = the 112 noise values of this decision (was: rng)
    with torch.inference_mode(): f0=p.pre(img,st,p.txt(TXT[tid:tid+1]) if TSA else None).numpy()[0]
    fixed=f0@Wi[:nfix]+bi; a=a0.astype(np.float32).copy(); dt=1/steps; F=film(tid)
    for i in range(steps):
        t=np.float32(i*dt); e=np.concatenate([np.sin(t*fr),np.cos(t*fr)]); h=fixed+np.concatenate([a,e])@Wv
        for (ba,bb,_,nw,nb),f in zip(B,F): u=(ln(h,nw,nb)@ba[0]+ba[1])*(1+f[:1024])+f[1024:]; h=h+gelu(u)@bb[0]+bb[1]
        a=a+dt*(ln(h,*lo)@Wo+bo)
    a=a.reshape(H,A); return (a+1)/2*(amax-amin)+amin
import hashlib
class FakeNPU:   # P7 host test only: stored chip features, found by the sha256 of the 224x224x3 uint8 frame
    def __init__(s,f): z=np.load(f); s.d={hashlib.sha256(np.ascontiguousarray(fr).tobytes()).hexdigest():ft for fr,ft in zip(z['frames'],z['feats'])}
    def embed(s,fr): return s.d[hashlib.sha256(np.ascontiguousarray(fr).tobytes()).hexdigest()]
npu=FakeNPU(os.environ['P7_FAKE_NPU']) if os.environ.get('P7_FAKE_NPU') else NPU(n=49*64*4); FR=224*224*3; HDR=struct.calcsize('<iiqi'); MSG=HDR+4*FR+16*4; STREAM=NR.Stream()
KHZ='/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq'
def cpu_khz():
    try:
        with open(KHZ) as f: return int(f.read())
    except Exception: return 0
LOG=open(os.environ['P7_LOG'],'a') if os.environ.get('P7_LOG') else None
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',int(os.environ.get('P7_PORT','9912')))); srv.listen(8); srv.settimeout(30); print('ready',flush=True)
end=time.time()+float(os.environ.get('PI_SERVER_HOURS','3'))*3600
while time.time()<end:
    try: c,_=srv.accept()
    except socket.timeout: continue
    c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        m=rd(c,MSG)
        if m is None: c.close(); break
        t_arr=time.time(); khz=cpu_khz()   # P7: arrival time on the server clock, Pi clock frequency
        tid,steps,seed,pos=struct.unpack('<iiqi',m[:HDR]); fr4=[np.frombuffer(m[HDR+i*FR:HDR+(i+1)*FR],dtype=np.uint8).reshape(224,224,3) for i in range(4)]
        st=np.frombuffer(m[HDR+4*FR:],dtype=np.float32).reshape(2,8); a0=STREAM.block(seed,pos)   # P7
        t0=time.perf_counter(); now=[npu.embed(f).reshape(49,64) for f in fr4[:2]]; t1=time.perf_counter(); prev=[npu.embed(f).reshape(49,64) for f in fr4[2:]]; t2=time.perf_counter()
        img=torch.from_numpy(np.stack([np.stack(now),np.stack(prev)])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32))
        act=head(img,stn,tid,steps,a0); t3=time.perf_counter()
        c.sendall(act.astype(np.float32).tobytes()+np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes()+struct.pack('<dIqi',t_arr,khz,seed,pos))
        if LOG: LOG.write(json.dumps(dict(seed=seed,pos=pos,tid=tid,steps=steps,t_arrival=t_arr,khz=khz,ms=[1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)]))+'\n'); LOG.flush()
