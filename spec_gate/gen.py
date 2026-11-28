# Generates greedy Llama 3.2 1B responses to Alpaca instructions: the tokens a drafter must predict.
import torch,json,sys,time,datasets
from transformers import AutoTokenizer,AutoModelForCausalLM
P='/SSD/huggingface/unsloth/Llama-3.2-1B-Instruct'; dev='cuda:1'; N=int(sys.argv[1]); OUT=sys.argv[2]
tk=AutoTokenizer.from_pretrained(P); tk.padding_side='left'; tk.pad_token=tk.eos_token
m=AutoModelForCausalLM.from_pretrained(P,torch_dtype=torch.float16,device_map=dev).eval()
ds=datasets.load_dataset('tatsu-lab/alpaca',split='train').shuffle(seed=0).select(range(N)); t0=time.time()
with open(OUT,'w') as f:
    for i in range(0,N,48):
        b=ds[i:i+48]; ps=[tk.apply_chat_template([{'role':'user','content':a+('\n'+c if c else '')}],tokenize=False,add_generation_prompt=True) for a,c in zip(b['instruction'],b['input'])]
        x=tk(ps,return_tensors='pt',padding=True,add_special_tokens=False).to(dev)
        with torch.no_grad(): y=m.generate(**x,max_new_tokens=128,do_sample=False,pad_token_id=tk.eos_token_id,temperature=None,top_p=None)
        L=x['input_ids'].shape[1]
        for j in range(len(ps)):
            pr=x['input_ids'][j][x['attention_mask'][j].bool()].tolist(); g=y[j,L:].tolist()
            if tk.eos_token_id in g: g=g[:g.index(tk.eos_token_id)+1]
            eot=[k for k,t in enumerate(g) if t in (128009,128001,128008)]
            if eot: g=g[:eot[0]+1]
            f.write(json.dumps(dict(p=pr,g=g))+'\n')
        if i%480==0: print(i,round(time.time()-t0),flush=True)
