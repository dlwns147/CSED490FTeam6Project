# E-0059 p5: reads the fetched board session (results/probes/p5/out/) and writes results/probes/p5_tables.md and p5_tables.json. Run from the project root: python3 experiments/E-0059/code/p5_read.py [OUTDIR]
import json,sys,os,glob,math,numpy as np
E='experiments/E-0059/'; OUT=sys.argv[1] if len(sys.argv)>1 else E+'results/probes/p5/out'; L=[]; pr=lambda *a:L.append(' '.join(str(x) for x in a)); J={}
def fam(t): return 'Backg' if t<270 else 'Robot' if t<615 else 'Camer' if t<1002 else 'Langu' if t<1397 else 'Senso' if t<1735 else 'Objec' if t<2122 else 'Light'
rec=json.load(open(E+'results/probes/inputs/p3_ext_g359_g379.json')); cells=json.load(open(E+'results/probes/p5/cells4.json')); CL={v['task']:k for k,v in cells.items()}
times={}; 
if os.path.exists(OUT+'/times.txt'):
    for l in open(OUT+'/times.txt'): a=l.split(); times[a[0]]=dict(nd=int(a[1]),s=float(a[2]),e=float(a[3]),rc=int(a[4]))
marks={}
if os.path.exists(OUT+'/marks.txt'):
    for l in open(OUT+'/marks.txt'): a=l.split(); marks[a[0]]=float(a[1])
EP=[]
for tag,tm in times.items():
    pol,c,nd=tag.split('_'); c=int(c[1:]); f=OUT+'/'+tag+'.json'
    if not os.path.exists(f): EP.append(dict(tag=tag,policy=pol,task=c,nodraw=tm['nd'],rc=tm['rc'],failed=True)); continue
    d=json.load(open(f)); r=d['rows'][0]; p5=r['p5']; p4=r['p4']; pl=p5['plan']; pim=p5['pi_ms']; walls=np.array([x[1] for x in pl]); srv=np.array([x[2] for x in pl])
    rr=rec[('g379:' if pol=='ours' else 'g359:')+str(c)]
    e=dict(tag=tag,policy=pol,task=c,family=fam(c),cellclass=CL.get(c),nodraw=tm['nd'],ok=r['ok'],acts=r['acts'],ticks=r['t'],holds=r['holds'],ninf=r['ninf'],dd=r['dd'],rec_ok=rr['ok'],rec_ticks=rr['t'],rec_acts=rr['acts'],rec_ninf=rr['ninf'],rec_dd=rr['dd'],
      s_proc=p5['py_up']-tm['s'] if p5['proc0'] else None,s_policy=p5['pol_up']-p5['py_up'],s_env=p5['reset0']-p5['pol_up'],s_reset=p5['reset1']-p5['reset0'],s_loop=p5['loop_end']-p5['reset1'],s_end=tm['e']-p5['loop_end'],s_total=tm['e']-tm['s'],
      s_plan=float(walls.sum()),n_plan=len(walls),plan_wall_mean=float(walls.mean()) if len(walls) else None,plan_wall_max=float(walls.max()) if len(walls) else None,srv_ms_mean=float(srv.mean()) if len(srv) else None,
      skipped=p4['skipped'],ticks_stepped=p4['ticks'],render_calls=p4['render_calls'],render_hits=p4['hits'],render_s=p4['render_s'],step_s=p4['step_s'],load=p5['load'],host=p5['host'],rc=tm['rc'])
    if pim: a=np.array(pim); e.update(pi_enc_now_ms=float(a[:,0].mean()),pi_enc_prev_ms=float(a[:,1].mean()),pi_head_ms=float(a[:,2].mean()),pi_wall_ms=float(a[:,3].mean()),link_s_total=float((a[:,3]-a[:,:3].sum(1)/1).sum()/1000))
    e['s_nondecision_loop']=e['s_loop']-e['s_plan']; e['s_per_tick_nondecision']=e['s_nondecision_loop']/max(e['ticks'],1); EP.append(e)
