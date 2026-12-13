# E-0046 p2 analysis. usage: analyze_p2.py RAWDIR(out/ pulled from gs09) RESULTS_DIR
import sys,os,json,glob,hashlib,collections,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from score import score
R,O=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(here+'/dev_cells_p3.json')); TASK={d['vid']:d['task'] for d in D}; CAT={d['vid']:d['category'] for d in D}

def load(arm):
    out={}
    for f in sorted(glob.glob(f'{R}/{arm}/c*.json')):
        c=int(os.path.basename(f)[1:-5]); j=json.load(open(f)); r=j['rows'][0]; z=np.load(f[:-5]+'.npz'); out[c]=dict(row=r,e=r['e46'],zc=z['zc'],wc=z['wc'],ticks=[json.loads(x) for x in z['ticks']],desc=j['desc'])
    return out
A={a:load(a) for a in ('joint','product')}
print({a:len(v) for a,v in A.items()})
S={}
cells=sorted(set(A['joint'])&set(A['product']))
# ---- raw paired rows ----
rows=[]; chk=collections.defaultdict(list); fd={}
for c in cells:
    j,p=A['joint'][c],A['product'][c]; tj,tp=j['ticks'],p['ticks']; n=min(len(tj),len(tp))
    first=lambda f:next((i for i in range(n) if f(tj[i],tp[i])),None)
    i_act=first(lambda x,y:x['act']!=y['act']); i_arm=first(lambda x,y:x['act'][:6]!=y['act'][:6]); i_sh=first(lambda x,y:x['sh']!=y['sh']); i_ctrl=first(lambda x,y:x.get('ctrl')!=y.get('ctrl')); i_gc=first(lambda x,y:x['ctrl'][7:]!=y['ctrl'][7:]); i_arc=first(lambda x,y:x['ctrl'][:7]!=y['ctrl'][:7])
    i_sign=first(lambda x,y:np.sign(x['act'][6])!=np.sign(y['act'][6]))
    # parity checks
    pre=i_ctrl if i_ctrl is not None else n
    ok_pre=all(tj[i]['sh']==tp[i]['sh'] and tj[i]['act'][:6]==tp[i]['act'][:6] and tj[i]['ctrl']==tp[i]['ctrl'] for i in range(pre)) and (i_ctrl is None or (tj[i_ctrl]['sh']==tp[i_ctrl]['sh'] and tj[i_ctrl]['act'][:6]==tp[i_ctrl]['act'][:6] and i_gc==i_ctrl and i_sh is not None and i_sh>=i_ctrl+1 and (i_arm is None or i_arm>i_ctrl)))
    # chunks before divergence: plans whose decision tick <= first ctrl-diff tick are identical inputs -> z,w chunks bit-equal
    pj,pp=j['e']['plans'],p['e']['plans']; kdiv=next((k for k in range(min(len(pj),len(pp))) if pj[k]['t']>(tj[i_ctrl]['t'] if i_ctrl is not None else 10**9)),min(len(pj),len(pp)))
    zw_eq=bool(np.array_equal(j['zc'][:kdiv],p['zc'][:kdiv]) and np.array_equal(j['wc'][:kdiv],p['wc'][:kdiv]))
    keys_eq=all(pj[k]['keyz']==pp[k]['keyz'] and pj[k]['keyw']==pp[k]['keyw'] for k in range(kdiv))
    # decoded chunk used by each arm (expected): arm dims from z in both; gripper from z (joint) / w (product)
    rj=j['row']; rp=p['row']
    # gripper behaviour: number of ticks with command sign differences, first gripper close tick
    sd=sum(1 for i in range(n) if np.sign(tj[i]['act'][6])!=np.sign(tp[i]['act'][6]))
    zero=sum(1 for i in range(n) if abs(tj[i]['act'][6])<1e-3 or abs(tp[i]['act'][6])<1e-3)
    row=dict(metric='completion',group='pair',cell=c,task=TASK[c],category=CAT[c],joint_ok=bool(rj['ok']),product_ok=bool(rp['ok']),diff=int(rj['ok'])-int(rp['ok']),t_joint=rj['t'],t_product=rp['t'],ninf_joint=rj['ninf'],ninf_product=rp['ninf'],
        first_act_diff_tick=None if i_act is None else tj[i_act]['t'],first_arm_act_diff_tick=None if i_arm is None else tj[i_arm]['t'],first_state_diff_tick=None if i_sh is None else tj[i_sh]['t'],first_ctrl_diff_tick=None if i_ctrl is None else tj[i_ctrl]['t'],
        first_gripper_ctrl_diff_tick=None if i_gc is None else tj[i_gc]['t'],first_arm_ctrl_diff_tick=None if i_arc is None else tj[i_arc]['t'],first_sign_diff_tick=None if i_sign is None else tj[i_sign]['t'],
        first_diff_vals=None if i_ctrl is None else dict(joint_g=tj[i_ctrl]['act'][6],product_g=tp[i_ctrl]['act'][6],joint_gctrl=tj[i_ctrl]['ctrl'][7:],product_gctrl=tp[i_ctrl]['ctrl'][7:]),
        pre_div_state_arm_equal=bool(ok_pre),pre_div_chunks_equal=zw_eq,pre_div_keys_equal=keys_eq,n_sign_diff_ticks=sd,n_near_zero_grip_ticks=zero,
        t_lift_joint=rj['t_lift'],t_lift_product=rp['t_lift'],first_close_joint=(rj.get('first_close') or {}).get('t'),first_close_product=(rp.get('first_close') or {}).get('t'),rise_joint=rj['rise'].get(rj['target']),rise_product=rp['rise'].get(rp['target']),
        plans_joint=len(pj),plans_product=len(pp),contact='missing (no contact signal recorded in p2; finger width and target-object height are per tick)',ran_on_joint=j['e']['ran_on'],ran_on_product=p['e']['ran_on'])
    rows.append(row)
