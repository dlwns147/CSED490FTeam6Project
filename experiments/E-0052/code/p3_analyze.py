import json,sys,glob,re,math,numpy as np,collections
D=sys.argv[1]; TAG=sys.argv[2] if len(sys.argv)>2 else 'full'; OUT=sys.argv[3] if len(sys.argv)>3 else None
rows=[]; wall={}
for t in range(10):
    try: d=json.load(open(f'{D}/{TAG}_t{t}.json'))
    except Exception: continue
    for r in d['rows']: r['task']=t; rows.append(r)
    lg=open(f'{D}/{TAG}_t{t}.log').read(); wall[t]=d['prof']['t_end']-d['prof']['t_proc']
by=collections.defaultdict(dict)
for r in rows: by[(r['task'],r['ep'])][r['p3']['mode']]=r
units=[]; native=[]
for (t,ep),m in sorted(by.items()):
    a=m['a']['p3']; native.append(dict(task=t,ep=ep,wall=sum(x['p3']['wall_s'] for x in m.values()),rel=a['rel'],kinfo=a['kinfo'],reject=a['reject'],nreq=a['nreq'],rev=a['rev_all']))
    if 'R' not in m: continue
    k=a['kinfo']; r=k['kstar']; u=dict(task=t,ep=ep,kstar=r,rel=a['rel'],kinfo=k,support='off' if a['rel']['offsup'] else 'on',diag=m['R']['p3']['diag'])
    for X in 'NSCV':
        p=m[X]['p3']; cm=[c for c in p['cmds'] if c[2]==r and c[3]=='p' and c[0]>=r]
        rel=p['rel']; Y=int(rel is not None and rel['kstar']==r and rel['src']=='p')
        u['Y_'+X]=Y; u['min_'+X]=min([c[1] for c in cm]) if cm else None; u['rel_t_'+X]=rel['t'] if rel else None; u['relsrc_'+X]=(rel['kstar'] if rel else None)
        u['cm_'+X]=[(c[0],c[1]) for c in cm]
    units.append(u)
L=[]; P=lambda *a:L.append(' '.join(str(x) for x in a))
P('episodes started',len(native),'| native released',sum(1 for n in native if n['rel']),'| kinfo eligible',len(units),'| rejects',collections.Counter((n['reject'] or ('norel' if not n['rel'] else ('ok-elig' if n['kinfo'] and n['kinfo']['eligible'] else 'inelig'))) for n in native))
inel=collections.Counter()
for n in native:
    k=n['kinfo']
    if k and not k['eligible']: inel['src_h' if k['src']!='p' else 'nosnap' if not k['snap_found'] else 'norev' if k['rev'] is None else 'rel-rev>10' if k['rel_minus_rev']>10 else 'frames_not_post' if not k['frames_post'] else 'other']+=1
P('ineligible released reasons',dict(inel))
P('\nper task: started | released | eligible (off/on) | yield per episode started | Y_N Y_S Y_C Y_V (eligible)')
tab={}
for t in range(10):
    n=[x for x in native if x['task']==t]; u=[x for x in units if x['task']==t]
    off=[x for x in u if x['support']=='off']; on=[x for x in u if x['support']=='on']
    tab[t]=dict(n=len(n),rel=sum(1 for x in n if x['rel']),el=len(u),off=len(off),on=len(on),Y={X:sum(x['Y_'+X] for x in u) for X in 'NSCV'},Yoff={X:sum(x['Y_'+X] for x in off) for X in 'NSCV'})
    P(t,tab[t]['n'],tab[t]['rel'],f"{len(u)} ({len(off)}/{len(on)})",f"{len(u)/max(len(n),1):.2f}",tab[t]['Y'])
