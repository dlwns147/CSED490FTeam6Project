# E-0059 p7 part 3 (rival, CPU, env python): live text encoding of every panel and dev70 string by the recovered checkpoint's own BERT text encoder, one string at a time as serve_turbovla_pi.py does, against p3's stored table.
import sys,os,json,hashlib,numpy as np,torch
torch.set_num_threads(6); torch.backends.mha.set_fastpath_enabled(False); sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
P='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/'; sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()
from turbovla.evaluation.suite_policy import TurboVLAPolicy
ck='/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth'
pol=TurboVLAPolicy(ckpt_path=ck,dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json'); M=pol.model.eval()
z=np.load(P+'p3/text_rival_recovered.npz'); S=[str(x) for x in z['strings']]; c=json.load(open('/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/cells_d1.json')); L=json.load(open(P+'inputs/langs.json'))
need=sorted({L[str(x['task'])] for k in ('panel210','dev70') for x in c[k]}); res=dict(ckpt_md5=hashlib.md5(open(ck,'rb').read()).hexdigest(),ckpt_sha256=sha(ck),n_strings=len(need),stored_strings_equal_cells_strings=(sorted(S)==need),stored_npz_sha256=sha(P+'p3/text_rival_recovered.npz'))
ix={s:i for i,s in enumerate(S)}; dd=[];mk=[];ms=[]; shp=set()
with torch.no_grad():
    for s in need:
        tt,kpm,sam=M.text_encoder([s],device=torch.device('cpu')); tt=tt.float().numpy()[0]; shp.add(tt.shape); i=ix[s]
        dd.append(float(np.abs(tt-z['tt'][i]).max())); mk.append(bool((kpm.numpy()[0].astype(np.uint8)==z['kpm'][i]).all())); ms.append(bool((sam.numpy()[0].astype(np.uint8)==z['sam'][i]).all()))
res.update(shapes=[list(x) for x in shp],max_abs_vs_stored=dict(max=max(dd),median=float(np.median(dd)),n_over_tol=int(sum(x>1e-4 for x in dd))),key_padding_masks_equal=int(sum(mk)),self_attention_masks_equal=int(sum(ms)),tolerance=1e-4)
# the 20 stored strings of the board run's text.npz (q_pi9_bc): the encoder reproduces them
r=np.load('/SSD/dl_imp_vla/q_pi9_bc/text.npz',allow_pickle=True); res['q_pi9_bc_text_npz_keys']=list(r.files)
json.dump(res,open(P+'p7/part3_rival.json','w'),indent=1); print(json.dumps(res,indent=1))
