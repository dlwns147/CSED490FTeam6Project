# E-0059 p4: reads the fetched run outputs (results/probes/p4/runs, runs4) and writes results/probes/p4_tables.md (parts 1, 4, 5 and the table).  run from the project root
import json,glob,os,collections,math,numpy as np
E='experiments/E-0059/'; P=E+'results/probes/'; D=P+'p4/'; out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
L=json.load(open(D+'lists.json')); C18,CTL,T5=L['C18'],L['CTL'],L['T5']; rec={int(k):v for k,v in L['rec'].items()}
X=json.load(open(P+'inputs/p3_ext_g359_g379.json')); U={v['task']:v for v in json.load(open(P+'inputs/universe.json'))['V']}
R={}
for f in glob.glob(D+'runs/*.json'):
    try: R[os.path.basename(f)[:-5]]=json.load(open(f))['rows'][0]
    except Exception as e: pr('unreadable',f,e)
K=('tv','ours'); name={'tv':'rival (adapted TurboVLA)','ours':'ours'}
def lifted(x): return sorted([o for o,v in x['rise'].items() if v>=0.02],key=lambda o:-x['rise'][o])
def short(o): return o.replace('akita_black_bowl','bowl').replace('glazed_rim_porcelain_ramekin','ramekin')
def fc(x): return short(min(x['first_close']['d'],key=x['first_close']['d'].get))+('@%d'%x['first_close']['t']) if x.get('first_close') else '-'
# ---- part 1
pr('## Part 1 — the 18 on-the-ramekin cells, (a) replay as recorded (bowl where our stack settles it), (b) bowl put at the release environment\'s settled pose after the 10 waits')
miss=[t for t in C18 for k in K for a in 'ab' if f'p1_{k}_{t}_{a}' not in R]; pr(f'- runs present: {sum(1 for t in C18 for k in K for a in "ab" if f"p1_{k}_{t}_{a}" in R)} of 72; missing: {miss[:6]}{"..." if len(miss)>6 else ""}')
# stop check: start scene of arm a against our stack's settled pose (E-0058 p3_plus_ours, p1) and, where p3 replayed the cell, against p3's first trace row
po=json.load(open(P+'p4/p3_plus_ours_p1.json')) if os.path.exists(P+'p4/p3_plus_ours_p1.json') else None
mm=[];mm3=[]
for t in C18:
    for k in K:
        x=R.get(f'p1_{k}_{t}_a')
        if x is None: continue
        if po is not None: bp=po[str(t)]; mm.append(float(np.abs(np.array(x['tr'][0][1:4])-np.array(bp[:3])).max()))
        f=P+f'p3/part2/{k}_t{t}.json'
        if os.path.exists(f):
            r3=json.load(open(f))['rows'][0]; mm3.append((t,k,x['tr'][0]==r3['tr'][0],x['tr']==r3['tr'],x['ok']==r3['ok'] and x['acts']==r3['acts'] and x['t']==r3['t']))
pr(f'- STOP check, start scene of arm (a): bowl position at tick 0 against E-0058 p3\'s settled pose of our stack (rounded to 4 decimals in the trace): max abs difference over {len(mm)} runs {max(mm) if mm else None}; against p3\'s own replay of the cell ({len(mm3)} runs of cells p3 replayed): first trace row equal {sum(m[2] for m in mm3)}, whole trace equal {sum(m[3] for m in mm3)}, outcome/acts/ticks equal {sum(m[4] for m in mm3)}')
pr('| cell | family | policy | board ok (acts) | (a) ok / acts / ticks / t_lift / lifted (rise>=2 cm) / nearest at 1st close | (b) same | (c) same pose written back | b vs a | c vs a | b vs c |\n|---|---|---|---|---|---|---|---|---|---|')
ch={k:collections.Counter() for k in K}; chc={k:collections.Counter() for k in K}; chbc={k:collections.Counter() for k in K}; tot={k:dict(a=0,b=0,c=0,n=0) for k in K}; rows1=[]
for t in C18:
    for k in K:
        a=R.get(f'p1_{k}_{t}_a'); b=R.get(f'p1_{k}_{t}_b'); r=rec[t]; bo=r['tv_ok' if k=='tv' else 'o_ok']; ba=r['tv_acts' if k=='tv' else 'o_acts']
        c=R.get(f'c_{k}_{t}')
        if a is None or b is None: pr(f'| {t} | {r["family"]} | {name[k]} | {int(bo)} ({ba}) | missing | missing | | | | |'); continue
        d=int(b['ok'])-int(a['ok']); ch[k][d]+=1; tot[k]['a']+=int(a['ok']); tot[k]['b']+=int(b['ok']); tot[k]['n']+=1
        fm=lambda x:f"{int(x['ok'])} / {x['acts']} / {x['t']} / {x['t_lift']} / {','.join(short(o) for o in lifted(x)) or 'none'} / {fc(x)}"
        g=lambda d_:"gain" if d_>0 else "loss" if d_<0 else "="
        if c is not None: chc[k][int(c['ok'])-int(a['ok'])]+=1; chbc[k][int(b['ok'])-int(c['ok'])]+=1; tot[k]['c']+=int(c['ok'])
        pr(f'| {t} | {r["family"]} | {name[k]} | {int(bo)} ({ba}) | {fm(a)} | {fm(b)} | {fm(c) if c else "missing"} | {g(d)} | {g(int(c["ok"])-int(a["ok"])) if c else ""} | {g(int(b["ok"])-int(c["ok"])) if c else ""} |'); rows1.append((t,k,a,b))
