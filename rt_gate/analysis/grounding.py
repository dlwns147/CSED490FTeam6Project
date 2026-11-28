# P-G0 (QUEUE 2026-11-26 11:51 UTC): grounding vs. tracking on Spatial 10 cm/s, from --trace rows (g218).
# A failed episode is "wrong-bowl" if, at the first close command, the nearest object in xy is a black bowl other than the target,
# or a non-target black bowl rose >= 3 cm during the episode (classification fixed before data).
# Rule: grounding explains the gap if (student wrong-bowl rate - teacher wrong-bowl rate) >= half of (teacher - student) success.
#   python grounding.py g218/dag2tr_rand_v10 g218/pi05tr_rand_v10
import json,glob,sys,numpy as np
def cls(r):
    if r['ok']: return 'ok'
    tg=r['target']; bowls=[k for k in r['rise'] if 'black_bowl' in k and k!=tg]
    if any(r['rise'][k]>=0.03 for k in bowls): return 'wrong_bowl'
    fc=r.get('first_close')
    if fc and fc['d']:
        near=min(fc['d'],key=fc['d'].get)
        if near in bowls: return 'wrong_bowl'
    return 'other_fail'
def load(pat):
    out=[]
    for f in sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{pat}_sc*.json')):
        d=json.load(open(f)); c=(d['args']['seed'],d['args']['task'])
        out+=[(c,cls(r)) for r in d['rows']]
    return out
S,T=load(sys.argv[1]),load(sys.argv[2]); rng=np.random.default_rng(0)
def rates(L):
    n=len(L); return {k:sum(x[1]==k for x in L)/n for k in ('ok','wrong_bowl','other_fail')}
rs,rt=rates(S),rates(T)
for nm,r,L in (('student',rs,S),('teacher',rt,T)): print(nm,len(L),{k:round(100*v,1) for k,v in r.items()})
gap=rt['ok']-rs['ok']; wb=rs['wrong_bowl']-rt['wrong_bowl']
print(f'success gap (teacher - student) {100*gap:.1f}; wrong-bowl excess (student - teacher) {100*wb:.1f}; rule: excess >= gap/2 = {100*gap/2:.1f} -> {"MET" if wb>=gap/2 else "NOT MET"}')
cl=sorted({c for c,_ in S}&{c for c,_ in T}); B=[]
for _ in range(4000):
    pick=rng.choice(len(cl),len(cl)); cs=[cl[i] for i in pick]
    s=[x for c in cs for x in S if x[0]==c]; t=[x for c in cs for x in T if x[0]==c]
    a,b=rates(s),rates(t); B.append(((a['wrong_bowl']-b['wrong_bowl'])-(b['ok']-a['ok'])/2))
print('bootstrap 95% CI of (excess - gap/2):',np.round(100*np.percentile(B,[2.5,97.5]),1))
