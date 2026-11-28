import sys,os,json,argparse,numpy as np,torch,time
sys.path.insert(0,os.path.dirname(__file__)); from train_sp import SpPolicy
a=argparse.ArgumentParser(); a.add_argument('--suite',default='libero_spatial'); a.add_argument('--task',type=int); a.add_argument('--eps',type=int,default=10); a.add_argument('--exec',type=int,default=8); a.add_argument('--out'); a.add_argument('--seed',type=int,default=1000); A=a.parse_args()
torch.set_num_threads(2); dev='cpu'
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env,make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
import open_clip
S='/SSD/dl_imp_vla'; C=torch.load(S+f"/ckpt/sp_RN50_{os.environ.get('MODE','l1')}_s0.pt",weights_only=False,map_location='cpu'); p=SpPolicy().eval(); p.load_state_dict(C['sd'])
Pz=np.load(S+'/feat/rn50sp_pca.npz'); P=torch.tensor(Pz['P']); mu=torch.tensor(Pz['mu'])
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); v=m.visual; tok=open_clip.get_tokenizer('RN50')
mean=torch.tensor([0.48145466,0.4578275,0.40821073]).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711]).view(1,3,1,1)
sm,ss,amin,amax=[torch.tensor(C[k]) for k in ['smean','sstd','amin','amax']]
cfg=LiberoEnv(task=A.suite,task_ids=[A.task],observation_height=256,observation_width=256); N=1; env=make_env(cfg,n_envs=N)[A.suite][A.task]; pre,post=make_env_pre_post_processors(cfg,None)
def enc(x):
    x=torch.nn.functional.interpolate(x.float(),size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    with torch.no_grad():
        h=v.layer4(v.layer3(v.layer2(v.layer1(v.stem((x-mean)/std))))).permute(0,2,3,1).reshape(N,49,2048); return (h-mu)@P/C['Is']
succ=[];t0=time.time();maxs=env.call('_max_episode_steps')[0]; desc=env.call('task_description')[0]
with torch.no_grad(): txt=torch.nn.functional.normalize(m.encode_text(tok([desc])).float(),dim=-1)
for rd in range(A.eps):
    obs,_=env.reset(seed=[A.seed+rd]); hi=[];hs=[];done=False;ok=False;plan=None;k=0
    for t in range(maxs):
        o=pre(preprocess_observation(obs)); I=torch.stack([enc(o['observation.images.image']),enc(o['observation.images.image2'])],1); s=(o['observation.state']-sm)/ss
        hi=[I]+hi[:1]; hs=[s]+hs[:1]
        while len(hi)<2: hi.append(hi[-1]); hs.append(hs[-1])
        if plan is None or k>=A.exec:
            plan=p.act(torch.stack(hi,1),torch.stack(hs,1),txt)
            k=0
        act=(plan[:,k]+1)/2*(amax-amin)+amin; k+=1
        obs,r,term,trunc,info=env.step(act.numpy().astype(np.float64))
        if 'final_info' in info: ok|=bool(info['final_info']['is_success'][0])
        if 'is_success' in info: ok|=bool(info['is_success'][0])
        if term[0] or trunc[0]: break
    succ.append(bool(ok)); print(A.suite,A.task,rd,ok,round(time.time()-t0),flush=True)
json.dump(dict(suite=A.suite,task=A.task,desc=desc,succ=succ,rate=float(np.mean(succ))),open(A.out,'w')); print('RATE',np.mean(succ))