for k in K:
    n=tot[k]['n']; pr(f'- {name[k]}: replay (a) {tot[k]["a"]} of {n}, (b) {tot[k]["b"]} of {n}, (c) same pose written back {tot[k]["c"]}; paired change b vs a: gains {ch[k][1]}, losses {ch[k][-1]}, unchanged {ch[k][0]}; c vs a (the shim alone): gains {chc[k][1]}, losses {chc[k][-1]}, unchanged {chc[k][0]}; b vs c (the pose, shim noise held equal): gains {chbc[k][1]}, losses {chbc[k][-1]}, unchanged {chbc[k][0]}; recorded board {sum(rec[t]["tv_ok" if k=="tv" else "o_ok"] for t in C18)} of 18')
# recount over the 210
tasks=sorted(t for t in {x['task'] for x in X.values()}); fam={t:U[t]['family'] for t in tasks}
ours={t:bool(X['g379:%d'%t]['ok']) for t in tasks}; riv={t:bool(X['g359:%d'%t]['ok']) for t in tasks}
def table(o,r,label):
    c=collections.Counter((o[t],r[t]) for t in tasks); pr(f'- {label}: ours {sum(o.values())}, rival {sum(r.values())}, both {c[(True,True)]}, only ours {c[(True,False)]}, only rival {c[(False,True)]}, neither {c[(False,False)]}, net wins {c[(True,False)]-c[(False,True)]:+d}, lead {100*(sum(o.values())-sum(r.values()))/len(tasks):+.1f} points')
    for f in sorted(set(fam.values())):
        ts=[t for t in tasks if fam[t]==f]; cc=collections.Counter((o[t],r[t]) for t in ts); pr(f'    - {f}: n {len(ts)}, ours {sum(o[t] for t in ts)}, rival {sum(r[t] for t in ts)}, only ours {cc[(True,False)]}, only rival {cc[(False,True)]}, net {cc[(True,False)]-cc[(False,True)]:+d}')
    return c
pr('\n### The recorded 210 with the 18 cells replaced'); table(ours,riv,'recorded (board)')
if all(f'p1_{k}_{t}_b' in R for t in C18 for k in K):
    ob=dict(ours); rb=dict(riv); oa=dict(ours); ra=dict(riv)
    for t in C18: ob[t]=bool(R[f'p1_ours_{t}_b']['ok']); rb[t]=bool(R[f'p1_tv_{t}_b']['ok']); oa[t]=bool(R[f'p1_ours_{t}_a']['ok']); ra[t]=bool(R[f'p1_tv_{t}_a']['ok'])
    table(oa,ra,'the 18 replaced by their replay (a) (the simulator\'s own start scene)'); table(ob,rb,'the 18 replaced by (b) (bowl at the release environment\'s pose)')
    if all(f'c_{k}_{t}' in R for t in C18 for k in K):
        oc=dict(ours); rc=dict(riv)
        for t in C18: oc[t]=bool(R[f'c_ours_{t}']['ok']); rc[t]=bool(R[f'c_tv_{t}']['ok'])
        table(oc,rc,'the 18 replaced by (c) (same pose written back: the shim alone)')
    cb=collections.Counter((ob[t],rb[t]) for t in C18); ca=collections.Counter((oa[t],ra[t]) for t in C18); pr(f'- on the 18 alone: (a) both {ca[(True,True)]}, only ours {ca[(True,False)]}, only rival {ca[(False,True)]}, neither {ca[(False,False)]}; (b) both {cb[(True,True)]}, only ours {cb[(True,False)]}, only rival {cb[(False,True)]}, neither {cb[(False,False)]}')
