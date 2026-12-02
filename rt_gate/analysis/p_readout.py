# E-0014 target-readout diagnostic (Codex round 27): query an aux-on head (with its *.aux side file) with names A and B on the SAME held-out
# reset frame (g345 dumps: both views, state, object pixel masks), same flow noise and flow time (t = 0, first integration step); read the aux
# head on the last block's hidden state; compare with the objects' pixel centroids (encoder orientation, image fractions).
import glob,sys,os,numpy as np,torch,open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
G=sys.argv[1]; CKS=sys.argv[2].split(','); dev='cuda:0'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
def txt(n):
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok(['pick up the '+n.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket']).to(dev)).float(),dim=-1)
FR=[]
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); A,B=str(z['A']),str(z['B']); lbl=z['lbl']
    cen={}
    for n in (A,B):
        yy,xx=np.where(lbl==names.index(n))
        if len(yy)>=20: cen[n]=np.array([yy.mean()/lbl.shape[0],xx.mean()/lbl.shape[1]])
    if len(cen)<2: continue
    FR.append(dict(t=int(f.split('_t')[1].split('_')[0]),sw=str(z['swap']),A=A,B=B,cen=cen,Fb=z['Fboth'].astype(np.float32),st=z['state'].astype(np.float32)))
print('frames with both objects visible (>= 20 px):',len(FR))
for CK in CKS:
    C=torch.load(f'/SSD/dl_imp_vla/ckpt/{CK}',weights_only=False,map_location='cpu')
    p=SpPolicy(H=16,w=C['w'],blocks=C['blocks'],tsa=C['tsa'],state=C['state_dim']).eval(); p.load_state_dict(C['sd']); p.to(dev)
    aux=torch.nn.Linear(C['w'],2).to(dev); aux.load_state_dict(torch.load(f'/SSD/dl_imp_vla/ckpt/{CK}.aux',map_location=dev)); H={}
    p.b[-1].register_forward_hook(lambda m_,i_,o_:H.__setitem__('h',o_))
    sm,ss=torch.tensor(C['smean']).float().to(dev),torch.tensor(C['sstd']).float().to(dev); rows=[]
    for d in FR:
        img=torch.tensor(np.stack([d['Fb'],d['Fb']])[None],device=dev); S_=((torch.tensor(d['st'],device=dev)-sm)/ss)[None,None].repeat(1,2,1)
        pr={}
        for n in (d['A'],d['B']):
            torch.manual_seed(0); x=torch.randn(1,16,7,device=dev)
            with torch.no_grad(): p.vel(img,S_,txt(n),x,torch.zeros(1,device=dev)); pr[n]=aux(H['h'])[0].cpu().numpy()
        cA,cB=d['cen'][d['A']],d['cen'][d['B']]; sep=np.linalg.norm(cA-cB)
        okA=np.linalg.norm(pr[d['A']]-cA)<np.linalg.norm(pr[d['A']]-cB); okB=np.linalg.norm(pr[d['B']]-cB)<np.linalg.norm(pr[d['B']]-cA)
        rows.append(dict(sw=d['sw'],both=float(okA and okB),err=(np.linalg.norm(pr[d['A']]-cA)+np.linalg.norm(pr[d['B']]-cB))/2/sep,move=np.linalg.norm(pr[d['A']]-pr[d['B']])/sep))
    for sw in '01':
        R=[r for r in rows if r['sw']==sw]
        print(CK,'layout',sw,'n',len(R),'| both predictions closer to their named objects %.3f | mean error / A-B separation %.3f | |pred_A - pred_B| / separation %.3f'%(np.mean([r['both'] for r in R]),np.mean([r['err'] for r in R]),np.mean([r['move'] for r in R])))
