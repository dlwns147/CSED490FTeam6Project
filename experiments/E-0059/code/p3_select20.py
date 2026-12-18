# E-0059 p3 part 2: the 20 recorded cells to replay. Rule fixed before any run: base tasks in alphabetical order (10); in each, two picks: the pick j (j=0..19 over the list) wants the
# recorded adapted-TurboVLA outcome success if j is even, failure if odd, and the family families[j % 7] (families: Backg Camer Langu Light Objec Robot Senso); candidates = g359 cells of that base task,
# not yet picked; take the lowest task id with the wanted outcome in the wanted family, else the lowest id with the wanted outcome in the next family in the rotation, else the lowest id of the other outcome.
import json
P='experiments/E-0059/results/probes/'; I=P+'inputs/'
U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
X=json.load(open(I+'p2_ext_g359.json')); TV={v['task']:bool(v['row']['ok']) for v in X.values() if v['run']=='g359'}
PT={v['task']:bool(v['rows'][0]['ok']) for v in json.load(open(I+'g379.json')).values()}
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; bases=sorted({U[t]['base'] for t in TV}); sel=[]; j=0
for b in bases:
    pool=sorted(t for t in TV if U[t]['base']==b)
    for k in range(2):
        want=(j%2==0); chosen=None
        for dfam in range(7):
            f=fam[(j+dfam)%7]; c=[t for t in pool if t not in sel and U[t]['family']==f and TV[t]==want]
            if c: chosen=c[0]; break
        if chosen is None: c=[t for t in pool if t not in sel and TV[t]!=want]; chosen=c[0]
        sel.append(chosen); j+=1
rows=[dict(task=t,family=U[t]['family'],base=U[t]['base'],tv_board_ok=TV[t],ours_board_ok=PT[t]) for t in sel]
for r in rows: print(r)
print('families',sorted({r['family'] for r in rows}),'TV ok',sum(r['tv_board_ok'] for r in rows),'ours ok',sum(r['ours_board_ok'] for r in rows))
json.dump(rows,open(P+'p3_cells20.json','w'),indent=1)
