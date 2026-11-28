# Q30: serves TurboVLA (0.2B, official LIBERO checkpoint) to our harness (rt_eval_exp.py --policy remote).
#   python serve_turbovla.py [port] [device] [flip 0/1]
# DINOv3 weights are gated on HF; the backbone architecture is rebuilt locally (/SSD/huggingface/local/dinov3-vitb16-arch) and all
# weights come from the TurboVLA checkpoint (strict load). Our harness sends LeRobot-processed LIBERO frames (256x256); --flip rotates
# them by 180 degrees in case TurboVLA's convention differs (checked on still bowls).
import sys,socket,struct,pickle,time,numpy as np,torch
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.policy import TurboVLAPolicy
PORT=int(sys.argv[1]) if len(sys.argv)>1 else 9940; DEV=sys.argv[2] if len(sys.argv)>2 else 'cuda:0'; FLIP=int(sys.argv[3]) if len(sys.argv)>3 else 0
pol=TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth',dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',
                   bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device=DEV,precision='bf16' if 'cuda' in DEV else 'fp32',verbose=False)
print('params',sum(p.numel() for p in pol.model.parameters()),'chunk',pol.chunk_size,flush=True)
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
        if m.get('reset'): out=dict(ok=True)
        else:
            t0=time.perf_counter(); im=m['images']; f=(lambda x:np.ascontiguousarray(x[::-1,::-1])) if FLIP else (lambda x:x)
            with torch.no_grad(): ch=pol.predict_env_action_chunk(f(im['observation.images.image']),f(im['observation.images.image2']),m['task'],m['state'])
            out=dict(chunk=np.asarray(ch,np.float32),ms=1e3*(time.perf_counter()-t0))
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
