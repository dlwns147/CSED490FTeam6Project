# E-0059 p4 part 3 (gs09 container, CPU, 4 threads, env_plus python): the board head file against the host's head file, and the text table.
# (1) weights and constants of handover/part1/t2_ours_para_t_pi_full.pt (the Pi loads it) against ckpt/t2_ours_para_t.pt (the host's simulation head); (2) outputs on 20 stored inputs: host path = train_sp.SpPolicy.vel Euler flow in torch fp32 (as rt_eval SpP.plan) with the host
# file, Pi path = the NumPy head of rt_gate/pi_policy_server.py (its code, run here) with the board file; inputs: features rn50sp_test_ref.npy (stored fp32 encoder outputs, 7x7x64), states from the stored q_pi9_bc/ref.npz, task = the first 20 names of the board table, one fixed noise per input;
# (3) the board table T (rows = CLIP RN50 text embeddings of names) recomputed on the host for its own names, and for the 280 + 70 strings of cells_d1 (langs.json): the 20 chosen known names must stay equal.
import sys,os,json,numpy as np,torch
torch.set_num_threads(4); os.environ['MODE']='flow'
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
W='/SSD/dl_imp_vla/work/E-0059/'; OUT=sys.argv[1]
A=torch.load('/SSD/dl_imp_vla/handover/part1/t2_ours_para_t_pi_full.pt',map_location='cpu',weights_only=False); B=torch.load('/SSD/dl_imp_vla/ckpt/t2_ours_para_t.pt',map_location='cpu',weights_only=False)
res=dict(board_keys=list(A.keys()),host_keys=list(B.keys()),board_src=str(A.get('src'))[:300])
ka,kb=set(A['sd']),set(B['sd']); res['sd_keys_board']=len(ka); res['sd_keys_host']=len(kb); res['sd_keys_only_board']=sorted(ka-kb); res['sd_keys_only_host']=sorted(kb-ka)
d={k:float((A['sd'][k].float()-B['sd'][k].float()).abs().max()) for k in ka&kb}; res['sd_max_abs_diff']=max(d.values()); res['sd_n_tensors_compared']=len(d); res['sd_n_nonzero_diff']=sum(v>0 for v in d.values()); res['sd_worst']=sorted(d.items(),key=lambda x:-x[1])[:5]
res['sd_dtypes']=sorted({str(v.dtype) for v in A['sd'].values()}|{str(v.dtype) for v in B['sd'].values()}); res['sd_numel']=sum(v.numel() for v in A['sd'].values())
for k in ('Is','smean','sstd','amin','amax'): res['const_'+k]=float(np.abs(np.asarray(A[k],np.float64)-np.asarray(B[k],np.float64)).max())
res['host_other']={k:(B[k] if not hasattr(B[k],'shape') and not isinstance(B[k],(dict,list)) else str(type(B[k]).__name__)) for k in B if k not in ('sd','smean','sstd','amin','amax')}
names=A['names']; T=A['T'].float(); res['T_shape']=list(T.shape); res['n_names']=len(names)
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
def emb(S):
    with torch.no_grad(): return torch.nn.functional.normalize(m.encode_text(tok(S)).float(),dim=-1)
