# E-0033: pi0.5 (lerobot/pi05_libero_finetuned) per-decision latency on one RTX 3090, including pre- and post-processing (the path of serve_pi05_e20.py's chunk endpoint).
# Usage: PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site python pi05_latency.py CUDA_ID OUT.json [N]
import sys,time,json,numpy as np,torch,os
from lerobot.policies.pi05.modeling_pi05 import PI05Policy
from lerobot.policies.factory import make_pre_post_processors
CK='/SSD/huggingface/lerobot/pi05_libero_finetuned'; DEV=f'cuda:{sys.argv[1]}'; N=int(sys.argv[3]) if len(sys.argv)>3 else 40
torch.cuda.set_device(DEV)
pol=PI05Policy.from_pretrained(CK).to(DEV).eval(); pre,post=make_pre_post_processors(policy_cfg=pol.config,pretrained_path=CK,preprocessor_overrides={'device_processor':{'device':DEV},'tokenizer_processor':{'tokenizer_name':'/SSD/huggingface/local/paligemma-tokenizer'}})
rng=np.random.RandomState(0); ms=[]
for i in range(N+5):
    b={k:torch.from_numpy(rng.randint(0,255,(256,256,3)).astype(np.uint8)).permute(2,0,1)[None].float().div(255) for k in ('observation.images.image','observation.images.image2')}
    b['observation.state']=torch.from_numpy(rng.randn(8).astype(np.float32))[None]; b['task']=['pick up the black bowl between the plate and the ramekin and place it on the plate']
    torch.cuda.synchronize(); t0=time.perf_counter()
    with torch.no_grad(): b=pre(b); pol.reset(); ch=pol.predict_action_chunk(b); a=post(ch).float().cpu().numpy()[0]
    torch.cuda.synchronize(); ms.append(1e3*(time.perf_counter()-t0))
m=np.array(ms[5:]); r=dict(gpu=torch.cuda.get_device_name(DEV),n=len(m),median_ms=float(np.median(m)),mean_ms=float(m.mean()),std_ms=float(m.std()),p5_ms=float(np.percentile(m,5)),p95_ms=float(np.percentile(m,95)),min_ms=float(m.min()),max_ms=float(m.max()),chunk=list(a.shape),load1=os.getloadavg()[0],all_ms=[round(x,1) for x in ms])
json.dump(r,open(sys.argv[2],'w')); print({k:v for k,v in r.items() if k!='all_ms'})
