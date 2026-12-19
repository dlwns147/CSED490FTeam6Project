# E-0059 p9 part 2: the 70 slot-0 cells of panel210 in five blocks (registration "Units per arm", "Pairing"). Reads only manifest metadata (family, base, slot, ids); opens no outcome.
# base tasks sorted by name, index j (from 0) -> block j mod 5 (+1); inside a block: base task, then family (lexical); arm order alternates, ours first in blocks 1,3,5. Writes results/panel70_schedule.json with its hash.
import json,hashlib,collections
CF='experiments/E-0059/results/cells_d1.json'; raw=open(CF,'rb').read(); sha=hashlib.sha256(raw).hexdigest(); c=json.loads(raw); s0=[x for x in c['panel210'] if x['slot']==0]
bases=sorted({x['base'] for x in s0}); fams=sorted({x['family'] for x in s0}); blocks=[]
for b in range(5):
    bt=[x for j,x in enumerate(bases) if j%5==b]; cells=sorted([x for x in s0 if x['base'] in bt],key=lambda x:(x['base'],x['family']))
    blocks.append(dict(block=b+1,base_tasks=bt,arm_order=['ours','rival'] if b%2==0 else ['rival','ours'],cells=[dict(task=x['task'],init=x['init'],family=x['family'],base=x['base']) for x in cells]))
chk=dict(n_cells=sum(len(b['cells']) for b in blocks),per_block=[len(b['cells']) for b in blocks],strata_unique=len({(x['family'],x['base']) for x in s0})==70,families_per_block=[sorted(collections.Counter(x['family'] for x in b['cells']).values()) for b in blocks],
    family_counts=dict(collections.Counter(x['family'] for x in s0)),base_counts=dict(collections.Counter(x['base'] for x in s0)),distinct_cells=len({(x['task'],x['init']) for x in s0}),distinct_variants=len({x['task'] for x in s0}),
    in_dev70=len({x['task'] for x in s0}&{x['task'] for x in c['dev70']}),slots={str(k):v for k,v in collections.Counter(x['slot'] for x in s0).items()})
body=dict(cells_file=CF,cells_file_sha256=sha,rule='slot==0 of panel210; base tasks sorted, block = index mod 5; cells ordered by base task then family; ours first in blocks 1,3,5',blocks=blocks,checks=chk)
txt=json.dumps(body,indent=1,sort_keys=True); body['schedule_sha256']=hashlib.sha256(txt.encode()).hexdigest()
json.dump(body,open('experiments/E-0059/results/panel70_schedule.json','w'),indent=1,sort_keys=True); print(body['schedule_sha256']); print(json.dumps(chk))
assert chk['n_cells']==70 and chk['per_block']==[14]*5 and chk['strata_unique'] and chk['distinct_cells']==70 and chk['in_dev70']==0 and all(set(v)=={2} for v in chk['families_per_block'])
