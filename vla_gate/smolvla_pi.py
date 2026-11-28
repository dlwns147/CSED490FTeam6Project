# Times one trained SmolVLA inference on this machine's CPU, stage by stage. Inputs are dummy; timing does not depend on them.
import sys,time,json,torch,os
sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_pkgs'))
import unittest.mock as um,importlib.util as iu,importlib.machinery as im
MISSING={m for m in ['datasets','jsonlines','deepdiff','gymnasium','imageio','torchcodec','av','cv2','rerun','pyarrow','pandas','wandb','diffusers','pynput','serial'] if iu.find_spec(m) is None}
class Fake:
    # Data-loading and logging packages are not needed for timing inference; stand-ins let the policy module import.
    def find_spec(s,name,path=None,target=None):
        return im.ModuleSpec(name,s,is_package=True) if (name.split('.')[0] in MISSING or any(name.startswith('lerobot.policies.'+q) for q in ['groot','wall_x','xvla','diffusion','pi0','pi05','sarm','tdmpc','vqbet','sac','rtc'])) else None
    def create_module(s,spec):
        m=um.MagicMock(); m.__path__=[]; m.__spec__=spec; m.__name__=spec.name; return m
    def exec_module(s,m): pass
from transformers import AutoProcessor,AutoTokenizer,AutoConfig,AutoModel,AutoModelForImageTextToText,SmolVLMForConditionalGeneration
sys.meta_path.insert(0,Fake())
from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy
T=int(sys.argv[1]); torch.set_num_threads(T); dev='cpu'
t0=time.time(); p=SmolVLAPolicy.from_pretrained(os.path.expanduser('~/llm_cost/smolvla_libero')).to(dev).eval(); t_load=time.time()-t0
n=sum(x.numel() for x in p.parameters()); m=p.model; print('params M',n/1e6,'load s',round(t_load,1),'images',list(p.config.image_features),'steps',p.config.num_steps,flush=True)
S={}
def wrap(o,name,key):
    f=getattr(o,name)
    def g(*a,**k):
        t=time.time(); r=f(*a,**k); S.setdefault(key,[]).append(time.time()-t); return r
    setattr(o,name,g)
wrap(m,'embed_prefix','embed_prefix'); wrap(m,'denoise_step','denoise_step'); wrap(m.vlm_with_expert,'embed_image','vision'); wrap(m.vlm_with_expert,'forward','vlm_expert_forward')
L=p.config.tokenizer_max_length
b={k:torch.rand(1,3,256,256) for k in p.config.image_features}; sd=p.config.robot_state_feature.shape[0]; b['observation.state']=torch.zeros(1,sd)
b['observation.language.tokens']=torch.randint(5,1000,(1,L)); b['observation.language.attention_mask']=torch.ones(1,L,dtype=torch.bool)
R=[]
with torch.inference_mode():
    for i in range(4):
        S.clear(); t=time.time(); a=p.predict_action_chunk(b); dt=time.time()-t
        R.append(dict(total=dt,**{k:(round(sum(v),3),len(v)) for k,v in S.items()})); print(i,a.shape,R[-1],flush=True)
json.dump(dict(threads=T,params=n,load=t_load,runs=R),open(sys.argv[2],'w'))
