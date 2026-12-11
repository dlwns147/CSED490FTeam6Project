# E-0027 copy of baselines/serve_pi05.py: only change = the unused T2 feature projection load is skipped (file absent on gs09)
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
_MU=_PP=None  # E-0027: turbo feature projection file absent on gs09; the 'feat' endpoint is not used by the teacher rollouts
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
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0]))
        if m.get('reset'): pol.reset(); out=dict(ok=True,seed=m.get('seed'))
        elif m.get('feat'): out=dict(feat=pi05_feat(np.stack([m['images']['observation.images.image'],m['images']['observation.images.image2']])))
        # P-V2 (2026-11-26): velocity-level teacher queries (pi05_vel.py) and the action normalisation that defines their space
        elif m.get('vel'): t0=time.perf_counter(); out=teacher_vel(pol,pre,post,m,DEV); out['ms']=1e3*(time.perf_counter()-t0)
        elif m.get('norm'): out=dict(zip(('mean','std'),action_norm(post)))
        else:
            t0=time.perf_counter()
            b={k:torch.from_numpy(v).permute(2,0,1)[None].float().div(255) for k,v in m['images'].items()}
            b['observation.state']=torch.from_numpy(m['state'])[None]; b['task']=[m['task']]
            with torch.no_grad():
                b=pre(b); pol.reset()
                # E-0027: the policy's flow noise (torch.normal on the CUDA default generator inside sample_actions) is re-seeded from the request's (seed, step) before every chunk;
                # requests are served one at a time, so the noise is a pure function of (seed, step) and the order of the clients sharing this server cannot change it.
                # (Passing noise= explicitly instead would change the torch.compile'd graph and recompile.)
                torch.manual_seed(int(m['seed'])*100003+int(m['step']))
                ch=pol.predict_action_chunk(b); acts=post(ch).float().cpu().numpy()[0]
            out=dict(chunk=acts,ms=1e3*(time.perf_counter()-t0),seed=m['seed'],step=m['step'])
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
