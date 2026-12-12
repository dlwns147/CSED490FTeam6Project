import json,glob,sys,numpy as np,collections
sys.path.insert(0,'experiments/E-0037/code'); from recon import recon
ARMS={'OURS':'ours E8','PI0':'pi0.5','TV':'TurboVLA'}
EP=[]  # per-episode records
for arm in ARMS:
  for t in range(10):
    d=json.load(open(f'experiments/E-0034/results/raw/F3_v10_{arm}_t{t}.json')); a=d['args']
    for r in d['rows']:
        tr=np.array(r['tr']); ro,vl,rel_t=recon(r,a['seed'],a['amp'])
        y0=r['e33']['rfin'][1]-r['e33']['roff']; x0=r['e33']['rfin'][0]
        rec=np.stack([np.full(len(tr),x0),y0+ro],1)
        tl=r['t_lift']; g=tr[:,7]; hand=tr[:,4:7]; obj=tr[:,1:4]
        # releases: closed->open command
        rels=[i for i in range(1,len(tr)) if g[i-1]>0 and g[i]<=0]
        # grasp-hold segments
        EP.append(dict(arm=arm,task=t,ep=r['ep'],ok=bool(r['ok']),t_ok=r['t_ok'],T=len(tr),tl=tl,tr=tr,rec=rec,vel=vl,ro=ro,rel_t=rel_t,rels=rels,hand=hand,obj=obj,g=g,amp=a['amp']))
def state(e,i):
    """receptacle state at step index i"""
    if e['rel_t'] is not None and i>=e['rel_t']: return 'rest(after 1st lifted release)'
    ro=e['ro'][i]; 
    # time since last reversal
    v=np.sign(e['vel'][:i+1]); ch=np.where(np.diff(v)!=0)[0]
    ts=(i-ch[-1])*0.05 if len(ch) else i*0.05
    if abs(ro)>=e['amp']/100-1e-3: return 'moving: at range end (reversing)'
    if ts<=0.5: return 'moving: <=0.5s after reversal'
    return 'moving: steady'
out={}; L=[]; P=L.append
def fmt(x,n=3): return 'nan' if x is None or (isinstance(x,float) and np.isnan(x)) else f'{x:.{n}f}'
# ---- place phase: lag regression, steps from lift to first lifted release (receptacle moving)
P('# E-0037 anatomy of F3 place failures (measurement; E-0034 F3 v10 traces: 10 tasks x 10 eps per arm, inits 5-14, seed 8000+100*task)\n')
P('Receptacle pose per step is not in the logs; it was reconstructed exactly from the seeded belt RNG (code/recon.py); validation: reconstructed final offset equals the logged `roff` in 300/300 E-0034 and 80/80 E-0036 episodes (code/val_recon.py); y0 = logged final rec y minus roff, x constant. Receptacle moves along world y at <= 10 cm/s within +-10 cm, random reversals (mean run 1 s), and STOPS for good at the first release after lift (env rule, rt_eval_e36.py:800). Offsets: along = hand_y - rec_y signed by receptacle velocity (+ = hand ahead in its direction of motion), across = hand_x - rec_x.\n')
P('## 0. Outcomes (60 s)\n| arm | task | ok/10 |\n|--|--|--|')
for arm in ARMS:
    for t in range(10):
        q=[e for e in EP if e['arm']==arm and e['task']==t]; P(f"| {arm} | {t} | {sum(e['ok'] for e in q)}/10 |")
    q=[e for e in EP if e['arm']==arm]; P(f"| {arm} | all | {sum(e['ok'] for e in q)}/100 |")
