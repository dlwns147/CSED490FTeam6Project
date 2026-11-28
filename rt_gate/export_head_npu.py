# P-Q2 step 1 (QUEUE 2026-11-26 23:45): the flow head's 4 Euler steps unrolled into one graph for the Hailo-8L.
# Inputs (computed on the CPU): h0 = fixed input projection of image keypoints + state (w), a = flow noise (112), F = per-task FiLM vectors
# (blocks x 2w, constant per instruction). Output: the normalised 16 x 7 chunk. Writes ONNX + a calibration / test set, and checks the
# unrolled module against the training-side policy (same weights, same noise).
#   python export_head_npu.py ckpt.pt OUTDIR
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
from train_sp import SpPolicy; import open_clip
ck,OUT=sys.argv[1],sys.argv[2]; S='/SSD/dl_imp_vla'; C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu'); W=C.get('w',1024); NB=C.get('blocks',4)
p=SpPolicy(H=16,w=W,blocks=NB).eval(); p.load_state_dict(C['sd']); H,A=16,7; NF=4
nfix=p.inp.in_features-(H*A+64)
class HeadNPU(nn.Module):
    def __init__(s):
        super().__init__(); Wi=p.inp.weight.data; s.Wa=nn.Linear(H*A,W,bias=False); s.Wa.weight.data=Wi[:,nfix:nfix+H*A].clone()
        k=torch.arange(32).float(); E=[]; We=Wi[:,nfix+H*A:]
        for i in range(NF):
            t=torch.tensor(i/NF); e=torch.cat([torch.sin(t*2**(k/4)*3),torch.cos(t*2**(k/4)*3)]); E.append(We@e)
        s.register_buffer('C',torch.stack(E)); s.blocks=p.b; s.out=p.out
    def forward(s,h0,a,F):
        for i in range(NF):
            h=h0+s.Wa(a)+s.C[i]
            for j,b in enumerate(s.blocks):
                g=F[:,j*2*W:j*2*W+W]; bb=F[:,j*2*W+W:(j+1)*2*W]; h=h+b.b(nn.functional.gelu(b.a(b.n(h))*(1+g)+bb))
            a=a+(1.0/NF)*s.out(h)
        return a
M=HeadNPU().eval()
def pieces(img,st,txt):
    # the CPU-side part: h0 (keypoints + state through the fixed rows of the input projection, plus bias) and FiLM vectors F
    with torch.no_grad():
        f=torch.cat([p.cam(img).reshape(img.shape[0],-1),p.state(st.reshape(st.shape[0],-1))],-1)
        c=p.txt(txt); F=torch.cat([b.f(c) for b in p.b],-1)
        return f@p.inp.weight[:,:nfix].T+p.inp.bias,F
LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); tok=open_clip.get_tokenizer('RN50')
sm,ss=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd')]; Is=float(C['Is']); torch.manual_seed(0)
H0=[];AA=[];FF=[];REF=[]
for f in sorted(glob.glob(f'{S}/turbo_ft/dagger_r3/*.npz'))[2::4]:
    z=np.load(f); ii=np.arange(0,min(len(z['ep']),400),8); prev=np.maximum(ii-1,0); h=np.stack([ii,prev],1)
    with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]])).float(),dim=-1).repeat(len(ii),1)
    img=torch.tensor(z['F'],dtype=torch.float32)[h]/Is; st=(torch.tensor(z['st'])[h]-sm)/ss; h0,F=pieces(img,st,txt); a=torch.randn(len(ii),H*A)
    with torch.no_grad():
        x=a.reshape(-1,H,A).clone()
        for i in range(NF): x=x+(1/NF)*p.vel(img,st,txt,x,torch.full((len(ii),),i/NF))
    H0.append(h0);AA.append(a);FF.append(F);REF.append(x.reshape(len(ii),-1))
H0,AA,FF,REF=map(torch.cat,(H0,AA,FF,REF))
with torch.no_grad(): Y=M(H0,AA,FF)
print('samples',len(H0),'unrolled vs policy max abs diff',float((Y-REF).abs().max()),'scale',float(REF.abs().mean()),flush=True)
os.makedirs(OUT,exist_ok=True); np.savez(f'{OUT}/calib.npz',h0=H0.numpy(),a=AA.numpy(),F=FF.numpy(),ref=Y.numpy())
torch.onnx.export(M,(H0[:1],AA[:1],FF[:1]),f'{OUT}/head_raw.onnx',input_names=['h0','a','F'],output_names=['chunk'],opset_version=13)
print('onnx written',f'{OUT}/head_raw.onnx',flush=True)