os.makedirs(O,exist_ok=True); open(O+'/p3_pairs.jsonl','w').write('\n'.join(json.dumps(r) for r in rows)+'\n')
# ---- sanity ----
inrun=[]; landeq=[]; armz=[]; uniq=set(); tot=0; lab=collections.Counter()
for a in ('joint','product'):
    for c,x in A[a].items():
        for k,pl in enumerate(x['e']['plans']):
            for f in ('replay_z','replay_w','swap_arm_eq_w','swap_grip_eq_z'):
                if f in pl: inrun.append(pl[f])
            inrun.append(pl['keys_distinct']); armz.append(pl['arm_eq_z']); lab[(a,pl['grip_src'])]+=1
        landeq+=x['e']['land_eq']
for c,x in A['joint'].items():
    for pl in x['e']['plans']: uniq.add(pl['keyz']); uniq.add(pl['keyw']); tot+=2
S['inrun_checks']=dict(n=len(inrun),all_true=all(inrun)); S['plan_landing_equals_expected_decoded_chunk']=dict(n=len(landeq),all_true=all(landeq)); S['arm_dims_equal_z']=dict(n=len(armz),all_true=all(armz))
S['unique_keys_joint_arm']=dict(keys=tot,distinct=len(uniq))
def cmp(a,b):
    res=[]
    for c in sorted(set(A[a])&set(A[b])):
        x,y=A[a][c],A[b][c]
        res.append(dict(cell=c,tick_hash_eq=x['e']['tick_hash']==y['e']['tick_hash'],ticks_eq=x['ticks']==y['ticks'],chunks_eq=bool(np.array_equal(x['zc'],y['zc']) and np.array_equal(x['wc'],y['wc'])),ok_eq=x['row']['ok']==y['row']['ok'],t_eq=x['row']['t']==y['row']['t'],ninf_eq=x['row']['ninf']==y['row']['ninf'],dispatch_eq=[p['t'] for p in x['e']['plans']]==[p['t'] for p in y['e']['plans']]))
    return res
