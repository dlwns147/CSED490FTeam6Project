# E-0032: summarize evaluation jsons of one arm: python summarize_eval.py DIR [OUT.jsonl]
# Units: plus cell (one ep) = unit "p<id>"; standard init = "s<task>_<ep>". Writes one line per unit: ok, no-lift, closes (gripper cmd 0->1 transitions in trace), t, t_lift.
import json,glob,os,sys
d=sys.argv[1]; out=[]
for f in sorted(glob.glob(d+'/e_*.json')):
    nm=os.path.basename(f)[2:-5]; z=json.load(open(f)); task=z['args'].get('task') if isinstance(z.get('args'),dict) else None
    for r in z['rows']:
        tr=r.get('tr') or []; g=[x[7]>0 for x in tr]; closes=sum(1 for i in range(1,len(g)) if g[i] and not g[i-1])+(1 if g and g[0] else 0)
        unit=nm if nm[0]=='p' else f"{nm}_{r['ep']}"
        out.append(dict(unit=unit,suite=('plus' if nm[0]=='p' else 'std'),task=(int(nm[1:]) if nm[0]=='s' else None),cell=nm,ok=bool(r['ok']),nolift=(not r['ok'] and r.get('t_lift') is None),closes=closes,t=r['t'],t_lift=r.get('t_lift')))
if len(sys.argv)>2: open(sys.argv[2],'w').write('\n'.join(json.dumps(x) for x in out)+'\n')
import statistics as S
for s in ('plus','std'):
    x=[o for o in out if o['suite']==s]
    if x:
        nl=[o for o in x if o['nolift']]
        print(s,'n',len(x),'ok %.1f'%(100*S.mean(o['ok'] for o in x)),'nolift',len(nl),'closes/nolift %.1f'%(S.mean(o['closes'] for o in nl) if nl else float('nan')))
