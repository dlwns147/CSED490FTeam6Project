# E-0059 p2 part 1: choose the 10 recorded cells to re-run (deterministic): one cell per family (7) with the family's first task id in the panel,
# plus the 3 cells of base task on_the_ramekin that differ most in outcome (so the ramekin base task, whose start scene our simulator shifts, is covered). Outcome mix reported.
import json
P='experiments/E-0059/results/probes/'
d=json.load(open(P+'inputs/p2_ext_g359.json')); U={v['task']:v for v in json.load(open(P+'inputs/universe.json'))['V']}
c={v['task']:v for k,v in d.items() if v['run']=='g359'}
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; sel=[]
for f in fam:
    ts=sorted(t for t in c if U[t]['family']==f)
    # alternate: first ok cell for even family index, first failing cell for odd, so both outcomes occur
    want=bool(fam.index(f)%2==0); pick=[t for t in ts if bool(c[t]['row']['ok'])==want][:1] or ts[:1]; sel+=pick
ram=sorted(t for t in c if 'ramekin' in U[t]['base'] and 'on_the_ramekin' in U[t]['base'] and t not in sel)
rf=[t for t in ram if not c[t]['row']['ok']][:2]+[t for t in ram if c[t]['row']['ok']][:1]; sel+=rf
sel=sel[:10]; print(sel)
for t in sel: print(t,U[t]['family'],U[t]['base'],'g359 ok',c[t]['row']['ok'],'t',c[t]['row']['t'],'lift',c[t]['row']['t_lift'],'desc',c[t]['desc'])
json.dump(sel,open(P+'p2_part1_cells.json','w'))
