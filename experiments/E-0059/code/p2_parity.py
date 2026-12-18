# E-0059 p2 smoke (part 1): (a) local ORT graph vs the Pi-export reference outputs ref.npz (24 pairs), (b) BERT text features of the released checkpoint vs the BC export text.npz (10+ instructions), (c) hashes.
import sys,json,hashlib,numpy as np,torch,onnxruntime as ort
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
torch.backends.mha.set_fastpath_enabled(False)
D='/SSD/dl_imp_vla/q_pi9_bc/'; r=np.load(D+'ref.npz'); t=np.load(D+'text.npz'); idx=json.load(open(D+'text_index.json'))
so=ort.SessionOptions(); so.intra_op_num_threads=4; s=ort.InferenceSession(D+'turbovla_decision_text.onnx',so,providers=['CPUExecutionProvider'])
mx=0
for i in range(24):
    y=s.run(None,{'pix':r['pix'][i:i+1],'state':r['state'][i:i+1],'tt':r['tt'],'kpm':r['kpm'],'sam':r['sam']})[0].reshape(12,7); mx=max(mx,float(np.abs(y-r['ref'][i]).max()))
print('ORT vs ref.npz max abs diff over 24 pairs',mx,'mean |ref|',float(np.abs(r['ref']).mean()))
pol=TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth',dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
print('text_index type',type(idx),len(idx)); L=idx if isinstance(idx,list) else list(idx.values()) if isinstance(idx,dict) else idx
dm=[]
for i,txt in enumerate(L):
    k='tt%d'%i
    if k not in t.files: break
    with torch.no_grad(): tt,kpm,sam=pol.model.text_encoder([txt],device=torch.device('cpu'))
    dm.append(float(np.abs(tt.float().numpy()-t[k]).max()))
print('text feature max abs diff, released-ckpt BERT vs BC export, per instruction',dm)
for f in ('turbovla_decision_text.onnx','ref.npz','text.npz'): print(f,hashlib.sha256(open(D+f,'rb').read()).hexdigest())
