# E-0059 S2 call 1: the split of the log rate ratio (success fraction, actions per success, ticks per action) on the 210 archived g379/g359 pairs. usage (project root): archive_split.py OUT.json
import sys,json,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import analyze_e0059_throughput as T
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); U={x['task']:x for x in json.load(open(P+'inputs/universe.json'))['V']}
cells=[dict(task=x['task'],init=0,family=U[x['task']]['family'],base=U[x['task']]['base']) for x in d.values() if x['run']=='g379']
rows=[dict(cell=[x['task'],0],arm='ours' if x['run']=='g379' else 'rival',ok=bool(x['ok']),t_ok=x['t_ok'],t_end=x['t'],acts=x['acts'],acts_at_success=x['acts'] if x['ok'] else None,start_sha=str(x['task'])) for x in d.values()]
out={}
for w in ('family','cell'):
    keys,fam,base,per,sc,seen=T._per(rows,cells,None,None); s=T.rate_split(per,fam,w); e=T.estimate(per,fam,base,w)['fixed']; s['ratio_estimator']=e['ratio']; s['log_ratio_estimator']=math.log(e['ratio']); s['check_sum']=s['success_fraction']+s['actions_per_success']+s['ticks_per_action']; out[w]=s
    print(w,json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in s.items() if k not in('rival','ours')}),'\n   rival',{k:round(v,3) for k,v in s['rival'].items()},'ours',{k:round(v,3) for k,v in s['ours'].items()})
json.dump(out,open(sys.argv[1],'w'),indent=1)