S['first_exec_diff']=dict(cells_with_ctrl_diff=sum(1 for r in rows if r['first_ctrl_diff_tick'] is not None),cells_total=len(rows),all_pre_div_state_arm_equal=all(r['pre_div_state_arm_equal'] for r in rows),all_pre_div_chunks_equal=all(r['pre_div_chunks_equal'] for r in rows),all_pre_div_keys_equal=all(r['pre_div_keys_equal'] for r in rows),
    arm_ctrl_diff_same_tick_as_gripper_ctrl_diff_cells=sum(1 for r in rows if r['first_arm_ctrl_diff_tick'] is not None and r['first_arm_ctrl_diff_tick']==r['first_gripper_ctrl_diff_tick']),arm_ctrl_diff_before_gripper_ctrl_diff_cells=[r['cell'] for r in rows if r['first_arm_ctrl_diff_tick'] is not None and (r['first_gripper_ctrl_diff_tick'] is None or r['first_arm_ctrl_diff_tick']<r['first_gripper_ctrl_diff_tick'])],first_state_diff_is_next_tick_after_ctrl_diff=sum(1 for r in rows if r['first_state_diff_tick'] is not None and r['first_state_diff_tick']==r['first_ctrl_diff_tick']+1),
    first_raw_act_diff_arm_dims_before_ctrl=[r['cell'] for r in rows if r['first_arm_act_diff_tick'] is not None and (r['first_ctrl_diff_tick'] is None or r['first_arm_act_diff_tick']<=r['first_ctrl_diff_tick'])],
    first_ctrl_diff_vs_first_sign_diff_equal=sum(1 for r in rows if r['first_ctrl_diff_tick']==r['first_sign_diff_tick']),near_zero_cells=[r['cell'] for r in rows if r['n_near_zero_grip_ticks']>0])
# ---- paired stats ----
sc=[dict(arm=a,cell=r['cell'],task=r['task'],ok=r[a+'_ok'],ran_on={k:r['ran_on_'+a][k] for k in ('device','cuda','torch','py','mujoco')}) for r in rows for a in ('joint','product')]
S['pilot_score']=score(sc,expected_cells=[d['vid'] for d in D])
d=np.array([r['diff'] for r in rows],float); S['cell_paired_sd']=float(d.std(ddof=1)); S['cell_mean_diff']=float(d.mean()); S['joint_only']=int((d>0).sum()); S['product_only']=int((d<0).sum()); S['both']=sum(1 for r in rows if r['joint_ok'] and r['product_ok']); S['neither']=sum(1 for r in rows if not r['joint_ok'] and not r['product_ok'])
S['joint_comp']=sum(r['joint_ok'] for r in rows)/len(rows); S['product_comp']=sum(r['product_ok'] for r in rows)/len(rows)
bt={}
for t in range(10):
    q=[r for r in rows if r['task']==t]; bt[t]=dict(cells=[r['cell'] for r in q],joint=sum(r['joint_ok'] for r in q),product=sum(r['product_ok'] for r in q),joint_only=sum(1 for r in q if r['diff']>0),product_only=sum(1 for r in q if r['diff']<0),mean_diff=float(np.mean([r['diff'] for r in q])))
S['by_task']=bt
CATS=sorted({r['category'] for r in rows}); SD=json.load(open(here+'/p3_cells.json'))['strata']; NTF={(x['task'],x['category']):x['n_tf'] for x in SD}
byfam={}
for f in CATS:
    q=[r for r in rows if r['category']==f]; byfam[f]=dict(cells=len(q),joint=sum(r['joint_ok'] for r in q),product=sum(r['product_ok'] for r in q),joint_only=sum(1 for r in q if r['diff']>0),product_only=sum(1 for r in q if r['diff']<0),mean_diff=float(np.mean([r['diff'] for r in q])))
