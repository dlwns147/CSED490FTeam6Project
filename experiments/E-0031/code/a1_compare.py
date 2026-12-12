# A1: compare two sim-variant dirs cell by cell: action traces (act.npy: every decision's 16x7 chunk), executed actions in the rows, outcome, delays.
import json,glob,sys,os,numpy as np
A,B=sys.argv[1],sys.argv[2]; out=[]
for f in sorted(glob.glob(A+'/*.json')):
    g=os.path.join(B,os.path.basename(f))
    if not os.path.exists(g): out.append(dict(cell=os.path.basename(f),missing=True)); continue
    a,b=json.load(open(f)),json.load(open(g)); ra,rb=a['rows'][0],b['rows'][0]
    xa,xb=np.load(f.replace('.json','.act.npy')),np.load(g.replace('.json','.act.npy'))
    n=min(len(xa),len(xb)); md=float(np.abs(xa[:n]-xb[:n]).max()) if n else float('nan')
    out.append(dict(cell=os.path.basename(f).split('sc')[1][:-5],ok=(ra['ok'],rb['ok']),t=(ra['t'],rb['t']),ndec=(len(xa),len(xb)),dd_equal=ra['dd']==rb['dd'],max_abs_act_diff=md,
        same_outcome=(ra['ok']==rb['ok'] and ra['t']==rb['t']),same_ndec=len(xa)==len(xb)))
d=[o for o in out if not o.get('missing')]
print('| cell | ok A/B | steps A/B | decisions A/B | dd equal | max abs diff over action chunks |\n|---|---|---|---|---|---|')
for o in d: print(f"| {o['cell']} | {o['ok'][0]}/{o['ok'][1]} | {o['t'][0]}/{o['t'][1]} | {o['ndec'][0]}/{o['ndec'][1]} | {o['dd_equal']} | {o['max_abs_act_diff']:.3g} |")
print(f"\ncells compared {len(d)}; identical outcome+steps {sum(o['same_outcome'] for o in d)}; same #decisions {sum(o['same_ndec'] for o in d)}; dd equal {sum(o['dd_equal'] for o in d)}; max over cells of max abs diff {max(o['max_abs_act_diff'] for o in d):.3g}")
json.dump(out,open(sys.argv[3],'w')) if len(sys.argv)>3 else None
