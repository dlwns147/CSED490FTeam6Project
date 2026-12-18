# E-0059 p1 step 3: paired outcomes on the stored 210 cells (E-0029 panel, init 0, seed 5000) and repeat/flip rates. Stored records only.
import json,collections,re,itertools
S='/login-scratch/claude-9112/s/112756390373/scratchpad/rec/'; OUT='experiments/E-0059/results/probes'
U=json.load(open(S+'universe.json')); V={v['task']:v for v in U['V']}
def load(f):
    d=json.load(open(S+f+'.json')); o={}
    for k,v in d.items():
        r=v['rows'][0]; o[v['task']]=dict(ok=int(bool(r['ok'])),lift=r['t_lift'] is not None,t=r['t'],t_ok=r['t_ok'],key=k)
    return o
BC=load('ref_g339'); PT=load('g379'); SIM=load('e59_g338'); T=load('e59_g360')
tasks=sorted(BC); assert tasks==sorted(PT)==sorted(T)==sorted(SIM)
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']
def stage(o): return 'ok' if o['ok'] else ('fail_after_lift' if o['lift'] else 'fail_no_lift')
lines=[]
def pr(*a): lines.append(' '.join(str(x) for x in a))
pr('# paired outcomes (step 3), 210 cells = E-0029 panel (task variant, init 0, seed 5000)\n')
pr('Records: teacher = pi0.5 in simulation, zero delay (rt/g360, remote policy); ours = t2_ours_para_t on the board (E-0029 g379, 187/210); BCall = retained g339 board run (172/210) and its simulation (rt/g338). Delay/simulator differ: board vs simulation; the teacher has no board delay.')
pr('Totals: teacher',sum(T[t]['ok'] for t in tasks),'ours(board)',sum(PT[t]['ok'] for t in tasks),'BCall(board)',sum(BC[t]['ok'] for t in tasks),'BCall(sim)',sum(SIM[t]['ok'] for t in tasks),'\n')
def four(A,B,sel):
    c=collections.Counter(); 
    for t in sel: c[(A[t]['ok'],B[t]['ok'])]+=1
    return c[(1,1)],c[(1,0)],c[(0,1)],c[(0,0)]
pr('## Teacher (pi0.5 sim) vs ours (board): both / teacher only / ours only / neither')
pr('| group | n | both | teacher only | ours only | neither |\n|---|---|---|---|---|---|')
for fm in fam+['all']:
    sel=[t for t in tasks if fm=='all' or V[t]['family']==fm]; pr('|',fm,'|',len(sel),'|',' | '.join(map(str,four(T,PT,sel))),'|')
BT=sorted({V[t]['base'] for t in tasks})
pr('\n by base task')
pr('| base task | n | both | teacher only | ours only | neither |\n|---|---|---|---|---|---|')
for b in BT:
    sel=[t for t in tasks if V[t]['base']==b]; pr('|',b,'|',len(sel),'|',' | '.join(map(str,four(T,PT,sel))),'|')
pr('\n## ours vs BCall (board): both / ours only / BCall only / neither (E-0029: 20 new-only, 5 BCall-only)')
pr(four(PT,BC,tasks)); 
pr('\n## teacher vs BCall (board)'); pr(four(T,BC,tasks))
pr('\n## failure stage of ours (board) split by whether teacher solved the cell')
c=collections.Counter()
for t in tasks:
    if not PT[t]['ok']: c[(stage(PT[t]),'teacher ok' if T[t]['ok'] else 'teacher fails')]+=1
pr(dict(c))
pr('\nfailure stage of teacher (sim):',dict(collections.Counter(stage(T[t]) for t in tasks if not T[t]['ok'])),'; ours (board):',dict(collections.Counter(stage(PT[t]) for t in tasks if not PT[t]['ok'])))
pr('\n## ours failures by family and stage (no lift / after lift) and teacher status')
pr('| family | ours fails | no lift | after lift | teacher also fails | teacher solves |\n|---|---|---|---|---|---|')
for fm in fam:
    f=[t for t in tasks if V[t]['family']==fm and not PT[t]['ok']]
    pr('|',fm,'|',len(f),'|',sum(not PT[t]['lift'] for t in f),'|',sum(PT[t]['lift'] for t in f),'|',sum(not T[t]['ok'] for t in f),'|',sum(T[t]['ok'] for t in f),'|')
