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
elig=[c for c in B2 if B2[c]['a']['t_branch'] is not None]
rec=[(c,al(B1[c]['a'],B2[c]['a'])) for c in elig]
out.append(f"arm a run1 vs run2 (independent full episodes), eligible cells {len(elig)}: exact in {sum(1 for _,(m,f) in rec if m<=1e-3)}; diverging: "+str([(c,f) for c,(m,f) in rec if m>1e-3]))
# restored vs original across both runs
n=0;ex=0
for B in (B1,B2):
    for c in elig:
        for m in 'cd':
            if m in B[c]: n+=1; ex+= al(B[c]['a'],B[c][m])[0]<=1e-3
out.append(f"restored replay (c, d) vs its own run's a: exact {ex}/{n}")
open('results/probes/p1c_numbers.txt','w').write('\n'.join(out)); print('\n'.join(out))
