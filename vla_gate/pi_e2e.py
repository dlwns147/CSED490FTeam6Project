# Times the whole NPU + CPU policy on the Pi: two real NPU embeddings, calibration, then the flow-matching head. Also logs PMIC power.
import sys,time,json,os,subprocess as sp,re,threading,numpy as np,torch
sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt')); from common import Policy
from npu_client import NPU
torch.set_num_threads(int(sys.argv[1])); steps=int(sys.argv[2])
C=torch.load(os.path.expanduser('~/llm_cost/vla_rt/gate_RN50_flow_s0.pt'),weights_only=False,map_location='cpu'); p=Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode']).eval(); p.load_state_dict(C['sd'])
Mp=np.load(os.path.expanduser('~/llm_cost/vla_rt/npu_map.npz')); npu=NPU(); P=sum(x.numel() for x in p.parameters())
Im,Is=C['Imean'].numpy(),C['Istd'].numpy(); txt=torch.nn.functional.normalize(C['T'][:1],dim=-1)
frames=[np.random.randint(0,255,(224,224,3),dtype=np.uint8) for _ in range(2)]
W=[];stop=False
def sampler():
    while not stop:
        t=sp.run(['vcgencmd','pmic_read_adc'],capture_output=True,text=True).stdout;A={};V={}
        for l in t.splitlines():
            m=re.match(r'\s*(\S+)_([AV]) \S+=([\d.]+)',l)
            if m: (A if m[2]=='A' else V)[m[1]]=float(m[3])
        W.append(sum(A[k]*V[k] for k in A if k in V)); time.sleep(.5)
th=threading.Thread(target=sampler,daemon=True); th.start(); T=[];Tn=[];Th=[]; hist=None; t00=time.time()
with torch.inference_mode():
    while time.time()-t00<40:
        t0=time.time(); e=[npu.embed(f) for f in frames]; t1=time.time()
        v=np.stack([(((x-Mp['mE'])/Mp['Sd'])@Mp['W']+Mp['mT']-Im)/Is for x in e]); I=torch.tensor(v,dtype=torch.float32)[None]; I=torch.stack([I[:,0],I[:,1]],1)[None,0:1]
        img=torch.stack([I[0],I[0]],1); st=torch.zeros(1,2,8); t2=time.time()
        a=torch.randn(1,p.H,p.A); dt=1/steps
        for i in range(steps): a=a+dt*p.vel(img,st,txt,a,torch.full((1,),i*dt))
        t3=time.time(); T.append(t3-t0);Tn.append(t1-t0);Th.append(t3-t2)
stop=True; th.join()
print(json.dumps(dict(threads=sys.argv[1],flow_steps=steps,params_M=round(P/1e6,1),runs=len(T),total_ms=round(1e3*np.median(T),1),npu_two_frames_ms=round(1e3*np.median(Tn),1),head_ms=round(1e3*np.median(Th),1),host_W=round(float(np.mean(W)),2))))
