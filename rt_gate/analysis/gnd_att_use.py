# Does the action head use the attended feature? (P-GND, 2026-11-29) On held-out probe frames, the head's action chunk is computed with the
# agentview attention forced to (i) the true target map and (ii) a map at a different place (the target cell mirrored left-right),
# with identical flow noise. Reported: the change in the first-8-step xy motion vs. the spread between flow-noise samples.
import numpy as np,torch,glob,sys,os,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy,gnd_map
from libero.libero import benchmark
B=benchmark.get_benchmark_dict()['libero_object'](); dev='cuda:0'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): TX=torch.nn.functional.normalize(m.encode_text(tok([B.get_task(t).language for t in range(10)]).to(dev)).float(),dim=-1)
ck=sys.argv[2]; C=torch.load(f'/SSD/dl_imp_vla/ckpt/{ck}',weights_only=False,map_location='cpu'); p=SpPolicy(H=16,w=C.get('w',1024),blocks=C.get('blocks',4),tsa=1); p.load_state_dict(C['sd']); p.to(dev).eval()
sm,ss=[torch.tensor(np.asarray(C[k]),device=dev).float() for k in ('smean','sstd')]
D=[];S=[]
for f in sorted(glob.glob(sys.argv[1])):
    z=np.load(f); t=int(z['task']); idx=np.arange(1,len(z['F']),7)
    img=torch.tensor(np.stack([z['F'][idx],z['F'][idx-1]],1),device=dev).float()/C['Is']; st=(torch.tensor(np.stack([z['st'][idx],z['st'][idx-1]],1),device=dev)-sm)/ss
    tg=torch.tensor(z['tg'][idx],device=dev); tgm=tg.clone(); tgm[:,1]=1-tgm[:,1]
    def act(mp,seed):
        p.att_override=torch.stack([mp,mp],1); g=torch.Generator(device=dev).manual_seed(seed)
        a=torch.randn(len(img),16,7,device=dev,generator=g); dt=0.25
        with torch.no_grad():
            for i in range(4): a=a+dt*p.vel(img,st,TX[t:t+1].expand(len(img),-1),a,torch.full((len(img),),i*dt,device=dev))
        return a[:,:8,:2].sum(1)
    a1=act(gnd_map(tg),0); a2=act(gnd_map(tgm),0); a3=act(gnd_map(tg),1)
    keep=(tg[:,1]-0.5).abs()>0.15   # mirrored map is a different place
    D.append((a1-a2).norm(dim=-1)[keep].cpu()); S.append((a1-a3).norm(dim=-1)[keep].cpu())
p.att_override=None; D,S=torch.cat(D),torch.cat(S)
print(ck,'frames',len(D),'| median |delta xy| target-map vs mirrored-map %.4f | between flow-noise samples %.4f | ratio %.2f'%(D.median(),S.median(),D.median()/S.median()))
