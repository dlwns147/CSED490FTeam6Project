# Export a trained head (train_t2.py checkpoint) for the board server (pi_policy_server.py): weights, normalisation and a text table T.
# T holds the CLIP RN50 sentence embeddings (L2-normalised, as the simulator's clip_setup) of the 40 LIBERO instructions, optionally
# extended with exact benchmark instructions from a json list (the client sends the index of its instruction in that list: PI_NAMES).
#   python export_pi_full.py HEAD.pt OUT_pi_full.pt [NAMES.json]
import sys,json,torch,open_clip,pandas as pd
S='/SSD/dl_imp_vla'; ck,out=sys.argv[1],sys.argv[2]
names=list(pd.read_parquet(f'{S}/data/lerobot_libero/meta/tasks.parquet').sort_values('task_index').index)
if len(sys.argv)>3:
    ext=json.load(open(sys.argv[3])); assert ext[:40]==names, 'the extended list must start with the 40 LIBERO instructions'; names=ext
C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu'); assert not C.get('tsa',0), 'the board server has no tsa branch'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): T=torch.nn.functional.normalize(m.encode_text(tok(names)).float(),dim=-1)
torch.save(dict(sd=C['sd'],Is=float(C['Is']),smean=torch.as_tensor(C['smean']),sstd=torch.as_tensor(C['sstd']),amin=torch.as_tensor(C['amin']),amax=torch.as_tensor(C['amax']),T=T,names=names,src=f'{ck} + {len(names)-40} benchmark instructions'),out)
print('saved',out,'T',tuple(T.shape))
