# P-REF expert qualification audit (QUEUE 2026-12-01, Codex round 10). Input g334: exp_s{0,1}{A,B}_t*.json (expert) and ref_s0A_t*.json (BCall).
import json,glob,sys,numpy as np
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g334'
def rows(pat):
    out=[]
    for f in sorted(glob.glob(f'{G}/{pat}')):
        d=json.load(open(f)); t=d['args']['task']
        for r in d['rows']: out.append(dict(r,task=t))
    return out
ok=True
for cell in ('s0A','s0B','s1A','s1B'):
    R=rows(f'exp_{cell}_t*.json'); n=len(R)
    nm=lambda r:r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B']
    fl=sum(r['xinst']['first_lift']==nm(r) for r in R)
    def placed(r):
        P=r['xinst']['fin']; bk=[k for k in P if k.startswith('basket')][0]; return np.linalg.norm(np.array(P[nm(r)][:2])-np.array(P[bk][:2]))<0.05
    pl=sum(placed(r) for r in R); c=fl>=45 and pl>=45 and n==50; ok&=c
    print(f'{cell}: n {n}, named first lift {fl}/50, named placed {pl}/50 -> {"PASS" if c else "FAIL"}')
def style(r):
    tr=np.array(r['tr']); g=tr[:,7]; cl=np.where(g>0)[0]
    if not len(cl): return None
    i=cl[0]; rel=tr[i,4:6]-tr[i,1:3]; j=max(i-10,0); v=tr[i,4:7]-tr[j,4:7]; ang=np.degrees(np.arctan2(np.linalg.norm(v[:2]),-v[2]+1e-9))
    opens=np.sum(np.diff((g>0).astype(int))==1)
    return dict(rel=rel,dz=float(tr[i,6]-tr[i,3]),ang=ang,tc=i,tl=(r['t_lift']-i) if r['t_lift'] is not None else None,second=opens>=2)
E={(r['task'],r['ep']):r for r in rows('exp_s0A_t*.json')}; F={(r['task'],r['ep']):r for r in rows('ref_s0A_t*.json')}
k=[c for c in E if c in F and E[c]['ok'] and F[c]['ok']]; print('shared nominal-A successes',len(k)); c1=len(k)>=40
SE={c:style(E[c]) for c in k}; SF={c:style(F[c]) for c in k}; k=[c for c in k if SE[c] and SF[c]]
dg=np.median([np.linalg.norm(SE[c]['rel']-SF[c]['rel']) for c in k]); da=np.median([abs(SE[c]['ang']-SF[c]['ang']) for c in k])
mtE,mtF=np.median([SE[c]['tc'] for c in k]),np.median([SF[c]['tc'] for c in k]); mlE=np.median([SE[c]['tl'] for c in k if SE[c]['tl'] is not None]); mlF=np.median([SF[c]['tl'] for c in k if SF[c]['tl'] is not None])
s2=np.mean([SE[c]['second'] for c in k])-np.mean([SF[c]['second'] for c in k])  # amended (Codex round 11): one-sided, expert - BCall <= 10 pt
dh=abs(np.median([SE[c]['dz']-SF[c]['dz'] for c in k]))  # amended: |median paired height difference| <= 1 cm
c2=dg<=0.01 and da<=15 and dh<=0.01 and 0.8<=mtE/mtF<=1.2 and 0.8<=mlE/mlF<=1.2 and s2<=0.10
print(f'grasp point |diff| median {100*dg:.2f} cm (<=1), approach angle |diff| {da:.1f} deg (<=15), first close {mtE:.0f} vs {mtF:.0f} steps, close-to-lift {mlE:.0f} vs {mlF:.0f}, second-close share diff (expert-BCall) {100*s2:.0f} pt, height |diff| {100*dh:.2f} cm -> {"PASS" if c1 and c2 else "FAIL"}')
for t in sorted({c[0] for c in k}):
    kk=[c for c in k if c[0]==t]; print('  task',t,'grasp diff %.1f cm'%(100*np.median([np.linalg.norm(SE[c]['rel']-SF[c]['rel']) for c in kk])),'close step %d vs %d'%(np.median([SE[c]['tc'] for c in kk]),np.median([SF[c]['tc'] for c in kk])))
print('AUDIT', 'PASS' if ok and c1 and c2 else 'FAIL')
