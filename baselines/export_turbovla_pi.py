# Q-Pi9 (TurboVLA hardware-in-the-loop baseline): export TurboVLA's per-decision graph (DINOv3 vision on both views, projection,
# vision-language interaction, action head) to ONNX with the BERT text outputs as INPUTS (computed once per task on GS11), so the
# official checkpoint runs on the Pi CPU with onnxruntime. Also writes per-task text tensors and a reference set (torch fp32 outputs on
# real LIBERO frames) to check the Pi's ONNX run.
import sys,os,numpy as np,torch,json
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
# TV_OUT / TV_CK (P-TURBO-BC board run, 2026-11-30): export another (fine-tuned) checkpoint to another directory; defaults unchanged
OUT=os.environ.get('TV_OUT','/SSD/dl_imp_vla/q_pi9'); CK=os.environ.get('TV_CK','/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth')
pol=TurboVLAPolicy(ckpt_path=CK,dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,
                   stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
M=pol.model.eval()
# the eval-mode MultiheadAttention fast path (aten::_native_multi_head_attention) has no ONNX export: use the reference math path
torch.backends.mha.set_fastpath_enabled(False)
class Decision(torch.nn.Module):
    def __init__(s): super().__init__(); s.m=M
    def forward(s,pix,state,tt,kpm,sam):
        v=s.m.encode_vision(pix); v,t=s.m.vision_language_interaction(visual_tokens=v,text_tokens=tt,text_key_padding_mask=kpm,text_self_attention_masks=sam)
        c=torch.cat([v,t],1); return s.m.action_head(c,state)
D=Decision().eval()
names=json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/object_instructions.json'))
names.update({f's{k}':v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()})
TXT={}
with torch.no_grad():
    for k,ins in names.items():
        tt,kpm,sam=M.text_encoder([ins],device=torch.device('cpu')); TXT[ins]=(tt.float().numpy(),kpm.numpy(),(sam.numpy() if sam is not None else None))
print('text shapes',{k:(v[0].shape,v[1].shape,None if v[2] is None else v[2].shape) for k,v in list(TXT.items())[:2]},flush=True)
lens={v[0].shape[1] for v in TXT.values()}; print('text lengths',sorted(lens),flush=True)
# reference set: 24 real LIBERO-Spatial demo frame pairs + states through the official pre-processing; torch fp32 decision outputs
IMG=np.load('/SSD/dl_imp_vla/turbo_ft/spatial_img.npy',mmap_mode='r'); M_=np.load('/SSD/dl_imp_vla/turbo_ft/spatial_meta.npy',allow_pickle=True).item()
idx=np.linspace(0,len(IMG)-1,24).astype(int); ins=names['s0']; tt,kpm,sam=[torch.as_tensor(x) for x in TXT[ins]]
P=[];S=[];R=[];R2=[]
with torch.no_grad():
    for i in idx:
        st=np.asarray(M_['state'][i],dtype=np.float32); samp,sts=pol._build_batch([np.asarray(IMG[i,0])],[np.asarray(IMG[i,1])],[st]); samp,sts=pol._prepare_model_inputs(samp,sts)
        pix=samp['dinov3']; y=D(pix,sts,tt,kpm,sam); y2=M([ins],samp,sts); P.append(pix.numpy()); S.append(sts.numpy()); R.append(y.numpy()); R2.append(y2.numpy())
P,S,R,R2=map(np.concatenate,(P,S,R,R2)); print('Decision vs full model forward max abs',float(np.abs(R-R2).max()),'scale',float(np.abs(R2).mean()),'pix',P.shape,flush=True)
np.savez(f'{OUT}/ref.npz',pix=P,state=S,tt=tt.numpy(),kpm=kpm.numpy(),sam=sam.numpy(),ref=R)
np.savez(f'{OUT}/text.npz',**{f'tt{i}':v[0] for i,v in enumerate(TXT.values())},**{f'kpm{i}':v[1] for i,v in enumerate(TXT.values())},**{f'sam{i}':v[2] for i,v in enumerate(TXT.values())}); json.dump(list(TXT.keys()),open(f'{OUT}/text_index.json','w'))
torch.onnx.export(D,(torch.as_tensor(P[:1]),torch.as_tensor(S[:1]),tt,kpm,sam),f'{OUT}/turbovla_decision_text.onnx',input_names=['pix','state','tt','kpm','sam'],output_names=['act'],opset_version=17,
                  dynamic_axes=({'tt':{1:'L'},'kpm':{1:'L'},'sam':{1:'L',2:'L'}} if os.environ.get('TV_DYNTXT') else None))  # TV_DYNTXT=1: variable instruction length (LIBERO-Plus)
print('onnx written',os.path.getsize(f'{OUT}/turbovla_decision_text.onnx')/1e6,'MB',flush=True)
