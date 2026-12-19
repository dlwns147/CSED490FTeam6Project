# E-0059 p7 part 3c (CPU, env python): what does the 1.5e-4 text difference (this CPU vs p3's table) do to the rival's chunk? The decision graph (as p3_relay.py: encode_vision, interaction, action head) on 4 stored inputs of ref.npz with 12 panel strings' text from (a) live encoding here, (b) p3's stored table.
import sys,os,json,numpy as np,torch
torch.backends.mha.set_fastpath_enabled(False); torch.set_num_threads(6); sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
P='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/'
from turbovla.evaluation.suite_policy import TurboVLAPolicy
pol=TurboVLAPolicy(ckpt_path='/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth',dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json'); M=pol.model.eval(); M.vision_encoder.set_compute_precision('fp32')
def decide(pix,state,tt,kpm,sam):
    v=M.encode_vision(pix); v,t=M.vision_language_interaction(visual_tokens=v,text_tokens=tt,text_key_padding_mask=kpm,text_self_attention_masks=sam); return M.action_head(torch.cat([v,t],1),state)
z=np.load(P+'p3/text_rival_recovered.npz'); S=[str(x) for x in z['strings']]; r=np.load('/SSD/dl_imp_vla/q_pi9_bc/ref.npz'); rows=[]
with torch.no_grad():
    for j,i in enumerate([0,5,9,14]):
        pix=torch.as_tensor(r['pix'][i:i+1]); st=torch.as_tensor(r['state'][i:i+1])
        for s in S[:12:4]:
            tt,kpm,sam=M.text_encoder([s],device=torch.device('cpu')); k=S.index(s)
            ya=decide(pix,st,tt.float(),kpm,sam).numpy(); yb=decide(pix,st,torch.as_tensor(z['tt'][k:k+1]),torch.as_tensor(z['kpm'][k:k+1]).bool() if kpm.dtype==torch.bool else torch.as_tensor(z['kpm'][k:k+1]).to(kpm.dtype),torch.as_tensor(z['sam'][k:k+1]).bool() if sam.dtype==torch.bool else torch.as_tensor(z['sam'][k:k+1]).to(sam.dtype)).numpy()
            rows.append(dict(input=i,string=s[:60],text_max_abs=float(np.abs(tt.float().numpy()[0]-z['tt'][k]).max()),chunk_max_abs=float(np.abs(ya-yb).max()),chunk_scale_mean_abs=float(np.abs(ya).mean())))
res=dict(rows=rows,max_chunk_diff=max(x['chunk_max_abs'] for x in rows),max_text_diff=max(x['text_max_abs'] for x in rows),tolerance_chunk=1e-3)
json.dump(res,open(P+'p7/part3c_rival_text_effect.json','w'),indent=1); print(json.dumps(res,indent=1))
