import json,glob,numpy as np,collections
def load(pat):
    by=collections.defaultdict(dict)
    for f in sorted(glob.glob(pat)):
        J=json.load(open(f)); t=J['args']['task']
        for r in J['rows']: by[(t,r['ep'])][r['mode']]=r
    return by
B1=load('results/raw/p1_t[0-9].json'); B2=load('results/raw/p1b_t[0-9].json'); out=[]
def al(x,y):
    la={t:a for t,a in x['actlog']}; lc={t:a for t,a in y['actlog']}; ks=sorted(set(la)&set(lc))
    d=[np.abs(np.array(la[k])-np.array(lc[k])).max() for k in ks]; return (max(d) if d else 0.0), next((k for k,v in zip(ks,d) if v>1e-3),None)
# run-to-run: arm a, outcome + t_branch
same_branch=sum(B1[c]['a']['t_branch']==B2[c]['a']['t_branch'] for c in B1); same_ok=sum(B1[c]['a']['ok']==B2[c]['a']['ok'] for c in B1)
out.append(f"run1 vs run2 arm a (full episode from reset): t_branch equal {same_branch}/40, success equal {same_ok}/40, t equal {sum(B1[c]['a']['t']==B2[c]['a']['t'] for c in B1)}/40")
elig=[c for c in B2 if B2[c]['a']['t_branch'] is not None]
out.append(f"run2: eligible {len(elig)}/40; a succ {sum(B2[c]['a']['ok'] for c in B2)}/40")
ex={'ac':0,'ad':0,'cd':0}; ag={'ac':0,'ad':0,'cd':0}; rec=[]
for c in elig:
    r=B2[c]
    for k,(x,y) in {'ac':('a','c'),'ad':('a','d'),'cd':('c','d')}.items():
        m,f=al(r[x],r[y]); ex[k]+= m<=1e-3; ag[k]+= bool(r[x]['ok'])==bool(r[y]['ok'])
    rec.append((c,al(r['a'],r['c'])[1],al(r['c'],r['d'])[1],r['a']['ok'],r['c']['ok'],r['d']['ok'],r['b']['ok']))
out.append(f"eligible cells {len(elig)}: exact action replay (max|dact|<=1e-3): a-c {ex['ac']}, a-d {ex['ad']}, c-d {ex['cd']}; outcome agreement a-c {ag['ac']}, a-d {ag['ad']}, c-d {ag['cd']}")
out.append("cell, first diverge a-c, first diverge c-d, ok a,c,d,b"); out+=["  "+str(x) for x in rec]
A=sum(B2[c]['a']['ok'] for c in elig);Bq=sum(B2[c]['b']['ok'] for c in elig);C=sum(B2[c]['c']['ok'] for c in elig);D=sum(B2[c]['d']['ok'] for c in elig)
out.append(f"run2 eligible successes: a {A}, b {Bq}, c {C}, d {D}; teacher-only {sum(B2[c]['b']['ok'] and not B2[c]['a']['ok'] for c in elig)}, N-only {sum(B2[c]['a']['ok'] and not B2[c]['b']['ok'] for c in elig)}; 40-cell diff b-a {(Bq-A)/40*100:+.1f} pp")
for m in 'abcd':
    rr=[r[m] for r in B2.values() if m in r]; out.append(f"run2 arm {m}: {len(rr)} rows, loop_s sum {sum(x['loop_s'] for x in rr):.0f}")
open('results/probes/p1b_numbers.txt','w').write('\n'.join(out)); print('\n'.join(out))
