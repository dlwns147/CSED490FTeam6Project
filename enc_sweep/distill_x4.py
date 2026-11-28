# Byte-budget distillation for the Hailo-8L: on this chip time per frame follows model bytes, so train a small student
# (CLIP RN50 stem..layer3, about 9.5M parameters) to output the big rn50x4 encoder's 7x7x64 PCA features directly.
# The x4 policy head can then run on the student's features without retraining.
#   python distill_x4.py cuda:2 [stride]   -> /SSD/dl_imp_vla/ckpt/x4d_student.pt and feat/x4d_pca.npz (identity)
import av,glob,sys,os,time,numpy as np,torch,torch.nn as nn
from enc import MEAN,STD
dev=sys.argv[1]; ST=int(sys.argv[2]) if len(sys.argv)>2 else 8; S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; torch.manual_seed(0)
keys=['observation.images.image','observation.images.image2']
T={k:np.load(f'{S}/feat/rn50x4_{k.split(".")[-1]}.npy',mmap_mode='r') for k in keys}   # (273465, 49, 64) fp16 targets
X,Y,VAL=[],[],[]; t0=time.time()
for k in keys:  # same frame order as embed_enc.py: files in order, every frame; keep every ST-th
    n=0
    for fn in sorted(glob.glob(f'{D}/videos/{k}/chunk-*/file-*.mp4')):
        c=av.open(fn); c.streams.video[0].thread_type='AUTO'
        for fr in c.decode(video=0):
            if n%ST==0:
                im=torch.from_numpy(fr.to_ndarray(format='rgb24')).permute(2,0,1)[None].float()/255
                im=nn.functional.interpolate(im,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
                X.append((im[0]*255).round().byte().numpy()); Y.append(np.asarray(T[k][n])); VAL.append((n//ST)%20==0)
            n+=1
        c.close()
    print(k,n,len(X),round(time.time()-t0),flush=True)
X=np.stack(X); Y=np.stack(Y).astype(np.float32); VAL=np.array(VAL); tr=np.where(~VAL)[0]; va=np.where(VAL)[0]; print('frames',X.shape,'val',len(va),flush=True)
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); v=m.visual
ARCH=sys.argv[4] if len(sys.argv)>4 else 'rn50l3'
class Student(nn.Module):
    def __init__(s):
        super().__init__(); s.v=v; s.h=nn.Sequential(nn.Conv2d(1024,256,1),nn.GELU(),nn.Conv2d(256,256,3,stride=2,padding=1),nn.GELU(),nn.Conv2d(256,64,1))
    def forward(s,x): return s.h(s.v.layer3(s.v.layer2(s.v.layer1(s.v.stem(x)))))
class StudentMN(nn.Module):  # MobileNetV2 backbone (fits in the chip's memory) + 1x1 head; CLIP-normalised input re-normalised to ImageNet
    def __init__(s):
        super().__init__(); import torchvision; s.f=torchvision.models.mobilenet_v2(weights='IMAGENET1K_V2').features; s.h=nn.Sequential(nn.Conv2d(1280,256,1),nn.GELU(),nn.Conv2d(256,64,1))
        s.register_buffer('a',torch.tensor(STD).view(1,3,1,1)/torch.tensor([0.229,0.224,0.225]).view(1,3,1,1)); s.register_buffer('b',(torch.tensor(MEAN)-torch.tensor([0.485,0.456,0.406])).view(1,3,1,1)/torch.tensor([0.229,0.224,0.225]).view(1,3,1,1))
    def forward(s,x): return s.h(s.f(x*s.a+s.b))
if ARCH=='mnv2': st=StudentMN().to(dev)
else: st=Student().to(dev); del st.v.layer4, st.v.attnpool
print('student params M',round(sum(p.numel() for p in st.parameters())/1e6,2),flush=True)
mean=torch.tensor(MEAN,device=dev).view(1,3,1,1); std=torch.tensor(STD,device=dev).view(1,3,1,1)
Yt=torch.from_numpy(Y); sc=Yt[tr].std().item()
AUG=float(os.environ.get('DISTILL_NOISE','0')); BLUR=float(os.environ.get('DISTILL_BLUR','0'))  # >0: denoising distillation, student sees noisy frames (std ~ U(0,AUG)), target = teacher on the clean frame
def run(ix,train=False):
    x=torch.from_numpy(X[ix]).to(dev).float()/255
    if train and BLUR>0:  # random Gaussian blur, sigma ~ U(0,BLUR) px, one sigma per batch (camera / motion blur)
        sg=float(np.random.rand()*BLUR)
        if sg>0.2:
            r=int(3*sg)+1; g=torch.exp(-torch.arange(-r,r+1,dtype=x.dtype,device=dev)**2/(2*sg**2)); g=g/g.sum()
            x=nn.functional.conv2d(nn.functional.pad(x,(r,r,0,0),mode='replicate'),g.view(1,1,1,-1).repeat(3,1,1,1),groups=3)
            x=nn.functional.conv2d(nn.functional.pad(x,(0,0,r,r),mode='replicate'),g.view(1,1,-1,1).repeat(3,1,1,1),groups=3)
    if train and AUG>0: x=(x+torch.rand(len(ix),1,1,1,device=dev)*AUG*torch.randn_like(x)).clamp(0,1)
    x=(x-mean)/std; return st(x).permute(0,2,3,1).reshape(len(ix),49,64), Yt[ix].to(dev)
EP=int(sys.argv[3]) if len(sys.argv)>3 else 12; B=128; it_ep=len(tr)//B; op=torch.optim.AdamW(st.parameters(),3e-4,weight_decay=1e-4); sch=torch.optim.lr_scheduler.OneCycleLR(op,3e-4,total_steps=EP*it_ep)
for ep in range(EP):
    st.train(); perm=np.random.permutation(tr)
    for i in range(it_ep):
        with torch.autocast('cuda',dtype=torch.bfloat16): p,y=run(perm[i*B:(i+1)*B],True); l=((p.float()-y)**2).mean()/sc**2
        op.zero_grad(); l.backward(); op.step(); sch.step()
    st.eval(); e=c=0
    with torch.no_grad():
        for i in range(0,len(va),256):
            p,y=run(va[i:i+256]); p=p.float(); e+=((p-y)**2).sum().item(); c+=((p*y).sum(-1)/(p.norm(dim=-1)*y.norm(dim=-1)+1e-9)).sum().item()
    print('epoch',ep,'train',round(l.item(),4),'val err/var',round(e/(len(va)*49*64)/sc**2,4),'val cos',round(c/(len(va)*49),4),round(time.time()-t0),flush=True)
OUTN=('x4d' if ARCH=='rn50l3' else 'x4dm')+('n' if AUG>0 else '')+('b' if BLUR>0 else '')+os.environ.get('DISTILL_TAG',''); torch.save(dict(sd=st.state_dict(),scale=sc,stride=ST,arch=ARCH),f'{S}/ckpt/{OUTN}_student.pt'); np.savez(f'{S}/feat/{OUTN}_pca.npz',P=np.eye(64,dtype=np.float32),mu=np.zeros(64,dtype=np.float32)); print('saved')
