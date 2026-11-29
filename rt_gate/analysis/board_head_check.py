# Board NumPy head (pi_policy_server.py) vs. the training model (train_sp.SpPolicy) on the same inputs and flow noise
# usage: PYTHONPATH=<dir with npu_client.py> python board_head_check.py HEAD_pi_full.pt   (runs on GS11, no NPU needed)
import sys,os,types,numpy as np,torch
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'
sys.modules['npu_client']=types.SimpleNamespace(NPU=None)
ck=sys.argv[1]; src=open('/NAS/SJ/POSTECH/dl_imp/project/rt_gate/pi_policy_server.py').read(); src=src[:src.index('npu=NPU(')]
src=src.replace("os.path.expanduser(f'~/llm_cost/vla_rt/{sys.argv[1]}')","CK")
g={'CK':ck,'__name__':'board'}; exec(compile(src,'board','exec'),g)
from train_sp import SpPolicy
Z=torch.load(ck,weights_only=False,map_location='cpu'); q=SpPolicy(H=16,tsa=int('tq.weight' in Z['sd'])).eval(); q.load_state_dict(Z['sd'])
rng=np.random.default_rng(1); err=[]
for k in range(5):
    img=torch.randn(1,2,2,49,64); st=torch.randn(1,2,8); tid=int(rng.integers(len(Z['T'])))
    r=np.random.default_rng(k); a_b=g['head'](img,st,tid,4,r)
    a=torch.tensor(np.random.default_rng(k).standard_normal(16*7).astype(np.float32)).reshape(1,16,7); dt=1/4
    with torch.no_grad():
        for i in range(4): a=a+dt*q.vel(img,st,Z['T'][tid:tid+1].float(),a,torch.full((1,),i*dt))
    amin,amax=np.asarray(Z['amin'],np.float32),np.asarray(Z['amax'],np.float32); a_t=(a[0].numpy()+1)/2*(amax-amin)+amin
    err.append(np.abs(a_b-a_t).max())
print('tsa',g['TSA'],'max |board - torch| over 5 random inputs',max(err))