J['episodes']=EP; OK=[e for e in EP if not e.get('failed')]
pr('# E-0059 p5 — tables from the live board session (code/p5_read.py)\n')
pr('## Episodes (one process per episode; seconds: start = python up after the shell started it, policy = policy/model set-up, env = env build, reset, loop, end = after the loop to process exit; plan = seconds inside P.plan (all decisions); nondec = loop - plan)')
pr('| policy | cell | class | family | switch | ok (recorded) | acts | ticks (rec) | decisions (rec) | start | policy | env | reset | loop | plan | nondec loop | s/tick nondec | end | total | skipped/ticks stepped | render s | step s | load 1m |\n|'+'---|'*23)
for e in sorted(EP,key=lambda e:(e['policy'],e['task'],e['nodraw'])):
    if e.get('failed'): pr(f"| {e['policy']} | {e['task']} | | | {'nodraw' if e['nodraw'] else 'draw'} | FAILED rc {e['rc']} |"+' |'*18); continue
    f=lambda x:'' if x is None else f'{x:.1f}'
    pr(f"| {e['policy']} | {e['task']} | {e['cellclass']} | {e['family']} | {'nodraw' if e['nodraw'] else 'draw'} | {int(e['ok'])} ({int(e['rec_ok'])}) | {e['acts']} | {e['ticks']} ({e['rec_ticks']}) | {e['ninf']} ({e['rec_ninf']}) | {f(e['s_proc'])} | {f(e['s_policy'])} | {f(e['s_env'])} | {f(e['s_reset'])} | {f(e['s_loop'])} | {f(e['s_plan'])} | {f(e['s_nondecision_loop'])} | {e['s_per_tick_nondecision']:.3f} | {f(e['s_end'])} | {f(e['s_total'])} | {e['skipped']}/{e['ticks_stepped']} | {f(e['render_s'])} | {f(e['step_s'])} | {e['load'][0]:.1f} |")
# --- switch effect on timing, per policy x arm
pr('\n## Per policy and switch: means over the cells run (n episodes each)')
pr('| policy | switch | n | total s | loop s | nondec loop s | s per tick (nondec) | decision wall s each | Pi/server ms each | start+policy+env+reset+end s |\n|---|---|---|---|---|---|---|---|---|---|')
AGG={}
for pol in ('ours','riv'):
    for nd in (0,1):
        S=[e for e in OK if e['policy']==pol and e['nodraw']==nd]
        if not S: continue
        m=lambda k:float(np.mean([e[k] for e in S])); fixed=float(np.mean([e['s_proc']+e['s_policy']+e['s_env']+e['s_reset']+e['s_end'] if e['s_proc'] is not None else e['s_policy']+e['s_env']+e['s_reset']+e['s_end'] for e in S]))
        dwall=float(sum(e['s_plan'] for e in S)/max(sum(e['n_plan'] for e in S),1))
        AGG[(pol,nd)]=dict(n=len(S),fixed=fixed,dec=dwall,ptick_mean=m('s_per_tick_nondecision'),ptick_max=max(e['s_per_tick_nondecision'] for e in S),
            ptick_by_class={e['cellclass']:e['s_per_tick_nondecision'] for e in S},total=m('s_total'),loop=m('s_loop'),nondec=m('s_nondecision_loop'))
        pr(f"| {pol} | {'nodraw' if nd else 'draw'} | {len(S)} | {m('s_total'):.1f} | {m('s_loop'):.1f} | {m('s_nondecision_loop'):.1f} | {m('s_per_tick_nondecision'):.3f} (max {AGG[(pol,nd)]['ptick_max']:.3f}) | {dwall:.3f} | {np.mean([e['srv_ms_mean'] for e in S]):.1f} | {fixed:.1f} |")
