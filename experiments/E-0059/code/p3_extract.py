# E-0059 p3: per-episode board records of the g359 (adapted TurboVLA) and g379 (ours) runs, all 210 cells, summary fields; dd, tr for the 20 selected cells. Runs in the gs09 container (reads rt/g359, rt/g379).
import json,glob,re,sys
SEL=set(json.load(open('/SSD/dl_imp_vla/e59p3/cells20_tasks.json'))); out={}
for run,pat in (('g359','/SSD/dl_imp_vla/rt/g359/piturbobcSp_*_sc5000_t*.json'),('g379','/SSD/dl_imp_vla/rt/g379/pt_*_sc5000_t*.json')):
    for f in sorted(glob.glob(pat)):
        t=int(re.search(r'_t(\d+)\.json',f).group(1)); d=json.load(open(f)); r=d['rows'][0]; a=d['args']
        o=dict(run=run,task=t,ok=bool(r['ok']),t_ok=r['t_ok'],t_lift=r['t_lift'],t=r['t'],acts=r['acts'],holds=r['holds'],ninf=r['ninf'],dd=r['dd'],args={k:a[k] for k in ('policy','E','d','mode','dauto','seed','init0','eps','nfe') if k in a},desc=d['desc'],pi_ms=d['pi_ms'] if isinstance(d['pi_ms'],list) and run=='g379' else None,ntr=len(r['tr']) if r.get('tr') else None,mtime=__import__('os').path.getmtime(f))
        if t in SEL: o['tr']=r['tr']
        out[f'{run}:{t}']=o
json.dump(out,open(sys.argv[1],'w')); print(len(out))