out['success']={arm:sum(e['ok'] for e in EP if e['arm']==arm) for arm in ARMS}
# ---- 1 timeline: lag
P('\n## 1. Place-phase offset vs receptacle velocity (steps after lift, before first lifted release, receptacle moving; 1 sample per step)')
P('Model: along_off = a + b*vy  (vy = signed receptacle y-velocity, m/s; b in s = lag; b>0: hand trails the receptacle by b s). Also mean |along|, |across|, and mean along when |v|=0.10 m/s.\n| arm | n steps | n eps | a (m) | b (s) | corr(along_y, vy) | mean abs y-offset (m) | mean abs x-offset (m) |\n|--|--|--|--|--|--|--|--|')
out['lag']={}
for arm in ARMS:
    dy=[];vv=[];dx=[];ne=0
    for e in EP:
        if e['arm']!=arm or e['tl'] is None: continue
        end=e['rel_t'] if e['rel_t'] is not None else e['T']
        idx=[i for i in range(e['T']) if e['tr'][i,0]>e['tl'] and i<end]
        if not idx: continue
        ne+=1
        for i in idx: dy.append(e['hand'][i,1]-e['rec'][i,1]); dx.append(e['hand'][i,0]-e['rec'][i,0]); vv.append(e['vel'][i])
    dy=np.array(dy);vv=np.array(vv);dx=np.array(dx)
    A=np.stack([np.ones_like(vv),vv],1); (a_,b_),*_=np.linalg.lstsq(A,dy,rcond=None); c=np.corrcoef(dy,vv)[0,1]
    out['lag'][arm]=dict(n=len(dy),eps=ne,a=a_,b=b_,corr=c,absy=float(np.abs(dy).mean()),absx=float(np.abs(dx).mean()))
    P(f"| {arm} | {len(dy)} | {ne} | {a_:+.3f} | {b_:+.2f} | {c:+.2f} | {np.abs(dy).mean():.3f} | {np.abs(dx).mean():.3f} |")
P('\nPer task, same regression (b in s; n steps):\n| arm | '+' | '.join(f't{t}' for t in range(10))+' |\n|--|'+'--|'*10)
for arm in ARMS:
    cells=[]
    for t in range(10):
        dy=[];vv=[]
        for e in EP:
            if e['arm']!=arm or e['task']!=t or e['tl'] is None: continue
            end=e['rel_t'] if e['rel_t'] is not None else e['T']
            for i in range(e['T']):
                if e['tr'][i,0]>e['tl'] and i<end: dy.append(e['hand'][i,1]-e['rec'][i,1]); vv.append(e['vel'][i])
        if len(dy)>20 and np.std(vv)>0: b=np.polyfit(vv,dy,1)[0]; cells.append(f'{b:+.2f} ({len(dy)})')
        else: cells.append(f'n/a ({len(dy)})')
    P(f'| {arm} | '+' | '.join(cells)+' |')
# ---- 2 releases
P('\n## 2. Releases (closed->open gripper command)\nlifted = target lifted earlier in the episode (t > t_lift). "1st lifted" = the release that stops the receptacle. Landing: object xy offset to receptacle at release, at contact (first step after release with object z-velocity ~0 and z within 1.5 cm of its minimum over the next 40 steps) and +20 steps.\n')
P('| arm | episodes | eps with >=1 release | releases/ep mean | lifted releases/ep (mean; among eps with lift) | pre-lift releases (drops) total | eps with >=2 lifted releases |\n|--|--|--|--|--|--|--|')
out['rel']={}
REL=[]
for e in EP:
    for k,i in enumerate(e['rels']):
        lifted=e['tl'] is not None and e['tr'][i,0]>e['tl']
        st=state(e,i-1) if lifted or True else ''
        # order among lifted
        # contact detection
        o=e['obj']; z=o[i:i+41,2]; 
        jc=None
        if len(z)>3:
            zm=z.min(); 
            for j in range(1,len(z)):
                if z[j]<=zm+0.015 and abs(z[j]-z[j-1])<0.002: jc=j;break
        j20=min(i+20,e['T']-1); 
        rc=e['rec'][min(i+(jc if jc else 20),e['T']-1)]; 
        REL.append(dict(arm=e['arm'],task=e['task'],ep=e['ep'],ok=e['ok'],i=i,t=int(e['tr'][i,0]),lifted=lifted,state=st,
            off_hand=float(np.linalg.norm(e['hand'][i,:2]-e['rec'][i,:2])),
            along=float(np.sign(e['vel'][i-1] or 1)*(e['hand'][i,1]-e['rec'][i,1])),across=float(e['hand'][i,0]-e['rec'][i,0]),
            off_obj=float(np.linalg.norm(o[i,:2]-e['rec'][i,:2])),
            disp=float(np.linalg.norm(o[min(i+(jc or 20),e['T']-1),:2]-o[i,:2])),jc=jc,
            off_obj_contact=float(np.linalg.norm(o[min(i+(jc or 20),e['T']-1),:2]-rc)),
            off_obj_20=float(np.linalg.norm(o[j20,:2]-e['rec'][j20])),speed=float(abs(e['vel'][i-1])),vsign=float(np.sign(e['vel'][i-1])),
            hv=float(np.linalg.norm(e['hand'][i,:2]-e['hand'][i-3,:2])/0.15)))
