# E-0059 p3 part 2: replay of 20 recorded cells (recovered rival with its own text encoder on cuda, ours in simulation), each at the episode's recorded per-decision delays, against the board rows.
# first step where the trajectories part = first tick where the end-effector position of the replay differs from the board's trace by > 5 mm, or the gripper command differs (trace columns: t, bowl xyz, eef xyz, gripper cmd, ...).
import json,os,glob,collections,numpy as np,sys
P='experiments/E-0059/results/probes/'; O=P+'p3/part2/'; cells=json.load(open(P+'p3_cells20.json')); d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
def load(kind,t):
    f=O+f'{kind}_t{t}.json'
    if not os.path.exists(f): return None
    return json.load(open(f))['rows'][0]
def first_part(tr_a,tr_b,tol=0.005):
    n=min(len(tr_a),len(tr_b))
    for i in range(n):
        a=tr_a[i]; b=tr_b[i]
        if np.abs(np.array(a[4:7])-np.array(b[4:7])).max()>tol or abs(a[7]-b[7])>0.5: return i
    return None if len(tr_a)==len(tr_b) else n
rows=[]
for kind,run in (('tv','g359'),('ours','g379')):
    for c in cells:
        t=c['task']; r=load(kind,t); b=d[f'{run}:{t}']
        if r is None: rows.append(dict(kind=kind,task=t,done=False)); continue
        rows.append(dict(kind=kind,task=t,family=c['family'],base=c['base'],done=True,board_ok=b['ok'],ok=bool(r['ok']),board_lift=b['t_lift'],lift=r['t_lift'],board_t=b['t'],t=r['t'],board_acts=b['acts'],acts=r['acts'],board_ninf=b['ninf'],ninf=r['ninf'],dd_equal_prefix=(r['dd']==b['dd'][:len(r['dd'])]),replay_over=r.get('replay_over'),first_part=first_part(b['tr'],r['tr']),dmin=r['dmin'],board_dmin=None))
json.dump(rows,open(P+'p3/part2_rows.json','w'),indent=1)
for kind,name in (('tv','recovered rival (own text encoder), cuda graph, recorded delays'),('ours','ours (t2_ours_para_t, simulation), recorded delays')):
    R=[r for r in rows if r['kind']==kind and r['done']]; pr(f'## {name}: {len(R)} of 20 cells done')
    if not R: continue
    ag=sum(r['ok']==r['board_ok'] for r in R); pr(f'- outcome agrees with the board row: {ag} of {len(R)}; replay successes {sum(r["ok"] for r in R)}, board successes (same cells) {sum(r["board_ok"] for r in R)}')
    c4=collections.Counter((r['board_ok'],r['ok']) for r in R); pr(f'- board ok -> replay ok: {c4[(True,True)]}; board ok -> replay fail: {c4[(True,False)]}; board fail -> replay ok: {c4[(False,True)]}; board fail -> replay fail: {c4[(False,False)]}')
    both=[r for r in R if r['lift'] is not None and r['board_lift'] is not None]; dl=[r['lift']-r['board_lift'] for r in both]
    pr(f'- lift step (both lifted: {len(both)}): replay - board median {np.median(dl) if dl else None}, max |diff| {max(abs(x) for x in dl) if dl else None}; lifted in replay but not on the board {sum(r["lift"] is not None and r["board_lift"] is None for r in R)}, on the board but not in replay {sum(r["lift"] is None and r["board_lift"] is not None for r in R)}')
    okb=[r for r in R if r['ok'] and r['board_ok']]; pr(f'- end step (both ok: {len(okb)}): replay - board median {np.median([r["t"]-r["board_t"] for r in okb]) if okb else None}; executed actions replay - board median {np.median([r["acts"]-r["board_acts"] for r in okb]) if okb else None}')
    fp=[r['first_part'] for r in R]; pr(f'- first step where the trajectory parts from the board trace (>5 mm or gripper command): none in {sum(x is None for x in fp)}; values {sorted(x for x in fp if x is not None)}')
    pr(f'- decisions: same count as the board {sum(r["ninf"]==r["board_ninf"] for r in R)} of {len(R)}; recorded delays used as recorded (prefix equal) {sum(bool(r["dd_equal_prefix"]) for r in R)} of {len(R)}; decisions beyond the recorded list (fallback = median delay): total {sum(r["replay_over"] or 0 for r in R)}')
    pr('| cell | family | base | board ok/lift/t | replay ok/lift/t | first part | decisions board/replay |\n|---|---|---|---|---|---|---|')
    for r in R: pr(f'| {r["task"]} | {r["family"]} | {r["base"][-18:]} | {int(r["board_ok"])}/{r["board_lift"]}/{r["board_t"]} | {int(r["ok"])}/{r["lift"]}/{r["t"]} | {r["first_part"]} | {r["board_ninf"]}/{r["ninf"]} |')
    fam=collections.defaultdict(lambda:[0,0])
    for r in R: fam[r['family']][0]+=1; fam[r['family']][1]+=int(r['ok']==r['board_ok'])
    pr('- agreement by family: '+', '.join(f'{k} {v[1]}/{v[0]}' for k,v in sorted(fam.items())))
    bo=collections.defaultdict(lambda:[0,0])
    for r in R: bo[r['board_ok']][0]+=1; bo[r['board_ok']][1]+=int(r['ok']==r['board_ok'])
    pr('- agreement by recorded outcome: '+', '.join(f'board {"ok" if k else "fail"} {v[1]}/{v[0]}' for k,v in bo.items()))
open(P+'p3_part2.md','w').write('\n'.join(out)); print('\n'.join(out))
