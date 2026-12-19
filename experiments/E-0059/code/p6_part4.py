# E-0059 p6 part 4: from the stored p5 episode records only (results/probes/p5/out/*.json): first drawn-vs-undrawn difference per policy and cell, and delay vs gap since the previous request (ours).
# trace row tr[t] = [t, object xyz(1-3), hand xyz(4-6), gripper command(7), vcur(8), held(9), two finger joints(10-11), action xyz(12-14)] recorded after env.step of tick t, 4-5 decimals.
import json,sys,numpy as np
from scipy.stats import spearmanr
E='experiments/E-0059/'; O=E+'results/probes/p5/out/'; OUT=sys.argv[1]; res=dict(pairs=[],gap=[]); L=[]
ACT=[7,12,13,14]; ST=[1,2,3,4,5,6,10,11]
def load(pol,c,nd): return json.load(open(f'{O}{pol}_c{c}_nd{nd}.json'))['rows'][0]
def first(a,b,cols):
    n=min(len(a),len(b))
    for t in range(n):
        if any(a[t][c]!=b[t][c] for c in cols): return t
    return None if len(a)==len(b) else n
cells=sorted(json.load(open(E+'results/probes/p5/cells4.json')).items())
for pol in ('ours','riv'):
  for cls,v in cells:
    c=v['task']; d,n=load(pol,c,0),load(pol,c,1); a,b=d['tr'],n['tr']; dd0,dd1=d['dd'],n['dd']; p0,p1=d['p5']['plan'],n['p5']['plan']
    k=next((i for i in range(min(len(dd0),len(dd1))) if dd0[i]!=dd1[i]),None if len(dd0)==len(dd1) else min(len(dd0),len(dd1)))
    tdec=p0[k][0] if k is not None and k<len(p0) else None
    kt=next((i for i in range(min(len(p0),len(p1))) if p0[i][0]!=p1[i][0]),None)      # first decision at a different tick
    ta=first(a,b,ACT); ts=first(a,b,ST); first_dec_tick=kt
    cand={'delay':tdec,'action':ta,'state':ts}; known={k_:x for k_,x in cand.items() if x is not None}
    if not known: who='none differ'
    else:
        m=min(known.values()); who='/'.join(k_ for k_,x in known.items() if x==m)
    # an action difference at tick ta is recorded together with the state of the same tick: they cannot be ordered from the record
    r=dict(policy=pol,cell=c,cls=cls,family=v.get('family'),ok_draw=d['ok'],ok_nodraw=n['ok'],ticks=(d['t'],n['t']),decisions=(d['ninf'],n['ninf']),first_delay_decision=k,tick_of_that_decision=tdec,dd_pair=(dd0[k] if k is not None and k<len(dd0) else None,dd1[k] if k is not None and k<len(dd1) else None),
      first_decision_tick_difference=kt,first_action_tick=ta,first_state_tick=ts,first_by_tick=who,same_tick_state_vs_action=(ta==ts))
    # what state/action is at the first difference
    if ts is not None and ts<len(a) and ts<len(b): r['state_diff_at_first']=[round(a[ts][c_]-b[ts][c_],5) for c_ in ST]
    if ta is not None and ta<len(a) and ta<len(b): r['action_diff_at_first']=[round(a[ta][c_]-b[ta][c_],5) for c_ in ACT]
    res['pairs'].append(r)
# ours: delay vs the gap since the previous request, both arms, per decision
for nd in (0,1):
  for cls,v in cells:
    c=v['task']; d=load('ours',c,nd); pl=d['p5']['plan']; dd=d['dd']; pm=d['p5']['pi_ms']; p5=d['p5']; spt=(p5['loop_end']-p5['reset1']-sum(x[1] for x in pl))/max(d['t'],1)
    for i in range(len(pl)):
        gap_t=pl[i][0]-pl[i-1][0] if i>0 else None; gap_s=(gap_t*spt+pl[i-1][1]) if i>0 else None     # request-to-request seconds, estimated from ticks x the episode's mean s/tick + the previous blocking plan
        res['gap'].append(dict(nodraw=nd,cell=c,i=i,tick=pl[i][0],delay=dd[i],server_ms=pl[i][2],enc_now_ms=pm[i][0],head_ms=pm[i][2],wall_ms=pm[i][3],gap_ticks=gap_t,gap_s_est=gap_s,prev_delay=dd[i-1] if i>0 else None,s_per_tick_ep=spt,check_ceil=int(max(1,np.ceil(pl[i][2]/50.0)))==dd[i]))
G=res['gap']; summ={}
for nd in (0,1):
    g=[x for x in G if x['nodraw']==nd and x['gap_s_est'] is not None]; y=np.array([x['delay'] for x in g]); s=np.array([x['gap_s_est'] for x in g]); gt=np.array([x['gap_ticks'] for x in g]); pdl=np.array([x['prev_delay'] for x in g]); sm=np.array([x['server_ms'] for x in g]); hm=np.array([x['head_ms'] for x in g])
    sp=lambda a,b:(None if np.std(a)==0 or np.std(b)==0 else [float(spearmanr(a,b)[0]),float(spearmanr(a,b)[1])])
    summ[nd]=dict(n=len(g),delay_vs_gap_s=sp(y,s),delay_vs_gap_ticks=sp(y,gt),delay_vs_prev_delay=sp(y,pdl),server_ms_vs_gap_s=sp(sm,s),head_ms_vs_gap_s=sp(hm,s),gap_s_mean=float(s.mean()),gap_s_range=[float(s.min()),float(s.max())],gap_ticks_counts={int(k):int((gt==k).sum()) for k in np.unique(gt)},
        mean_delay_by_prev_delay={int(k):[float(y[pdl==k].mean()),int((pdl==k).sum())] for k in np.unique(pdl)},mean_delay_gap_below_median=float(y[s<np.median(s)].mean()),mean_delay_gap_above_median=float(y[s>=np.median(s)].mean()),ceil_rule_holds=all(x['check_ceil'] for x in G if x['nodraw']==nd),
        mean_gap_s_by_delay={int(k):float(s[y==k].mean()) for k in np.unique(y)},n_delay2=int((y==2).sum()))
res['summary']=summ; json.dump(res,open(OUT,'w'),indent=1,default=float)
for r in res['pairs']: print(json.dumps(r,default=float))
print(json.dumps(summ,default=float,indent=1))
