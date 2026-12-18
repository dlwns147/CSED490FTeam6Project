# E-0059 p2 smoke: is the BC text encoder the released one? compare the stored BC text features (text.npz) with the released checkpoint's BERT features, all 20x20 pairs, and the token padding masks.
import sys,json,numpy as np,torch
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
D='/SSD/dl_imp_vla/q_pi9_bc/'; t=np.load(D+'text.npz'); L=json.load(open(D+'text_index.json'))
pol=TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth',dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
R=[];M=[]
for x in L:
    with torch.no_grad(): tt,kpm,sam=pol.model.text_encoder([x],device=torch.device('cpu'))
    R.append(tt.float().numpy()); M.append((kpm.numpy().astype(bool),sam.numpy().astype(bool)))
S=[t['tt%d'%i] for i in range(20)]
D2=np.array([[np.abs(R[i]-S[j]).max() for j in range(20)] for i in range(20)])
print('diag',np.round(np.diag(D2),3).tolist()); print('best j per i',D2.argmin(1).tolist(),'min per i',np.round(D2.min(1),3).tolist())
print('mask equal',[bool((M[i][0]==t['kpm%d'%i]).all() and (M[i][1]==t['sam%d'%i]).all()) for i in range(20)])
print('mean abs feature rel',float(np.abs(R[0]).mean()),'stored',float(np.abs(S[0]).mean()),'cos',float((R[0]*S[0]).sum()/np.linalg.norm(R[0])/np.linalg.norm(S[0])))
print('L',L[:3],len(set(L)))
