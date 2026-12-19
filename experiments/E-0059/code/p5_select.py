# E-0059 p5: the four used cells by a rule fixed before any run: the lowest task id in each class (classes in this order), never a task of cells_d1.json
import json
e=json.load(open('results/probes/inputs/p3_ext_g359_g379.json')); c=json.load(open('results/cells_d1.json'))
new={x['task'] for k in ('panel210','dev70') for x in c[k]}
tasks=sorted({int(k.split(':')[1]) for k in e})
def fam(t): return 'Backg' if t<270 else 'Robot' if t<615 else 'Camer' if t<1002 else 'Langu' if t<1397 else 'Senso' if t<1735 else 'Objec' if t<2122 else 'Light'
rec={t:dict(tv=e[f'g359:{t}']['ok'],ours=e[f'g379:{t}']['ok'],fam=fam(t)) for t in tasks if t not in new}
print('excluded (in cells_d1):',sorted(set(tasks)&new))
pick={}
def first(name,f):
    for t in sorted(rec):
        if t not in pick.values() and f(rec[t]): pick[name]=t; return
first('ordinary_success',lambda r:r['tv'] and r['ours'] and r['fam']!='Senso')
first('sensor',lambda r:r['tv'] and r['ours'] and r['fam']=='Senso')
first('rival_fails_to_limit',lambda r:(not r['tv']) and r['ours'])
first('ours_fails_to_limit',lambda r:(not r['ours']) and r['tv'])
out={k:dict(task=t,**rec[t],recorded_ours=e[f'g379:{t}'],recorded_tv=e[f'g359:{t}']) for k,t in pick.items()}
json.dump(out,open('results/probes/p5/cells4.json','w'),indent=1); print(json.dumps({k:(v['task'],v['fam'],v['tv'],v['ours']) for k,v in out.items()}))