def disc(a,b,us): return (sum(1 for x in us if x['Y_'+a]==1 and x['Y_'+b]==0),sum(1 for x in us if x['Y_'+a]==0 and x['Y_'+b]==1))
P('\nreproduction of native release (all eligible): N',sum(x['Y_N'] for x in units),'/',len(units),'; S',sum(x['Y_S'] for x in units),'/',len(units),' (by support off/on): N',[sum(x['Y_N'] for x in units if x['support']==s) for s in ('off','on')],'S',[sum(x['Y_S'] for x in units if x['support']==s) for s in ('off','on')])
P('native release tick == N release tick:',sum(1 for x in units if x['rel_t_N']==x['rel']['t']),'/',len(units))
for pair in (('S','C'),('S','V'),('N','S')):
    for s in ('off','on','all'):
        us=[x for x in units if s=='all' or x['support']==s]; b,c=disc(*pair,us); P(f'discord {pair[0]}-{pair[1]} support={s}: n={len(us)} {pair[0]}=1&{pair[1]}=0: {b}  {pair[0]}=0&{pair[1]}=1: {c}')
P('\nper-task discordance S-C / S-V (S=1,X=0 ; S=0,X=1), off|on support')
for t in range(10):
    u=[x for x in units if x['task']==t]; P(t,{s:(disc('S','C',[x for x in u if x['support']==s]),disc('S','V',[x for x in u if x['support']==s])) for s in ('off','on')})
P('\nmin executed gripper value (plan-k* commands in window): per arm, by support: median [min,max] and count with value<0')
for s in ('off','on'):
    us=[x for x in units if x['support']==s]
    for X in 'NSCV':
        v=[x['min_'+X] for x in us if x['min_'+X] is not None]
        if v: P(s,X,'n',len(v),'median %.3f min %.3f max %.3f'%(np.median(v),min(v),max(v)),'n<0:',sum(1 for z in v if z<0))
dg=[x['diag'] for x in units]
for key in ('native_vs_N','N_vs_S_arm','N_vs_S_grip','S_vs_C_arm','S_vs_C_grip','S_vs_V_grip'):
    v=[d[key] for d in dg if d[key] is not None]; P(key,'n',len(v),'median %.4f max %.4f'%(np.median(v),max(v)))
P('simhash equal before/after R renders:',sum(d['simhash_equal'] for d in dg),'/',len(dg))
P('rel_t - t_rev (eligible):',collections.Counter(x['kinfo']['rel_minus_rev'] for x in units))
P('kstar idx in plan (release command index):',collections.Counter(x['rel']['idx'] for x in units))
P('\nGPU: per-task process wall (s, incl. startup)',{t:round(w) for t,w in wall.items()},'sum',round(sum(wall.values())),'s; sum of per-row loop wall',round(sum(n['wall'] for n in native)),'s')
tot=sum(wall.values()); ne=len(units); nst=len(native)
P('GPU-s per episode started %.1f ; per eligible unit incl. rejected %.1f ; per off-support eligible unit %.1f'%(tot/max(nst,1),tot/max(ne,1),tot/max(sum(1 for x in units if x['support']=='off'),1)))
# projection: 1500 episodes / 6 GPU-h, off-support
off=[x for x in units if x['support']=='off']; noff=len(off)
if nst and noff:
    sec=tot/nst; n_by_gpu=6*3600/sec; neps=min(1500,n_by_gpu); n_off=noff/nst*neps
    b,c=disc('S','C',off); b2,c2=disc('S','V',off)
    # necessity among off-support = P(S=1,C=0)-P(S=0,C=1) paired risk difference; SE from observed discordance (zero-discordance: Clopper-Pearson upper bound 95% of rate)
    def hw(b,c,n,N):
        if n==0: return None
        k=b+c
        if k==0:
            ub=1-(0.025)**(1/n); pd=ub; src='CP95 upper bound of discordance %.3f'%ub
        else: pd=k/n; src='observed discordance %.3f'%pd
        se=math.sqrt(max(pd-((b-c)/n)**2,0)/N); return 2.262*se,src
    P('\nprojection: episodes by 1500 cap / by 6 GPU-h cap = 1500 /',round(n_by_gpu),'-> episodes',round(neps),'; off-support eligible per episode started %.3f -> n_off at cap = %.0f'%(noff/nst,n_off))
    P('half-width (t9, SE=sqrt(pd/N)) S-C necessity off-support:',hw(b,c,noff,n_off),'; S-V:',hw(b2,c2,noff,n_off))
if OUT:
    json.dump(dict(units=units,native=native,tab=tab,wall=wall),open(OUT+'.json','w'),default=str)
    open(OUT+'.txt','w').write('\n'.join(L))
print('\n'.join(L))
