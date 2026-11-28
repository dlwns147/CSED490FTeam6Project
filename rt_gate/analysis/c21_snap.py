# C21 probe: can a once-per-task text model map a reworded instruction onto the deployed task list ("instruction snapping")?
# The instruction is read once per task, so its cost does not touch the 50 ms control loop; only the snapped
# (original) instruction reaches our policy. Measures snap accuracy offline for several text models.
#   python c21_snap.py [device]
import sys,json,torch,open_clip
dev=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else 'cuda:2'
S='/tmp/claude-0/-NAS-SJ/c84a52fb-5b5b-4328-a900-85a1a6b308c6/scratchpad'
O=json.load(open(f'{S}/orig_desc.json')); TASKS=[O[str(i)] for i in range(10)]
P=json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/paraphrases_spatial.json'))
TEST=[('mine',int(k),v) for k,v in P.items() if not k.startswith('_')]
try:
    H=json.load(open(f'{S}/paraphrases_heldout.json')); TEST+=[('heldout',int(k),v) for k,vs in H.items() for v in vs]
except FileNotFoundError: pass
res={}
def report(name,pred):
    for src in ['mine','heldout']:
        z=[(t,p) for (s,t,_),p in zip(TEST,pred) if s==src]
        if z: res[(name,src)]=sum(t==p for t,p in z)/len(z); print(f'{name:28s} {src:8s} {sum(t==p for t,p in z)}/{len(z)}  wrong: {[(t,p) for t,p in z if t!=p]}',flush=True)
# 1. CLIP-RN50 text tower (what our policy uses), nearest of the 10 deployed instructions
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad():
    e=lambda xs:torch.nn.functional.normalize(m.encode_text(tok(xs).to(dev)).float(),dim=-1)
    T=e(TASKS); report('clip-rn50 nearest',(e([x for _,_,x in TEST])@T.T).argmax(1).tolist())
del m
# 1b. small sentence encoders (22-110M; run once per instruction, fine on the Pi CPU), nearest of the 10 deployed instructions
from transformers import AutoTokenizer,AutoModel
for path,pool in [('/SSD/huggingface/sentence-transformers/all-MiniLM-L6-v2','mean'),('/SSD/huggingface/BAAI/bge-small-en-v1.5','cls'),('/SSD/huggingface/BAAI/bge-base-en-v1.5','cls')]:
    tk=AutoTokenizer.from_pretrained(path); em=AutoModel.from_pretrained(path).to(dev).eval()
    def enc(xs):
        b=tk(xs,padding=True,return_tensors='pt').to(dev)
        with torch.no_grad(): h=em(**b).last_hidden_state
        v=h[:,0] if pool=='cls' else (h*b['attention_mask'][...,None]).sum(1)/b['attention_mask'].sum(1,keepdim=True)
        return torch.nn.functional.normalize(v.float(),dim=-1)
    n_=sum(x.numel() for x in em.parameters())/1e6; report(f'{path.split("/")[-1]} ({n_:.0f}M)',(enc([x for _,_,x in TEST])@enc(TASKS).T).argmax(1).tolist()); del em
if '--no_lm' in sys.argv: sys.exit(0)
# 2. small instruction-tuned LMs, closed-set multiple choice: logits of the option digit after the prompt (deterministic)
from transformers import AutoTokenizer,AutoModelForCausalLM
def mc(path):
    tk=AutoTokenizer.from_pretrained(path); lm=AutoModelForCausalLM.from_pretrained(path,torch_dtype=torch.float16).to(dev).eval()
    ids=[tk.encode(str(i),add_special_tokens=False)[0] for i in range(10)]; pred=[]
    opts='\n'.join(f'{i}: {t}' for i,t in enumerate(TASKS))
    for _,_,x in TEST:
        msg=[{'role':'user','content':f'A robot can do exactly these tasks:\n{opts}\n\nWhich task number does this request mean: "{x}"?\nAnswer with the number only.'}]
        kw={'enable_thinking':False} if 'Qwen3' in path else {}
        p=tk.apply_chat_template(msg,tokenize=False,add_generation_prompt=True,**kw)
        with torch.no_grad(): lg=lm(**tk(p,return_tensors='pt').to(dev)).logits[0,-1]
        pred.append(int(lg[ids].argmax()))
    n=sum(x.numel() for x in lm.parameters())/1e6; del lm; torch.cuda.empty_cache(); return pred,n
for path in ['/SSD/huggingface/Qwen/Qwen2.5-0.5B-Instruct','/SSD/huggingface/Qwen/Qwen3-0.6B','/SSD/huggingface/Qwen/Qwen2.5-1.5B-Instruct','/SSD/huggingface/Qwen/Qwen3-1.7B','/SSD/huggingface/Qwen/Qwen2.5-3B-Instruct']:
    pred,n=mc(path); report(f'{path.split("/")[-1]} ({n:.0f}M)',pred)
json.dump({f'{k[0]}|{k[1]}':v for k,v in res.items()},open(f'{S}/c21_snap.json','w'),indent=1)
