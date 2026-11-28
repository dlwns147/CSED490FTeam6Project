# Fine-tune the spatial flow policy on its own successful moving-object episodes (filtered behaviour cloning,
# i.e. one round of RL with a 0/1 reward). Each batch mixes the original demonstrations with the kept episodes.
#   python selfimit.py --recs '/SSD/dl_imp_vla/si/r1/*.npz' --out si_r1.pt
import os,sys,glob,argparse,time,json,numpy as np,pandas as pd,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
a=argparse.ArgumentParser(); a.add_argument('--recs'); a.add_argument('--out'); a.add_argument('--init',default='sp_RN50_flow_s0.pt'); a.add_argument('--iters',type=int,default=10000)
a.add_argument('--lr',type=float,default=1e-4); a.add_argument('--mix',type=float,default=0.5); a.add_argument('--dev',default='cuda:0'); a.add_argument('--all',type=int,default=0); a.add_argument('--vsel',default=''); a.add_argument('--vmax',type=float,default=1e9); a.add_argument('--keep',default=''); a.add_argument('--adv',type=int,default=0); a.add_argument('--maxkeep',type=int,default=0); a.add_argument('--hgap',type=int,default=1); a.add_argument('--seed',type=int,default=0); a.add_argument('--rtc',type=int,default=0); a.add_argument('--demo_feat',default=''); A=a.parse_args()
S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; dev=A.dev; H,K=16,2; torch.manual_seed(A.seed); np.random.seed(A.seed)
C=torch.load(f'{S}/ckpt/{A.init}',weights_only=False,map_location='cpu'); Is=C['Is']; smean,sstd,amin,amax=[np.asarray(C[k],dtype=np.float32) for k in ['smean','sstd','amin','amax']]
nrm_s=lambda x:(x-smean)/sstd; nrm_a=lambda x:np.clip(2*(x-amin)/(amax-amin+1e-6)-1,-1,1)
# original demonstrations (same indexing as train_sp.py)
df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
ep=df['episode_index'].values; end={e:np.where(ep==e)[0].max() for e in np.unique(ep)}
def pack(F,st,ac,fi,endi,ti): return dict(F=F,st=torch.tensor(nrm_s(st),device=dev),ac=torch.tensor(nrm_a(ac),device=dev),fi=torch.tensor(fi,device=dev),end=torch.tensor(endi,device=dev),ti=torch.tensor(ti,device=dev))
FE=A.demo_feat or C.get('feat','rn50sp'); G=C.get('grid',7); print('encoder',FE,'grid',G,flush=True)  # --demo_feat: demo features from another encoder (a student uses its teacher's)
O=pack(torch.from_numpy(np.stack([np.load(f'{S}/feat/{FE}_image.npy'),np.load(f'{S}/feat/{FE}_image2.npy')],1)).to(dev),np.stack(df['observation.state'].values).astype(np.float32),
       np.stack(df['action'].values).astype(np.float32),df['frame_index'].values,np.array([end[e] for e in ep]),df['task_index'].values)
# kept episodes from the recordings; task ids map through the task description
tasks=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(tasks.index); tid={n:i for i,n in enumerate(names)}
import json,collections; P=collections.defaultdict(lambda:[0,0])
for f in glob.glob(A.recs.replace('.npz','.json')):
    J=json.load(open(f))
    for r in J['rows']: P[(J['desc'],r['v'])][0]+=r['ok']; P[(J['desc'],r['v'])][1]+=1
Fs,Ss,As,FI,EN,TI,W=[],[],[],[],[],[],[]; n0=0; kept=tot=0
KS=None
if A.keep: KS=set((f,int(e)) for f,e in json.load(open(A.keep)))  # --keep list.json: [[npz path, episode], ...] - train only on these (still subject to the success / speed filters)
if A.maxkeep:  # keep a random subset of A.maxkeep eligible episodes (to match episode counts across ablations)
    el=[]
    for f in sorted(glob.glob(A.recs)):
        z=np.load(f); J=json.load(open(f.replace('.npz','.json'))); vv={r['ep']:r['v'] for r in J['rows']}
        el+=[(f,int(e)) for e in np.unique(z['ep']) if (z['ok'][e] or A.all) and not (A.vsel=='still' and vv[e]>0 or A.vsel=='moving' and vv[e]==0) and vv[e]<=A.vmax]
    KS=set(el[i] for i in np.random.RandomState(0).permutation(len(el))[:A.maxkeep])
