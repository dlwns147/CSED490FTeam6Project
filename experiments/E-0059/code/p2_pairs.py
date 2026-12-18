# E-0059 p2 part 2: paired records, ours (E-0029 g379, board) vs adapted TurboVLA (g359, board), same 210 cells (init 0, seed 5000). Stored records only.
import json,collections,numpy as np
P='experiments/E-0059/results/probes/'; I=P+'inputs/'
U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
def load(f):
    d=json.load(open(I+f)); o={}
    for k,v in d.items():
        r=v['rows'][0]; o[v['task']]=dict(ok=int(bool(r['ok'])),lift=r['t_lift'] is not None,t=r['t'])
    return o
PT=load('g379.json'); BC=load('ref_g339.json'); T=load('e59_g360.json'); SIM=load('e59_g338.json')
X=json.load(open(I+'p2_ext_g359.json')); TV={v['task']:dict(ok=int(bool(v['row']['ok'])),lift=v['row']['t_lift'] is not None,t=v['row']['t'],ninf=v['row']['ninf']) for v in X.values() if v['run']=='g359'}
tasks=sorted(PT); assert tasks==sorted(TV)==sorted(BC)==sorted(T)
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; bases=sorted({U[t]['base'] for t in tasks}); RAM='on_the_ramekin'
L=[]; pr=lambda *a: L.append(' '.join(str(x) for x in a))
def stage(o): return 'ok' if o['ok'] else ('fail_after_lift' if o['lift'] else 'fail_no_lift')
def four(A,B,sel):
    c=collections.Counter((A[t]['ok'],B[t]['ok']) for t in sel); return c[(1,1)],c[(1,0)],c[(0,1)],c[(0,0)]
pr('# p2 part 2: ours (board, E-0029 g379) vs adapted TurboVLA (board, g359) on the same 210 cells\n')
pr('Totals: ours',sum(PT[t]['ok'] for t in tasks),'adapted TV',sum(TV[t]['ok'] for t in tasks),'BCall(board)',sum(BC[t]['ok'] for t in tasks),'pi0.5 (sim)',sum(T[t]['ok'] for t in tasks),'; panel sizes: families',collections.Counter(U[t]['family'] for t in tasks).most_common(),'\n')
pr('## both / only ours / only TV / neither')
pr('| group | n | both | only ours | only TV | neither | ours % | TV % | diff (pts) |\n|---|---|---|---|---|---|---|---|---|')
def row(name,sel):
    a,b,c,d=four(PT,TV,sel); n=len(sel); pr('|',name,'|',n,'|',a,'|',b,'|',c,'|',d,'|',round(100*(a+b)/n,1),'|',round(100*(a+c)/n,1),'|',round(100*(b-c)/n,1),'|')
row('all',tasks)
for f in fam: row(f,[t for t in tasks if U[t]['family']==f])
pr('\n| base task | n | both | only ours | only TV | neither | ours % | TV % | diff (pts) |\n|---|---|---|---|---|---|---|---|---|')
for b in bases: row(b,[t for t in tasks if U[t]['base']==b])
row('all without '+RAM,[t for t in tasks if U[t]['base']!=RAM])
# disagreement share
dis=sum(PT[t]['ok']!=TV[t]['ok'] for t in tasks); pr('\nDisagreement share ours vs TV:',dis,'/210 =',round(dis/210,4),'; ours vs BCall board',sum(PT[t]['ok']!=BC[t]['ok'] for t in tasks),'; TV vs BCall',sum(TV[t]['ok']!=BC[t]['ok'] for t in tasks),'; TV vs pi0.5',sum(TV[t]['ok']!=T[t]['ok'] for t in tasks))
# failure stages
pr('\n## failure stage (no lift / after lift)'); 
for nm,o in (('ours',PT),('TV',TV),('BCall',BC),('pi0.5',T)):
    pr(nm,dict(collections.Counter(stage(o[t]) for t in tasks if not o[t]['ok'])))
pr('\nby family: failures no-lift/after-lift (ours | TV)'); pr('| family | ours no lift | ours after lift | TV no lift | TV after lift |\n|---|---|---|---|---|')
for f in fam:
    s=[t for t in tasks if U[t]['family']==f]; pr('|',f,'|',sum(stage(PT[t])=='fail_no_lift' for t in s),'|',sum(stage(PT[t])=='fail_after_lift' for t in s),'|',sum(stage(TV[t])=='fail_no_lift' for t in s),'|',sum(stage(TV[t])=='fail_after_lift' for t in s),'|')