for e in EP: e['nl']=sum(1 for i in e['rels'] if e['tl'] is not None and e['tr'][i,0]>e['tl'])
# first lifted release index per episode
for arm in ARMS:
    q=[e for e in EP if e['arm']==arm]
    n=[len(e['rels']) for e in q]; nl=[e['nl'] for e in q if e['tl'] is not None]
    P(f"| {arm} | {len(q)} | {sum(1 for x in n if x)} | {np.mean(n):.2f} | {np.mean(nl):.2f} | {sum(len(e['rels'])-e['nl'] for e in q)} | {sum(1 for e in q if e['nl']>=2)} |")
P('\nPer task: mean releases/episode (all | lifted):\n| arm | '+' | '.join(f't{t}' for t in range(10))+' |\n|--|'+'--|'*10)
for arm in ARMS:
    P(f'| {arm} | '+' | '.join(f"{np.mean([len(e['rels']) for e in EP if e['arm']==arm and e['task']==t]):.1f} \\| {np.mean([e['nl'] for e in EP if e['arm']==arm and e['task']==t]):.1f}" for t in range(10))+' |')
P('\nReceptacle state at each lifted release, by arm (counts; first lifted release is always while moving unless gripper-open happened with receptacle at range end):\n| arm | state | n | mean hand-rec offset (m) | mean obj-rec at release (m) | mean obj displacement release->contact (m) | mean obj-rec at contact (m) | mean obj-rec +20 (m) |\n|--|--|--|--|--|--|--|--|')
for arm in ARMS:
    for s in sorted({r['state'] for r in REL if r['arm']==arm and r['lifted']}):
        q=[r for r in REL if r['arm']==arm and r['lifted'] and r['state']==s]
        P(f"| {arm} | {s} | {len(q)} | {np.mean([r['off_hand'] for r in q]):.3f} | {np.mean([r['off_obj'] for r in q]):.3f} | {np.mean([r['disp'] for r in q]):.3f} | {np.mean([r['off_obj_contact'] for r in q]):.3f} | {np.mean([r['off_obj_20'] for r in q]):.3f} |")
# moving first lifted releases: displacement vs speed / signed along-velocity
P('\nFirst lifted release of each episode (receptacle moving or at end, n per arm): landing displacement relative to receptacle motion. `disp_along` = object y displacement release->contact, signed by receptacle direction (+ = object travels with receptacle direction); receptacle itself stops at release.\n| arm | n | hand-rec offset (m) | along offset (m) | across (m) | obj-rec at release | obj-rec at contact | obj displacement (m) | disp_along mean (m) | corr(obj-rec at contact, speed) |\n|--|--|--|--|--|--|--|--|--|--|')
FR=[]
for arm in ARMS:
    q=[]
    for e in EP:
        if e['arm']!=arm: continue
        c=[r for r in REL if r['arm']==arm and r['task']==e['task'] and r['ep']==e['ep'] and r['lifted']]
        if c: q.append(c[0])
    FR+=q
    da=[]
    for r in q:
        e=[x for x in EP if x['arm']==arm and x['task']==r['task'] and x['ep']==r['ep']][0]; i=r['i']; j=min(i+(r['jc'] or 20),e['T']-1); da.append(r['vsign']*(e['obj'][j,1]-e['obj'][i,1]))
    P(f"| {arm} | {len(q)} | {np.mean([r['off_hand'] for r in q]):.3f} | {np.mean([r['along'] for r in q]):+.3f} | {np.mean([abs(r['across']) for r in q]):.3f} | {np.mean([r['off_obj'] for r in q]):.3f} | {np.mean([r['off_obj_contact'] for r in q]):.3f} | {np.mean([r['disp'] for r in q]):.3f} | {np.mean(da):+.3f} | {np.corrcoef([r['off_obj_contact'] for r in q],[r['speed'] for r in q])[0,1]:+.2f} |")
    out['rel'][arm]=dict(first_lifted=len(q))
