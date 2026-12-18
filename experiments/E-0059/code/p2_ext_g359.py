# E-0059 p2 part 1/2: read-only extraction of the adapted-TurboVLA board runs (g359 = 210 cells, g304 = 105 cells): per-cell outcome, lift, time, Pi ms, delay. Runs on gs09 (reads /SSD/dl_imp_vla/rt).
import json,glob,os,sys,re
out={}
for g in ('g359','g304'):
    for f in sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{g}/*.json')):
        d=json.load(open(f)); r=d['rows'][0]
        m=re.search(r'_t(\d+)\.json',f); t=int(m.group(1))
        out[f'{g}:{t}']=dict(run=g,task=t,args={k:d['args'][k] for k in ('E','d','dauto','mode','seed','init0','eps')},row={k:(v if not isinstance(v,(list,dict)) else None) for k,v in r.items()},row_lists={k:len(v) for k,v in r.items() if isinstance(v,(list,dict))},pi_ms=d.get('pi_ms'),rate=d.get('rate'),desc=d.get('desc'),mtime=os.path.getmtime(f))
json.dump(out,open('/SSD/dl_imp_vla/e59p2_ext_g359.json','w'))
k=next(iter(out)); print(k,json.dumps(out[k])[:1500]); print(len(out))
