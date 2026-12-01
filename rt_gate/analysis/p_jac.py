# P-JAC (QUEUE 2026-12-01, codex-4 diagnostic): does int8 (Hailo HEF) change the heads' feedback response more than their mean action?
# Input: g320/pair_t*.npz (per feat() call: HEF features, float features, robot state; calls come in (o1, o0) pairs per decision) and the
# matching json (task description). For each head and decision i, the same seeded flow noise is used for the HEF and float inputs:
#   e_A = ||a_q,i - a_f,i||;  e_J = ||(a_q,i+1 - a_q,i) - (a_f,i+1 - a_f,i)|| / (||z_f,i+1 - z_f,i|| + eps)   (normalised actions, first 8 steps)
# Head score = median over tasks of each task's 90th percentile. Gate: Spearman(e_J, loss) >= 0.8, every affected head's e_J above both
# stable heads', and e_A failing at least one of the two.
import os,sys,glob,json,numpy as np,torch
from scipy.stats import spearmanr
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'
from train_sp import SpPolicy; import open_clip
dev='cuda:0'; S='/SSD/dl_imp_vla'; G=sys.argv[1] if len(sys.argv)>1 else f'{S}/rt/g320'
HEADS={'hyb':'t2_l10_dagger3hyb.pt','mix':'t2_l10_dagger3mix.pt','hybqat':'t2_l10_dagger3hybqat.pt','lr':'t2_l10_dagger3lr.pt','bcvp':'t2_l10_dagger3bcvp.pt'}
LOSS={'hyb':9,'mix':8,'hybqat':6,'bcvp':2,'lr':0}   # fixed in the pre-registration
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer('RN50')
def txt(desc):
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok([desc]).to(dev)).float(),dim=-1)
data=[]
for f in sorted(glob.glob(f'{G}/pair_t*.npz')):
    z=np.load(f); d=json.load(open(f[:-4]+'.json')); n=len(z['hef'])//2*2
    hq,hf,st=z['hef'][:n].astype(np.float32),z['flt'][:n].astype(np.float32),z['state'][:n].astype(np.float32)
    # decisions: (o1, o0) pairs; episode boundary where the hand jumps > 10 cm between consecutive decisions
    q1,q0,f1,f0,s1,s0=hq[0::2],hq[1::2],hf[0::2],hf[1::2],st[0::2],st[1::2]
    ep=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s1[:,:3],axis=0),axis=1)>0.10)])
    data.append(dict(task=d['args']['task'],desc=d['desc'],q1=q1,q0=q0,f1=f1,f0=f0,s1=s1,s0=s0,ep=ep))
print('decisions',sum(len(x['q1']) for x in data),'tasks',len(data),flush=True)
res={}
for hn,ck in HEADS.items():
    C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu')
    p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',8)).eval(); p.load_state_dict(C['sd']); p.to(dev)
    sm,ss=torch.tensor(C['smean']).float().to(dev),torch.tensor(C['sstd']).float().to(dev)
    eA,eJ=[],[]
    for x in data:
        T=txt(x['desc'])
        def act(F1,F0):
            out=[]
            for i in range(len(F1)):
                img=torch.tensor(np.stack([F1[i],F0[i]])[None],device=dev); S_=torch.stack([(torch.tensor(x['s1'][i],device=dev)-sm)/ss,(torch.tensor(x['s0'][i],device=dev)-sm)/ss])[None]
                torch.manual_seed(10_000+i)
                with torch.no_grad(): out.append(p.act(img,S_,T,steps=4)[0,:8].flatten().cpu().numpy())
            return np.stack(out)
        aq,af=act(x['q1'],x['q0']),act(x['f1'],x['f0'])
        ea=np.linalg.norm(aq-af,axis=1); same=x['ep'][1:]==x['ep'][:-1]
        dz=np.linalg.norm((x['f1'][1:]-x['f1'][:-1]).reshape(len(ea)-1,-1),axis=1)
        ej=np.linalg.norm((aq[1:]-aq[:-1])-(af[1:]-af[:-1]),axis=1)/(dz+1e-3)
        eA.append(np.percentile(ea,90)); eJ.append(np.percentile(ej[same],90))
    res[hn]=dict(eA=float(np.median(eA)),eJ=float(np.median(eJ)),eA_tasks=[float(v) for v in eA],eJ_tasks=[float(v) for v in eJ]); print(hn,round(res[hn]['eA'],4),round(res[hn]['eJ'],4),flush=True)
hs=list(HEADS); L=[LOSS[h] for h in hs]
def gate(k):
    rho=spearmanr([res[h][k] for h in hs],L).correlation; sep=min(res[h][k] for h in ('hyb','mix','hybqat'))>max(res[h][k] for h in ('lr','bcvp'))
    return float(rho),bool(sep)
gJ,gA=gate('eJ'),gate('eA'); ok=gJ[0]>=0.8 and gJ[1] and not (gA[0]>=0.8 and gA[1])
print('e_J: spearman %.2f separation %s | e_A: spearman %.2f separation %s | GATE %s'%(gJ[0],gJ[1],gA[0],gA[1],'PASS' if ok else 'FAIL'))
json.dump(dict(res=res,gate_J=gJ,gate_A=gA,passed=ok),open(f'{G}/p_jac_result.json','w'),indent=1)