# ---- 3 / 4 outcomes by first release
P('\n## 3-4. Successes and failures by receptacle state at the first lifted release; opportunity\nFailure = not ok at 60 s. Rest after first lifted release = receptacle is stationary from then on (env rule), so "the receptacle rested" in a failure equals "the head released once while holding the lifted object" and had the remaining steps with a motionless receptacle.\n')
P('| arm | outcome | eps | with a lifted release | 1st lifted release state moving (steady / <=0.5s after reversal / at range end) | median steps from 1st lifted release to end | eps with a closed-gripper again after release (re-grasp attempt) | eps never lifted |\n|--|--|--|--|--|--|--|--|')
out['out']={}
for arm in ARMS:
    for ok in (True,False):
        q=[e for e in EP if e['arm']==arm and e['ok']==ok]; w=[e for e in q if e['rel_t'] is not None]
        sts=collections.Counter()
        for e in w: sts[state(e,e['rel_t']-1)]+=1
        rem=[e['T']-e['rel_t'] for e in w]
        regr=0
        for e in w:
            ii=np.where(e['tr'][:,0]>e['rel_t'])[0]
            if len(ii) and (e['g'][ii]>0).any() and (ok is False or True): regr+=1
        nolift=sum(1 for e in q if e['tl'] is None)
        P(f"| {arm} | {'success' if ok else 'fail'} | {len(q)} | {len(w)} | {sts.get('moving: steady',0)} / {sts.get('moving: <=0.5s after reversal',0)} / {sts.get('moving: at range end (reversing)',0)} | {np.median(rem) if rem else float('nan'):.0f} | {regr} | {nolift} |")
        out['out'][f'{arm}_{ok}']=dict(n=len(q),with_rel=len(w),regrasp=regr,states=dict(sts))
P('\nSuccess/failure by task and arm: (success with release while receptacle moving / total success) and failure tallies:\n| arm | task | ok | fail | fail: lifted+released (receptacle then at rest) | fail: lifted, never released (held to timeout) | fail: never lifted | fail: >=2 lifted releases |\n|--|--|--|--|--|--|--|--|')
for arm in ARMS:
    for t in range(10):
        q=[e for e in EP if e['arm']==arm and e['task']==t]; f=[e for e in q if not e['ok']]
        P(f"| {arm} | {t} | {len(q)-len(f)} | {len(f)} | {sum(1 for e in f if e['rel_t'] is not None)} | {sum(1 for e in f if e['tl'] is not None and e['rel_t'] is None)} | {sum(1 for e in f if e['tl'] is None)} | {sum(1 for e in f if e['nl']>=2)} |")