pr('\nPaired by cell (same cell, the two arms): draw -> nodraw')
pr('| policy | cell | class | total s draw | total s nodraw | saved s | s/tick draw | s/tick nodraw | ratio | ok draw/nodraw | ticks draw/nodraw | decisions draw/nodraw |\n|'+'---|'*12)
for pol in ('ours','riv'):
    for c in sorted({e['task'] for e in OK if e['policy']==pol}):
        a=[e for e in OK if e['policy']==pol and e['task']==c and e['nodraw']==0]; b=[e for e in OK if e['policy']==pol and e['task']==c and e['nodraw']==1]
        if a and b: a,b=a[0],b[0]; pr(f"| {pol} | {c} | {a['cellclass']} | {a['s_total']:.1f} | {b['s_total']:.1f} | {a['s_total']-b['s_total']:.1f} | {a['s_per_tick_nondecision']:.3f} | {b['s_per_tick_nondecision']:.3f} | {b['s_per_tick_nondecision']/a['s_per_tick_nondecision']:.2f} | {int(a['ok'])}/{int(b['ok'])} | {a['ticks']}/{b['ticks']} | {a['ninf']}/{b['ninf']} |")
# --- delays
pr('\n## Delays (ticks per decision), with and without the switch')
rng=np.random.RandomState(7)
for pol in ('ours','riv'):
    D={nd:[x for e in OK if e['policy']==pol and e['nodraw']==nd for x in e['dd']] for nd in (0,1)}
    R_=[x for e in OK if e['policy']==pol and e['nodraw']==0 for x in e['rec_dd']]
    if not D[0] or not D[1]: continue
    vals=sorted(set(D[0])|set(D[1])|set(R_)); q=lambda v,p:float(np.percentile(v,p))
    pr(f"- **{pol}**: draw n {len(D[0])} median {q(D[0],50):.0f} p95 {q(D[0],95):.0f} mean {np.mean(D[0]):.3f}; nodraw n {len(D[1])} median {q(D[1],50):.0f} p95 {q(D[1],95):.0f} mean {np.mean(D[1]):.3f}; recorded board run (same cells, g{'379' if pol=='ours' else '359'}) n {len(R_)} median {q(R_,50):.0f} p95 {q(R_,95):.0f} mean {np.mean(R_):.3f}")
    pr('  - count per tick value (draw / nodraw / recorded): '+', '.join(f"{v}: {D[0].count(v)}/{D[1].count(v)}/{R_.count(v)}" for v in vals))
    a,b=np.array(D[0],float),np.array(D[1],float); obs=b.mean()-a.mean(); pool=np.concatenate([a,b]); null=[]
    for _ in range(20000): rng.shuffle(pool); null.append(pool[len(a):].mean()-pool[:len(a)].mean())
    from scipy.stats import chi2_contingency
    tab=np.array([[D[0].count(v) for v in vals],[D[1].count(v) for v in vals]]); tab=tab[:,tab.sum(0)>0]
    p_chi=float(chi2_contingency(tab)[1]) if tab.shape[1]>1 else 1.0
    J.setdefault('delay_tests',{})[pol]=dict(p_chi=None,mean_draw=float(a.mean()),mean_nodraw=float(b.mean()),n_draw=len(a),n_nodraw=len(b),frac2_draw=float((a>=2).mean()),frac2_nodraw=float((b>=2).mean()),frac2_recorded=float((np.array(R_)>=2).mean()))
    pr(f"  - difference of means (nodraw - draw) {obs:+.3f} ticks; permutation p (decisions pooled, not independent within an episode) {float((np.abs(null)>=abs(obs)).mean()):.3f}; chi-square p on the count table {p_chi:.3f}")
    J['delay_tests'][pol]['p_chi']=p_chi
    # per cell
    for c in sorted({e['task'] for e in OK if e['policy']==pol}):
        da=[e for e in OK if e['policy']==pol and e['task']==c and e['nodraw']==0]; db=[e for e in OK if e['policy']==pol and e['task']==c and e['nodraw']==1]
        if da and db: pr(f"  - cell {c}: draw dd {da[0]['dd']} | nodraw dd {db[0]['dd']} | recorded {da[0]['rec_dd']}")
