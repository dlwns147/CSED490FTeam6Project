# E-0059 p2 part 1: compare the 10 re-run cells (adapted TurboVLA via local-ONNX relay; our head in use, simulation) with the stored board rows. Reads the outputs copied to results/probes/p2_part1/.
import json,glob,os,numpy as np
P='experiments/E-0059/results/probes/'; D=P+'p2_part1/'; I=P+'inputs/'
cells=json.load(open(P+'p2_part1_cells.json')); U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
X=json.load(open(I+'p2_ext_g359.json')); TV={v['task']:v['row'] for v in X.values() if v['run']=='g359'}
G=json.load(open(I+'g379.json')); PT={v['task']:v['rows'][0] for v in G.values()}
B=json.load(open(I+'e59_g338.json')); SIM={v['task']:v['rows'][0] for v in B.values()}
def rd(n,t):
    f=f'{D}{n}_t{t}.json'
    if not os.path.exists(f): return None
    return json.load(open(f))
L=['# p2 part 1: 10 recorded cells re-run in simulation\n','Adapted TurboVLA: local FP32 ONNX graph (sha256 7c55fc26...) on gs09 CPU, text features from the RELEASED text encoder (the fine-tuned one is lost), Pi compute time replaced by seeded draws from the 667 board-measured times (median 1198 ms -> 24-25 control steps). Ours: t2_ours_para_t in simulation, delay 2, async, E 8. Same harness, init 0, seed 5000 as the stored rows.\n',
 '| cell | family | base task | stored board TV: ok / t / lift | re-run TV: ok / t / lift / decisions / mean delay | stored board ours: ok / t / lift | re-run ours (sim): ok / t / lift | stored BCall sim (other head) ok |','|---|---|---|---|---|---|---|---|']
agree_tv=agree_o=n_tv=n_o=0; rec=[]
for t in cells:
    a=TV[t]; r=rd('tv',t); o=PT[t]; ro=rd('ours',t); fm=lambda x:'%s / %s / %s'%(int(bool(x['ok'])),x['t'],x['t_lift'])
    rr=r['rows'][0] if r else None; ror=ro['rows'][0] if ro else None
    if rr: n_tv+=1; agree_tv+=int(bool(rr['ok'])==bool(a['ok']))
    if ror: n_o+=1; agree_o+=int(bool(ror['ok'])==bool(o['ok']))
    tvtxt=(fm(rr)+' / %s / %.1f'%(rr['ninf'],np.mean(rr['dd']) if rr.get('dd') else float('nan'))) if rr else 'not finished'
    L.append(f"| {t} | {U[t]['family']} | {U[t]['base']} | {fm(a)} | {tvtxt} | {fm(o)} | {fm(ror) if ror else 'not finished'} | {int(bool(SIM[t]['ok']))} |")
    rec.append(dict(task=t,stored_tv=bool(a['ok']),rerun_tv=(bool(rr['ok']) if rr else None),stored_ours_board=bool(o['ok']),rerun_ours=(bool(ror['ok']) if ror else None)))
L.append(f'\nOutcome agreement with the stored board row: adapted TV {agree_tv}/{n_tv}; ours {agree_o}/{n_o}.')
for nm,key in (('adapted TV',('stored_tv','rerun_tv')),('ours',('stored_ours_board','rerun_ours'))):
    x=[r for r in rec if r[key[1]] is not None]; L.append(f'{nm}: stored successes {sum(r[key[0]] for r in x)}, re-run successes {sum(r[key[1]] for r in x)} of {len(x)}')
open(P+'p2_part1.md','w').write('\n'.join(L)); print('\n'.join(L))
