# E-0059 p4: item files of the 8 workers (2 per GPU 0-3). item = TAG KIND TASK POSE NODRAW. part 1 and the controls run with P4_NODRAW=1 (bit-identity checked in the smoke and again in part 5); part 5 runs each cell with and without.
import json
L=json.load(open('experiments/E-0059/results/probes/p4/lists.json')); C18,CTL,T5=L['C18'],L['CTL'],L['T5']
cost={('tv',0):170,('tv',1):45,('ours',0):65,('ours',1):35}
groups=[]
for t in C18: groups.append((sum(cost[(k,1)] for k in('tv','ours'))*2,[f'p1_{k}_{t}_{a} {k} {t} {pm} 1' for k in('tv','ours') for a,pm in(('a','none'),('b','rel'))]))
for t in CTL: groups.append((sum(cost[(k,1)] for k in('tv','ours')),[f'ct_{k}_{t} {k} {t} same 1' for k in('tv','ours')]))
g5=[(sum(cost[(k,n)] for k in('tv','ours') for n in(0,1)),[f'p5_{k}_{t}_{nm} {k} {t} none {n}' for k in('tv','ours') for nm,n in(('draw',0),('nodraw',1))]) for t in T5]
W=[dict(load=0,items=[],tail=[]) for _ in range(8)]
for c,it in sorted(groups,key=lambda x:-x[0]): w=min(W,key=lambda w:w['load']); w['load']+=c; w['items']+=it
for c,it in g5: w=min(W,key=lambda w:w['load']); w['load']+=c; w['tail']+=it
for i,w in enumerate(W): open(f'experiments/E-0059/results/probes/p4/items_w{i}.txt','w').write('\n'.join(w['items']+w['tail'])+'\n'); print(i,len(w['items']),len(w['tail']),w['load'])
