# E-0032 call 9: breakdown of stage S (plus panel). python3 code/breakdown.py -> results/breakdown.md, results/breakdown.json
import json,re,collections,numpy as np
O=[json.loads(l) for l in open('results/analysis/outputs.jsonl')]
P={a:{o['cell']:o for o in O if o['arm']==a and o['suite']=='plus'} for a in('base','C','R')}
cells=sorted(set(P['base'])&set(P['C'])&set(P['R'])); out=[]; J={}
pr=lambda s='':out.append(s)
def rate(a,cs): return 100*np.mean([P[a][c]['ok'] for c in cs]) if cs else float('nan')
pr(f'cells {len(cells)}'); 
pr('\n## success % per arm x task (plus panel, paired cells)\n| task | n | base | C | R | base->C win/loss | C->R win/loss | base->R win/loss |\n|--|--|--|--|--|--|--|--|')
fl=lambda a,b,cs:(sum(P[b][c]['ok'] and not P[a][c]['ok'] for c in cs),sum(P[a][c]['ok'] and not P[b][c]['ok'] for c in cs))
tasks={t:[c for c in cells if P['base'][c]['task']==t] for t in range(10)}
for t,cs in tasks.items():
    pr(f"| {t} | {len(cs)} | {rate('base',cs):.1f} | {rate('C',cs):.1f} | {rate('R',cs):.1f} | {fl('base','C',cs)[0]}/{fl('base','C',cs)[1]} | {fl('C','R',cs)[0]}/{fl('C','R',cs)[1]} | {fl('base','R',cs)[0]}/{fl('base','R',cs)[1]} |")