# failure: what the head did at rest
P('\nWhat the head did in failures after the receptacle stopped (steps after 1st lifted release): fraction of steps gripper closed, mean hand-rec xy distance at the end of the first 40 steps (2 s) and at episode end, fraction of eps where object ends within 0.08 m of rec but not ok.\n| arm | fail eps with lifted release | steps at rest (median) | frac steps gripper closed | hand-rec dist @2 s (m) | hand-rec dist @end (m) | obj-rec dist @end (m) | eps obj within 0.08 of rec at end |\n|--|--|--|--|--|--|--|--|')
for arm in ARMS:
    f=[e for e in EP if e['arm']==arm and not e['ok'] and e['rel_t'] is not None]
    fc=[];h2=[];he=[];oe=[];near=0;rem=[]
    for e in f:
        ii=np.where(e['tr'][:,0]>e['rel_t'])[0]; rem.append(len(ii)); fc.append(np.mean(e['g'][ii]>0)); h2.append(np.linalg.norm(e['hand'][min(e['rel_t']+40,e['T']-1),:2]-e['rec'][-1])); he.append(np.linalg.norm(e['hand'][-1,:2]-e['rec'][-1])); d=np.linalg.norm(e['obj'][-1,:2]-e['rec'][-1]); oe.append(d); near+=d<0.08
    P(f"| {arm} | {len(f)} | {np.median(rem) if rem else float('nan'):.0f} | {np.mean(fc) if fc else float('nan'):.2f} | {np.mean(h2) if h2 else float('nan'):.3f} | {np.mean(he) if he else float('nan'):.3f} | {np.mean(oe) if oe else float('nan'):.3f} | {near} |")
P('\nSuccess release geometry (the release that precedes t_ok; receptacle state at that release):\n| arm | n success | released while moving (<= at 1st lifted release) | at rest (a later release) | mean speed of receptacle at release (m/s) | mean hand-rec offset (m) | mean along (m) | mean obj-rec at release (m) | mean obj displacement (m) | t_ok-t_lift median (steps) |\n|--|--|--|--|--|--|--|--|--|--|')
for arm in ARMS:
    s=[e for e in EP if e['arm']==arm and e['ok']]; mv=rs=0; rr=[]
    for e in s:
        c=[r for r in REL if r['arm']==arm and r['task']==e['task'] and r['ep']==e['ep'] and r['lifted'] and r['t']<=e['t_ok']]
        if not c: continue
        r=c[-1]; rr.append(r)
        if r['state'].startswith('rest'): rs+=1
        else: mv+=1
    P(f"| {arm} | {len(s)} | {mv} | {rs} | {np.mean([r['speed'] for r in rr]):.3f} | {np.mean([r['off_hand'] for r in rr]):.3f} | {np.mean([r['along'] for r in rr]):+.3f} | {np.mean([r['off_obj'] for r in rr]):.3f} | {np.mean([r['disp'] for r in rr]):.3f} | {np.median([e['t_ok']-e['tl'] for e in s]):.0f} |")
    out.setdefault('succ',{})[arm]=dict(moving=mv,rest=rs)
P('\nSuccess moment (step t_ok): gripper command at t_ok, whether the receptacle was still moving (no lifted release yet), hand-rec and obj-rec offsets at t_ok, speed of receptacle:\n| arm | n success | success with gripper closed (held) & receptacle moving | gripper open, receptacle moving (release at t_ok-ish) | gripper open after earlier release (receptacle at rest) | closed, receptacle at rest | mean obj-rec at t_ok (m) | mean hand-rec at t_ok (m) |\n|--|--|--|--|--|--|--|--|')
for arm in ARMS:
    s=[e for e in EP if e['arm']==arm and e['ok']]; c=collections.Counter(); oo=[];hh=[]
    for e in s:
        i=e['T']-1; rest=e['rel_t'] is not None and i>=e['rel_t']; closed=e['g'][i]>0
        c[(bool(closed),bool(rest))]+=1; oo.append(np.linalg.norm(e['obj'][i,:2]-e['rec'][i])); hh.append(np.linalg.norm(e['hand'][i,:2]-e['rec'][i]))
    P(f"| {arm} | {len(s)} | {c[(True,False)]} | {c[(False,False)]} | {c[(False,True)]} | {c[(True,True)]} | {np.mean(oo):.3f} | {np.mean(hh):.3f} |")
    out.setdefault('succ_moment',{})[arm]={str(k):v for k,v in c.items()}
