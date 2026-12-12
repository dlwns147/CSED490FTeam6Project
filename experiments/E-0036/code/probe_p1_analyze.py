import json,glob,re,subprocess,sys,numpy as np
R='results/probes/p1raw'; subprocess.run(['python3','code/analyze.py','build',R,'results/probes/p1_build'],check=True,capture_output=True)
O=[json.loads(l) for l in open('results/probes/p1_build/outputs.jsonl')]
raw={}
for f in glob.glob(R+'/F3_*_t*_c0.json'):
    m=re.search(r'F3_(E8|RC)_t(\d+)',f); d=json.load(open(f)); raw[(m.group(1),int(m.group(2)))]=d
by={(o['arm'],o['task'],o['init']):o for o in O}
cells=sorted({(o['task'],o['init']) for o in O}); T=range(10)
L=[]; P=L.append
def m(x): return float(np.mean(x)) if len(x) else float('nan')
P('## 1. Success at 60 s (F3 v10, tasks 0-9 x inits 40-43; 40 cells/arm)')
P('| task | E8 | RC | RC-E8 | discordant cells (E8 only / RC only) |\n|--|--|--|--|--|')
dv=[];eo=ro=0
for t in T:
    cs=[c for c in cells if c[0]==t]; e=[by[('E8',)+c]['ok'] for c in cs]; r=[by[('RC',)+c]['ok'] for c in cs]
    a=sum(x and not y for x,y in zip(e,r)); b=sum(y and not x for x,y in zip(e,r)); eo+=a; ro+=b; dv.append(m(r)-m(e))
    P(f'| {t} | {sum(e)}/{len(e)} | {sum(r)}/{len(r)} | {m(r)-m(e):+.2f} | {a}/{b} |')
E=[by[('E8',)+c]['ok'] for c in cells]; Rr=[by[('RC',)+c]['ok'] for c in cells]
P(f'| all | {sum(E)}/40 = {m(E):.3f} | {sum(Rr)}/40 = {m(Rr):.3f} | {m(Rr)-m(E):+.3f} | {eo}/{ro} |')
P(f'\nPaired task vector RC-E8 (tasks 0-9): {[round(x,2) for x in dv]}. Discordance rate: {(eo+ro)}/40 = {(eo+ro)/40:.3f} (E8-only {eo}, RC-only {ro}). Task-cluster bootstrap not computed (probe).')
P('\nFailure phase at termination (grasp/carry/place): '+'; '.join(f"{ar}: "+'/'.join(str(sum(1 for o in O if o['arm']==ar and o['phase']==p)) for p in('grasp','carry','place')) for ar in('E8','RC')))
P('\n## 2. Release events')
P('Definitions (code/rt_eval_e36.py:748): `post` = decision whose chunk predicts gripper open (kopen) beyond the E8 executed prefix (E8 postpones it); `ext` = RC extended the prefix to the predicted open. Offsets from rel records (`hand` - `rec`, xy): along = component on belt axis y signed by the belt velocity at release (+ = hand ahead of receptacle in its direction of motion), across = x.')
P('| arm | episodes | eps with >=1 open-beyond-prefix decision | open-beyond-prefix decisions/ep (mean) | total | eps where RC fired | RC fires total |\n|--|--|--|--|--|--|--|')
for ar in ('E8','RC'):
    q=[o for o in O if o['arm']==ar]; n=[sum(d['post'] for d in o['dec']) for o in q]; x=[sum(d['ext'] for d in o['dec']) for o in q]
    P(f"| {ar} | {len(q)} | {sum(1 for v in n if v)} | {m(n):.2f} | {sum(n)} | {sum(1 for v in x if v)} | {sum(x)} |")
P('\nPer task (open-beyond-prefix decisions per episode, E8 | RC; RC fires per episode):\n| task | E8 post/ep | RC post/ep | RC fires/ep |\n|--|--|--|--|')
for t in T:
    e=[o for o in O if o['arm']=='E8' and o['task']==t]; r=[o for o in O if o['arm']=='RC' and o['task']==t]
    P(f"| {t} | {m([sum(d['post'] for d in o['dec']) for o in e]):.2f} | {m([sum(d['post'] for d in o['dec']) for o in r]):.2f} | {m([sum(d['ext'] for d in o['dec']) for o in r]):.2f} |")
# RC fires -> release at plan index == extended? match decisions extended to releases: release whose idx>=E8 prefix (idx>8) 
def vel(raw_row,t):
    tr=raw_row['tr']; 
    for r_ in tr:
        if r_[0]==t: return r_[8]
    return 0.0
P('\nReleases of RC episodes at plan index beyond the E8 prefix (idx >= 9, lifted; i.e. executed through a predicted release):')
P('| task | init | t | idx | along (m) | across (m) | off(tgt,rec) at release (m) | off20 (m) | episode ok |\n|--|--|--|--|--|--|--|--|--|')
rows=[];n_land=0
for o in sorted([o for o in O if o['arm']=='RC'],key=lambda o:(o['task'],o['init'])):
    d=raw[('RC',o['task'])]; row=d['rows'][o['init']-40]
    for r_ in o['rel']:
        if r_['idx']>=9 and r_['lifted'] and r_['rec'] is not None:
            v=vel(row,r_['t']); s=1 if v>=0 else -1
            al=(r_['hand'][1]-r_['rec'][1])*s; ac=r_['hand'][0]-r_['rec'][0]; rows.append((al,ac,r_['off_tgt_rec_xy'],r_['off20'],o['ok']))
            P(f"| {o['task']} | {o['init']} | {r_['t']} | {r_['idx']} | {al:+.3f} | {ac:+.3f} | {r_['off_tgt_rec_xy']:.3f} | {r_['off20'] if r_['off20'] is None else round(r_['off20'],3)} | {o['ok']} |")
if rows:
    P(f"\nN fires with release (lifted, idx>=9): {len(rows)}; median along {np.median([r[0] for r in rows]):+.3f}, median |across| {np.median([abs(r[1]) for r in rows]):.3f}; off20 non-null {sum(r[3] is not None for r in rows)}; object within 0.08 m of receptacle (off20, else off at release) {sum(((r[3] if r[3] is not None else r[2])<0.08) for r in rows)}/{len(rows)}; episode ok after the release {sum(r[4] for r in rows)}/{len(rows)}.")
P('\nAll lifted releases (any index), per arm: count/ep, share with off20<0.08, idx>=9 share')
for ar in ('E8','RC'):
    q=[o for o in O if o['arm']==ar]; rl=[r_ for o in q for r_ in o['rel'] if r_['lifted']]; o20=[r_['off20'] for r_ in rl if r_['off20'] is not None]
    P(f"- {ar}: {len(rl)/len(q):.1f}/ep; off20 known {len(o20)}, <0.08: {sum(v<0.08 for v in o20)}; idx>=9: {sum(r_['idx']>=9 for r_ in rl)}")
P('\n## 3. Time per episode (wall, 8 concurrent clients on GPUs 0-3 x2, 4 episodes per run)')
P('| arm | mean s/ep (t_loop1-t_loop0 over 4 eps) | min | max |\n|--|--|--|--|')
for ar in ('E8','RC'):
    v=[(raw[(ar,t)]['prof']['t_loop1']-raw[(ar,t)]['prof']['t_loop0'])/4 for t in T]; P(f'| {ar} | {m(v):.1f} | {min(v):.1f} | {max(v):.1f} |')
P('Whole probe: START 1797105652, EXIT 1797106003 = 351 s for 80 episodes (+ startup ~15 s per run).')
open('results/probes/p1_tables.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