pr(f"| all | {len(cells)} | {rate('base',cells):.1f} | {rate('C',cells):.1f} | {rate('R',cells):.1f} | {fl('base','C',cells)[0]}/{fl('base','C',cells)[1]} | {fl('C','R',cells)[0]}/{fl('C','R',cells)[1]} | {fl('base','R',cells)[0]}/{fl('base','R',cells)[1]} |")
pr('\n## success % per arm x perturbation dimension (LIBERO-Plus family)\n| family | n | base | C | R | base->C w/l | C->R w/l |\n|--|--|--|--|--|--|--|')
fams=collections.defaultdict(list)
for c in cells: fams[P['base'][c]['family']].append(c)
for f,cs in sorted(fams.items()): pr(f"| {f} | {len(cs)} | {rate('base',cs):.1f} | {rate('C',cs):.1f} | {rate('R',cs):.1f} | {fl('base','C',cs)[0]}/{fl('base','C',cs)[1]} | {fl('C','R',cs)[0]}/{fl('C','R',cs)[1]} |")
# recovery groups
rf=json.load(open('results/recovery_frames_by_file.json')); rec_task=collections.Counter(); rec_fr=collections.Counter(); 
import sys; sys.path.insert(0,'code')
CL=json.load(open('/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
ST=['KITCHEN_SCENE3_turn_on','KITCHEN_SCENE4_put_the_black_bowl','KITCHEN_SCENE6_put_the_yellow','KITCHEN_SCENE8_put_both','LIVING_ROOM_SCENE1_put_both','LIVING_ROOM_SCENE2_put_both_the_alphabet','LIVING_ROOM_SCENE2_put_both_the_cream','LIVING_ROOM_SCENE5','LIVING_ROOM_SCENE6','STUDY_SCENE1']
task_of={}
for e in CL:
    for i,s in enumerate(ST):
        if e['name'].startswith(s): task_of[e['id']-1]=i;break
for n,k in rf.items():
    m=re.match(r'r_t(\d+)_i(\d+)_',n); t,i=int(m[1]),int(m[2]); tt=t if i>=20 else task_of[t]  # init>=20: standard task index
    rec_task[tt]+=1; rec_fr[tt]+=k
pr('\n## recovery data per LIBERO-10 task (accepted segments in R, files / frames; std-init segments are keyed by std task, plus-id segments by task_classification)\n| task | segments | frames |\n|--|--|--|')
for t in range(10): pr(f'| {t} | {rec_task[t]} | {rec_fr[t]} |')
J['rec_task']=dict(rec_task)
G1=[c for t in range(10) if rec_task[t]>0 for c in tasks[t]]; G0=[c for t in range(10) if rec_task[t]==0 for c in tasks[t]]
tk=lambda g:sorted({t for t in range(10) if (rec_task[t]>0)==g})
pr('\n## R - C by recovery group (cells; point estimate pp, paired; no CI, descriptive)')
for nm,g,gs in(('tasks WITH accepted recovery',G1,tk(True)),('tasks WITHOUT',G0,tk(False))):
    if g: pr(f"- {nm} (tasks {gs}, {len(g)} cells): base {rate('base',g):.1f}, C {rate('C',g):.1f}, R {rate('R',g):.1f}; R-C {rate('R',g)-rate('C',g):+.1f}; R-base {rate('R',g)-rate('base',g):+.1f}; C-base {rate('C',g)-rate('base',g):+.1f}; C->R win/loss {fl('C','R',g)}")
# cluster bootstrap by task of R-C within group (descriptive)
rng=np.random.default_rng(20261201)
def bs(ts):
    d=lambda cs:[P['R'][c]['ok']-P['C'][c]['ok'] for c in cs]
    B=[]
    for _ in range(20000):
        s=rng.choice(ts,len(ts)); x=[v for t in s for v in d(tasks[t])]; B.append(100*np.mean(x))
    return np.percentile(B,[2.5,97.5])
for nm,ts in(('with',tk(True)),) : pr(f'- R-C bootstrap 95% ({nm}, {len(ts)} task clusters): [{bs(ts)[0]:.1f}, {bs(ts)[1]:.1f}]')
pr('\nAll 10 tasks have >= 1 accepted segment, so the registered with/without split is empty. Post-hoc descriptive split (not registered): HIGH = tasks with >= 1000 accepted recovery frames, LOW = fewer.')
for nm,ts in(('HIGH',[t for t in range(10) if rec_fr[t]>=1000]),('LOW',[t for t in range(10) if rec_fr[t]<1000])):
    g=[c for t in ts for c in tasks[t]]; b=bs(ts)
    pr(f"- {nm} (tasks {ts}, {len(g)} cells, {sum(rec_fr[t] for t in ts)} recovery frames): base {rate('base',g):.1f}, C {rate('C',g):.1f}, R {rate('R',g):.1f}; R-C {rate('R',g)-rate('C',g):+.1f} (boot95 [{b[0]:.1f},{b[1]:.1f}]); R-base {rate('R',g)-rate('base',g):+.1f}; C-base {rate('C',g)-rate('base',g):+.1f}; C->R win/loss {fl('C','R',g)}")
# failure types
pr('\n## failure types per arm (plus panel, all 105)\n| arm | fails | no_lift | lifted_not_completed | closes/ep | closes per no_lift fail | mean steps |\n|--|--|--|--|--|--|--|')
for a in('base','C','R'):
    u=[P[a][c] for c in cells]; f=[x for x in u if not x['ok']]; nl=[x for x in f if x['phase']=='no_lift']
    pr(f"| {a} | {len(f)} | {len(nl)} | {sum(x['phase']=='lifted_not_completed' for x in f)} | {np.mean([x['closes'] for x in u]):.2f} | {np.mean([x['closes'] for x in nl]):.2f} | {np.mean([x['t'] for x in u]):.0f} |")
pr('\n## no-lift failures per arm x task (n of base/C/R)\n| task | base | C | R |\n|--|--|--|--|')
for t,cs in tasks.items(): pr(f"| {t} | "+" | ".join(str(sum((not P[a][c]['ok']) and P[a][c]['phase']=='no_lift' for c in cs)) for a in('base','C','R'))+' |')
# both-arm outcome patterns
pat=collections.Counter((P['base'][c]['ok'],P['C'][c]['ok'],P['R'][c]['ok']) for c in cells)
pr('\n## outcome patterns (base,C,R) -> cells\n'+'; '.join(f'{k}: {v}' for k,v in sorted(pat.items())))
# examples
def ex(c): return ' | '.join(f"{a}: ok={P[a][c]['ok']} t={P[a][c]['t']} closes={P[a][c]['closes']} lifts={P[a][c]['lifts']} phase={P[a][c]['phase']}" for a in('base','C','R'))
pr('\n## example cells (quoted from outputs.jsonl; task, family)')
pick={'R win (base fail, R ok)':[c for c in cells if not P['base'][c]['ok'] and P['R'][c]['ok']][:3],'R loss (base ok, R fail)':[c for c in cells if P['base'][c]['ok'] and not P['R'][c]['ok']][:3],'C win':[c for c in cells if not P['base'][c]['ok'] and P['C'][c]['ok']][:2],'C loss':[c for c in cells if P['base'][c]['ok'] and not P['C'][c]['ok']][:2]}
for k,v in pick.items():
    for c in v: pr(f"- {k}: {c} (task {P['base'][c]['task']}, {P['base'][c]['family']}): {ex(c)}")
open('results/breakdown.md','w').write('\n'.join(out)); json.dump(J,open('results/breakdown.json','w'))