# ---- controls
pr('\n## Part 1 controls — ten other used cells, the shim writes back the same pose; against p3\'s replay of the same cell')
pr('| cell | family | policy | p3 replay ok / acts / ticks | same-pose ok / acts / ticks | whole trace equal | outcome equal |\n|---|---|---|---|---|---|---|'); ne=0; nt=0; nn=0
for t in CTL:
    for k in K:
        x=R.get(f'ct_{k}_{t}'); f=P+f'p3/part2/{k}_t{t}.json'
        if x is None or not os.path.exists(f): pr(f'| {t} | {rec[t]["family"]} | {name[k]} | - | missing | | |'); continue
        r3=json.load(open(f))['rows'][0]; eq=x['tr']==r3['tr']; oe=(x['ok'],x['acts'],x['t'],x['t_lift'])==(r3['ok'],r3['acts'],r3['t'],r3['t_lift']); nn+=1; ne+=eq; nt+=oe
        pr(f'| {t} | {rec[t]["family"]} | {name[k]} | {int(r3["ok"])} / {r3["acts"]} / {r3["t"]} | {int(x["ok"])} / {x["acts"]} / {x["t"]} | {eq} | {oe} |')
pr(f'- same-pose runs with the whole trace equal to p3\'s replay: {ne} of {nn}; outcome, actions, ticks and lift tick equal: {nt} of {nn}')
# ---- part 5
pr('\n## Part 5 — drawing only the pictures a decision reads (6 cells, both policies, recorded delays)')
pr('| cell | policy | draw: ok / acts / ticks | nodraw: ok / acts / ticks | hash equal | draw trace = p3 replay | loop s draw | loop s nodraw | saved s | ticks not drawn | render s in draw run (hooked) |\n|---|---|---|---|---|---|---|---|---|---|---|')
S={k:dict(d=0.0,n=0.0,c=0,skip=0,ticks=0,ok=0,bad=[],last=0) for k in K}
def ident(d,n):
    td,tn=d['p4']['tick'],n['p4']['tick']; same_out=(d['ok'],d['acts'],d['t'],d['holds'],d['t_lift'],d['t_ok'],d['dd'])==(n['ok'],n['acts'],n['t'],n['holds'],n['t_lift'],n['t_ok'],n['dd']) and d['tr']==n['tr']
    pre=td['act']==tn['act'] and td['state'][:-1]==tn['state'][:-1] and td['dec']==tn['dec']
    return pre and same_out, td['state'][-1]==tn['state'][-1], (next((i for i,(u,v) in enumerate(zip(td['state'],tn['state'])) if u!=v),None))
for t in T5:
    for k in K:
        d=R.get(f'v2p5_{k}_{t}_draw'); n=R.get(f'v2p5_{k}_{t}_nodraw')
        if d is None or n is None: pr(f'| {t} | {name[k]} | missing | | | | | | | | |'); continue
        r3=json.load(open(P+f'p3/part2/{k}_t{t}.json'))['rows'][0]; he,last,fd=ident(d,n)
        s=S[k]; s['d']+=d['p4']['loop_s']; s['n']+=n['p4']['loop_s']; s['c']+=1; s['skip']+=n['p4']['skipped']; s['ticks']+=n['p4']['ticks']; s['ok']+=int(he); s['last']+=int(last)
        if not he: s['bad'].append(t)
        pr(f'| {t} | {name[k]} | {int(d["ok"])} / {d["acts"]} / {d["t"]} | {int(n["ok"])} / {n["acts"]} / {n["t"]} | {he} (last-step state equal: {last}; first differing state tick {fd}) | {d["tr"]==r3["tr"]} | {d["p4"]["loop_s"]:.0f} | {n["p4"]["loop_s"]:.0f} | {d["p4"]["loop_s"]-n["p4"]["loop_s"]:.0f} | {n["p4"]["skipped"]}/{n["p4"]["ticks"]} | {n["p4"]["render_s"]:.0f} |')
sv={}
for k in K:
    s=S[k]
    if s['c']: sv[k]=dict(draw=s['d']/s['c'],nodraw=s['n']/s['c'],saved=(s['d']-s['n'])/s['c'],ratio=s['n']/s['d'],identical=s['ok'],cells=s['c'],skipfrac=s['skip']/max(s['ticks'],1)); pr(f'- {name[k]}: identical on every tick (executed action, full qpos/qvel after every step except the terminal one, pictures read by every decision, outcome, trace) {s["ok"]} of {s["c"]}; terminal-step state (the env auto-resets inside it) equal in {s["last"]} of {s["c"]}{" — DIFFERENT in cells "+str(s["bad"]) if s["bad"] else ""}; mean loop seconds per episode draw {sv[k]["draw"]:.1f}, nodraw {sv[k]["nodraw"]:.1f}, saved {sv[k]["saved"]:.1f} s ({100*(1-sv[k]["ratio"]):.0f}%); ticks without a drawn picture {100*sv[k]["skipfrac"]:.0f}%')
