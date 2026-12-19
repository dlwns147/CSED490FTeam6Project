# E-0059 p4: lists and input files for the gs09 work folder (delays recorded on the board per episode, the release env's settled bowl pose per cell, the cell lists).
import json,hashlib
P='experiments/E-0059/results/probes/'; I=P+'inputs/'
X=json.load(open(I+'p3_ext_g359_g379.json')); U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
C18=[173,185,191,431,432,797,1172,1182,1189,1549,1577,1996,2003,2023,2029,2324,2329,2344]
CTL=[15,919,1072,2169,2103,397,1587,722,2282,367]; T5=[15,919,1072,2103,1587,722]
used=set(json.load(open('experiments/E-0058/results/probes/p3_data/used210_tasks.json')))
assert all(t in used for t in C18+CTL) and not set(C18)&set(CTL) and set(T5)<=set(CTL)
assert all(U[t]['base']=='on_the_ramekin' for t in C18)
fam={f:[t for t in CTL if U[t]['family']==f] for f in sorted({U[t]['family'] for t in CTL})}; print('control families',{k:len(v) for k,v in fam.items()})
allc=sorted(set(C18+CTL))
dd_tv={str(t):X['g359:%d'%t]['dd'] for t in allc}; dd_o={str(t):X['g379:%d'%t]['dd'] for t in allc}
json.dump(dd_tv,open(P+'p4/dd_tv.json','w')); json.dump(dd_o,open(P+'p4/dd_ours.json','w'))
rec={t:dict(tv_ok=bool(X['g359:%d'%t]['ok']),tv_acts=X['g359:%d'%t]['acts'],tv_t_lift=X['g359:%d'%t]['t_lift'],o_ok=bool(X['g379:%d'%t]['ok']),o_acts=X['g379:%d'%t]['acts'],o_t_lift=X['g379:%d'%t]['t_lift'],family=U[t]['family'],base=U[t]['base']) for t in allc}
json.dump(dict(C18=C18,CTL=CTL,T5=T5,rec=rec),open(P+'p4/lists.json','w'),indent=1)
print('18 cells recorded: tv ok',sum(rec[t]['tv_ok'] for t in C18),'ours ok',sum(rec[t]['o_ok'] for t in C18))