P('\nSuccess moment by task (held-and-moving / released-moving / rest-open / rest-closed):\n| arm | '+' | '.join(f't{t}' for t in range(10))+' |\n|--|'+'--|'*10)
for arm in ARMS:
    cells=[]
    for t in range(10):
        c=collections.Counter()
        for e in EP:
            if e['arm']==arm and e['task']==t and e['ok']:
                i=e['T']-1; c[(bool(e['g'][i]>0),bool(e['rel_t'] is not None and i>=e['rel_t']))]+=1
        cells.append(f"{c[(True,False)]}/{c[(False,False)]}/{c[(False,True)]}/{c[(True,True)]}")
    P(f'| {arm} | '+' | '.join(cells)+' |')
# first-release mover classification by outcome
P('\nFirst lifted release: obj-rec offset at contact (m) by outcome:\n| arm | outcome | n | mean | median | frac <=0.04 | frac >0.08 |\n|--|--|--|--|--|--|--|')
for arm in ARMS:
    for ok in (True,False):
        q=[r for r in FR if r['arm']==arm and r['ok']==ok]
        if q: v=np.array([r['off_obj_contact'] for r in q]); P(f"| {arm} | {'success' if ok else 'fail'} | {len(q)} | {v.mean():.3f} | {np.median(v):.3f} | {np.mean(v<=0.04):.2f} | {np.mean(v>0.08):.2f} |")
# timelines
P('\n## 5. Example timelines (every 10 steps = 0.5 s from lift to 40 steps after 1st release; along/across hand-rec offset in m, vy receptacle m/s, g gripper command)')
rng=np.random.RandomState(0)
for arm in ARMS:
    ex=[('fail, released while moving', [e for e in EP if e['arm']==arm and not e['ok'] and e['rel_t'] is not None]),('success',[e for e in EP if e['arm']==arm and e['ok'] and e['rel_t'] is not None]),('fail, never released / never lifted',[e for e in EP if e['arm']==arm and not e['ok'] and e['rel_t'] is None])]
    for lab,c in ex:
        if not c: P(f'\n### {arm}: {lab}: none'); continue
        e=c[len(c)//2]; P(f"\n### {arm}: {lab}: task {e['task']} ep {e['ep']} ok={e['ok']} t_lift={e['tl']} first lifted release step={e['rel_t']} T={e['T']}\n`t | along | across | vy | g | obj-rec(m)`")
        s0=e['tl'] if e['tl'] is not None else 0; s1=min(e['T']-1,(e['rel_t'] or s0+120)+40)
        s1=min(s1,s0+160); 
        for i in range(s0,s1,10):
            sg=np.sign(e['vel'][i] or 1)
            P(f"`{int(e['tr'][i,0])} | {sg*(e['hand'][i,1]-e['rec'][i,1]):+.3f} | {e['hand'][i,0]-e['rec'][i,0]:+.3f} | {e['vel'][i]:+.2f} | {e['g'][i]:+.1f} | {np.linalg.norm(e['obj'][i,:2]-e['rec'][i]):.3f}`")
P('\n## 6. Data gaps\n- Per-step receptacle pose was never logged; it is reconstructed (exact for offset; y0 from final position, which can differ from the start if the receptacle was pushed after release; no effect before the first release).\n- Receptacle yaw/z, hand orientation, per-decision logits/margins not in these traces (no signals for pi0.5 at the decision level beyond the gripper command).\n- Contact time is estimated from object z (no contact flags logged).\n- E-0034 traces: inits 5-14 (10 per task); no E-0035 F3 base traces used.\n- No re-run was needed for items 1-4.')
open('experiments/E-0037/results/anatomy.md','w').write('\n'.join(L))
json.dump(out,open('experiments/E-0037/results/anatomy.json','w'),indent=1,default=float)
with open('experiments/E-0037/results/outputs.jsonl','w') as f:
    for r in REL: f.write(json.dumps(r,default=float)+'\n')
print('ok',len(REL))
