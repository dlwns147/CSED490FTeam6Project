# Mechanism probe (P-GND): how much of the tsa head's agentview attention falls on the target object's 3x3 cell neighbourhood
import numpy as np,torch,glob,sys,os,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
from libero.libero import benchmark
B=benchmark.get_benchmark_dict()['libero_object'](); dev='cuda:0'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
def txt(t):
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok([B.get_task(t).language]).to(dev)).float(),dim=-1)
gc=torch.stack(torch.meshgrid((torch.arange(7)+.5)/7,(torch.arange(7)+.5)/7,indexing='ij'),-1).reshape(49,2).to(dev)
def run(ck,files):
    C=torch.load(f'/SSD/dl_imp_vla/ckpt/{ck}',weights_only=False,map_location='cpu'); p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0)); p.load_state_dict(C['sd']); p.to(dev).eval()
    M=[];E=[];D=[]
    for f in files:
        z=np.load(f); t=int(z['task']); img=torch.tensor(z['F'],device=dev).float()/C['Is']; tg=torch.tensor(z['tg'],device=dev)
        with torch.no_grad():
            c=p.txt(txt(t)).expand(len(img),-1); q=p.tq(c)[:,None,None,:]; att=((q*p.tk(img)).sum(-1)/8.0).softmax(-1)[:,0]  # (N,49) agentview
        cell=(tg*7).floor().clamp(0,6); d=(gc*7-.5)[None]-cell[:,None]; near=(d.abs().max(-1).values<=1).float()  # 3x3 neighbourhood
        M.append((att*near).sum(-1).cpu()); E.append((-(att*torch.log(att+1e-9)).sum(-1)).cpu()); D.append(((att@gc-tg).norm(dim=-1)*7).cpu())
    M,E,D=[torch.cat(x) for x in (M,E,D)]; return M.mean().item(),E.mean().item(),D.mean().item()
files=sorted(glob.glob(sys.argv[1]))
z=[np.load(f) for f in files]; tgall=np.concatenate([x['tg'] for x in z]); cell=np.floor(tgall*7).clip(0,6)
nb=np.mean([((np.abs(np.arange(7)[:,None]-c[0])<=1)&(np.abs(np.arange(7)[None]-c[1])<=1)).sum()/49 for c in cell])
print(f'frames {len(tgall)}; uniform-attention mass on target 3x3 = {nb:.3f}')
for ck in sys.argv[2:]: print(ck, 'mass on target 3x3 %.3f | entropy %.2f nats (uniform 3.89) | attention-centroid distance to target %.2f cells'%run(ck,files))
