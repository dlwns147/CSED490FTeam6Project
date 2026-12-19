# E-0059 p7 part 3b (CPU, env python): is the 1e-4-level difference between live text encoding and p3's stored table a machine / thread effect? The 20 stored strings of the board run (q_pi9_bc/text.npz) against live encoding at 1 and 6 threads, twice; p3's table against both.
import sys,os,json,hashlib,numpy as np,torch,platform
torch.backends.mha.set_fastpath_enabled(False); sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
P='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/'
from turbovla.evaluation.suite_policy import TurboVLAPolicy
pol=TurboVLAPolicy(ckpt_path='/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth',dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json'); M=pol.model.eval()
ti=json.load(open('/SSD/dl_imp_vla/q_pi9_bc/text_index.json')); r=np.load('/SSD/dl_imp_vla/q_pi9_bc/text.npz'); z=np.load(P+'p3/text_rival_recovered.npz'); S=[str(x) for x in z['strings']]; ix={s:i for i,s in enumerate(S)}
strs=list(ti) if isinstance(ti,list) else [k for k,_ in sorted(ti.items(),key=lambda kv:kv[1])]
def enc(s):
    with torch.no_grad(): tt,k,m=M.text_encoder([s],device=torch.device('cpu'))
    return tt.float().numpy()[0]
res=dict(torch=torch.__version__,machine=platform.node(),cpu=platform.processor(),n_stored=len(strs),mkl=torch.backends.mkl.is_available(),threads_default=torch.get_num_threads())
out={}
for nt in (1,6):
    torch.set_num_threads(nt); a=[enc(s) for s in strs]; b=[enc(s) for s in strs]; out[nt]=a
    res[f'threads{nt}']=dict(run_to_run_max=float(max(np.abs(x-y).max() for x,y in zip(a,b))),vs_board_stored_tt_max=float(max(np.abs(a[i]-r[f'tt{i}']).max() for i in range(len(strs)))))
pan=S[:12]
for nt in (1,6):
    torch.set_num_threads(nt); res[f'panel12_threads{nt}_vs_p3_table_max']=float(max(np.abs(enc(s_)-z['tt'][ix[s_]]).max() for s_ in pan))
res['threads1_vs_threads6_max']=float(max(np.abs(x-y).max() for x,y in zip(out[1],out[6])))
res['p3_table_vs_board_stored_max']=None  # the 20 board strings are LIBERO-Object names, not in p3's panel table
json.dump(res,open(P+'p7/part3b_rival_threads.json','w'),indent=1); print(json.dumps(res,indent=1))
