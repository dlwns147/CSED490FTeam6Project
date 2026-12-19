# gs09: harness remote-policy protocol on PORT <-> SmolVLA on the Pi (127.0.0.1:9914 through the tunnel). Pre/post-processing = SmolP of rt_eval_exp.py. Reports the Pi's compute time.
# `relay_smolvla.py test`: one random input through the server and through the same policy here, prints the largest difference.
import sys,io,pickle,socket,struct,numpy as np,torch
from lerobot.policies.factory import make_pre_post_processors
from lerobot.configs.policies import PreTrainedConfig
N='HuggingFaceVLA/smolvla_libero'; cfg=PreTrainedConfig.from_pretrained(N); cfg.device='cpu'
pre,post=make_pre_post_processors(policy_cfg=cfg,pretrained_path=N,preprocessor_overrides={'device_processor':{'device':'cpu'}})
pi=socket.create_connection(('127.0.0.1',9914)); pi.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); rng=np.random.default_rng(5000)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(min(n-len(b),1<<20))
        if not d: return None
        b+=d
    return bytes(b)
def decide(img,state,task):
    o={k:torch.from_numpy(v.copy()).permute(2,0,1)[None].float()/255 for k,v in img.items()}; o['observation.state']=torch.from_numpy(np.asarray(state,np.float32))[None]; o['task']=[task]
    b={k:v for k,v in pre(o).items() if torch.is_tensor(v) and k.startswith('observation')}; nz=rng.standard_normal((1,cfg.chunk_size,cfg.max_action_dim)).astype(np.float32)
    f=io.BytesIO(); np.savez(f,noise=nz,**{'b/'+k:v.numpy() for k,v in b.items()}); f=f.getvalue(); pi.sendall(struct.pack('!I',len(f))+f)
    z=np.load(io.BytesIO(rd(pi,struct.unpack('!I',rd(pi,4))[0]))); return post(torch.from_numpy(z['chunk'])).float().numpy()[0],float(z['ms']),b,nz
if sys.argv[1]=='test':
    from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy
    r=np.random.default_rng(1); img={k:r.integers(0,255,(256,256,3),dtype=np.uint8) for k in('observation.images.image','observation.images.image2')}
    a,ms,b,nz=decide(img,r.standard_normal(8),'pick up the milk and place it in the basket'); p=SmolVLAPolicy.from_pretrained(N,config=cfg).eval()
    with torch.no_grad(): p.reset(); y=post(p.predict_action_chunk(b,noise=torch.from_numpy(nz))).float().numpy()[0]
    print('chunk',a.shape,'ms',round(ms),'max diff',float(np.abs(a-y).max()),'scale',float(np.abs(y).mean())); sys.exit()
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',int(sys.argv[1]))); srv.listen(4); print('ready',flush=True)
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0])); out=dict(ok=True)
        if not m.get('reset'): a,ms,_,_=decide(m['images'],m['state'],m['task']); out=dict(chunk=a.astype(np.float32),ms=ms)
        q=pickle.dumps(out); c.sendall(struct.pack('!I',len(q))+q)
