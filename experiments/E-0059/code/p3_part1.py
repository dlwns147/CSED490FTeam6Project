# E-0059 p3 part 1 (gs09 container, CPU, <=8 threads): the recovered checkpoint against the stored text features, the stored decision pairs and the weights of the stored ONNX graph.
import sys,json,os,numpy as np,torch,onnx,onnxruntime as ort
from onnx import numpy_helper
torch.set_num_threads(8); torch.backends.mha.set_fastpath_enabled(False)
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
CK='/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth'; D='/SSD/dl_imp_vla/q_pi9_bc/'; OUT=sys.argv[1]
def mk(ck): return TurboVLAPolicy(ckpt_path=ck,dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
res={}
raw=torch.load(CK,map_location='cpu',weights_only=False); res['ckpt_keys']=list(raw.keys()); res['ft']=str(raw['ft'])[:300]
res['n_params_model']=sum(v.numel() for v in raw['model_state_dict'].values()); res['n_params_ema']=sum(v.numel() for v in raw['ema_model_state_dict'].values())
ma=max(float((raw['model_state_dict'][k].float()-raw['ema_model_state_dict'][k].float()).abs().max()) for k in raw['model_state_dict'] if k in raw['ema_model_state_dict'] and raw['model_state_dict'][k].is_floating_point()); res['max_abs_model_minus_ema']=ma
pol=mk(CK); M=pol.model.eval(); rel=mk('/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth')
# which weights did the policy load: compare to raw model / ema
sd=M.state_dict()
def dist(sdx): return max(float((sd[k].float()-sdx[k].float()).abs().max()) for k in sd if k in sdx and sd[k].is_floating_point())
res['loaded_vs_model_sd']=dist(raw['model_state_dict']); res['loaded_vs_ema_sd']=dist(raw['ema_model_state_dict'])
# text: 20 stored strings
t=np.load(D+'text.npz'); L=json.load(open(D+'text_index.json')); tf=[]
for i,x in enumerate(L):
    with torch.no_grad(): tt,kpm,sam=M.text_encoder([x],device=torch.device('cpu')); tr,_,_=rel.model.text_encoder([x],device=torch.device('cpu'))
    tf.append(dict(i=i,s=x,max_abs=float(np.abs(tt.float().numpy()-t['tt%d'%i]).max()),cos=float((tt.float().numpy()*t['tt%d'%i]).sum()/np.linalg.norm(tt.float().numpy())/np.linalg.norm(t['tt%d'%i])),kpm_eq=bool((kpm.numpy().astype(bool)==t['kpm%d'%i].astype(bool)).all()),sam_eq=bool((sam.numpy().astype(bool)==t['sam%d'%i].astype(bool)).all()),released_vs_stored=float(np.abs(tr.float().numpy()-t['tt%d'%i]).max()),recovered_vs_released=float(np.abs(tr.float().numpy()-tt.float().numpy()).max())))
res['text']=tf; res['text_max_abs']=max(x['max_abs'] for x in tf); res['text_masks_all_equal']=all(x['kpm_eq'] and x['sam_eq'] for x in tf)
# decision outputs vs ref.npz: torch graph of the recovered model, and ORT on the stored graph
r=np.load(D+'ref.npz'); so=ort.SessionOptions(); so.intra_op_num_threads=8; sess=ort.InferenceSession(D+'turbovla_decision_text.onnx',so,providers=['CPUExecutionProvider'])
class Dec(torch.nn.Module):
    def __init__(s,m): super().__init__(); s.m=m
    def forward(s,pix,state,tt,kpm,sam):
        v=s.m.encode_vision(pix); v,t_=s.m.vision_language_interaction(visual_tokens=v,text_tokens=tt,text_key_padding_mask=kpm,text_self_attention_masks=sam); return s.m.action_head(torch.cat([v,t_],1),state)
Dm=Dec(M).eval(); Dr=Dec(rel.model.eval()).eval(); ys=[];ysr=[];yo=[]
with torch.no_grad():
    for i in range(len(r['ref'])):
        a=[torch.as_tensor(r['pix'][i:i+1]),torch.as_tensor(r['state'][i:i+1]),torch.as_tensor(r['tt']),torch.as_tensor(r['kpm']),torch.as_tensor(r['sam'])]
        ys.append(Dm(*a).numpy()); ysr.append(Dr(*a).numpy())
        yo.append(sess.run(None,{'pix':r['pix'][i:i+1],'state':r['state'][i:i+1],'tt':r['tt'],'kpm':r['kpm'],'sam':r['sam']})[0])
ys,ysr,yo=map(np.concatenate,(ys,ysr,yo)); R=r['ref']
res['pairs']=len(R); res['scale_mean_abs']=float(np.abs(R).mean())
res['recovered_torch_vs_ref_max']=float(np.abs(ys-R).max()); res['recovered_torch_vs_ref_per_pair_max']=np.abs(ys-R).reshape(len(R),-1).max(1).round(7).tolist()
res['onnx_vs_ref_max']=float(np.abs(yo-R).max()); res['released_torch_vs_ref_max']=float(np.abs(ysr-R).max()); res['recovered_torch_vs_onnx_max']=float(np.abs(ys-yo).max())
# graph weights vs checkpoint tensors
g=onnx.load(D+'turbovla_decision_text.onnx'); ini={i.name:numpy_helper.to_array(i) for i in g.graph.initializer}
P={k:v.float().numpy() for k,v in M.state_dict().items() if v.is_floating_point()}; Pr={k:v.float().numpy() for k,v in rel.model.state_dict().items() if v.is_floating_point()}
def match(W,src):
    out=[];byshape={}
    for k,v in src.items(): byshape.setdefault(v.shape,[]).append(k)
    for n,w in W.items():
        if w.size<1000 or w.dtype.kind!='f': continue
        c=[(float(np.abs(w-src[k]).max()),k) for k in byshape.get(w.shape,[])]
        if w.ndim==2: c+=[(float(np.abs(w-src[k].T).max()),k+'.T') for k in byshape.get(w.shape[::-1],[])]
        if c: out.append((min(c),n))
        else: out.append(((None,None),n))
    return out
mm=match(ini,P); mr=match(ini,Pr)
d=[x[0][0] for x in mm if x[0][0] is not None]; dr=[x[0][0] for x in mr if x[0][0] is not None]
res['graph_initializers_big']=len(mm); res['graph_unmatched_shape']=sum(1 for x in mm if x[0][0] is None)
res['graph_vs_recovered_max_abs']=max(d); res['graph_vs_recovered_n_exact_le1e-7']=sum(1 for x in d if x<=1e-7); res['graph_vs_recovered_n_over_1e-4']=sum(1 for x in d if x>1e-4)
res['graph_vs_released_max_abs']=max(dr); res['graph_vs_released_n_over_1e-4']=sum(1 for x in dr if x>1e-4)
res['graph_vs_recovered_worst']=sorted(mm,reverse=True,key=lambda x:(x[0][0] or 0))[:5]
json.dump(res,open(OUT,'w'),indent=1,default=str); print(json.dumps({k:v for k,v in res.items() if k not in('text','pairs_detail')},default=str)[:3000])
