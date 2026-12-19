# E-0059 p7 part 3 (ours, CPU, env_plus): live CLIP RN50 text encoding of all 530 table names against the stored 530-row table (p4), the 530-row board head file built from the board file (not installed), the 530-name list, hashes.
import sys,os,json,hashlib,numpy as np,torch
torch.set_num_threads(4); P='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/'; W='/SSD/dl_imp_vla/work_e59p7/'; os.makedirs(W,exist_ok=True)
sha=lambda f:hashlib.sha256(open(f,'rb').read()).hexdigest()
A=torch.load('/SSD/dl_imp_vla/handover/part1/t2_ours_para_t_pi_full.pt',map_location='cpu',weights_only=False); z=np.load(P+'p4/text_ours_extended.npz'); N=[str(x) for x in z['names']]; T=z['T']
res=dict(old_file_sha256=sha('/SSD/dl_imp_vla/handover/part1/t2_ours_para_t_pi_full.pt'),old_file_bytes=os.path.getsize('/SSD/dl_imp_vla/handover/part1/t2_ours_para_t_pi_full.pt'),ext_npz_sha256=sha(P+'p4/text_ours_extended.npz'),old_keys=list(A.keys()),old_T_shape=list(A['T'].shape),old_T_dtype=str(A['T'].dtype),old_names_type=type(A['names']).__name__,n_old_names=len(A['names']))
old_names=[str(x) for x in A['names']]; assert N[:len(old_names)]==old_names; res['first_rows_names_equal_old']=True; res['first_rows_values_bit_equal_old']=bool(np.array_equal(T[:len(old_names)],A['T'].float().numpy()))
res['n_names']=len(N); res['n_distinct_names']=len(set(N)); res['duplicates']=[n for n in set(N) if N.count(n)>1][:5]
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): live=torch.nn.functional.normalize(m.encode_text(tok(N)).float(),dim=-1).numpy()
d=np.abs(live-T).max(1); res['live_vs_stored_max_abs']=dict(all=float(d.max()),first250=float(d[:250].max()),new280=float(d[250:].max()),n_over_tol=int((d>1e-4).sum()))
with torch.no_grad(): one=np.stack([torch.nn.functional.normalize(m.encode_text(tok([n])).float(),dim=-1).numpy()[0] for n in N[:12]+N[250:262]]); idx=list(range(12))+list(range(250,262))
res['single_vs_batched_max_abs']=float(np.abs(one-live[idx]).max()); res['row_norm_min_max']=[float(np.linalg.norm(T,axis=1).min()),float(np.linalg.norm(T,axis=1).max())]
# cells: exact-string lookup of every panel and dev70 string
c=json.load(open('/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/cells_d1.json')); L=json.load(open('/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/inputs/langs.json'))
for k in ('panel210','dev70'):
    S=[L[str(x['task'])] for x in c[k]]; res[f'{k}_strings_found_exact']=sum(s in N for s in S); res[f'{k}_lookup_unique']=all(N.count(s)==1 for s in S)
# build the head file: the board file with T and names replaced; the rest untouched
B=dict(A); B['T']=torch.from_numpy(T.copy()).to(A['T'].dtype); B['names']=(list(N) if isinstance(A['names'],list) else type(A['names'])(N))
out=W+'t2_ours_para_t_pi_full_530.pt'; torch.save(B,out); R=torch.load(out,map_location='cpu',weights_only=False)
res['new_file']=out; res['new_file_sha256']=sha(out); res['new_file_bytes']=os.path.getsize(out); res['new_minus_old_bytes']=res['new_file_bytes']-res['old_file_bytes']
res['new_sd_equal_old']=all(torch.equal(R['sd'][k],A['sd'][k]) for k in A['sd']); res['new_consts_equal_old']=all(np.array_equal(np.asarray(R[k]),np.asarray(A[k])) for k in ('Is','smean','sstd','amin','amax')); res['new_T_shape']=list(R['T'].shape); res['new_T_first250_equal_old']=bool(torch.equal(R['T'][:250],A['T'])); res['new_names_equal_list']=list(R['names'])==N
res['other_keys_equal']={k:(str(R[k])==str(A[k])) for k in A if k not in('sd','T','names','Is','smean','sstd','amin','amax')}
json.dump(N,open(P+'p7/names530.json','w'),indent=0); res['names530_json_sha256']=sha(P+'p7/names530.json')
json.dump(res,open(P+'p7/part3_ours.json','w'),indent=1); print(json.dumps(res,indent=1))
