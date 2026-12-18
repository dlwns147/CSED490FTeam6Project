import json,numpy as np,collections,sys
D=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0042/results/p2raw'
MODES=sys.argv[2] if len(sys.argv)>2 else 'RAB'
rows=[]
for t in range(10):
    d=json.load(open(f'{D}/full_t{t}.json'))
    for r in d['rows']: r['task']=t; rows.append(r)
by={}
for r in rows: by.setdefault((r['task'],r['ep']),{})[r['p2']['mode']]=r
out=[];rej=[];wall=0
al=lambda r:{x[0]:np.array(x[1]) for x in r['actlog']}
def trd(a,b,t0):  # max position difference of object/hand over ticks >= t0 between two traces
    ta={x[0]:np.array(x[1:7]) for x in a['tr']}; tb={x[0]:np.array(x[1:7]) for x in b['tr']}
    ks=[k for k in ta if k in tb and k>=t0]; return (max(np.abs(ta[k]-tb[k]).max() for k in ks) if ks else None)
for (t,ep),m in sorted(by.items()):
    wall+=sum(x['p2']['wall_s'] for x in m.values())
    a=m['a']; p=a['p2']
    if 'A' not in m: rej.append(dict(task=t,ep=ep,reason=p['reject'],elig=p['elig'])); continue
    c=m['R']['p2']['chunks']; A_,B_=m['A'],m['B']; ts=c['t']
    la,lA,lB=al(a),al(A_),al(B_); ks=sorted(set(la)&set(lA))
    div=None
    for k in sorted(set(lA)&set(lB)):
        dd=np.abs(lA[k]-lB[k])
        if dd.max()>1e-6: div=dict(tick=k,dims=[int(i) for i in np.where(dd>1e-6)[0]],maxdiff=float(dd.max())); break
    # arm-only divergence (dims 0-5) between A and B
    divarm=None
    for k in sorted(set(lA)&set(lB)):
        dd=np.abs(lA[k][:6]-lB[k][:6])
        if dd.max()>1e-6: divarm=dict(tick=k,maxdiff=float(dd.max())); break
    out.append(dict(task=t,ep=ep,t_snap=ts,t_rev=c['rv']['t'],bounce=bool(abs(c['rv']['off_before'])>0.0949),
        chk=dict(A=A_['chk']['match'],B=B_['chk']['match'],R=m['R']['chk']['match'] if m['R']['chk'] else None),
        sham_exact_img_max=max(c['sham_exact_img_max'].values()),sham_exact_img_mean=c['sham_exact_img_mean'],
        cont_vs_ctrl_img_mean=max(c['cont_vs_ctrl']['cur_mean'].values()),cont_vs_ctrl_img_max=max(c['cont_vs_ctrl']['cur_max'].values()),
        chunk_det=c['chunk_det'],chunk_sham=c['chunk_sham'],chunk_ctrl=c['chunk_ctrl'],chunk_cont_vs_ctrl_arm=c['chunk_cont_vs_ctrl_arm'],chunk_cont_vs_ctrl_grip=c['chunk_cont_vs_ctrl_grip'],
        chunk_cont_vs_true_arm=c['chunk_cont_vs_true_arm'],chunk_cont_vs_true_grip=c['chunk_cont_vs_true_grip'],
        gripT_min10=min(c['grip_T'][:10]),gripK_min10=min(c['grip_K'][:10]),gripC_min10=min(c['grip_C'][:10]),
        simhash_same=c['simhash_before']==c['simhash_after'],
        replay_aA_act_maxdiff_exec=float(max(np.abs(la[k]-lA[k]).max() for k in ks if k<ts+10)),n_ticks=len(ks),
        replay_aA_pos_maxdiff=trd(a,A_,ts),replay_AB_pos_maxdiff=trd(A_,B_,ts),
        rel=dict(a=a['p2']['rel'],A=A_['p2']['rel'],B=B_['p2']['rel']),first_div_AB=div,first_div_AB_arm=divarm,wall={k:v['p2']['wall_s'] for k,v in m.items()}))
json.dump(out,open(D+'/../probes/p2_cells.json','w'),indent=1,default=str)
print('episodes',len(by),'eligible pairs',len(out),'rejected',len(rej),collections.Counter(r['reason'] for r in rej))
print('eligible per task',dict(sorted(collections.Counter(o['task'] for o in out).items())),' rejected per task',dict(sorted(collections.Counter(r['task'] for r in rej).items())))
f=lambda k:np.array([o[k] for o in out],dtype=float)
for k in ['sham_exact_img_max','cont_vs_ctrl_img_mean','chunk_det','chunk_sham','chunk_ctrl','chunk_cont_vs_ctrl_arm','chunk_cont_vs_ctrl_grip','chunk_cont_vs_true_grip','gripT_min10','gripC_min10','replay_aA_act_maxdiff_exec']:
    v=f(k); print(k,'min/med/max',v.min().round(4),np.median(v).round(4),v.max().round(4))
print('sham exact img mean per cam (first 3):',[o['sham_exact_img_mean'] for o in out[:3]])
print('chk all match',all(all(x for x in o['chk'].values() if x is not None) for o in out),'simhash same all',all(o['simhash_same'] for o in out))
pa=[o['replay_aA_pos_maxdiff'] for o in out if o['replay_aA_pos_maxdiff'] is not None]; print('native vs A position maxdiff over window: n',len(pa),'max',max(pa) if pa else None,'median',np.median(pa) if pa else None)
print('releases a/A/B:',[(bool(o['rel']['a']),bool(o['rel']['A']),bool(o['rel']['B'])) for o in out].count((False,False,False)),'of',len(out),'with no release in any branch')
print('first divergent command A vs B:',collections.Counter((o['first_div_AB'] or {}).get('tick',None)-o['t_snap'] if o['first_div_AB'] else None for o in out))
print('divergence dims',collections.Counter(tuple(o['first_div_AB']['dims']) if o['first_div_AB'] else None for o in out))
print('wall total s',round(wall,1),'rejected detail',[(r['task'],r['ep'],r['reason'],r['elig']) for r in rej][:20])
