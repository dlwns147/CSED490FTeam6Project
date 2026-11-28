# Compares real-chip spatial features with PyTorch's on held-out frames, then fits one linear channel map on calibration frames only.
import numpy as np,torch,open_clip,sys,json
SP=sys.argv[1]; S='/SSD/dl_imp_vla'; O=S+'/dfc'; dev='cuda:3'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); v=m.visual; Z=np.load(f'{S}/feat/rn50sp_pca.npz'); P=torch.tensor(Z['P'],device=dev); mu=torch.tensor(Z['mu'],device=dev)
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
def ref(u):
    R=[]
    for i in range(0,len(u),64):
        x=(torch.from_numpy(u[i:i+64]).to(dev).permute(0,3,1,2).float()/255-mean)/std
        with torch.no_grad(): h=v.layer4(v.layer3(v.layer2(v.layer1(v.stem(x))))).permute(0,2,3,1).reshape(-1,49,2048); R.append(((h-mu)@P).cpu().numpy())
    return np.concatenate(R)
cal=ref(np.load(SP+'/calib.npy')); te=ref(np.load(O+'/test.npy')); yc=np.load(SP+'/calib_chip.npy'); yt=np.load(SP+'/test_chip.npy')
q=np.load(O+'/test_quant.npy').reshape(-1,49,64)
ev=lambda a,b:float(((a-b)**2).mean()/b.var()); co=lambda a,b:float(np.mean((a*b).sum(-1)/(np.linalg.norm(a,axis=-1)*np.linalg.norm(b,axis=-1)+1e-9)))
R=dict(chip_vs_torch_errvar=ev(yt,te),chip_cos=co(yt,te),chip_vs_emulator_errvar=ev(yt,q))
X=yc.reshape(-1,64).astype(np.float64); Y=cal.reshape(-1,64).astype(np.float64); mx,my=X.mean(0),Y.mean(0); A=(X-mx).T@(X-mx); lam=1e-3*np.trace(A)/64; W=np.linalg.solve(A+lam*np.eye(64),(X-mx).T@(Y-my))
f=lambda y:((y.reshape(-1,64)-mx)@W+my).reshape(y.shape); R.update(mapped_errvar=ev(f(yt),te),mapped_cos=co(f(yt),te)); print(json.dumps(R))
np.savez(S+'/sp_npu_map.npz',W=W.astype(np.float32),mx=mx.astype(np.float32),my=my.astype(np.float32))
