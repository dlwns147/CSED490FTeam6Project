# Encoder variants for the speed-vs-size sweep. Each maps a CLIP-normalised image to a G x G grid of C channels;
# a per-variant PCA (fitted on LIBERO frames) then brings C down to 64, as for the original rn50sp.
import torch,open_clip
V={'rn50x4h':('RN50x4',448,4,14),'rn50sp':('RN50',224,4,7),'rn50l3':('RN50',224,3,14),'rn50s160':('RN50',160,4,5),'rn50x4':('RN50x4',224,4,7),'x4d':('RN50',224,'x4d',7),'mnv2':('mnv2',224,'tv',7),'r18':('r18',224,'tv',7),'x4dm':('RN50',224,'x4dm',7),'x4dn':('RN50',224,'x4d',7),'x4dn3':('RN50',224,'x4d',7),'x4dnb3':('RN50',224,'x4d',7),'x4dnb1':('RN50',224,'x4d',7)}   # mnv2/r18: standard small ImageNet encoders (baselines)   # clip model, input size, last layer, grid
def trunk(name,dev):
    clip,size,last,G=V[name]
    if last=='tv':  # torchvision ImageNet backbone; inputs arrive CLIP-normalised, so re-normalise inside
        import torchvision,torch.nn as nn
        net=torchvision.models.mobilenet_v2(weights='IMAGENET1K_V2').features if clip=='mnv2' else nn.Sequential(*list(torchvision.models.resnet18(weights='IMAGENET1K_V1').children())[:-2])
        net=net.to(dev).eval(); cm=torch.tensor(MEAN,device=dev).view(1,3,1,1); cs=torch.tensor(STD,device=dev).view(1,3,1,1)
        im=torch.tensor([0.485,0.456,0.406],device=dev).view(1,3,1,1); isd=torch.tensor([0.229,0.224,0.225],device=dev).view(1,3,1,1)
        holder=nn.Module(); holder.net=net
        return (lambda x: net((x*cs+cm-im)/isd)),size,G,holder
    clip,size,last,G=V[name]; m,_,_=open_clip.create_model_and_transforms(clip,pretrained='openai',device=dev); v=m.visual.eval()
    if last=='x4dm':  # distilled MobileNetV2 student (distill_x4.py ... mnv2) -> rn50x4's 7x7x64 PCA features
        import torchvision,torch.nn as nn
        f=torchvision.models.mobilenet_v2(weights=None).features; h=nn.Sequential(nn.Conv2d(1280,256,1),nn.GELU(),nn.Conv2d(256,64,1))
        sd=torch.load('/SSD/dl_imp_vla/ckpt/x4dm_student.pt',map_location='cpu')['sd']; f.load_state_dict({k[2:]:w for k,w in sd.items() if k.startswith('f.')}); h.load_state_dict({k[2:]:w for k,w in sd.items() if k.startswith('h.')})
        a,b=sd['a'].to(dev),sd['b'].to(dev); holder=nn.Module(); holder.f=f.to(dev).eval().requires_grad_(False); holder.h=h.to(dev).eval().requires_grad_(False)
        return (lambda x: holder.h(holder.f(x*a+b))),size,G,holder
    if last=='x4d':  # distilled student (distill_x4.py): RN50 stem..layer3 + small head -> rn50x4's 7x7x64 PCA features
        import torch.nn as nn
        h=nn.Sequential(nn.Conv2d(1024,256,1),nn.GELU(),nn.Conv2d(256,256,3,stride=2,padding=1),nn.GELU(),nn.Conv2d(256,64,1)).to(dev)
        sd=torch.load(f'/SSD/dl_imp_vla/ckpt/{name}_student.pt',map_location=dev)['sd']; h.load_state_dict({k[2:]:w for k,w in sd.items() if k.startswith('h.')})
        v.load_state_dict({k[2:]:w for k,w in sd.items() if k.startswith('v.')},strict=False); h.eval().requires_grad_(False); m.x4d_head=h
        return (lambda x: h(v.layer3(v.layer2(v.layer1(v.stem(x)))))),size,G,m
    def f(x):
        h=v.layer1(v.stem(x)); h=v.layer3(v.layer2(h))
        return v.layer4(h) if last==4 else h
    return f,size,G,m
MEAN=[0.48145466,0.4578275,0.40821073]; STD=[0.26862954,0.26130258,0.27577711]
