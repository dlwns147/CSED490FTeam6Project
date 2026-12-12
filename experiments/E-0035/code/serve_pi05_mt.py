# C27: serves pi0.5 (3.6B, lerobot/pi05_libero_finetuned) to our harness (rt_eval_exp.py --policy remote) as the strong-VLA upper bound.
# Needs the patched transformers (fix/lerobot_openpi) that LeRobot's pi05 requires; it lives in pi05_site and is put first on PYTHONPATH
# for this process only, so the main environment is unchanged:
#   PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site python serve_pi05.py PORT cuda:N
# Each request: the env-processed observation as RemoteP sends it (two uint8 256x256 cameras, 8-D state, task text) -> the full
# 50-step action chunk in environment units (LeRobot pre / post processors from the checkpoint, as SmolP does in-process).
import sys,socket,struct,pickle,time,numpy as np,torch
from lerobot.policies.pi05.modeling_pi05 import PI05Policy
from lerobot.policies.factory import make_pre_post_processors
CK='/SSD/huggingface/lerobot/pi05_libero_finetuned'; PORT=int(sys.argv[1]); DEV=sys.argv[2]
torch.cuda.set_device(DEV)  # from_pretrained otherwise stages the 3.6B model on GPU 0 (OOM there when GPU 0 is busy)
pol=PI05Policy.from_pretrained(CK).to(DEV).eval(); pre,post=make_pre_post_processors(policy_cfg=pol.config,pretrained_path=CK,preprocessor_overrides={'device_processor':{'device':DEV},'tokenizer_processor':{'tokenizer_name':'/SSD/huggingface/local/paligemma-tokenizer'}})  # google/paligemma-3b-pt-224 is gated; same Gemma tokenizer from a public mirror (vocab 257153, bos 2)
# T2 feature endpoint: a request {'feat': True, 'images': {...}} returns pi0.5's image features for both cameras in our policy's
# format (7x7 pooled, PCA-64 with the projection fitted in extract_pi05_feat.py), so a small head can run on pi0.5's perception.
from lerobot.policies.pi05.modeling_pi05 import resize_with_pad_torch
_Z=np.load('/SSD/dl_imp_vla/turbo_ft/pi05feat_spatial.npz'); _MU=torch.tensor(_Z['mu'],device=DEV); _PP=torch.tensor(_Z['P'],device=DEV)
def pi05_feat(u8):
    x=torch.from_numpy(np.ascontiguousarray(u8)).to(DEV).float()/255.0; x=resize_with_pad_torch(x,*tuple(pol.config.image_resolution))*2.0-1.0; x=x.permute(0,3,1,2)
    with torch.no_grad(), torch.autocast('cuda',dtype=torch.bfloat16): t=pol.model.paligemma_with_expert.embed_image(x)
    t=t.float(); B_,T_,C_=t.shape; g=int(T_**0.5); t=torch.nn.functional.adaptive_avg_pool2d(t.reshape(B_,g,g,C_).permute(0,3,1,2),7).flatten(2).transpose(1,2)
    return ((t-_MU)@_PP).cpu().numpy()   # (B, 49, 64)
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/baselines'); from pi05_vel import teacher_vel,action_norm
print('params',sum(p.numel() for p in pol.parameters()),'chunk',pol.config.chunk_size,flush=True)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(64); print('ready',PORT,flush=True)
import threading,queue
# E-0035: the model (torch cudagraphs) must be called from ONE thread: connection threads only do socket IO and hand requests to the model thread.
Q=queue.Queue()
def handle(m):
        if m.get('reset'): pol.reset(); out=dict(ok=True)
        elif m.get('feat'): out=dict(feat=pi05_feat(np.stack([m['images']['observation.images.image'],m['images']['observation.images.image2']])))
        # P-V2 (2026-11-26): velocity-level teacher queries (pi05_vel.py) and the action normalisation that defines their space
        elif m.get('vel'): t0=time.perf_counter(); out=teacher_vel(pol,pre,post,m,DEV); out['ms']=1e3*(time.perf_counter()-t0)
        elif m.get('norm'): out=dict(zip(('mean','std'),action_norm(post)))
        else:
            t0=time.perf_counter()
            b={k:torch.from_numpy(v).permute(2,0,1)[None].float().div(255) for k,v in m['images'].items()}
            b['observation.state']=torch.from_numpy(m['state'])[None]; b['task']=[m['task']]
            with torch.no_grad():
                b=pre(b); pol.reset(); ch=pol.predict_action_chunk(b); acts=post(ch).float().cpu().numpy()[0]
            out=dict(chunk=acts,ms=1e3*(time.perf_counter()-t0))
        return out
def model_loop():
    torch.cuda.set_device(DEV)
    while True:
        m,box=Q.get()
        try: box.append(handle(m))
        except Exception as ex: box.append(dict(error=repr(ex)))
        box.ev.set()
class Box(list):
    def __init__(s): super().__init__(); s.ev=threading.Event()
def serve(c):
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0]))
        box=Box(); Q.put((m,box)); box.ev.wait(); out=box[0]
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
threading.Thread(target=model_loop,daemon=True).start()
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); threading.Thread(target=serve,args=(c,),daemon=True).start()
