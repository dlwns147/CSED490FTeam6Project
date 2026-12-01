# P-REACH (proposed 2026-12-01 23:3x, Codex round 21 pending): action-level identity probe with zero rollouts. On dumped fresh reset frames
# (both views + state + object positions, sim float features), query a head's planned chunk under instruction A and under instruction B and
# score where the planned xy reach points: cos(reach, named - ee) - cos(reach, other - ee). Frames where the two objects' directions from the
# end effector differ by < 30 deg are excluded by geometry before any query. argv: frame dir, head ckpt[,ckpt...], [K steps]
import glob,sys,os,json,numpy as np,torch,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
G=sys.argv[1]; CKS=sys.argv[2].split(','); K=int(sys.argv[3]) if len(sys.argv)>3 else 8; dev='cuda:0'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer('RN50')
def txt(n):
    s='pick up the '+n.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok([s]).to(dev)).float(),dim=-1)
cos=lambda u,v:float(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-9))
FR=[]
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); A,B=str(z['A']),str(z['B']); st=z['state'].astype(np.float32); ee=st[:2]; pos={n:z['pos'][i][:2] for i,n in enumerate(names)}
    ang=np.degrees(np.arccos(np.clip(cos(pos[A]-ee,pos[B]-ee),-1,1)))
    FR.append(dict(f=f,t=int(f.split('_t')[1].split('_')[0]),swap=str(z['swap']),A=A,B=B,ee=ee,pos=pos,ang=ang,Fb=z['Fboth'].astype(np.float32),st=st))
ok=[d for d in FR if d['ang']>=30]; print('frames',len(FR),'eligible (A/B directions >= 30 deg apart)',len(ok),'by layout',{s:sum(d['swap']==s for d in ok) for s in '01'},flush=True)
TX={}
OUT={}
for CK in CKS:
    C=torch.load(f'/SSD/dl_imp_vla/ckpt/{CK}',weights_only=False,map_location='cpu')
    p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',8)).eval(); p.load_state_dict(C['sd']); p.to(dev)
    sm,ss=torch.tensor(C['smean']).float().to(dev),torch.tensor(C['sstd']).float().to(dev); amin,amax=np.asarray(C['amin'])[:2],np.asarray(C['amax'])[:2]
    def reach(d,n):
        if n not in TX: TX[n]=txt(n)
        img=torch.tensor(np.stack([d['Fb'],d['Fb']])[None],device=dev); S_=((torch.tensor(d['st'],device=dev)-sm)/ss)[None,None].repeat(1,2,1); out=[]
        for k in range(8):
            torch.manual_seed(7000+k)
            with torch.no_grad(): out.append(p.act(img,S_,TX[n],steps=4)[0,:K,:2].cpu().numpy())
        a=np.mean(out,0); return ((a+1)/2*(amax-amin)+amin).sum(0)  # summed planned xy displacement over K steps (env action units)
    rows=[]
    for d in ok:
        rA,rB=reach(d,d['A']),reach(d,d['B']); uA,uB=d['pos'][d['A']]-d['ee'],d['pos'][d['B']]-d['ee']
        sA=cos(rA,uA)-cos(rA,uB); sB=cos(rB,uB)-cos(rB,uA)
        rows.append(dict(t=d['t'],swap=d['swap'],sA=sA,sB=sB,named=(sA+sB)/2,same=cos(rA,rB),mag=float((np.linalg.norm(rA)+np.linalg.norm(rB))/2)))
    OUT[CK]=rows
rng=np.random.default_rng(20261201); tasks=sorted({d['t'] for d in ok}); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def ci(rows,key,sw,ref=None):
    by={t:[r[key] for r in rows if r['t']==t and r['swap']==sw] for t in tasks}
    rb={t:[r[key] for r in ref if r['t']==t and r['swap']==sw] for t in tasks} if ref else None
    pt=np.mean(sum(by.values(),[]))-(np.mean(sum(rb.values(),[])) if ref else 0)
    bs=[np.mean(sum((by[tasks[i]] for i in dr),[]))-(np.mean(sum((rb[tasks[i]] for i in dr),[])) if ref else 0) for dr in draws]
    return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
for CK,rows in OUT.items():
    for sw in '01':
        print(CK,'layout',sw,'named-reach index',ci(rows,'named',sw),'| name A %.3f name B %.3f | cos(reach_A, reach_B) %.3f | |reach| %.4f'%(np.mean([r['sA'] for r in rows if r['swap']==sw]),np.mean([r['sB'] for r in rows if r['swap']==sw]),np.mean([r['same'] for r in rows if r['swap']==sw]),np.mean([r['mag'] for r in rows if r['swap']==sw])))
if len(CKS)>=2:
    for sw in '01': print('%s - %s layout %s'%(CKS[-1],CKS[-2],sw),ci(OUT[CKS[-1]],'named',sw,OUT[CKS[-2]]))
json.dump({k:v for k,v in OUT.items()},open(f'{G}/p_reach_{K}.json','w'))
