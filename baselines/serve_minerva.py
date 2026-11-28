# Q30: serves MINERVA (tinyflow, 0.54M) to our harness (rt_eval_exp.py --policy remote). Runs in MINERVA's own environment.
#   env_minerva/bin/python serve_minerva.py [port] [ckpt dir] [device]
# Each request: the raw observation (two 256x256 uint8 cameras, 8-D state, task text) -> the full action chunk from the current step
# (horizon 16 minus the n_obs_steps-1 history slots = 15 actions), unnormalised, in environment units. The policy's own
# 2-step observation queue is fed on every call, so it should be called every step (published setting: replan every step + ensembling).
import sys,socket,struct,pickle,time,numpy as np,torch
from lerobot.policies.tinyflow.modeling_tinyflow import TinyflowPolicy
from lerobot.policies.factory import make_pre_post_processors
from lerobot.policies.utils import populate_queues
PORT=int(sys.argv[1]) if len(sys.argv)>1 else 9920; CK=sys.argv[2] if len(sys.argv)>2 else '/SSD/huggingface/k1000dai/MINERVA/t05_l1_0.54M'; DEV=sys.argv[3] if len(sys.argv)>3 else 'cpu'
pol=TinyflowPolicy.from_pretrained(CK).to(DEV).eval(); pre,post=make_pre_post_processors(pol.config,pretrained_path=CK,preprocessor_overrides={'device_processor':{'device':DEV}})
print('params',sum(p.numel() for p in pol.parameters()),flush=True)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(64); print('ready',PORT,flush=True)
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0]))
        if m.get('reset'): pol.reset(); out=dict(ok=True)
        else:
            t0=time.perf_counter()
            b={k:torch.from_numpy(v).permute(2,0,1)[None].float().div(255) for k,v in m['images'].items()}
            b['observation.state']=torch.from_numpy(m['state'])[None]; b['task']=[m['task']]
            with torch.no_grad():
                b=pre(b); b=pol._prepare_batch(b); pol._queues=populate_queues(pol._queues,b); pol._queues['action'].clear(); ch=pol._plan_chunk(b)   # (1, T, 7) normalised
                acts=torch.stack([post(ch[:,i]) for i in range(ch.shape[1])],1)[0].cpu().numpy()
            out=dict(chunk=acts,ms=1e3*(time.perf_counter()-t0))
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
