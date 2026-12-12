import json,sys,glob,numpy as np
sys.path.insert(0,'experiments/E-0037/code'); from recon import recon
# validate on E-0034 (final roff) and E-0036 p1 (rec at releases)
bad=0;n=0
for f in sorted(glob.glob('experiments/E-0034/results/raw/F3_v10_*_t*.json')):
    d=json.load(open(f)); a=d['args']
    for r in d['rows']:
        ro,vl,rt=recon(r,a['seed'],a['amp'])
        n+=1; e=abs(ro[-1]-r['e33']['roff']); 
        if e>1e-6: bad+=1
print('E34 final-roff mismatches',bad,'of',n)
bad=0;n=0;errs=[]
for f in sorted(glob.glob('experiments/E-0036/results/probes/p1raw/F3_*.json')):
    d=json.load(open(f)); a=d['args']
    for r in d['rows']:
        ro,vl,rt=recon(r,a['seed'],a['amp']); n+=1
        if abs(ro[-1]-r['e33']['roff'])>1e-6: bad+=1
        y0=r['e33']['rfin'][1]-r['e33']['roff']
        for q in r['rc']['rel']:
            t=q['t']; idx=[i for i,x in enumerate(r['tr']) if x[0]==t]
            if idx: errs.append(abs(y0+ro[idx[0]]-q['rec'][1]))
print('E36 mismatches',bad,'of',n,'rec_y err at releases: n',len(errs),'median',np.median(errs),'max',np.max(errs))
