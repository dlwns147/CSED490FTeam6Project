# E-0059 p3 part 5 (gs09 container, CPU, 4 threads): text features of every panel and development string from each policy's own encoder.
# rival: the recovered checkpoint's BERT text encoder (tt, key-padding mask, self-attention mask), next to the released encoder's; ours: CLIP RN50 (openai) text embedding, L2-normalised, as baselines/train_t2.py builds the head's table.
import sys,json,hashlib,numpy as np,torch
torch.set_num_threads(4); torch.backends.mha.set_fastpath_enabled(False)
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
W='/SSD/dl_imp_vla/e59p3/'; c=json.load(open(W+'cells_d1.json')); L=json.load(open(W+'langs.json')); names=json.load(open(W+'g339_names.json'))
lists={k:[L[str(x['task'])] for x in c[k]] for k in ('panel210','half140','dev70')}
S=sorted({s for v in lists.values() for s in v}); print('strings',len(S),{k:len(set(v)) for k,v in lists.items()},flush=True)
from turbovla.evaluation.suite_policy import TurboVLAPolicy
def mk(ck): return TurboVLAPolicy(ckpt_path=ck,dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
rec=mk('/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth').model.eval(); rel=mk('/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth').model.eval()
TT=[];KP=[];SA=[];TR=[]
with torch.no_grad():
    for s in S:
        a,k,m=rec.text_encoder([s],device=torch.device('cpu')); b,k2,m2=rel.text_encoder([s],device=torch.device('cpu'))
        TT.append(a.float().numpy()[0]); KP.append(k.numpy()[0].astype(np.uint8)); SA.append(m.numpy()[0].astype(np.uint8)); TR.append(b.float().numpy()[0])
        assert (k.numpy()==k2.numpy()).all()
lens={t.shape for t in TT}; print('rival feature shapes',lens,flush=True)
TT=np.stack(TT); KP=np.stack(KP); SA=np.stack(SA); TR=np.stack(TR)
d=np.abs(TT-TR).reshape(len(S),-1).max(1); cos=(TT*TR).sum((1,2))/np.linalg.norm(TT.reshape(len(S),-1),axis=1)/np.linalg.norm(TR.reshape(len(S),-1),axis=1)
np.savez(W+'text_rival_recovered.npz',strings=np.array(S),tt=TT,kpm=KP,sam=SA); np.savez(W+'text_rival_released.npz',strings=np.array(S),tt=TR)
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); tok=open_clip.get_tokenizer('RN50'); m.eval()
with torch.no_grad(): E=torch.nn.functional.normalize(m.encode_text(tok(S)).float(),dim=-1).numpy()
np.savez(W+'text_ours_clip_rn50.npz',strings=np.array(S),emb=E)
sha=lambda f:hashlib.sha256(open(W+f,'rb').read()).hexdigest()
inn=lambda S_,N:sum(s in set(N) for s in S_)
res=dict(n_strings=len(S),per_list_distinct={k:len(set(v)) for k,v in lists.items()},
 rival_recovered_vs_released_max_abs=dict(min=float(d.min()),median=float(np.median(d)),max=float(d.max())),rival_cos_min=float(cos.min()),rival_tokens=int(TT.shape[1]),rival_mask_all_21=bool((KP.sum(1)>=0).all()),rival_kpm_valid_len=dict(min=int((1-KP).sum(1).min()) if KP.dtype!=bool else 0),
 ours_dim=int(E.shape[1]),ours_norm_min=float(np.linalg.norm(E,axis=1).min()),ours_in_g339_names=inn(S,names),ours_in_g339_names_panel=inn(lists['panel210'],names),ours_in_g339_names_dev=inn(lists['dev70'],names),
 sha256={f:sha(f) for f in ('text_rival_recovered.npz','text_rival_released.npz','text_ours_clip_rn50.npz')})
res['ours_nearest_other_cos']=float(((E@E.T)-np.eye(len(S))*2).max()); res['ours_cos_percentiles']=[float(x) for x in np.percentile((E@E.T)[np.triu_indices(len(S),1)],[0,50,100])]
json.dump(res,open(W+'text_summary.json','w'),indent=1); print(json.dumps(res,indent=1))