# upper bounds
nf=sum(1-PT[t]['ok'] for t in tasks); nfT=sum((1-PT[t]['ok'])*T[t]['ok'] for t in tasks)
pr(f'\nCells: ours fails {nf} (bound {nf/210*100:.2f} pts); of them teacher solves {nfT} ({nfT/210*100:.2f} pts, "recoverable if the student matched the teacher on cells it misses"); ours-only cells (teacher fails, ours ok): {sum(PT[t]["ok"]*(1-T[t]["ok"]) for t in tasks)}')
# sim vs board (same head family BCall)
pr('\n## BCall: sim vs board per cell (delay and simulator differ)'); pr(four(SIM,BC,tasks),'(both, sim only, board only, neither)')
# repeats: g378 vs g379 pt on 30 Language cells
G378=json.load(open(S+'ref_g378.json')); pt378={v['task']:int(bool(v['rows'][0]['ok'])) for k,v in G378.items() if k.startswith('pt_')}
pr('\n## Same head run twice (E-0029 g378 vs g379, Language 30 cells, same cell, same seed 5000, board): both ok / flips:',sum(pt378[t]*PT[t]['ok'] for t in pt378),'/',sum(pt378[t]!=PT[t]['ok'] for t in pt378),'of',len(pt378))
# BCall sim vs retrained seeds (different heads, same cells)
G=json.load(open(S+'e59_g340.json'))
for s in ('13001','13002'):
    o={v['task']:int(bool(v['rows'][0]['ok'])) for k,v in G.items() if k.startswith('s'+s)}
    pr(f'BCall sim seed head {s} vs the original BCall sim head (retrained head, same 210 cells): flips',sum(o[t]!=SIM[t]['ok'] for t in o),'of',len(o),'; successes',sum(o.values()),'vs',sum(SIM[t]['ok'] for t in o))
# E-0049: fresh-init outcomes of the same task (HEF = deployed board arm?), r1 vs r2
EX=[json.loads(l) for l in open('experiments/E-0049/results/executions.jsonl')]
pr('\n## E-0049 (board, fresh inits on the same variants): within-arm flips between pair 1 and 2 (same scene, different client/reset seed), and vs init 0')
by=collections.defaultdict(dict)
for r in EX: by[(r['arm'],r['task'],r['init'])][r['pair']]=r['success']
for arm in ('hef','float'):
    k=[(a,t,i) for (a,t,i) in by if a==arm]; fl=sum(by[x][1]!=by[x][2] for x in k)
    pr(f' arm {arm}: scenes {len(k)}; success r1 {sum(by[x][1] for x in k)}, r2 {sum(by[x][2] for x in k)}; pair-flip {fl} ({fl/len(k):.3f})')
k=[(a,t,i) for (a,t,i) in by if a=='hef']
fl0=[(by[x][1]!=PT[x[1]]['ok'],by[x][2]!=PT[x[1]]['ok']) for x in k]
pr(f' hef vs ours-g379 at init 0 on the same task: disagreement r1 {sum(a for a,b in fl0)}/{len(k)}, r2 {sum(b for a,b in fl0)}/{len(k)} (different head arm/delay path: E-0049 arm hef; inits fresh)')
fl0f=[(by[('float',x[1],x[2])][1]!=PT[x[1]]['ok']) for x in k]
pr(f' float-arm r1 vs ours-g379 init 0: {sum(fl0f)}/{len(k)}; hef vs float same scene r1: {sum(by[x][1]!=by[("float",x[1],x[2])][1] for x in k)}/{len(k)}')
open(OUT+'/p1_pairs.md','w').write('\n'.join(lines)+'\n')
# save for step 4
json.dump(dict(tasks=tasks,T={t:T[t]['ok'] for t in tasks},PT={t:PT[t]['ok'] for t in tasks},BC={t:BC[t]['ok'] for t in tasks},
  fam={t:V[t]['family'] for t in tasks},base={t:V[t]['base'] for t in tasks}),open(S+'pairs.json','w'))
print('\n'.join(lines))