pr('\nTV episode length (steps, mean): ok',round(np.mean([TV[t]['t'] for t in tasks if TV[t]['ok']]),1),'fail',round(np.mean([TV[t]['t'] for t in tasks if not TV[t]['ok']]),1),'; ours ok',round(np.mean([PT[t]['t'] for t in tasks if PT[t]['ok']]),1),'; decisions per episode TV mean',round(np.mean([TV[t]['ninf'] for t in tasks]),1))
# ramekin apart, every policy
pr('\n## base task',RAM,'apart (stored records)'); ram=[t for t in tasks if U[t]['base']==RAM]
pr('| policy | n | success | % | rest-of-panel % |\n|---|---|---|---|---|')
for nm,o in (('ours (board)',PT),('adapted TV (board)',TV),('BCall (board)',BC),('BCall (sim)',SIM),('pi0.5 (sim)',T)):
    r=[t for t in tasks if U[t]['base']!=RAM]; pr('|',nm,'|',len(ram),'|',sum(o[t]['ok'] for t in ram),'|',round(100*np.mean([o[t]['ok'] for t in ram]),1),'|',round(100*np.mean([o[t]['ok'] for t in r]),1),'|')
pr('ramekin cells by family:',dict(collections.Counter(U[t]['family'] for t in ram)))
# intervals: one resampling of clusters, 20000 draws, seed 20261201
def ci(sel,cluster,B=20000,seed=20261201):
    rng=np.random.default_rng(seed); d=np.array([PT[t]['ok']-TV[t]['ok'] for t in sel],float); cl=np.array([cluster(t) for t in sel]); ks=sorted(set(cl))
    s=np.array([d[cl==k].sum() for k in ks]); n=np.array([(cl==k).sum() for k in ks]); idx=rng.integers(0,len(ks),size=(B,len(ks)))
    est=s[idx].sum(1)/n[idx].sum(1); return 100*d.mean(),100*np.percentile(est,[2.5,97.5]),100*est.std(),len(ks)
pr('\n## difference ours - adapted TV (points), cluster bootstrap, clusters resampled once, 20000 draws, seed 20261201, ratio estimator (cells weighted)')
pr('| cells | clusters | point | 95% interval | SE |\n|---|---|---|---|---|')
res={}
for nm,sel in (('all 210',tasks),('without '+RAM,[t for t in tasks if U[t]['base']!=RAM])):
    for cn,fn in (('base task',lambda t:U[t]['base']),('family',lambda t:U[t]['family'])):
        p,(lo,hi),se,k=ci(sel,fn); res[(nm,cn)]=(p,lo,hi,se); pr('|',nm,'|',cn,k,'|',round(p,2),'|','[%.1f, %.1f]'%(lo,hi),'|',round(se,2),'|')
# equal-family weighting (the Q-Pi40 rule) for reference: family-stratified, cells resampled within family
rng=np.random.default_rng(20261201); d=np.array([PT[t]['ok']-TV[t]['ok'] for t in tasks],float); F=np.array([fam.index(U[t]['family']) for t in tasks])
est=np.mean([d[F==k][rng.integers(0,(F==k).sum(),size=(20000,(F==k).sum()))].mean(1) for k in range(7)],axis=0)
pr('Q-Pi40 rule (family-stratified, cells within family): point',round(100*d.mean(),2),'interval',np.round(100*np.percentile(est,[2.5,97.5]),1).tolist())
# base-task spread of the difference (needed for part 4)
bd=[np.mean([PT[t]['ok']-TV[t]['ok'] for t in tasks if U[t]['base']==b]) for b in bases]; bn=[sum(U[t]['base']==b for t in tasks) for b in bases]
pr('\nbase-task mean differences (pts):',dict(zip(bases,[round(100*x,1) for x in bd])),'n',bn,'; SD across base tasks',round(100*np.std(bd,ddof=1),2)); fd=[np.mean([PT[t]['ok']-TV[t]['ok'] for t in tasks if U[t]['family']==f]) for f in fam]
pr('family mean differences (pts):',dict(zip(fam,[round(100*x,1) for x in fd])),'SD',round(100*np.std(fd,ddof=1),2))
open(P+'p2_pairs.md','w').write('\n'.join(L)); print('\n'.join(L))
json.dump(dict(disagree=dis,base_diff=dict(zip(bases,bd)),fam_diff=dict(zip(fam,fd)),res={'|'.join(k):v for k,v in res.items()}),open(P+'p2_pairs.json','w'))
