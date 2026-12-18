# E-0059 p1 step 2: largest disjoint panel (30 per family, even base tasks) in two versions. Not frozen, not run.
import json,collections,numpy as np
from scipy.optimize import linprog
S='/login-scratch/claude-9112/s/112756390373/scratchpad'; OUT='experiments/E-0059/results/probes'
U=json.load(open(S+'/rec/universe.json')); V=U['V']; marks=json.load(open(S+'/rec/marks.json'))
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; BT=sorted({v['base'] for v in V})
used_t=collections.defaultdict(set)
for k,m in marks.items():
    t,i=map(int,k.split('_')); used_t[t].add(i)
# classification of variants for the head in use + control: trained = any train/collect mark
def trained(t): return any(x.startswith('train') or 'other head' in x for i in used_t[t] for x in marks[f'{t}_{i}'])
unseen={}; allv={}
for v in V:
    c=(v['family'],v['base']); allv.setdefault(c,[]).append(v['task'])
    if v['task']>=10 and not used_t[v['task']]: unseen.setdefault(c,[]).append(v['task'])
def flow(cap,per_fam=30,per_base=21):
    # transport LP (totally unimodular -> integral): max sum x_fb, x_fb<=cap, sum_b x<=per_fam, sum_f x<=per_base
    keys=[(f,b) for f in fam for b in BT if cap.get((f,b),0)>0]
    n=len(keys); A=[];ub=[]
    for f in fam: A.append([1 if k[0]==f else 0 for k in keys]); ub.append(per_fam)
    for b in BT: A.append([1 if k[1]==b else 0 for k in keys]); ub.append(per_base)
    r=linprog(-np.ones(n),A_ub=np.array(A),b_ub=ub,bounds=[(0,cap[k]) for k in keys],method='highs-ds')
    x={k:int(round(v)) for k,v in zip(keys,r.x)}
    return int(round(-r.fun)),x
res=[]
def rep(name,cap,per_fam=30,per_base=21):
    val,x=flow(cap,per_fam,per_base)
    pf={f:sum(x.get((f,b),0) for b in BT) for f in fam}; pb={b:sum(x.get((f,b),0) for f in fam) for b in BT}
    res.append((name,val,pf,pb))
    return val,x
capa1={(f,b):min(len(unseen.get((f,b),[])),3) for f in fam for b in BT}
capa1x={(f,b):len(unseen.get((f,b),[])) for f in fam for b in BT}
capb={(f,b):3 for f in fam for b in BT}
rep('(a) unseen variants, one scene per variant, at most 3 per family x base cell',capa1)
rep('(a) unseen variants, one scene per variant, flexible per cell (family 30, base 21)',capa1x)
rep('(a) unseen variants, two scenes per variant (different inits), flexible per cell',{k:2*c for k,c in capa1x.items()})
rep('(a) six families only (no Language), 30 per family, per base 18',{k:v for k,v in capa1x.items() if k[0]!='Langu'},30,18)
rep('(b) seen variants with fresh init, 3 per cell, distinct variants',{k:min(len(allv[k]),3) for k in capb})
# training pool left after panel (a) flexible
val,x=flow(capa1x)
left=collections.Counter(); 
for (f,b),vs in unseen.items(): left[f]+=len(vs)-x.get((f,b),0)
short=[(f,b,len(unseen.get((f,b),[]))) for f in fam for b in BT if len(unseen.get((f,b),[]))<3]
with open(OUT+'/p1_panel.md','w') as f:
    f.write('# panel (step 2): largest disjoint layouts (not frozen, not run)\n\n')
    for name,val,pf,pb in res:
        f.write(f'## {name}\n- scenes: **{val}** of 210. per family {pf}\n- per base task {pb}\n\n')
    f.write('## Cells with fewer than 3 unseen variants (family, base task, count)\n'+'; '.join(f'{a}/{b.split("_")[-1]}:{c}' for a,b,c in short)+f'\n\n({len(short)} of 70 cells)\n')
    f.write('\n## Unseen variants left after the flexible (a) panel, by family\n'+str(dict(left))+'\n')
    f.write('\n## Version (a) flexible layout, scenes per family x base task\n| base | '+' | '.join(fam)+' |\n|---|'+'---|'*7+'\n')
    for b in BT: f.write(f'| {b} | '+' | '.join(str(x.get((fm,b),0)) for fm in fam)+' |\n')
print(open(OUT+'/p1_panel.md').read())
