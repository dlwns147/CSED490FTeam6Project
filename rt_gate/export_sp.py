# Exports the spatial encoder for the Hailo compiler: CLIP ResNet-50 up to its 7x7 map, then the PCA to 64 channels as a 1x1 convolution, in the same form the head was trained on. Also saves calibration and test frames.
import torch,numpy as np,open_clip,av,glob
S='/SSD/dl_imp_vla'; O=S+'/dfc'; m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); v=m.visual
Z=np.load(f'{S}/feat/rn50sp_pca.npz'); P=torch.tensor(Z['P']); mu=torch.tensor(Z['mu'])
class Enc(torch.nn.Module):
    def __init__(s):
        super().__init__(); s.v=v; s.c=torch.nn.Conv2d(2048,64,1); s.c.weight.data=P.T[:,:,None,None].clone(); s.c.bias.data=-(mu@P)
    def forward(s,x): h=s.v.layer4(s.v.layer3(s.v.layer2(s.v.layer1(s.v.stem(x))))); return s.c(h)
e=Enc().eval(); x=torch.randn(2,3,224,224)
with torch.no_grad():
    y=e(x); h=v.layer4(v.layer3(v.layer2(v.layer1(v.stem(x))))).permute(0,2,3,1).reshape(2,49,2048); r=(h-mu)@P
print('conv form vs training form',float((y.permute(0,2,3,1).reshape(2,49,64)-r).abs().max()),'scale',float(r.std()))
torch.onnx.export(e,torch.zeros(1,3,224,224),O+'/rn50sp_raw.onnx',input_names=['input'],output_names=['output'],opset_version=13,dynamo=False)
# 2,048 frames spread over episodes and both cameras: 1,536 for calibration, 512 held out
keys=['observation.images.image','observation.images.image2']; rng=np.random.RandomState(0); F=[]
for k in keys:
    fs=sorted(glob.glob(f'{S}/data/lerobot_libero/videos/{k}/chunk-*/file-*.mp4'))
    for f in fs[::max(1,len(fs)//32)]:
        c=av.open(f); a=[fr.to_ndarray(format='rgb24') for i,fr in enumerate(c.decode(video=0)) if i%97==0]; c.close(); F+=a
idx=rng.permutation(len(F))[:2048]; F=np.stack([F[i] for i in idx]); print('frames',F.shape,flush=True)
t=torch.from_numpy(F).permute(0,3,1,2).float()/255; t=torch.nn.functional.interpolate(t,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
u=(t*255).round().byte().permute(0,2,3,1).numpy(); np.save(O+'/calib.npy',u[:1536]); np.save(O+'/test.npy',u[1536:])
mean=torch.tensor([0.48145466,0.4578275,0.40821073]).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711]).view(1,3,1,1)
with torch.no_grad(): ref=torch.cat([e(((torch.from_numpy(u[1536+i:1536+i+64]).permute(0,3,1,2).float()/255)-mean)/std) for i in range(0,512,64)])
np.save(O+'/test_ref.npy',ref.permute(0,2,3,1).numpy()); print('saved',ref.shape)
