# E-0018: off-board instruction canonicalizers on the 390 LIBERO-Plus Spatial language variants (held-out = not on the Q-Pi39 panel)
import json,glob,numpy as np,torch
from transformers import AutoTokenizer,AutoModel,AutoModelForCausalLM
P='/NAS/SJ/POSTECH/dl_imp/project'; V=json.load(open(f'{P}/rt_gate/spatial_language_variants.json')); cat=list(json.load(open(f'{P}/baselines/data/spatial_instructions.json')).values())
panel={int(f.split('_t')[-1][:-5]) for f in glob.glob('/SSD/dl_imp_vla/rt/g339/pibcallSp_Langu_*.json')}
H=[v for v in V if v['id'] not in panel]; Pn=[v for v in V if v['id'] in panel]; dev='cuda:0'; print('held-out',len(H),'panel',len(Pn))
def meanpool(path,texts,prefix=''):
    tok=AutoTokenizer.from_pretrained(path); m=AutoModel.from_pretrained(path,torch_dtype=torch.float16).to(dev).eval(); out=[]
    for i in range(0,len(texts),32):
        b=tok([prefix+x for x in texts[i:i+32]],padding=True,truncation=True,return_tensors='pt').to(dev)
        with torch.no_grad(): h=m(**b).last_hidden_state.float()
        out.append((h*b['attention_mask'][...,None]).sum(1)/b['attention_mask'].sum(1,keepdim=True))
    del m; torch.cuda.empty_cache(); return torch.nn.functional.normalize(torch.cat(out),dim=-1)
def lasttok(path,texts,prefix=''):
    tok=AutoTokenizer.from_pretrained(path); tok.padding_side='left'; m=AutoModel.from_pretrained(path,torch_dtype=torch.float16).to(dev).eval(); out=[]  # native Qwen2 (the repo's remote code is incompatible with transformers 4.57)
    for i in range(0,len(texts),16):
        b=tok([prefix+x for x in texts[i:i+16]],padding=True,truncation=True,return_tensors='pt').to(dev)
        with torch.no_grad(): out.append(m(**b).last_hidden_state[:,-1].float())
    del m; torch.cuda.empty_cache(); return torch.nn.functional.normalize(torch.cat(out),dim=-1)
def emb_method(fn,path,qpre=''):
    C=fn(path,cat); return lambda xs:[cat[i] for i in (fn(path,xs,qpre)@C.T).argmax(1).tolist()]
def llm_choice(path):
    tok=AutoTokenizer.from_pretrained(path); m=AutoModelForCausalLM.from_pretrained(path,torch_dtype=torch.float16).to(dev).eval()
    opts='\n'.join(f'{i}: {c}' for i,c in enumerate(cat)); ids=[tok.encode(str(i),add_special_tokens=False)[0] for i in range(10)]
    def f(xs):
        r=[]
        for x in xs:
            msg=[{'role':'user','content':f'A robot receives the instruction: "{x}"\nWhich of these commands means exactly the same task (same bowl, same reference object, same relation)?\n{opts}\nAnswer with the number only.'}]
            s=tok.apply_chat_template(msg,tokenize=False,add_generation_prompt=True); b=tok(s,return_tensors='pt').to(dev)
            with torch.no_grad(): lg=m(**b).logits[0,-1]
            r.append(cat[int(torch.argmax(lg[ids]))])
        return r
    return f
ONLY=__import__('os').environ.get('ONLY')
M={'minilm':lambda: emb_method(meanpool,'/SSD/huggingface/sentence-transformers/all-MiniLM-L6-v2'),
   'bge-base':lambda: emb_method(meanpool,'/SSD/huggingface/BAAI/bge-base-en-v1.5','Represent this sentence for searching relevant passages: '),
   'gte-qwen2-7b':lambda: emb_method(lasttok,'/SSD/huggingface/Alibaba-NLP/gte-Qwen2-7B-instruct','Instruct: Given a robot instruction, retrieve the command that describes the same task\nQuery: '),
   'qwen2.5-7b-choice':lambda: llm_choice('/SSD/huggingface/Qwen/Qwen2.5-7B-Instruct')}
rng=np.random.default_rng(20261201); R={}
for k,mk in M.items():
    if ONLY and k!=ONLY: continue
    try:
        f=mk()
        ph=f([v['text'] for v in H]); pp=f([v['text'] for v in Pn])
    except Exception as e: print(k,'FAILED',repr(e)[:200]); continue
    acc=np.array([a==v['base'] for a,v in zip(ph,H)],float); bases=sorted({v['base'] for v in H}); by={b:acc[[v['base']==b for v in H]] for b in bases}
    bs=[np.mean(np.concatenate([by[bases[i]] for i in rng.integers(0,len(bases),len(bases))])) for _ in range(20000)]
    pa=np.mean([a==v['base'] for a,v in zip(pp,Pn)]); R[k]=acc.mean()
    print('%-18s held-out acc %.3f [%.3f, %.3f] | panel acc %.3f (%d/30)'%(k,acc.mean(),*np.percentile(bs,[2.5,97.5]),pa,round(pa*30)),flush=True)
    json.dump({str(v['id']):a for a,v in zip(pp,Pn)},open(f'{P}/experiments/E-0018/panel_{k}.json','w'),indent=0)
best=max(R,key=R.get); print('selected',best,'board-eligible',R[best]>=0.95)
