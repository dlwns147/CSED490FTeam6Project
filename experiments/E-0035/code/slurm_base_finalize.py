# E-0035 call 3: base-arm raw jsons -> results/base/per_unit.jsonl + summary.md. Usage: slurm_base_finalize.py RAWDIR OUTDIR
import sys,json,glob,os,re,collections,numpy as np
raw,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); U=[]; miss=[]
EXP={'F3_v10':(10,20),'F2_d8t':(10,10),'REG_static':(10,10)}
for fam,(nt,ne) in EXP.items():
    for t in range(nt):
        f=f'{raw}/{fam}_base_t{t}.json'
        if not os.path.exists(f): miss.append((fam,t,'file')); continue
        d=json.load(open(f)); a=d['args']; got=set()
        for r in d['rows']:
            got.add(r['ep'])
            ok=bool(r['ok']); ph='success' if ok else ('no_lift' if r['t_lift'] is None else 'lifted_not_placed')
            U.append(dict(metric='success',group='base',family=fam,task=t,init=a['init0']+r['ep'],seed=a['seed']+r['ep'],unit=f'{fam}-t{t}-i{a["init0"]+r["ep"]}',value=int(ok),t_ok=r['t_ok'],t_end=r['t'],t_lift=r['t_lift'],phase=ph,n_dec=r.get('ninf'),dmin=r.get('dmin'),by=dict(family=fam,task=t,model='base'),raw=os.path.basename(f)))
        for e in range(ne):
            if e not in got: miss.append((fam,t,e))
with open(f'{out}/per_unit.jsonl','w') as g:
    for u in U: g.write(json.dumps(u)+'\n')
L=['# E-0035 base arm (t2_ours_para_t.pt) — Slurm evaluation','',f'episodes: {len(U)}; missing cells: {miss or "none"}','','## success by family x task (n, successes)','']
for fam in EXP:
    L.append(f'### {fam}'); L.append('| task | n | success | rate |'); L.append('|--|--|--|--|')
    for t in range(EXP[fam][0]):
        x=[u['value'] for u in U if u['family']==fam and u['task']==t]
        if x: L.append(f'| {t} | {len(x)} | {sum(x)} | {np.mean(x):.2f} |')
    x=[u['value'] for u in U if u['family']==fam]
    if x: L.append(f'| all | {len(x)} | {sum(x)} | {np.mean(x):.3f} |')
    c=collections.Counter(u['phase'] for u in U if u['family']==fam); L.append(f'failure phases: {dict(c)}'); L.append('')
open(f'{out}/summary.md','w').write('\n'.join(L)); print('\n'.join(L[:6]))