# --- Pi decision time with and without the switch
pr('\n## Pi decision time with and without the switch (ms; ours: encode now / encode previous / head / wall incl. link; rival: Pi onnx ms and plan() wall incl. host relay)')
for pol in ('ours','riv'):
    for nd in (0,1):
        S=[e for e in OK if e['policy']==pol and e['nodraw']==nd]
        if not S: continue
        if pol=='ours': pr(f"- ours {'nodraw' if nd else 'draw'}: enc-now {np.mean([e['pi_enc_now_ms'] for e in S]):.1f}, enc-prev {np.mean([e['pi_enc_prev_ms'] for e in S]):.1f}, head {np.mean([e['pi_head_ms'] for e in S]):.1f}, wall {np.mean([e['pi_wall_ms'] for e in S]):.1f} ms; per episode: "+', '.join(f"{e['task']}: {e['pi_wall_ms']:.1f}" for e in S))
        else: pr(f"- rival {'nodraw' if nd else 'draw'}: Pi ms {np.mean([e['srv_ms_mean'] for e in S]):.1f}, plan() wall {np.mean([1000*e['plan_wall_mean'] for e in S]):.1f} ms (max over episodes {max(1000*e['plan_wall_max'] for e in S):.0f}); per episode: "+', '.join(f"{e['task']}: {e['srv_ms_mean']:.0f}/{1000*e['plan_wall_mean']:.0f}" for e in S))
# --- swaps
pr('\n## Server swaps (seconds, each timed once)')
def d(a,b): return marks[b]-marks[a] if a in marks and b in marks else None
sw=dict(ours_up_to_npu_ready=d('ours_up_begin','ours_npu_ready'),ours_npu_ready_to_server_ready=d('ours_npu_ready','ours_server_ready'),ours_up_total_incl_tunnel=d('ours_up_begin','ours_tunnel_ready'),ours_down=d('ours_down_begin','ours_down_end'),
        riv_files_in=d('riv_files_begin','riv_files_done'),riv_server_ready=d('riv_files_done','riv_server_ready'),riv_up_total_incl_tunnel=d('riv_files_begin','riv_tunnel_ready'),riv_relay_start=d('part3_rival_done','riv_relay_ready'),riv_down=d('riv_down_begin','riv_down_end'))
for k,v in sw.items(): pr(f"- {k}: {'n/a' if v is None else f'{v:.1f} s'}")
J['swaps']=sw
# --- part 3
pr('\n## Part 3 — the chip')
for f,name in ((OUT+'/part3_ours.json','ours'),(OUT+'/part3_rival.json','rival')):
    if not os.path.exists(f): pr(f'- {name}: no file'); continue
    d3=json.load(open(f)); J['part3_'+name]={k:v for k,v in d3.items() if k!='C_rows'}
    if name=='rival': pr(f"- **rival** (Pi onnx decision graph, port 9913) on the first 20 stored inputs of ref.npz against ref['ref'] (host fp32 graph): max abs {d3['max_abs']:.2e}, mean abs {d3['mean_abs']:.2e} (chunk scale: mean abs {d3['ref_abs_mean']:.3f}, max {d3['ref_abs_max']:.2f}); within 1e-3: {d3['within_tol']} of 20; per action dim max {', '.join(f'{x:.1e}' for x in d3['per_dim_max'])}; Pi ms mean {np.mean(d3['pi_ms']):.0f}")
    else:
        st=lambda s:f"max {s['max_abs']:.3g}, mean {s['mean_abs']:.3g}, cosine mean {s['cos_mean']:.4f} (min {s['cos_min']:.4f}), err/var {s['err_over_var']:.4f}, n {s['n']}, feature scale mean abs {s['ref_abs_mean']:.2f} max {s['ref_abs_max']:.1f}"
        pr(f"- **ours (A)** chip-check: {d3['A_chipcheck']['frames']} stored frames, chip features vs stored fp32 student `x4dn3_test_ref.npy`: {st(d3['A_chipcheck'])}")
        pr(f"- ours (D) my host fp32 student (enc_sweep trunk + PCA as SpP.feat) vs that stored reference, 40 frames: {st(d3['D_host_fp32_student_vs_stored_ref'])}")
        pr(f"- **ours (B)** 20 stored raw observations (40 frames; round trip of de-normalising ref.npz max deviation from an integer pixel {d3['B_raw_roundtrip_max_dev_from_integer']:.1e}): chip features vs host fp32 student: {st(d3['B_chip_vs_fp32student'])}")
        pr(f"  - per camera: image: {st(d3['B_chip_vs_fp32_per_camera']['0'])}; image2: {st(d3['B_chip_vs_fp32_per_camera']['1'])}")
        pr(f"  - the same against the fp32 student fed the uint8 224 frames the chip got: {st(d3['B_chip_vs_fp32student_on_uint8_input'])}; fp32 student float vs uint8 input: {st(d3['B_fp32_float_input_vs_uint8_input'])}")
        C=d3['C']; pr(f"- **ours (C)** Pi server's whole path, {C['steps']} flow steps, noise default_rng(0) in request order, 20 observations, chunk in normalised units (mean abs of the host chunk {C['chunk_scale_mean_abs']:.3f}): Pi vs host head on fp32-student features: max abs {C['pi_vs_host_fp32feat_max']:.3g}, mean of per-input means {C['pi_vs_host_fp32feat_mean_of_means']:.3g}; Pi vs host head on the chip's own features (head only): max abs {C['pi_vs_host_chipfeat_max']:.2g}; Pi ms (enc now, enc prev, head) {', '.join(f'{x:.1f}' for x in C['pi_ms_mean'])}; wall {C['wall_ms_mean']:.1f} ms")
        pr('  - per input (max abs, normalised units, Pi vs host fp32 features / host on chip features vs host fp32): '+'; '.join(f"{r['j']}: {r['pi_vs_host_fp32feat_max']:.3f} / {r['host_chip_vs_fp32feat_max']:.3f}" for r in d3['C_rows']))