Tn=emb(list(names)); dT=(Tn-T).abs().max(1).values; res['T_recomputed_vs_board_max_all']=float(dT.max()); res['T_recomputed_vs_board_max_first20']=float(dT[:20].max()); res['T_row_norm_board_min_max']=[float(T.norm(dim=1).min()),float(T.norm(dim=1).max())]
# (3) 280 strings
L=json.load(open(W+'langs.json')); c=json.load(open(W+'cells_d1.json')); S=sorted({L[str(x['task'])] for k in ('panel210','dev70') for x in c[k]}); res['n_new_strings']=len(S); res['new_strings_already_in_board_names']=sum(s in set(names) for s in S)
En=emb(S); known=list(names[:20]); En2=emb(known+S); res['known20_equal_after_extension_max_abs']=float((En2[:20]-T[:20]).abs().max()); res['known20_same_in_batch_with_new']=float((En2[:20]-Tn[:20]).abs().max()); res['new_rows_batch_vs_alone_max']=float((En2[20:]-En).abs().max())
res['new_rows_norm_min_max']=[float(En.norm(dim=1).min()),float(En.norm(dim=1).max())]; res['new_vs_old_nearest_cos_max']=float((En@T.T).max()); res['new_vs_new_offdiag_cos_max']=float((En@En.T-2*torch.eye(len(S))).max())
res['extended_table_rows']=len(names)+len(S); np.savez(W+'text_ours_extended.npz',names=np.array(list(names)+S),T=torch.cat([T,En]).numpy()); res['extended_table_file']='text_ours_extended.npz'
# (2) outputs on 20 stored inputs
Is=float(A['Is']); smean,sstd,amin,amax=[np.asarray(A[k],np.float32) for k in ('smean','sstd','amin','amax')]
ref=np.load('/SSD/dl_imp_vla/handover/part1/rn50sp_test_ref.npy'); rs=np.load('/SSD/dl_imp_vla/q_pi9_bc/ref.npz')['state'].astype(np.float32)
H,Ac=16,7
class SP(torch.nn.Module): pass
def mkhost(C): 
    p=SpPolicy(H=C.get('H',16),w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',8)).eval(); p.load_state_dict(C['sd']); return p
ph=mkhost(B); pb=mkhost(A) if False else None
# the Pi's own class (rt_gate/pi_policy_server.py): needs Block from common.py of handover/part1
sys.path.insert(0,'/SSD/dl_imp_vla/handover/part1'); from common import Block
import torch.nn as nn
src=open('/NAS/SJ/POSTECH/dl_imp/project/rt_gate/pi_policy_server.py').read(); a0=src.index('class SpPolicy'); a1=src.index('Z=torch.load')
ns=dict(torch=torch,nn=nn,np=np,Block=Block,H=H,A=Ac); exec(src[a0:a1],ns); PiSp=ns['SpPolicy']
TSA=int('tq.weight' in A['sd']); pp=PiSp(tsa=TSA).eval(); pp.load_state_dict(A['sd']); res['tsa_board']=TSA; res['tsa_host']=int(B.get('tsa',0))
Wr=lambda m_:(m_.weight.detach().numpy().T.copy(),m_.bias.detach().numpy().copy())
Wi,bi=Wr(pp.inp); Bk=[(Wr(b.a),Wr(b.b),Wr(b.f),b.n.weight.detach().numpy().copy(),b.n.bias.detach().numpy().copy()) for b in pp.b]; Wo,bo=Wr(pp.out[1]); lo=(pp.out[0].weight.detach().numpy().copy(),pp.out[0].bias.detach().numpy().copy())
kk=np.arange(32,dtype=np.float32); fr=(2**(kk/4)*3).astype(np.float32); nfix=(64+128)*4+128+(128*4 if TSA else 0); Wv=Wi[nfix:]
gelu=lambda x:torch.nn.functional.gelu(torch.from_numpy(x)).numpy()
def ln(x,w,b): return (x-x.mean())/np.sqrt(x.var()+1e-5)*w+b
def pi_head(img,st,tid,steps,a):
    with torch.inference_mode(): c=pp.txt(T[tid:tid+1]); f0=pp.pre(img,st,c if TSA else None).numpy()[0]; F=[ (c.numpy()[0]@b[2][0]+b[2][1]) for b in Bk]
    fixed=f0@Wi[:nfix]+bi; dt=1/steps
    for i in range(steps):
        t=np.float32(i*dt); e=np.concatenate([np.sin(t*fr),np.cos(t*fr)]); h=fixed+np.concatenate([a,e])@Wv
        for (ba,bb,_,nw,nb),f in zip(Bk,F): u=(ln(h,nw,nb)@ba[0]+ba[1])*(1+f[:1024])+f[1024:]; h=h+gelu(u)@bb[0]+bb[1]
        a=a+dt*(ln(h,*lo)@Wo+bo)
    return (a.reshape(H,Ac)+1)/2*(amax-amin)+amin
def host_head(img,S_,txt,steps,a):
    a=a.clone(); dt=1/steps
    with torch.no_grad():
        for i in range(steps): a=a+dt*ph.vel(img,S_,txt,a,torch.full((1,),i*dt))
    return ((a[0]+1)/2*torch.tensor(amax-amin)+torch.tensor(amin)).numpy()
out=[]; rng=np.random.default_rng(0)
for steps in (4,8):
    D=[];D_tab=[]
    for j in range(20):
        fm=[ref[4*j+i].reshape(49,64) for i in range(4)]; img=torch.from_numpy(np.stack([np.stack(fm[:2]),np.stack(fm[2:])])[None].astype(np.float32)/Is)   # (1,2 steps,2 cams,49,64)
        st=np.stack([rs[j],rs[(j+1)%24]]); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32)); a0=rng.standard_normal(H*Ac).astype(np.float32)
        yp=pi_head(img,stn,j,steps,a0.copy()); yh=host_head(img,stn,Tn[j:j+1],steps,torch.from_numpy(a0.reshape(1,H,Ac)))   # host: text embedded live from the string (= recomputed table row)
        yh_t=host_head(img,stn,T[j:j+1],steps,torch.from_numpy(a0.reshape(1,H,Ac)))
        D.append(float(np.abs(yp-yh).max())); D_tab.append(float(np.abs(yp-yh_t).max())); out.append(dict(steps=steps,input=j,name=names[j],pi_vs_host_max=D[-1],pi_vs_host_tablerow_max=D_tab[-1],out_scale=float(np.abs(yh).mean())))
    res[f'outputs_steps{steps}']=dict(max=max(D),mean=float(np.mean(D)),max_tablerow=max(D_tab),scale_mean_abs=float(np.mean([o['out_scale'] for o in out if o['steps']==steps])))
res['output_rows']=out; res['inputs']='rn50sp_test_ref.npy[0:80] (4 maps per input), q_pi9_bc/ref.npz states, names[0:20] of the board table; the Pi path = rt_gate/pi_policy_server.py NumPy head run on the host in fp32; the Hailo encoder (int8 on the chip) is not in this comparison'
json.dump(res,open(OUT,'w'),indent=1,default=str); print(json.dumps({k:v for k,v in res.items() if k!='output_rows'},indent=1,default=str)[:5000])
