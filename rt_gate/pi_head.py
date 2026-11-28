# Times one head evaluation on the Pi three ways: PyTorch FP32, NumPy FP32 and the raw memory-read floor, to see how much of the head's 44 ms per step is real work.
import sys,os,time,json,numpy as np
sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_pkgs')); sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt'))
import torch; from common import Policy
T=int(sys.argv[1]); torch.set_num_threads(T); p=Policy(dim=1024,hist=2,H=16,mode='flow',views=2).eval(); n=sum(x.numel() for x in p.parameters())
img=torch.randn(1,2,2,1024); st=torch.randn(1,2,8); txt=torch.randn(1,1024); a=torch.randn(1,16,7); t=torch.zeros(1); R={}
def tm(f,k=30):
    f(); f(); L=[]
    for _ in range(k):
        c=time.perf_counter(); f(); L.append(time.perf_counter()-c)
    return round(1e3*float(np.median(L)),2)
with torch.inference_mode():
    R['torch_vel_ms']=tm(lambda:p.vel(img,st,txt,a,t))
    W=[(k,tuple(v.shape)) for k,v in p.named_parameters() if v.dim()==2]; R['biggest']=sorted(W,key=lambda x:-x[1][0]*x[1][1])[:3]
    Ws=[v.numpy().copy() for k,v in p.named_parameters() if v.dim()==2]
    xs=[np.random.randn(1,w.shape[1]).astype(np.float32) for w in Ws]
    R['numpy_all_mats_ms']=tm(lambda:[x@w.T for x,w in zip(xs,Ws)])
    Wt=[np.ascontiguousarray(w.T) for w in Ws]
    R['numpy_all_mats_T_ms']=tm(lambda:[x@w for x,w in zip(xs,Wt)])
    R['torch_all_mats_ms']=tm(lambda:[torch.nn.functional.linear(torch.from_numpy(x),torch.from_numpy(w)) for x,w in zip(xs,Ws)])
    big=np.concatenate([w.ravel() for w in Ws]); R['read_all_ms']=tm(lambda:big.sum())
R['params_M']=round(n/1e6,2); R['mb']=round(big.nbytes/1e6,1); R['threads']=T; R['torch']=torch.__version__; print(json.dumps(R))