for f in ('pi_loaded_ours.txt','pi_loaded_rival.txt','pi_preflight.txt'):
    if os.path.exists(OUT+'/'+f): pr(f'\n### {f}\n```\n'+open(OUT+'/'+f).read().strip()+'\n```')
# --- part 4 hours
pr('\n## Part 4 — board hours (model: per episode = fixed + ticks x s/tick(nondecision) + decisions x decision seconds; recorded ticks / decisions per cell and policy; bootstrap over cells, 20,000 resamples, seed 20261219)')
ext=rec; tasks=sorted({int(k.split(':')[1]) for k in ext}); T={t:dict(ours=ext[f'g379:{t}'],riv=ext[f'g359:{t}'],fam=fam(t)) for t in tasks}
def pred(pol,nd,t,upper=False):
    a=AGG.get((pol,nd)); 
    if a is None: return None
    r=T[t]['ours' if pol=='ours' else 'riv']; cls=('sensor' if T[t]['fam']=='Senso' else None)
    bc=a['ptick_by_class']; non=[v for k,v in bc.items() if k!='sensor']; pt=(a['ptick_max'] if upper else (bc.get('sensor',np.mean(non)) if cls=='sensor' else np.mean(non)))
    return a['fixed']+r['t']*pt+r['ninf']*a['dec']
HR={}
sw_stage=sum(v for k,v in sw.items() if k in('ours_up_total_incl_tunnel','ours_down','riv_up_total_incl_tunnel','riv_relay_start','riv_down') and v is not None)
pr(f'- swap seconds per stage (ours up incl. tunnel + ours down + rival files + up + relay + down, measured once each): {sw_stage:.0f} s'); J['swap_stage_s']=sw_stage
prng=np.random.RandomState(20261219)
def boots(nd,n,upper):
    P=np.array([[pred('ours',nd,t,upper),pred('riv',nd,t,upper)] for t in tasks]); 
    if np.isnan(P.astype(float)).any(): return None
    out=[]
    for _ in range(20000):
        idx=prng.randint(0,len(tasks),size=n); s=P[idx].sum()/3600; st=1
        while True:
            st2=math.ceil((s+st*sw_stage/3600)/4.0)
            if st2==st: break
            st=st2
        out.append(s+st*sw_stage/3600)
    return np.array(out)
