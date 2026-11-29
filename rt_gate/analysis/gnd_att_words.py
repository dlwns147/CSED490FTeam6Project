# Does the tsa attention depend on the words? Same frames, all 10 Object instructions: mean JS divergence between the attention maps,
# and where the attention mass sits (top cells)
import numpy as np,torch,glob,sys,os,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
from libero.libero import benchmark
B=benchmark.get_benchmark_dict()['libero_object'](); dev='cuda:0'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): T=torch.nn.functional.normalize(m.encode_text(tok([B.get_task(t).language for t in range(10)]).to(dev)).float(),dim=-1)
F=np.concatenate([np.load(f)['F'][::10] for f in sorted(glob.glob(sys.argv[1]))])
for ck in sys.argv[2:]:
    C=torch.load(f'/SSD/dl_imp_vla/ckpt/{ck}',weights_only=False,map_location='cpu'); p=SpPolicy(H=16,w=C.get('w',1024),blocks=C.get('blocks',4),tsa=1); p.load_state_dict(C['sd']); p.to(dev).eval()
    img=torch.tensor(F,device=dev).float()/C['Is']
    with torch.no_grad():
        A=torch.stack([((p.tq(p.txt(T[t:t+1]))[:,None,None,:]*p.tk(img)).sum(-1)/8.0).softmax(-1)[:,0] for t in range(10)])  # (10,N,49)
    Mn=A.mean(0,keepdim=True); kl=lambda a,b:(a*(torch.log(a+1e-9)-torch.log(b+1e-9))).sum(-1)
    js=(kl(A,Mn)).mean().item(); avg=A.mean((0,1)).reshape(7,7).cpu().numpy()
    print(ck,'mean JS-to-mean across instructions %.4f nats'%js,'| average map (rows top->bottom):'); print((avg*100).round(1))