S['by_family']=byfam
S['cells_with_ctrl_diff_by_family']={f:[sum(1 for r in rows if r['category']==f and r['first_ctrl_diff_tick'] is not None),sum(1 for r in rows if r['category']==f)] for f in CATS}
strata=[]
for (t,f),n in sorted(NTF.items()):
    q=[r for r in rows if r['task']==t and r['category']==f]; dd=[r['diff'] for r in q]
    strata.append(dict(task=t,family=f,n_tf=n,dev_cells=[r['cell'] for r in q],diffs=dd,joint_only=sum(1 for x in dd if x>0),product_only=sum(1 for x in dd if x<0),zero_discordance=all(x==0 for x in dd),sparse=len(q)<2))
S['strata']=strata
# ---- precision projection (prereg step 3) ----
rng=np.random.RandomState(20261201); T=range(10); B=20000
sd_={t:[(s['n_tf'],np.array(s['diffs'],float)) for s in strata if s['task']==t] for t in T}; sz=np.array([sum(n for n,_ in sd_[t]) for t in T]); assert sz.sum()==105
est=np.empty(B)
for b in range(B):
    sm=np.array([sum(rng.choice(d,n,replace=True).sum() for n,d in sd_[t]) for t in T]); idx=rng.randint(0,10,10); est[b]=sm[idx].sum()/sz[idx].sum()
e=est-est.mean(); q=lambda x:float(np.quantile(e,x)); q025,q20,q80,q975=q(.025),q(.20),q(.80),q(.975)
S['task_sizes']=sz.tolist()
S['projection']=dict(draws=B,seed=20261201,ratio_mean_before_centering=float(est.mean()),ratio_sd=float(est.std()),q025=q025,q20=q20,q80=q80,q975=q975,win_distance=-q025-q20,kill_distance=q975+q80,max_distance=max(-q025-q20,q975+q80),gate_15pp=bool(max(-q025-q20,q975+q80)<0.15),wholly_tied=bool(all(r['diff']==0 for r in rows)))
S['leave_one_task_out']={t:float(np.mean([r['diff'] for r in rows if r['task']!=t])) for t in T}
# ---- timing ----
def med(v): return dict(median=float(np.median(v)),p95=float(np.percentile(v,95)),n=len(v))
allp=[pl for a in ('joint','product') for x in A[a].values() for pl in x['e']['plans'][1:]]; ff=[m for a in ('joint','product') for x in A[a].values() for m in x['e']['feat_ms'][1:]]
S['timing_concurrent']=dict(head_z_ms=med([p['ms_z'] for p in allp]),head_w_ms=med([p['ms_w'] for p in allp]),encoder_ms=med(ff),note='16 jobs shared 4 GPUs (4 per GPU): inflated vs solo')
S['plans_per_episode']=med([len(x['e']['plans']) for a in ('joint','product') for x in A[a].values()]); S['ticks_per_episode']=med([len(x['ticks']) for a in ('joint','product') for x in A[a].values()])
S['ran_on_distinct']=sorted({json.dumps(r['ran_on_joint'],sort_keys=True) for r in rows}|{json.dumps(r['ran_on_product'],sort_keys=True) for r in rows} ) and len({json.dumps({k:v for k,v in r['ran_on_joint'].items() if k not in('host','gpu_index')},sort_keys=True) for r in rows}|{json.dumps({k:v for k,v in r['ran_on_product'].items() if k not in('host','gpu_index')},sort_keys=True) for r in rows})
S['per_episode_wall_s']=med([float(x['row'].get('wall',0)) for x in A['joint'].values()]) if False else None
json.dump(S,open(O+'/p3_analysis.json','w'),indent=1,default=str); print(json.dumps({k:v for k,v in S.items() if k not in('by_task','leave_one_task_out','strata')},indent=1,default=str))