pr('| pairs | switch | mean h | 2.5-97.5% | upper (95th pct of bootstrap, slowest measured s/tick everywhere) | fits 12 h (mean / upper) | model check: mean per-cell seconds on the 4 cells run vs measured |\n|---|---|---|---|---|---|---|')
for nd in (0,1):
    for n in (70,140,210):
        b=boots(nd,n,False); u=boots(nd,n,True)
        if b is None or u is None: continue
        HR[(nd,n)]=dict(mean=float(b.mean()),lo=float(np.percentile(b,2.5)),hi=float(np.percentile(b,97.5)),upper=float(np.percentile(u,95)))
        pr(f"| {n} | {'nodraw' if nd else 'draw'} | {b.mean():.1f} | {np.percentile(b,2.5):.1f}-{np.percentile(b,97.5):.1f} | {np.percentile(u,95):.1f} | {'yes' if b.mean()<=12 else 'no'} / {'yes' if np.percentile(u,95)<=12 else 'no'} | |")
J['hours']={f"{'nodraw' if k[0] else 'draw'}_{k[1]}":v for k,v in HR.items()}
pr('\nModel check on the cells run (predicted vs measured total seconds, same arm): '+'; '.join(f"{e['policy']} {e['task']} {'nd' if e['nodraw'] else 'dr'}: {pred(e['policy'],e['nodraw'],e['task']):.0f} vs {e['s_total']:.0f}" for e in OK if pred(e['policy'],e['nodraw'],e['task']) is not None))
pr('Seconds saved per pair at the recorded ticks (mean over the 210 cells; model, mean s/tick): '+(f"{np.mean([pred('ours',0,t)+pred('riv',0,t)-pred('ours',1,t)-pred('riv',1,t) for t in tasks]):.0f} s" if all((p,n) in AGG for p in ('ours','riv') for n in (0,1)) else 'n/a'))
ANS=['## Answer (computed by code/p5_read.py from the tables below; the rule for "may the switch be used" is mine, not the brief\'s: delays equal (chi-square p >= 0.05 for both policies) and every cell run gives the same outcome with and without the switch)']
for n in (70,140,210):
    d0,d1=HR.get((0,n)),HR.get((1,n))
    if d1: ANS.append(f"- {n} pairs: with the switch {d1['mean']:.1f} h (95% of bootstrap, slowest measured s/tick: {d1['upper']:.1f} h), fits 12 h: {'yes' if d1['upper']<=12 else ('mean only' if d1['mean']<=12 else 'no')}; without the switch {d0['mean']:.1f} h (upper {d0['upper']:.1f} h), fits 12 h: {'yes' if d0['upper']<=12 else ('mean only' if d0['mean']<=12 else 'no')}")
dt=J.get('delay_tests',{}); same_ok=all(int(a_['ok'])==int(b_['ok']) for p_ in ('ours','riv') for c_ in {e['task'] for e in OK if e['policy']==p_} for a_ in [e for e in OK if e['policy']==p_ and e['task']==c_ and e['nodraw']==0][:1] for b_ in [e for e in OK if e['policy']==p_ and e['task']==c_ and e['nodraw']==1][:1])
dl_same=bool(dt) and all(v['p_chi'] is not None and v['p_chi']>=0.05 for v in dt.values()) and len(dt)==2
ANS.append(f"- delays (ticks) with vs without the switch: "+'; '.join(f"{p_}: share of 2-tick-or-longer delays draw {v['frac2_draw']:.2f}, nodraw {v['frac2_nodraw']:.2f}, recorded run {v['frac2_recorded']:.2f}, chi-square p {v['p_chi']:.3g}" for p_,v in dt.items())+f"; outcome equal in every cell run: {same_ok}")
ANS.append(f"- **the switch may be used under this rule: {'yes' if (dl_same and same_ok) else 'no'}**")
L=ANS+['']+L
open(E+'results/probes/p5_tables.md','w').write('\n'.join(L)+'\n'); json.dump(J,open(E+'results/probes/p5_tables.json','w'),indent=1,default=str); print('\n'.join(L)[:6000])