json.dump(sv,open(D+'part5_summary.json','w'),indent=1)
# ---- part 4
pr('\n## Part 4 — success forced on the step that executes action N (scripted state, no policy)')
pr('| runner settings | N forced | ok | executed actions at the end | ticks | tick of success | hold ticks | how the loop scored it |\n|---|---|---|---|---|---|---|---|')
for f in sorted(glob.glob(D+'runs4/*.json')):
    r=json.load(open(f)); x=r['rows'][0]; m=os.path.basename(f)[:-5]; md,N=m.split('_N'); N=int(N)
    pr(f'| {"rival: sync, E 12, delay 25" if md=="rival" else "ours: async, E 8, delays 1-2"} | {N or "never (control)"} | {int(x["ok"])} | {x["acts"]} | {x["t"]} | {x["t_ok"]} | {x["holds"]} | {"success" if x["ok"] else "not counted"} |')
# ---- the table
tab=json.load(open(P+'p3/board_hours.json')); pr('\n## Board hours with part 5')
# seconds by family group: the Sensor family (cell 1587) has a per-tick cost that drawing less does not remove; ratio = family-weighted (6 of 7 families like the five other cells, 1 of 7 like the Sensor cell), weights = equal families as in the panel (30 cells each)
ratio={}; per={}
for k in K:
    nz=[(R[f'v2p5_{k}_{t}_draw']['p4']['loop_s'],R[f'v2p5_{k}_{t}_nodraw']['p4']['loop_s']) for t in T5 if t!=1587 and f'v2p5_{k}_{t}_nodraw' in R]; sn=[(R[f'v2p5_{k}_{t}_draw']['p4']['loop_s'],R[f'v2p5_{k}_{t}_nodraw']['p4']['loop_s']) for t in T5 if t==1587 and f'v2p5_{k}_{t}_nodraw' in R]
    if not nz or not sn: continue
    dn,nn=np.mean([x[0] for x in nz]),np.mean([x[1] for x in nz]); ds,ns=sn[0]; w=1/7
    ratio[k]=((1-w)*nn+w*ns)/((1-w)*dn+w*ds); per[k]=dict(non_sensor=nn/dn,sensor=ns/ds,median_cell=float(np.median([b/a for a,b in nz+sn])))
    pr(f'- {name[k]}: nodraw/draw loop-seconds ratio: five non-Sensor cells {nn/dn:.2f} (per cell {", ".join(f"{b/a:.2f}" for a,b in nz)}), Sensor cell 1587 {ns/ds:.2f}; family-weighted {ratio[k]:.2f}')
if len(ratio)==2:
    ov={'tv':12.5,'ours':15.7}; lp={'tv':194.4,'ours':97.1}; pi={'tv':15.9,'ours':1.3}  # p3 part 5: per-episode overhead outside the loop, mean loop seconds, Pi time inside the loop
    pair_now=sum(ov[k]+lp[k] for k in K); pair_new=sum(ov[k]+pi[k]+(lp[k]-pi[k])*ratio[k] for k in K); pr(f'- mean seconds per pair of episodes (p3 part 5): now {pair_now:.0f} (rival {ov["tv"]+lp["tv"]:.0f} + ours {ov["ours"]+lp["ours"]:.0f}); with part 5 {pair_new:.0f} (ratio applied to loop seconds minus the Pi time; per-episode overhead outside the loop kept)')
    for n in (70,140,210):
        def hrs(sec_pair):
            s_=n*sec_pair/3600; st=1
            while True:
                st2=math.ceil((s_+st*2*2/60)/4.0)
                if st2==st: break
                st=st2
            return s_+st*2*2/60,st
        pr(f'- {n} pairs: now {hrs(pair_now)[0]:.1f} h ({hrs(pair_now)[1]} stages; p3 bootstrap {tab[str(n)]["mean"]:.1f} h), with part 5 {hrs(pair_new)[0]:.1f} h ({hrs(pair_new)[1]} stages)')
    json.dump(dict(ratio=ratio,per=per,pair_now=pair_now,pair_new=pair_new),open(D+'part5_hours.json','w'),indent=1)
open(P+'p4_tables.md','w').write('\n'.join(out)); print('\n'.join(out))
