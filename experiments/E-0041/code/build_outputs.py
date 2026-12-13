# results/outputs.jsonl: per cell and arm the executed output summary (steps, success, request / delay log, queries, signals recorded by the runner); actlogs (per-step actions after the branch) to results/actlog/*.json
import json,glob,os,sys
raw,res=sys.argv[1],sys.argv[2]; os.makedirs(res+'/actlog',exist_ok=True); n=0
with open(res+'/outputs.jsonl','w') as f:
    for fn in sorted(glob.glob(raw+'/*.json')):
        J=json.load(open(fn)); t=J['args']['task']
        for r in J['rows']:
            key=f"t{t}_i{r['ep']}_{r['mode']}"; al=None
            if r['actlog']: al=f'actlog/{key}.json'; json.dump(r['actlog'],open(res+'/'+al,'w'))
            f.write(json.dumps(dict(unit=f"t{t}_i{r['ep']}",task=t,arm=r['mode'],ok=bool(r['ok']),steps=r['t'],t_ok=r['t_ok'],t_branch=r['t_branch'],n_actions=r['acts'],n_queries_after_branch=r['n_q_after'],n_requests=len(r['dlog']),
                delays=r['dlog'][:3]+['...'] if len(r['dlog'])>3 else r['dlog'],delay_mean=(sum(d for _,d in r['dlog'])/len(r['dlog']) if r['dlog'] else None),delay_hist={str(k):sum(1 for _,d in r['dlog'] if d==k) for k in (1,2,3,4)},
                chk=r['chk'],snapinfo=r['snapinfo'],roff=r['e33'].get('roff'),drmin=r['e33'].get('drmin'),holds=r['holds'],actlog=al))+'\n'); n+=1
print('outputs rows',n)
