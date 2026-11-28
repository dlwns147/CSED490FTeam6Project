# Closed-loop LIBERO evaluation. --delay simulates inference latency in control steps: actions from an observation only start after that delay.
import sys,os,json,argparse,numpy as np,torch,time
sys.path.insert(0,os.path.dirname(__file__)); from common import Policy
a=argparse.ArgumentParser(); a.add_argument('--ckpt'); a.add_argument('--suite',default='libero_spatial'); a.add_argument('--task',type=int); a.add_argument('--eps',type=int,default=10); a.add_argument('--exec',type=int,default=8); a.add_argument('--out'); a.add_argument('--seed',type=int,default=1000); a.add_argument('--noise',type=float,default=0.0); a.add_argument('--npu',type=int,default=0); A=a.parse_args()
torch.set_num_threads(2); dev='cpu'
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env,make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
import open_clip
C=torch.load(A.ckpt,weights_only=False,map_location='cpu'); p=Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode'],views=C.get('views',2)).to(dev).eval(); p.load_state_dict(C['sd'])
size={'RN50':224,'RN50x4':288}[C['clip']]; m,_,_=open_clip.create_model_and_transforms(C['clip'],pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer(C['clip'])
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
Im,Is,sm,ss,amin,amax=[torch.tensor(C[k],device=dev) for k in ['Imean','Istd','smean','sstd','amin','amax']]
cfg=LiberoEnv(task=A.suite,task_ids=[A.task],observation_height=256,observation_width=256); N=1; envs=make_env(cfg,n_envs=N); env=envs[A.suite][A.task]; pre,post=make_env_pre_post_processors(cfg,None)
if A.npu:
    from npu_client import NPU; npu=NPU(); Mp=np.load('/SSD/dl_imp_vla/npu_map.npz')
def enc(x):
    x=torch.nn.functional.interpolate(x.to(dev).float(),size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    if A.npu:
        # real Hailo-8L embedding, mapped to the training features by a held-out-checked linear calibration
        u=(x*255).round().byte().permute(0,2,3,1).cpu().numpy()[0]; e=npu.embed(u); e=((e-Mp['mE'])/Mp['Sd'])@Mp['W']+Mp['mT']
        return torch.tensor(e,dtype=torch.float32)[None]
    with torch.no_grad(): return m.encode_image((x-mean)/std).float()
succ=[];t0=time.time();maxs=env.call('_max_episode_steps')[0]; desc=env.call('task_description')[0]
with torch.no_grad(): txt=torch.nn.functional.normalize(m.encode_text(tok([desc]).to(dev)).float(),dim=-1).repeat(N,1)
for rd in range(A.eps//N):
    obs,_=env.reset(seed=[A.seed+rd*N+i for i in range(N)]); hi=[];hs=[];done=np.zeros(N,bool);ok=np.zeros(N,bool);plan=None;k=0
    for t in range(maxs):
        o=pre(preprocess_observation(obs)); a0=o['observation.images.image']; V=[enc(a0),enc(o['observation.images.image2'])]
        if C.get('tiles'):
            cs=160; of=a0.shape[-1]-cs; V+=[enc(a0[...,y:y+cs,z:z+cs]) for y in (0,of) for z in (0,of)]
        I=torch.stack(V,1); I=(I-Im)/Is; s=(o['observation.state'].to(dev)-sm)/ss
        hi=[I]+hi[:C['hist']-1]; hs=[s]+hs[:C['hist']-1]
        while len(hi)<C['hist']: hi.append(hi[-1]); hs.append(hs[-1])
        if plan is None or k>=A.exec: plan=p.act(torch.stack(hi,1),torch.stack(hs,1),txt); k=0
        act=(plan[:,k]+1)/2*(amax-amin)+amin; k+=1
        obs,r,term,trunc,info=env.step(act.cpu().numpy().astype(np.float64))
        if 'final_info' in info:
            fi=np.array([bool(x) for x in info['final_info']['is_success']]); mk=np.array(info.get('_final_info',np.ones(N,bool)),dtype=bool)
            ok|=(fi&mk); done|=mk
        if 'is_success' in info: ok|=np.array([bool(x) for x in info['is_success']])
        done|=(term|trunc)
        if done.all(): break
    succ+=ok.tolist(); print(A.suite,A.task,'round',rd,ok.tolist(),round(time.time()-t0),flush=True)
json.dump(dict(suite=A.suite,task=A.task,desc=desc,succ=[bool(x) for x in succ],rate=float(np.mean(succ)),exec=A.exec),open(A.out,'w')); print('RATE',np.mean(succ))