for f in sorted(glob.glob(A.recs)):
    z=np.load(f); J=__import__('json').load(open(f.replace('.npz','.json'))); desc=J['desc']; vv={r['ep']:r['v'] for r in J['rows']}
    for e in np.unique(z['ep']):
        tot+=1
        if not (z['ok'][e] or A.all): continue
        if A.vsel=='still' and vv[e]>0 or A.vsel=='moving' and vv[e]==0 or vv[e]>A.vmax: continue  # --vmax v: drop episodes faster than v cm/s
        if KS is not None and (f,int(e)) not in KS: continue  # ablation: which kept episodes matter
        m=np.where(z['ep']==e)[0]; L=len(m); kept+=1
        Fs.append(z['F'][m]); Ss.append(z['st'][m]); As.append(z['act'][m]); FI.append(np.arange(L)); EN.append(np.full(L,n0+L-1)); TI.append(np.full(L,tid[desc])); n0+=L
        b=P[(desc,vv[e])]; W.append(np.full(L,1-b[0]/b[1] if A.adv else 1.0))
print(f'kept {kept}/{tot} episodes, {n0} steps',flush=True)
N=pack(torch.from_numpy(np.concatenate(Fs)).to(dev),np.concatenate(Ss),np.concatenate(As),np.concatenate(FI),np.concatenate(EN),np.concatenate(TI))
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): T=nn.functional.normalize(m.encode_text(tok(names).to(dev)).float(),dim=-1)
del m
Wn=torch.tensor(np.concatenate(W),device=dev,dtype=torch.float32)+1e-6
def batch(Dd,n):
    ix=torch.multinomial(Wn,n,replacement=True) if (Dd is N and A.adv) else torch.randint(0,len(Dd['fi']),(n,),device=dev); h=torch.stack([ix-torch.clamp(Dd['fi'][ix],max=k*A.hgap) for k in range(K)],1)  # older frame A.hgap steps back
    fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),Dd['end'][ix][:,None]); return Dd['F'][h].float()/Is,Dd['st'][h],T[Dd['ti'][ix]],Dd['ac'][fut]
p=SpPolicy()
if G!=7: y_,x_=torch.meshgrid(torch.linspace(-1,1,G),torch.linspace(-1,1,G),indexing='ij'); p.xy=torch.stack([x_.flatten(),y_.flatten()],-1)
p.load_state_dict(C['sd'])
if A.rtc:  # training-time RTC: simulated delay d ~ U{0..A.rtc}, committed prefix given clean, loss on the rest
    sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); from rtc_mod import add_mask; add_mask(p,H)
p=p.to(dev); op=torch.optim.AdamW(p.parameters(),A.lr,weight_decay=1e-4); sc=torch.optim.lr_scheduler.CosineAnnealingLR(op,A.iters); t0=time.time()
nb=int(512*A.mix)
for it in range(A.iters):
    xs=[batch(N,nb),batch(O,512-nb)] if nb<512 else [batch(N,512)]; im,s,t,y=[torch.cat(z) for z in zip(*xs)]
    tt=torch.rand(len(y),device=dev); n=torch.randn_like(y); x=n+(y-n)*tt[:,None,None]
    if A.rtc:
        dd=torch.randint(0,A.rtc+1,(len(y),),device=dev); mk=(torch.arange(H,device=dev)[None]<dd[:,None]).float(); x=torch.where(mk[...,None]>0,y,x); p.inp.mask=mk
        lw=(1-mk)[...,None]; l=(((p.vel(im,s,t,x,tt)-(y-n))**2)*lw).sum()/(lw.sum()*y.shape[-1]+1e-6)
    else: l=((p.vel(im,s,t,x,tt)-(y-n))**2).mean()
    op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step()
    if it%2000==0 or it==A.iters-1: print(it,round(l.item(),4),round(time.time()-t0),flush=True)
C2=dict(C); C2['sd']=p.state_dict(); C2['rtc']=A.rtc; C2['selfimit']=dict(vars(A),kept=kept,tot=tot,steps=n0); torch.save(C2,f'{S}/ckpt/{A.out}'); print('saved',A.out)
